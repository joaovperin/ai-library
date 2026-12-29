"""Catálogo, instalação, atualização, changelog, hook SkillSpector e versionamento das skills. Python 3.10+."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import skillspector_hook

ROOT = Path(__file__).resolve().parents[1]
HOME = Path.home()
DEST = {
    "codex": HOME / ".agents/skills",
    "antigravity": HOME / ".gemini/config/skills",
    "orca": Path(os.getenv("CODEX_HOME") or HOME / ".codex") / "skills",
    "claude": HOME / ".claude/skills",
}
PART = r"(?:0|[1-9][0-9]*)"
VERSION = re.compile(rf'(?m)^  version: "({PART}\.{PART}\.{PART})"$')
CHANGELOG_HEADING = re.compile(rf'(?m)^## ({PART}\.{PART}\.{PART})(?:[ \t].*)?$')
TODO_PLACEHOLDER = "TODO: descreva de forma resumida o que mudou nesta versão."


def version(text):
    header = text.split("\n---\n", 1)
    if not text.startswith("---\n") or len(header) != 2:
        raise ValueError("Cabeçalho SKILL.md inválido")
    values = VERSION.findall(header[0])
    if len(values) != 1 or '\nmetadata:\n  version: "' not in header[0]:
        raise ValueError('Use metadata.version no formato "X.Y.Z"')
    return tuple(map(int, values[0].split(".")))


def label(v):
    return ".".join(map(str, v))


def parse_changelog(changelog_path):
    if not changelog_path.is_file():
        raise ValueError(f"CHANGELOG.md ausente em {changelog_path.parent}")
    text = changelog_path.read_text(encoding="utf-8")
    matches = list(CHANGELOG_HEADING.finditer(text))
    if not matches:
        raise ValueError(f"CHANGELOG.md sem seções de versão (## X.Y.Z) em {changelog_path}")
    entries = {}
    for index, match in enumerate(matches):
        ver = tuple(map(int, match.group(1).split(".")))
        if ver in entries:
            raise ValueError(f"Versão duplicada {label(ver)} em {changelog_path}")
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        bullets = [line.strip() for line in body.splitlines() if line.strip().startswith("- ")]
        if not bullets:
            raise ValueError(f"CHANGELOG.md sem resumo em itens (- ...) para v{label(ver)} em {changelog_path}")
        if any("TODO:" in line for line in bullets):
            raise ValueError(f"Preencha o resumo pendente (TODO:) para v{label(ver)} em {changelog_path}")
        entries[ver] = bullets
    return entries


def validate_changelog(skill_path, current):
    changelog_path = skill_path.parent / "CHANGELOG.md"
    entries = parse_changelog(changelog_path)
    if current not in entries:
        raise ValueError(
            f"CHANGELOG.md de {skill_path.parent.name} não registra a versão atual v{label(current)}"
        )
    return entries


def update_changelog(skill_path, new_version, note=None):
    changelog_path = skill_path.parent / "CHANGELOG.md"
    summary = (note or "").strip() or TODO_PLACEHOLDER
    entry = f"## {label(new_version)}\n- {summary}\n"
    if changelog_path.is_file():
        text = changelog_path.read_text(encoding="utf-8")
        if text.startswith("# Changelog"):
            parts = text.split("\n", 1)
            rest = parts[1].lstrip("\n") if len(parts) > 1 else ""
            updated = f"{parts[0]}\n\n{entry}\n{rest}" if rest else f"{parts[0]}\n\n{entry}"
        else:
            updated = f"# Changelog\n\n{entry}\n{text.lstrip()}"
    else:
        updated = f"# Changelog\n\n{entry}"
    changelog_path.write_text(updated, encoding="utf-8", newline="\n")
    return changelog_path


def catalog(validate_changelogs=True):
    result = {}
    for path in sorted((ROOT / "skills").rglob("SKILL.md")):
        name = path.parent.name
        text = path.read_text(encoding="utf-8")
        header = text.split("\n---\n", 1)[0].splitlines()
        if (path.parents[2] != ROOT / "skills" or name in result or
                not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or
                len(name) > 64 or f"name: {name}" not in header or
                not any(s.startswith("description: ") and s[13:].strip() for s in header)):
            raise ValueError(f"Confira tema, nome único e descrição de {path}")
        current = version(text)
        if validate_changelogs:
            validate_changelog(path, current)
        result[name] = (path, current)
    if not result:
        raise ValueError("Nenhuma skill encontrada")
    return result


def themes_map(skills):
    grouped = {}
    for name, (path, v) in skills.items():
        theme = path.parent.parent.name
        grouped.setdefault(theme, []).append((name, path, v))
    return grouped


def installed_version(path, incoming, target):
    if target.is_symlink():
        return "symlink", None
    if not target.exists():
        return "missing", None
    skill_md = target / "SKILL.md"
    if not skill_md.is_file():
        return "invalid", None
    installed = skill_md.read_text(encoding="utf-8")
    # Accept an unversioned predecessor only if its instructions match exactly.
    original = path.read_text(encoding="utf-8").replace(
        f'metadata:\n  version: "{label(incoming)}"\n', "", 1)
    if installed == original:
        return "unversioned-match", (-1, 0, 0)
    try:
        return "versioned", version(installed)
    except ValueError:
        return "unversioned-modified", None


def recent_notes(path, old_version, new_version):
    changelog_path = path.parent / "CHANGELOG.md"
    if not changelog_path.is_file():
        return []
    try:
        entries = parse_changelog(changelog_path)
    except ValueError:
        return []
    notes = []
    for ver in sorted(entries, reverse=True):
        if ver <= new_version and (old_version is None or ver > old_version):
            notes.append((ver, entries[ver]))
    return notes


def plan_apply(path, incoming, root, installed_only=False):
    source = path.parent
    target = root / source.name
    if any(item.is_symlink() for item in source.rglob("*")):
        raise ValueError("Revise os links simbólicos da skill antes de instalar")
    if target.is_symlink() or target.resolve() == source.resolve():
        raise ValueError(f"Instalação vinculada. Atualize a origem de {target}")
    state, old = installed_version(path, incoming, target)
    if state == "missing" and installed_only:
        return "skip", old
    if state in ("unversioned-modified", "invalid"):
        raise ValueError(
            f"Cópia local sem versão compatível em {target}. Revise manualmente antes de atualizar."
        )
    if state == "versioned" and old >= incoming:
        return "keep", old
    return "apply", old


def run_security_hook(
    skill_dirs,
    allow_caution=False,
    use_llm=False,
    skip_security_check=False,
    verifier=skillspector_hook.verify_skill,
):
    if skip_security_check:
        for skill_dir in skill_dirs:
            print(f"[Aviso] Hook SkillSpector ignorado via --skip-security-check para {skill_dir.name}.")
        return []
    results = []
    failures = []
    for skill_dir in skill_dirs:
        try:
            results.append(verifier(skill_dir, allow_caution=allow_caution, use_llm=use_llm))
        except skillspector_hook.SecurityCheckError as error:
            failures.append(str(error))
    if failures:
        raise skillspector_hook.SecurityCheckError("\n".join(failures))
    return results


def install(
    path,
    incoming,
    root,
    installed_only=False,
    allow_caution=False,
    use_llm=False,
    skip_security_check=False,
    verifier=skillspector_hook.verify_skill,
):
    source = path.parent
    target = root / source.name
    action, old = plan_apply(path, incoming, root, installed_only=installed_only)
    if action == "skip":
        print(f"Ignorada (não instalada): {source.name}")
        return "skipped"
    if action == "keep":
        print(f"Versão {label(old)} mantida em {target}")
        return "kept"
    if verifier is not None:
        run_security_hook(
            [source],
            allow_caution=allow_caution,
            use_llm=use_llm,
            skip_security_check=skip_security_check,
            verifier=verifier,
        )
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root.parent) as work:
        new = Path(work) / source.name
        shutil.copytree(source, new, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        backup = None
        if target.exists():
            folder = Path(tempfile.mkdtemp(prefix="ai-library-backup-", dir=root.parent))
            backup = folder / source.name
            target.rename(backup)
            print(f"Backup em {backup}")
        try:
            new.rename(target)
        except OSError:
            if backup:
                backup.rename(target)
            raise
    if old and old >= (0, 0, 0):
        print(f"Atualizada {source.name}: v{label(old)} → v{label(incoming)} em {target}")
        for ver, bullets in recent_notes(path, old, incoming):
            print(f"  v{label(ver)}: {'; '.join(b[2:] for b in bullets)}")
        return "updated"
    print(f"Instalada {source.name} v{label(incoming)} em {target}")
    return "installed"


def select_skills(skills, names, all_skills, theme, parser):
    chosen = sum([bool(all_skills), bool(theme), bool(names)])
    if chosen != 1:
        parser.error("Informe exatamente uma opção: --all, --theme <tema> ou um ou mais nomes de skills.")
    if all_skills:
        return list(skills.keys())
    if theme:
        grouped = themes_map(skills)
        if theme not in grouped:
            available = ", ".join(sorted(grouped))
            parser.error(f"Tema desconhecido: {theme}. Disponíveis: {available}.")
        return [name for name, _, _ in grouped[theme]]
    unknown = [name for name in names if name not in skills]
    if unknown:
        parser.error(f"Skill desconhecida: {', '.join(unknown)}. Consulte o comando list.")
    return list(dict.fromkeys(names))


def print_status(skills, root, theme=None):
    grouped = themes_map(skills)
    if theme:
        if theme not in grouped:
            raise ValueError(f"Tema desconhecido: {theme}. Disponíveis: {', '.join(sorted(grouped))}.")
        items = grouped[theme]
    else:
        items = [(name, path, v) for name, (path, v) in skills.items()]
    for name, path, incoming in items:
        skill_theme = path.parent.parent.name
        state, old = installed_version(path, incoming, root / name)
        if state == "missing":
            status = "não instalada"
        elif state == "symlink":
            status = "vínculo simbólico"
        elif state in ("unversioned-modified", "invalid"):
            status = "sem versão local (revisar manualmente)"
        elif state == "unversioned-match":
            status = f"atualização disponível (sem versão → v{label(incoming)})"
        elif old < incoming:
            status = f"atualização disponível (v{label(old)} → v{label(incoming)})"
        elif old == incoming:
            status = f"atualizada (v{label(old)})"
        else:
            status = f"local mais recente (v{label(old)})"
        print(f"{skill_theme} / {name}  v{label(incoming)}  [{status}]")


def check_changes(base, skills):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT, encoding="utf-8")
    previous = {}
    for name in git("ls-tree", "-r", "--name-only", base, "--", "skills/").splitlines():
        if name.endswith("/SKILL.md"):
            previous[Path(name).parent.name] = name
    changed = (
        git("diff", "--name-only", "--no-renames", base, "--", "skills/").splitlines()
        + git("ls-files", "--others", "--exclude-standard", "--", "skills/").splitlines()
    )
    for name, (path, current) in skills.items():
        prefix = path.parent.relative_to(ROOT).as_posix() + "/"
        if name in previous and any(f.startswith(prefix) for f in changed):
            old = version(git("show", f"{base}:{previous[name]}"))
            if current <= old:
                raise ValueError(f"{name} mudou. Incremente a versão acima de {label(old)}.")
            validate_changelog(path, current)


def add_scope_args(subparser):
    subparser.add_argument("names", nargs="*", help="Uma ou mais skills específicas")
    subparser.add_argument("--all", action="store_true", help="Todas as skills do catálogo")
    subparser.add_argument("--theme", help="Somente skills de um tema/tipo específico")


def add_security_args(subparser, include_skip=True):
    subparser.add_argument(
        "--allow-caution",
        action="store_true",
        help="Autoriza instalar/atualizar skills com veredicto CAUTION após revisão manual (nunca libera REJECT)",
    )
    subparser.add_argument(
        "--llm",
        action="store_true",
        help="Habilita análise com LLM no NVIDIA SkillSpector (padrão: --no-llm)",
    )
    if include_skip:
        subparser.add_argument(
            "--skip-security-check",
            action="store_true",
            help="Ignora explicitamente o hook de verificação do NVIDIA SkillSpector",
        )


def add_selection_args(subparser, include_installed_only=False):
    subparser.add_argument("provider", choices=DEST)
    add_scope_args(subparser)
    subparser.add_argument("--dest", type=Path, help="Diretório de destino alternativo (útil para testes)")
    if include_installed_only:
        subparser.add_argument(
            "--installed-only",
            action="store_true",
            help="Atualiza apenas skills já instaladas, ignorando skills novas",
        )
    add_security_args(subparser, include_skip=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)

    list_cmd = commands.add_parser("list", help="Lista skills disponíveis no catálogo")
    list_cmd.add_argument("--theme", help="Filtra por tema/tipo")

    commands.add_parser("themes", help="Lista temas/tipos disponíveis")

    check = commands.add_parser("check", help="Valida catálogo, versões e changelogs")
    check.add_argument("--base", help="Referência Git base para conferir incrementos de versão")

    inspect_cmd = commands.add_parser(
        "inspect",
        help="Executa o hook NVIDIA SkillSpector nas skills selecionadas sem instalar",
    )
    add_scope_args(inspect_cmd)
    add_security_args(inspect_cmd, include_skip=False)

    status_cmd = commands.add_parser("status", help="Compara versões do catálogo com as instaladas")
    status_cmd.add_argument("provider", choices=DEST)
    status_cmd.add_argument("--theme", help="Filtra por tema/tipo")
    status_cmd.add_argument("--dest", type=Path, help="Diretório de destino alternativo")

    add = commands.add_parser("install", help="Verifica com SkillSpector e instala ou atualiza skills")
    add_selection_args(add)

    upd = commands.add_parser("update", help="Verifica com SkillSpector e atualiza skills instaladas")
    add_selection_args(upd, include_installed_only=True)

    bump = commands.add_parser("bump", help="Incrementa a versão de uma skill e atualiza o CHANGELOG.md")
    bump.add_argument("name")
    bump.add_argument("part", choices=["major", "minor", "patch"], default="patch", nargs="?")
    bump.add_argument("--note", help="Resumo curto da alteração para registrar no CHANGELOG.md")

    args = parser.parse_args()
    skills = catalog(validate_changelogs=(args.action != "bump"))

    if args.action == "themes":
        for theme, items in sorted(themes_map(skills).items()):
            print(f"{theme} ({len(items)})")
        return

    if args.action == "list":
        grouped = themes_map(skills)
        if args.theme:
            if args.theme not in grouped:
                parser.error(f"Tema desconhecido: {args.theme}. Disponíveis: {', '.join(sorted(grouped))}.")
            for name, _, v in grouped[args.theme]:
                print(f"{args.theme} / {name}  v{label(v)}")
        else:
            for name, (path, v) in skills.items():
                print(f"{path.parent.parent.name} / {name}  v{label(v)}")
        return

    if args.action == "check":
        if args.base:
            check_changes(args.base, skills)
        for name, (path, v) in skills.items():
            print(f"{path.parent.parent.name} / {name}  v{label(v)}")
        return

    if args.action == "inspect":
        selected = select_skills(skills, args.names, args.all, args.theme, parser)
        run_security_hook(
            [skills[name][0].parent for name in selected],
            allow_caution=args.allow_caution,
            use_llm=args.llm,
        )
        return

    if args.action == "status":
        root = args.dest if args.dest else DEST[args.provider]
        print_status(skills, root, args.theme)
        return

    if args.action in ("install", "update"):
        selected = select_skills(skills, args.names, args.all, args.theme, parser)
        root = args.dest if args.dest else DEST[args.provider]
        installed_only = getattr(args, "installed_only", False)
        planned = []
        to_verify = []
        for name in selected:
            path, v = skills[name]
            decision, _ = plan_apply(path, v, root, installed_only=installed_only)
            planned.append((name, path, v, decision))
            if decision == "apply":
                to_verify.append(path.parent)
        if to_verify:
            run_security_hook(
                to_verify,
                allow_caution=args.allow_caution,
                use_llm=args.llm,
                skip_security_check=args.skip_security_check,
            )
        for _, path, v, _ in planned:
            install(path, v, root, installed_only=installed_only, verifier=None)
        return

    if args.name not in skills:
        parser.error("Skill desconhecida. Consulte o comando list.")
    path, v = skills[args.name]
    i = ("major", "minor", "patch").index(args.part)
    new = v[:i] + (v[i] + 1,) + (0,) * (2 - i)
    text = VERSION.sub(f'  version: "{label(new)}"', path.read_text(encoding="utf-8"), count=1)
    path.write_text(text, encoding="utf-8", newline="\n")
    changelog_path = update_changelog(path, new, args.note)
    print(f"{args.name}  {label(v)} → {label(new)}")
    if not args.note:
        print(f"Atualize o resumo de v{label(new)} em {changelog_path.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
