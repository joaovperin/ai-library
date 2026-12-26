"""Catálogo, instalação e versionamento das skills. Python 3.10+."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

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


def catalog():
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
        result[name] = (path, version(text))
    if not result:
        raise ValueError("Nenhuma skill encontrada")
    return result


def install(path, incoming, root):
    source = path.parent
    target = root / source.name
    if any(item.is_symlink() for item in source.rglob("*")):
        raise ValueError("Revise os links simbólicos da skill antes de instalar")
    if target.is_symlink() or target.resolve() == source.resolve():
        raise ValueError(f"Instalação vinculada. Atualize a origem de {target}")
    if target.exists():
        installed = (target / "SKILL.md").read_text(encoding="utf-8")
        # Accept an unversioned predecessor only if its instructions match exactly.
        original = path.read_text(encoding="utf-8").replace(
            f'metadata:\n  version: "{label(incoming)}"\n', "", 1)
        old = (-1, 0, 0) if installed == original else version(installed)
        if old >= incoming:
            print(f"Versão {label(old)} mantida em {target}")
            return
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
    print(f"Instalada v{label(incoming)} em {target}")


def check_changes(base, skills):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT, encoding="utf-8")
    previous = {}
    for name in git("ls-tree", "-r", "--name-only", base, "--", "skills/").splitlines():
        if name.endswith("/SKILL.md"):
            previous[Path(name).parent.name] = name
    changed = git("diff", "--name-only", "--no-renames", base, "--", "skills/").splitlines()
    for name, (path, current) in skills.items():
        prefix = path.parent.relative_to(ROOT).as_posix() + "/"
        if name in previous and any(f.startswith(prefix) for f in changed):
            old = version(git("show", f"{base}:{previous[name]}"))
            if current <= old:
                raise ValueError(f"{name} mudou. Incremente a versão acima de {label(old)}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    check = commands.add_parser("check")
    check.add_argument("--base")
    add = commands.add_parser("install")
    add.add_argument("provider", choices=DEST)
    add.add_argument("name")
    bump = commands.add_parser("bump")
    bump.add_argument("name")
    bump.add_argument("part", choices=["major", "minor", "patch"], default="patch", nargs="?")
    args = parser.parse_args()
    skills = catalog()
    if args.action in ("list", "check"):
        if args.action == "check" and args.base:
            check_changes(args.base, skills)
        for name, (path, v) in skills.items():
            print(f"{path.parent.parent.name} / {name}  v{label(v)}")
        return
    if args.name not in skills:
        parser.error("Skill desconhecida. Consulte o comando list.")
    path, v = skills[args.name]
    if args.action == "install":
        install(path, v, DEST[args.provider])
    else:
        i = ("major", "minor", "patch").index(args.part)
        new = v[:i] + (v[i] + 1,) + (0,) * (2 - i)
        text = VERSION.sub(f'  version: "{label(new)}"', path.read_text(encoding="utf-8"), count=1)
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"{args.name}  {label(v)} → {label(new)}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
