"""Run with python3 -m unittest discover -s tests. Only temporary notes are used."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(".agents/skills/next-round/SKILL.md")


class Practice(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / SKILL).parent.mkdir(parents=True)
        for file in (SKILL, "start.sh"):
            shutil.copy(ROOT / file, self.root / file)

    def start(self, app, stage, success=True):
        result = subprocess.run(["sh", "start.sh", app, stage], cwd=self.root,
                                text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout

    def test_rounds(self):
        stages = "hr manager behavioural coding design ai customer product leadership presentation final"
        questions = set()
        for stage in stages.split():
            question = self.start("demo", stage).strip().splitlines()[0]
            self.assertTrue(question.endswith("?"), stage)
            questions.add(question)
        self.assertEqual(len(questions), 11)

    def test_handover(self):
        self.start("a", "HR")
        log = self.root / "private/a/rounds.md"
        log.write_text(log.read_text() + "Next drill — adoption vs value\n")
        before = log.read_text()
        self.start("a", "recruiter")
        self.assertEqual(before, log.read_text())
        self.assertIn("adoption vs value", self.start("a", "hiring-manager"))
        self.assertTrue(log.read_text().startswith(before))
        self.assertNotIn("adoption vs value", self.start("b", "manager"))
        log.write_text(log.read_text() + "Next drill — done\n")
        self.assertNotIn("Carry forward", self.start("a", "final"))
        self.assertEqual(log.stat().st_mode & 0o077, 0)

    def test_invalid_input(self):
        self.start("../escape", "hr", False)
        self.start("demo", "unknown", False)
        self.assertFalse((self.root / "private").exists())
        (self.root / "private").symlink_to(self.root)
        self.start("demo", "hr", False)

    @unittest.skipUnless((ROOT / ".git").exists(), "requires a Git checkout")
    def test_public_files(self):
        public = {
            str(SKILL), str(SKILL.with_name("hiring-manager.md")), ".gitignore", "AGENTS.md", "README.md", "assets/next-round.svg",
            "examples/fde.md", "start.sh", "tests/test_workflow.py",
        }
        tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, text=True)
        self.assertEqual(set(tracked.rstrip("\0").split("\0")), public)

    def test_manager_agendas(self):
        guide = (ROOT / SKILL.with_name("hiring-manager.md")).read_text()
        rows = re.findall(r"^\| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", guide, re.M)
        self.assertEqual([int(row[0]) for row in rows], [15, 30, 45, 60])
        for row in rows:
            slot, opening, discussion, questions = map(int, row)
            self.assertEqual(slot, opening + discussion + questions)
            self.assertGreater(questions, 0)

    def test_docs(self):
        for path in (ROOT / "README.md", ROOT / SKILL):
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if not link.startswith("https://"):
                    self.assertTrue((path.parent / link).is_file(), link)
