"""Testes do catálogo, versionamento, changelog, hook SkillSpector e instalação de skills."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import skills as mgr
import skillspector_hook as hook


def fake_scan_runner(payload, returncode=0, stderr=""):
    def _run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace"):
        return subprocess.CompletedProcess(
            cmd,
            returncode,
            stdout=json.dumps(payload) if isinstance(payload, dict) else str(payload),
            stderr=stderr,
        )
    return _run


class SkillsManagerTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)

    def test_catalog_validates_all_skills_and_changelogs(self):
        catalog = mgr.catalog(validate_changelogs=True)
        self.assertIn("ai-library-updater", catalog)
        self.assertIn("github-auto-updater", catalog)
        self.assertGreaterEqual(len(catalog), 12)
        for name, (path, current) in catalog.items():
            entries = mgr.validate_changelog(path, current)
            self.assertIn(current, entries, name)

    def test_validate_changelog_rejects_missing_version_and_todo(self):
        skill_dir = self.tmp / "demo"
        skill_dir.mkdir()
        skill_md = skill_dir / "SKILL.md"
        skill_md.write_text(
            '---\nname: demo\nmetadata:\n  version: "1.1.0"\ndescription: Demo.\n---\n',
            encoding="utf-8",
        )
        with self.assertRaises(ValueError):
            mgr.validate_changelog(skill_md, (1, 1, 0))

        changelog = skill_dir / "CHANGELOG.md"
        changelog.write_text("# Changelog\n\n## 1.0.0\n- Inicial.\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            mgr.validate_changelog(skill_md, (1, 1, 0))

        mgr.update_changelog(skill_md, (1, 1, 0))
        with self.assertRaises(ValueError):
            mgr.validate_changelog(skill_md, (1, 1, 0))

        changelog.write_text("# Changelog\n\n## 1.0.0\n- Inicial.\n", encoding="utf-8")
        mgr.update_changelog(skill_md, (1, 1, 0), note="Adiciona recurso X.")
        entries = mgr.validate_changelog(skill_md, (1, 1, 0))
        self.assertEqual(entries[(1, 1, 0)], ["- Adiciona recurso X."])

    def test_skillspector_hook_verdicts_and_fail_closed(self):
        skill_dir = ROOT / "skills/devops/ai-library-updater"
        safe_payload = {
            "risk_assessment": {"score": 0, "severity": "LOW", "recommendation": "SAFE"},
            "issues": [],
        }
        caution_payload = {
            "risk_assessment": {
                "score": 25,
                "severity": "MEDIUM",
                "recommendation": "CAUTION",
                "max_issue_severity": "HIGH",
            },
            "issues": [{"id": "AE1", "severity": "HIGH", "pattern": "Incomplete analysis"}],
        }
        reject_payload = {
            "risk_assessment": {
                "score": 85,
                "severity": "CRITICAL",
                "recommendation": "REJECT",
                "max_issue_severity": "CRITICAL",
            },
            "issues": [{"id": "EX1", "severity": "CRITICAL", "pattern": "Exfiltration"}],
        }

        with mock.patch.object(hook, "find_skillspector", return_value="skillspector"):
            res = hook.verify_skill(skill_dir, runner=fake_scan_runner(safe_payload))
            self.assertEqual(res["verdict"], "APPROVE")

            with self.assertRaises(hook.SecurityCheckError):
                hook.verify_skill(skill_dir, allow_caution=False, runner=fake_scan_runner(caution_payload))

            res = hook.verify_skill(skill_dir, allow_caution=True, runner=fake_scan_runner(caution_payload))
            self.assertEqual(res["verdict"], "CAUTION")

            with self.assertRaises(hook.SecurityCheckError):
                hook.verify_skill(skill_dir, allow_caution=True, runner=fake_scan_runner(reject_payload))

            with self.assertRaises(hook.SecurityCheckError):
                hook.verify_skill(skill_dir, runner=fake_scan_runner("", returncode=1, stderr="scan crash"))

        with mock.patch.object(hook, "find_skillspector", return_value=None):
            with self.assertRaises(hook.SecurityCheckError):
                hook.verify_skill(skill_dir)

    def test_install_runs_security_hook_before_writing_files(self):
        dest = self.tmp / "guarded" / "skills"
        catalog = mgr.catalog()
        path, incoming = catalog["ai-library-updater"]
        calls = []

        def blocking_verifier(skill_dir, allow_caution=False, use_llm=False):
            calls.append(skill_dir.name)
            raise hook.SecurityCheckError("blocked")

        with self.assertRaises(hook.SecurityCheckError):
            mgr.install(path, incoming, dest, verifier=blocking_verifier)
        self.assertEqual(calls, ["ai-library-updater"])
        self.assertFalse((dest / "ai-library-updater").exists())

    def test_install_upgrade_backup_and_keep(self):
        dest = self.tmp / "profile" / "skills"
        catalog = mgr.catalog()
        path, incoming = catalog["ai-library-updater"]
        verified = []

        def ok_verifier(skill_dir, allow_caution=False, use_llm=False):
            verified.append(skill_dir.name)
            return {"verdict": "APPROVE"}

        result = mgr.install(path, incoming, dest, verifier=ok_verifier)
        self.assertEqual(result, "installed")
        self.assertEqual(verified, ["ai-library-updater"])
        self.assertTrue((dest / "ai-library-updater" / "SKILL.md").is_file())
        self.assertTrue((dest / "ai-library-updater" / "CHANGELOG.md").is_file())

        result = mgr.install(path, incoming, dest, verifier=ok_verifier)
        self.assertEqual(result, "kept")
        self.assertEqual(len(verified), 1)

        # Simulate an older installed version and ensure upgrade runs hook and creates a backup.
        installed_md = dest / "ai-library-updater" / "SKILL.md"
        installed_md.write_text(
            installed_md.read_text(encoding="utf-8").replace(
                f'version: "{mgr.label(incoming)}"', 'version: "0.9.0"', 1
            ),
            encoding="utf-8",
        )
        result = mgr.install(path, incoming, dest, verifier=ok_verifier)
        self.assertEqual(result, "updated")
        self.assertEqual(len(verified), 2)
        backups = list((self.tmp / "profile").glob("ai-library-backup-*"))
        self.assertEqual(len(backups), 1)
        self.assertTrue((backups[0] / "ai-library-updater" / "SKILL.md").is_file())

    def test_cli_theme_all_and_installed_only(self):
        dest = self.tmp / "cli" / "skills"
        script = str(ROOT / "scripts/skills.py")

        proc = subprocess.run(
            [
                sys.executable, script, "install", "antigravity",
                "--theme", "devops", "--dest", str(dest), "--skip-security-check",
            ],
            capture_output=True, text=True, check=True,
        )
        self.assertIn("ai-library-updater", proc.stdout)
        self.assertIn("github-auto-updater", proc.stdout)
        self.assertFalse((dest / "game-release").exists())

        proc = subprocess.run(
            [
                sys.executable, script, "update", "antigravity",
                "--all", "--installed-only", "--dest", str(dest), "--skip-security-check",
            ],
            capture_output=True, text=True, check=True,
        )
        self.assertIn("Ignorada (não instalada): game-release", proc.stdout)
        self.assertFalse((dest / "game-release").exists())

        subprocess.run(
            [
                sys.executable, script, "install", "antigravity",
                "--all", "--dest", str(dest), "--skip-security-check",
            ],
            capture_output=True, text=True, check=True,
        )
        self.assertTrue((dest / "game-release" / "SKILL.md").is_file())
        self.assertTrue((dest / "game-release" / "CHANGELOG.md").is_file())
