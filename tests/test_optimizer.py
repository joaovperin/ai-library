import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "agents/game-dev/optimizer"


class OptimizerTests(unittest.TestCase):
    def setUp(self):
        self.agent = tomllib.loads((ROOT / "optimizer.toml").read_text(encoding="utf-8"))

    def test_standalone_profile(self):
        self.assertEqual(self.agent["name"], "optimizer")
        self.assertTrue(self.agent["description"])
        prompt = self.agent["developer_instructions"]
        ids = re.findall(r"^(\d+) · ", prompt, re.MULTILINE)
        self.assertGreaterEqual(len(ids), 25)
        self.assertIn(f"{len(ids)} casos", (ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(list(map(int, ids)), list(range(1, len(ids) + 1)))

    def test_history_contract(self):
        prompt = self.agent["developer_instructions"]
        template = (ROOT / "ficha.md").read_text(encoding="utf-8")
        self.assertIn("docs/performance/optimizer/", prompt)
        sections = re.findall(r"^## (.+)$", template, re.MULTILINE)
        self.assertEqual(len(sections), 6)
        for section in sections:
            self.assertIn(section, prompt)
        for status in ("adotado", "rejeitado", "inconclusivo", "superado"):
            self.assertIn(status, prompt.lower())
            self.assertIn(status, template.lower())
