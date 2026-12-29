"""Testes de contrato do agente e do laboratório portátil, sem rede ou Docker."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest

REPO = Path(__file__).resolve().parents[1]
ROOT = REPO / "agents/game-dev/devops-tester"


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.agent = tomllib.loads((ROOT / "devops-tester.toml").read_text(encoding="utf-8"))
        self.prompt = self.agent["developer_instructions"]
        self.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_standalone_profile_and_catalogue(self):
        self.assertEqual(set(self.agent), {"name", "description", "developer_instructions"})
        self.assertEqual(self.agent["name"], ROOT.name)
        self.assertTrue(self.agent["description"])
        catalogue = (REPO / "README.md").read_text(encoding="utf-8")
        for filename in ("README.md", "devops-tester.toml"):
            self.assertIn((ROOT / filename).relative_to(REPO).as_posix(), catalogue)
        for relative in re.findall(r"\]\(([^)]+)\)", self.readme):
            if not relative.startswith("https://"):
                self.assertTrue((ROOT / relative.split("#")[0]).exists(), relative)
        ids = [int(n) for n in re.findall(r"^(\d+) · ", self.prompt, re.MULTILINE)]
        self.assertGreaterEqual(len(ids), 30)
        self.assertEqual(ids, list(range(1, len(ids) + 1)))
        self.assertIn(f"{len(ids)} casos", self.readme)

    def test_learning_loop_and_diagnostics(self):
        template = (ROOT / "ficha.md").read_text(encoding="utf-8")
        sections = re.findall(r"^## (.+)$", template, re.MULTILINE)
        self.assertEqual(len(sections), 6)
        for term in [*sections, "adotado", "rejeitado", "inconclusivo", "superado",
                     "prós", "contras", "contraexemplo", "previsão", "reversão"]:
            self.assertIn(term.lower(), self.prompt.lower())
            self.assertIn(term.lower(), template.lower())
        for term in ("docs/validation/devops-tester/", "cancel-in-progress", "memory.peak",
                     "expect.poll", "p95", "light-regression", "skip_browser_tests"):
            self.assertIn(term, self.prompt)


class LaboratoryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        self.project = self.base / "jogo com espaço"
        self.project.mkdir()
        self.package = self.base / "agente"
        shutil.copytree(ROOT, self.package)
        self.log = self.base / "tentativas.jsonl"

    def cli(self, *args, ok=True):
        result = subprocess.run(
            [sys.executable, "-B", str(self.package / "laboratorio.py"), *map(str, args)],
            cwd=self.base, capture_output=True, encoding="utf-8",
            env={**os.environ, "PYTHONUTF8": "1"}, timeout=15,
        )
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr)
            return result.stdout.strip()
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr

    def test_next_invocation_recovers_rejected_experiment_without_overwrite(self):
        def create():
            return self.project / self.cli("nova", "save-lento", "--raiz", self.project)

        self.assertEqual(self.cli("buscar", "--raiz", self.project), "")
        self.assertEqual(list(self.project.iterdir()), [])
        old = create()
        self.assertEqual(old.parent, self.project / "docs/validation/devops-tester")
        note = old.read_text(encoding="utf-8") + "\nRejeitado · pausa fixa na transação de IndexedDB."
        old.write_text(note, encoding="utf-8")
        new = create()
        self.assertNotEqual(old, new)
        self.assertEqual(old.read_text(encoding="utf-8"), note)
        hits = self.cli("buscar", "Transacao", "indexeddb", "--raiz", self.project)
        self.assertEqual(hits, old.relative_to(self.project).as_posix())
        self.assertEqual(self.cli("buscar", "gpu", "--raiz", self.project), "")

    def test_unsafe_names_and_unknown_project_do_not_write(self):
        for name in ("../out", "A/B", "a" * 65, "two words"):
            self.cli("nova", name, "--raiz", self.project, ok=False)
        self.assertEqual(list(self.project.iterdir()), [])
        self.cli("nova", "teste", "--raiz", self.base / "missing", ok=False)
        self.assertFalse((self.base / "missing").exists())

    def test_linked_memory_is_not_followed(self):
        outside = self.base / "externo"
        outside.mkdir()
        if os.name == "nt":
            # A junction exercises Windows reparse points without admin privileges.
            import _winapi
            _winapi.CreateJunction(str(outside), str(self.project / "docs"))
        else:
            (self.project / "docs").symlink_to(outside, target_is_directory=True)
        self.cli("nova", "teste", "--raiz", self.project, ok=False)
        self.cli("buscar", "--raiz", self.project, ok=False)
        self.assertEqual(list(outside.iterdir()), [])

    @staticmethod
    def row(**fields):
        return dict({
            "execucao": "run-01", "revisao": "abc", "runner": "linux",
            "perfil": "2cpu-8g", "cache": "quente", "caso": "save/retorno",
            "tentativa": 1, "estado": "passed", "ms": 100, "completa": True,
        }, **fields)

    def write(self, rows):
        self.log.write_text("\n".join(map(json.dumps, rows)), encoding="utf-8-sig")

    def test_documented_measurements_work_with_the_published_command(self):
        readme = (self.package / "README.md").read_text(encoding="utf-8")
        example = readme.split("```jsonl", 1)[1].split("```", 1)[0]
        self.log.write_text(example, encoding="utf-8")
        group, = json.loads(self.cli("medir", self.log, "--limite-ms", 240000))["grupos"]
        self.assertEqual(group["mediana_ms"], 244528)
        self.assertEqual(group["p95_ms"], 252056)
        self.assertEqual(group["aprovadas_no_limite_ou_acima"], 1)
        self.assertEqual(group["estados"]["timedOut"], 1)
        self.assertTrue(group["menos_de_20_aprovacoes"])

    def test_distinct_profiles_revisions_and_cache_do_not_mix(self):
        rows = [self.row(), self.row(execucao="b", runner="windows"),
                self.row(execucao="c", cache="frio"), self.row(execucao="d", perfil="6cpu"),
                self.row(execucao="e", revisao="xyz"), self.row(caso="save/migracao")]
        self.write(rows)
        report = json.loads(self.cli("medir", self.log))
        self.assertEqual(len(report["grupos"]), 6)
        self.assertTrue(all(g["estados"]["passed"] == 1 for g in report["grupos"]))

    def test_retries_failures_deduplication_and_censored_times(self):
        self.write([
            self.row(), self.row(), self.row(execucao="b", estado="timedOut", ms=999),
            self.row(execucao="b", tentativa=2, ms=300), self.row(execucao="c", estado="failed"),
            self.row(execucao="d", completa=False, ms=800),
            self.row(execucao="e", estado="skipped", ms=0),
        ])
        report = json.loads(self.cli("medir", self.log, "--limite-ms", 300))
        self.assertEqual(report["duplicadas"], 1)
        self.assertEqual(report["tentativas_de_sessoes_incompletas"], 1)
        group, = report["grupos"]
        self.assertEqual(group["execucoes"], 4)
        self.assertEqual(group["media_ms"], 200)
        self.assertEqual(group["mediana_ms"], 200)
        self.assertEqual(group["p95_ms"], 300)
        self.assertEqual(group["aprovadas_no_limite_ou_acima"], 1)
        self.assertEqual(group["aprovadas_de_primeira"], 1)
        self.assertEqual(group["aprovadas_em_reteste"], 1)
        for state in ("failed", "timedOut", "skipped"):
            self.assertEqual(group["estados"][state], 1)

    def test_nearest_rank_and_no_success(self):
        self.write([self.row(execucao=str(i), ms=i) for i in range(1, 21)])
        group, = json.loads(self.cli("medir", self.log))["grupos"]
        self.assertEqual(group["p95_ms"], 19)
        self.assertEqual(group["mediana_ms"], 10.5)
        self.assertFalse(group["menos_de_20_aprovacoes"])
        self.write([self.row(estado="failed")])
        group, = json.loads(self.cli("medir", self.log))["grupos"]
        for field in ("media_ms", "mediana_ms", "p95_ms", "maximo_ms"):
            self.assertIsNone(group[field])

    def test_bad_or_conflicting_data_is_not_a_success(self):
        for invalid in [[], [self.row(completa=False)], [self.row(), self.row(ms=1)],
                        [self.row(), self.row(runner="mac")], [self.row(ms=float("nan"))],
                        [self.row(ms=-1)], [self.row(tentativa=True)], [self.row(estado="ok")]]:
            with self.subTest(rows=invalid):
                self.write(invalid)
                self.cli("medir", self.log, ok=False)
        self.write([self.row()])
        self.cli("medir", self.log, "--limite-ms", 0, ok=False)
