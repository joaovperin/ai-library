"""Hook de verificação de segurança com NVIDIA SkillSpector. Python 3.10+."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

SKILLSPECTOR_URL = "https://github.com/NVIDIA/SkillSpector"
BLOCKING_RECOMMENDATIONS = {"REJECT", "BLOCK", "UNSAFE", "DANGEROUS", "DENY", "FAIL"}


class SecurityCheckError(ValueError):
    """Erro lançado quando a verificação do SkillSpector falha ou bloqueia uma skill."""


def find_skillspector():
    configured = os.getenv("AI_LIBRARY_SKILLSPECTOR_BIN")
    if configured:
        return configured
    return shutil.which("skillspector")


def run_scan(skill_dir, use_llm=False, runner=subprocess.run):
    binary = find_skillspector()
    if not binary:
        raise SecurityCheckError(
            "NVIDIA SkillSpector ('skillspector') não encontrado no PATH. "
            f"Instale em {SKILLSPECTOR_URL} antes de instalar ou atualizar skills "
            "(ou passe --skip-security-check para ignorar explicitamente)."
        )
    cmd = [binary, "scan", str(skill_dir), "--format", "json"]
    if not use_llm:
        cmd.append("--no-llm")
    proc = runner(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    stdout = (proc.stdout or "").strip()
    stderr = (proc.stderr or "").strip()
    if proc.returncode != 0:
        detail = stderr or stdout or f"código de saída {proc.returncode}"
        raise SecurityCheckError(
            f"SkillSpector falhou ao verificar {skill_dir.name}: {detail}"
        )
    try:
        report = json.loads(stdout)
    except json.JSONDecodeError as exc:
        raise SecurityCheckError(
            f"SkillSpector retornou saída JSON inválida para {skill_dir.name}: {exc}"
        ) from exc
    if not isinstance(report, dict):
        raise SecurityCheckError(
            f"Relatório inesperado do SkillSpector para {skill_dir.name}."
        )
    return report


def evaluate_report(skill_name, report):
    assessment = report.get("risk_assessment") or {}
    issues = report.get("issues") or []
    score = assessment.get("score")
    severity = str(assessment.get("severity") or "UNKNOWN").upper()
    recommendation = str(assessment.get("recommendation") or "UNKNOWN").upper()
    max_issue_severity = str(assessment.get("max_issue_severity") or "").upper()
    has_critical = max_issue_severity == "CRITICAL" or any(
        str(issue.get("severity") or "").upper() == "CRITICAL" for issue in issues
    )
    has_high = max_issue_severity == "HIGH" or any(
        str(issue.get("severity") or "").upper() == "HIGH" for issue in issues
    )

    if recommendation in BLOCKING_RECOMMENDATIONS or has_critical:
        verdict = "REJECT"
    elif recommendation == "SAFE" and not has_high and not issues:
        verdict = "APPROVE"
    elif recommendation == "CAUTION" or has_high or issues:
        verdict = "CAUTION"
    else:
        verdict = "REJECT"

    return {
        "skill": skill_name,
        "verdict": verdict,
        "score": score,
        "severity": severity,
        "recommendation": recommendation,
        "issues": issues,
    }


def format_issues(issues):
    lines = []
    for issue in issues:
        rule_id = issue.get("id") or "?"
        sev = issue.get("severity") or "?"
        pattern = issue.get("pattern") or issue.get("finding") or "sem detalhe"
        loc = issue.get("location") or {}
        file_ref = loc.get("file") or ""
        line_no = loc.get("start_line")
        where = f"{file_ref}:{line_no}" if file_ref and line_no else file_ref
        suffix = f" ({where})" if where else ""
        lines.append(f"  - [{sev}] {rule_id}: {pattern}{suffix}")
    return "\n".join(lines)


def verify_skill(skill_dir, allow_caution=False, use_llm=False, runner=subprocess.run):
    skill_dir = Path(skill_dir).resolve()
    if not skill_dir.is_dir():
        raise SecurityCheckError(f"Diretório da skill não encontrado: {skill_dir}")
    report = run_scan(skill_dir, use_llm=use_llm, runner=runner)
    result = evaluate_report(skill_dir.name, report)
    verdict = result["verdict"]
    summary = (
        f"[SkillSpector] {result['skill']}: {verdict} "
        f"(score={result['score']}/100, {result['severity']}, {result['recommendation']}, "
        f"issues={len(result['issues'])})"
    )
    print(summary)
    if result["issues"]:
        print(format_issues(result["issues"]))

    if verdict == "REJECT":
        raise SecurityCheckError(
            f"Instalação/atualização bloqueada para {result['skill']}: veredicto REJECT pelo SkillSpector."
        )
    if verdict == "CAUTION" and not allow_caution:
        raise SecurityCheckError(
            f"Instalação/atualização pausada para {result['skill']}: veredicto CAUTION pelo SkillSpector. "
            "Revise os achados acima e reexecute com --allow-caution somente após confirmação explícita."
        )
    if verdict == "CAUTION" and allow_caution:
        print(f"  → CAUTION autorizado explicitamente via --allow-caution para {result['skill']}.")
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Executa o hook de verificação NVIDIA SkillSpector em uma ou mais pastas de skill."
    )
    parser.add_argument("paths", nargs="+", type=Path, help="Diretórios de skills para verificar")
    parser.add_argument(
        "--allow-caution",
        action="store_true",
        help="Permite prosseguir em veredicto CAUTION após revisão manual (nunca libera REJECT)",
    )
    parser.add_argument(
        "--llm",
        action="store_true",
        help="Habilita análise com LLM no SkillSpector (padrão: --no-llm)",
    )
    args = parser.parse_args(argv)
    for path in args.paths:
        verify_skill(path, allow_caution=args.allow_caution, use_llm=args.llm)


if __name__ == "__main__":
    try:
        main()
    except (SecurityCheckError, OSError) as error:
        raise SystemExit(str(error))
