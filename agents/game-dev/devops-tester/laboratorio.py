"""Memória local e estatísticas de tentativas do devops-tester. Python 3.10+."""

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import re
import stat
import statistics
import unicodedata
import uuid

MEMORIA = Path("docs/validation/devops-tester")
GRUPO = ("revisao", "runner", "perfil", "cache", "caso")
ESTADOS = ("passed", "failed", "timedOut", "skipped", "cancelled", "interrupted")


def vinculo(path):
    # No Windows uma junção também pode redirecionar para fora do projeto.
    return path.is_symlink() or (
        os.name == "nt" and path.exists()
        and bool(getattr(path.lstat(), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)
    )


def pasta(raiz):
    atual = raiz.resolve(strict=True)
    if not atual.is_dir():
        raise ValueError("a raiz precisa ser um diretório existente")
    for parte in MEMORIA.parts:
        atual /= parte
        if vinculo(atual):
            raise ValueError("a memória não pode atravessar vínculos")
    return atual


def nova(raiz, assunto):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", assunto) or len(assunto) > 64:
        raise ValueError("use um assunto curto em kebab-case, até 64 caracteres")
    modelo = Path(__file__).with_name("ficha.md").read_text(encoding="utf-8")
    destino = pasta(raiz)
    destino.mkdir(parents=True, exist_ok=True)
    agora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    nome = f"{agora}-{assunto}-{uuid.uuid4().hex[:8]}.md"
    with (destino / nome).open("x", encoding="utf-8", newline="\n") as arquivo:
        arquivo.write(f"# {nome[:-3]}\n" + modelo.split("\n", 1)[1])
    return (MEMORIA / nome).as_posix()


def normalizar(texto):
    return "".join(
        c for c in unicodedata.normalize("NFD", texto.casefold())
        if not unicodedata.combining(c)
    )


def buscar(raiz, termos):
    termos = [normalizar(t) for t in termos]
    for item in sorted(pasta(raiz).glob("*.md"), reverse=True):
        if vinculo(item) or not item.is_file():
            continue
        texto = normalizar(item.stem + "\n" + item.read_text(encoding="utf-8-sig"))
        if all(t in texto for t in termos):
            yield (MEMORIA / item.name).as_posix()


def validar(dado):
    if not isinstance(dado, dict):
        raise ValueError("esperado um objeto JSON")
    for campo in (*GRUPO, "execucao"):
        valor = dado.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"{campo} precisa de texto")
    tentativa = dado.get("tentativa")
    if type(tentativa) is not int or tentativa < 1:
        raise ValueError("tentativa precisa ser um inteiro a partir de 1")
    if dado.get("estado") not in ESTADOS:
        raise ValueError("estado desconhecido")
    if type(dado.get("completa")) is not bool:
        raise ValueError("informe completa como booleano")
    ms = dado.get("ms")
    if type(ms) not in (int, float) or not math.isfinite(ms) or ms < 0:
        raise ValueError("ms precisa ser uma duração finita não negativa")


def medir(arquivo, limite_ms=None):
    """Uma execução identifica uma sessão de runner e lote, com IDs estáveis."""
    execucoes, tentativas = {}, {}
    grupos = defaultdict(list)
    duplicadas = incompletas = 0
    for numero, linha in enumerate(arquivo, 1):
        if not linha.strip():
            continue
        try:
            dado = json.loads(linha)
            validar(dado)
            grupo = tuple(dado[c] for c in GRUPO)
            sessao = dado["execucao"]
            contexto = grupo[:-1] + (dado["completa"],)
            if execucoes.setdefault(sessao, contexto) != contexto:
                raise ValueError("contextos divergentes na mesma execução")
            chave = (sessao, dado["caso"], dado["tentativa"])
            valor = (dado["estado"], dado["ms"])
            if chave in tentativas:
                if tentativas[chave] != valor:
                    raise ValueError("resultados divergentes na mesma tentativa")
                duplicadas += 1
                continue
            tentativas[chave] = valor
            if not dado["completa"]:
                incompletas += 1
                continue
            grupos[grupo].append((sessao, dado["tentativa"], *valor))
        except (ValueError, OverflowError) as erro:
            raise ValueError(f"linha {numero} — {erro}") from erro
    if not tentativas:
        raise ValueError("nenhuma tentativa informada")

    resumo = []
    for grupo, itens in sorted(grupos.items()):
        contagem = Counter(estado for _, _, estado, _ in itens)
        tempos = sorted(ms for _, _, estado, ms in itens if estado == "passed")
        n = len(tempos)
        resumo.append({
            **dict(zip(GRUPO, grupo)),
            "execucoes": len({s for s, *_ in itens}),
            "estados": {estado: contagem[estado] for estado in ESTADOS},
            "aprovadas_de_primeira": sum(i == 1 and e == "passed" for _, i, e, _ in itens),
            "aprovadas_em_reteste": sum(i > 1 and e == "passed" for _, i, e, _ in itens),
            "media_ms": statistics.fmean(tempos) if n else None,
            "mediana_ms": statistics.median(tempos) if n else None,
            "p95_ms": tempos[math.ceil(0.95 * n) - 1] if n else None,
            "maximo_ms": max(tempos, default=None),
            "menos_de_20_aprovacoes": n < 20,
            "aprovadas_no_limite_ou_acima": (
                sum(t >= limite_ms for t in tempos) if limite_ms is not None else None
            ),
        })
    return {
        "limite_ms": limite_ms,
        "duplicadas": duplicadas,
        "tentativas_de_sessoes_incompletas": incompletas,
        "grupos": resumo,
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    comandos = cli.add_subparsers(dest="comando", required=True)
    criar = comandos.add_parser("nova", help="cria uma ficha sem sobrescrever as anteriores")
    criar.add_argument("assunto")
    busca = comandos.add_parser("buscar", help="lista fichas que contêm todos os termos")
    busca.add_argument("termos", nargs="*")
    for cmd in (criar, busca):
        cmd.add_argument("--raiz", type=Path, required=True, help="raiz do projeto do jogo")
    relatorio = comandos.add_parser("medir", help="lê tentativas JSONL e imprime estatísticas")
    relatorio.add_argument("arquivo", type=Path)
    relatorio.add_argument("--limite-ms", type=int)
    args = cli.parse_args()
    try:
        if args.comando == "nova":
            print(nova(args.raiz, args.assunto))
        elif args.comando == "buscar":
            for caminho in buscar(args.raiz, args.termos):
                print(caminho)
        else:
            if args.limite_ms is not None and args.limite_ms <= 0:
                raise ValueError("use um limite positivo")
            with args.arquivo.open(encoding="utf-8-sig") as arquivo:
                resultado = medir(arquivo, args.limite_ms)
            print(json.dumps(resultado, ensure_ascii=False, indent=2, allow_nan=False))
            if not resultado["grupos"]:
                cli.error("nenhuma sessão completa para medir")
    except (OSError, ValueError, OverflowError) as erro:
        cli.error(str(erro))


if __name__ == "__main__":
    main()
