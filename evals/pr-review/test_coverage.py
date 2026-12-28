"""Exercise default-template discovery through the coverage CLI
against real Git history.
"""

import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = (
    Path(__file__).resolve().parents[2] / ".apm/skills/pull-request/scripts/coverage.py"
)


class TemplateDiscoveryTest(unittest.TestCase):
    def test_shipped_questions_have_independent_evidence(self):
        root = SCRIPT.parents[4]
        template = (
            SCRIPT.parents[1] / "references/pull_request_template.md"
        ).read_text()
        headings = re.findall(r"^### (\d+\. .+)$", template, re.MULTILINE)
        self.assertIn("10. Reaping", headings)
        with tempfile.TemporaryDirectory() as directory:
            output = subprocess.check_output(
                ["git", "-C", str(root), "rev-parse", "HEAD"], text=True
            ).strip()
            # Use a disposable clone because the CLI writes its evidence record
            # beneath its checkout.
            subprocess.run(
                ["git", "clone", "-q", "--local", str(root), directory], check=True
            )
            result = subprocess.check_output(
                [sys.executable, SCRIPT, output, output], cwd=directory, text=True
            )
            path, data = result.split("\n", 1)
            record = json.loads(data)
            keys = []
            for heading in headings:
                matches = [
                    key
                    for key, prompt in record["questions"].items()
                    if key.startswith("template-")
                    and prompt.startswith(heading + " — ")
                ]
                self.assertEqual(len(matches), 1, heading)
                keys.extend(matches)
            record["answers"][keys[0]] = {
                "status": "excluded",
                "evidence": "example",
                "judgment": "example",
            }
            Path(path).write_text(json.dumps(record))
            check = subprocess.run(
                [sys.executable, SCRIPT, output, output, "--check"],
                cwd=directory,
                text=True,
                capture_output=True,
            )
            self.assertNotEqual(check.returncode, 0)
            for key in keys[1:]:
                self.assertIn(f"{key}: missing disposition", check.stderr)

            def run_cli(*flags):
                return subprocess.run(
                    [sys.executable, SCRIPT, output, output, *flags],
                    cwd=directory,
                    text=True,
                    capture_output=True,
                )

            record["answers"][keys[0]].update(status="supported", counterexample=42)
            Path(path).write_text(json.dumps(record))
            self.assertIn("counterexample must be text", run_cli("--check").stderr)
            Path(path).write_text("[]")
            self.assertIn("expected an evidence object", run_cli("--check").stderr)

            record["answers"][keys[0]]["counterexample"] = "case inspected"
            record["questions"][keys[0]] = "Prior rubric with a different question"
            prior = json.dumps(record)
            Path(path).write_text(prior)
            retry = run_cli()
            self.assertNotEqual(retry.returncode, 0)
            self.assertIn("unused backup path", retry.stderr)
            self.assertEqual(Path(path).read_text(), prior)
            backup = Path(path).with_suffix(".backup")
            Path(path).rename(backup)
            self.assertEqual(run_cli().returncode, 0)
            self.assertEqual(backup.read_text(), prior)
            self.assertNotEqual(
                json.loads(Path(path).read_text())["questions"], record["questions"]
            )

    def test_reads_template_from_reviewed_commit(self):
        for name in (
            "docs/pull_request_template.md",
            "PULL_REQUEST_TEMPLATE.md",
            ".github/pull_request_template.md",
        ):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)

                def git(*args):
                    subprocess.run(
                        ["git", *args], cwd=root, check=True, capture_output=True
                    )

                git("init", "-q")
                template = root / name
                template.parent.mkdir(exist_ok=True)
                template.write_text("## Approval\n- Who approved release?\n")
                git("add", name)
                git(
                    "-c",
                    "user.name=Test",
                    "-c",
                    "user.email=test@example.invalid",
                    "commit",
                    "-qm",
                    "Add release review question",
                )
                template.write_text("## Different worktree question\n")
                output = subprocess.check_output(
                    [sys.executable, SCRIPT, "HEAD", "HEAD"], cwd=root, text=True
                )
                record = json.loads(output.split("\n", 1)[1])
                self.assertEqual(
                    [
                        v
                        for k, v in record["questions"].items()
                        if k.startswith("template-")
                    ],
                    ["Who approved release?", "Approval"],
                )
