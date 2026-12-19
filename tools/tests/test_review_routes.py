"""Offline installation and reading paths. Legal reasoning needs the manual cases in docs/review.md."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class ReviewRoutes(unittest.TestCase):
    def test_installed_routes(self):
        with tempfile.TemporaryDirectory() as home:
            folder = Path(home) / ".claude" / "skills"
            env = dict(os.environ, HOME=home, SKILLS_DIR=str(folder), NO_DEPS="1")
            subprocess.run([str(ROOT / "install.sh")], env=env, capture_output=True, check=True)

            def read(module, file="SKILL.md"):
                path = folder / ("legal-" + module) / file
                self.assertTrue(path.resolve().is_relative_to(ROOT / "skills"))
                return " ".join(path.read_text(encoding="utf-8").split())

            entry = read("workflow")
            self.assertIn("references/norms.md", entry)
            norms = read("workflow", "references/norms.md")
            for phrase in ("**Document**", "**Law**", "**Use**", "draft only", "For each N/A"):
                self.assertIn(phrase, norms)
            for module, ref, evidence in (
                ("privacy", "documents.md", ("start event", "evidence of display")),
                ("consumer", "performance.md", ("prior", "delivery or failure", "16(1)(m)")),
                ("consumer", "performance.md", ("14(5)", "14(6)", "16(1)(a)", "market value")),
                ("consumer", "performance.md", ("named instructor", "advance notice", "free termination")),
                ("contracts", "commercial.md", ("replace methods", "retest", "additional scope")),
                ("research", "answer.md", ("§14",)),
            ):
                with self.subTest(module=module, evidence=evidence):
                    self.assertIn("legal-" + module, entry)
                    self.assertIn("references/" + ref, read(module))
                    content = read(module, "references/" + ref)
                    for phrase in evidence:
                        self.assertIn(phrase, content)
            for phrase in ("Calculate the deadline", "read-only", "dated note", "delivery receipt"):
                self.assertIn(phrase, norms)
