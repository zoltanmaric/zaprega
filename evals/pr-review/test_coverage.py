"""Exercise default-template discovery through the coverage CLI against real Git history."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[2] / ".apm/skills/pull-request/scripts/coverage.py"


class TemplateDiscoveryTest(unittest.TestCase):
    def test_reads_template_from_reviewed_commit(self):
        for name in ("docs/pull_request_template.md", "PULL_REQUEST_TEMPLATE.md",
                     ".github/pull_request_template.md"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                def git(*args):
                    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)

                git("init", "-q")
                template = root / name
                template.parent.mkdir(exist_ok=True)
                template.write_text("## Approval\n- Who approved release?\n")
                git("add", name)
                git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "Add release review question")
                template.write_text("## Different worktree question\n")
                output = subprocess.check_output(
                    [sys.executable, SCRIPT, "HEAD", "HEAD"], cwd=root, text=True)
                record = json.loads(output.split("\n", 1)[1])
                self.assertEqual([v for k, v in record["questions"].items()
                                  if k.startswith("template-")], ["Who approved release?", "Approval"])
