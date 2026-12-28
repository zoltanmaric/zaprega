import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from types import ModuleType
from unittest.mock import Mock, patch

import check_flows


class DiscoveryTests(unittest.TestCase):
    def test_discovers_tracked_classes_without_executing_them(self) -> None:
        files = {
            "src/workflows/base flow.py": (
                "from metaflow import FlowSpec as Base\n"
                "class Direct(Base): pass\n"
                "class SameFile(Direct): pass\n"
                "raise AssertionError('Do not execute the flow module')\n"
            ),
            "src/workflows/qualified.py": (
                "import metaflow.flowspec as spec\n"
                "class Qualified(spec.FlowSpec): pass\n"
            ),
            "src/workflows/relative.py": (
                "from .qualified import Qualified as Parent\n"
                "class Relative(Parent): pass\n"
            ),
            "src/workflows/absolute.py": (
                "from workflows import relative as stages\n"
                "class Absolute(stages.Relative): pass\n"
            ),
            "unrelated.py": (
                "from somewhere_else import FlowSpec\nclass Unrelated(FlowSpec): pass\n"
            ),
            "untracked.py": (
                "from metaflow import FlowSpec\nclass Ignored(FlowSpec): pass\n"
            ),
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            for filename, source in files.items():
                target = root / filename
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(source)
            subprocess.run(
                ["git", "add", "--", "src", "unrelated.py"], cwd=root, check=True
            )
            self.assertCountEqual(
                check_flows.tracked_flow_files(root=root),
                [
                    Path("src/workflows/base flow.py"),
                    Path("src/workflows/qualified.py"),
                    Path("src/workflows/relative.py"),
                    Path("src/workflows/absolute.py"),
                ],
            )


class CheckTests(unittest.TestCase):
    def test_reports_when_no_flows_are_found(self) -> None:
        stderr = io.StringIO()
        with (
            patch.object(check_flows, "tracked_flow_files", return_value=[]),
            redirect_stderr(stderr),
        ):
            self.assertEqual(check_flows.main(), 1)
        self.assertIn("No Metaflow flows found", stderr.getvalue())

    def test_succeeds_only_when_pylint_completes_without_diagnostics(self) -> None:
        class PyLintWarn(Exception):
            pass

        wrapper = ModuleType("metaflow.pylint_wrapper")
        wrapper.PyLintWarn = PyLintWarn
        for found, result, error, expected, message in (
            (True, (True, ""), None, 0, ""),
            (False, None, None, 1, "Pylint is unavailable"),
            (True, (False, "analysis crashed"), None, 1, "analysis crashed"),
            (True, None, PyLintWarn(), 1, ""),
            (True, None, RuntimeError("analyzer exception"), 1, "analyzer exception"),
        ):
            with self.subTest(message=message):
                pylint = Mock()
                pylint.has_pylint.return_value = found

                pylint.run.return_value = result
                pylint.run.side_effect = error
                wrapper.PyLint = Mock(return_value=pylint)
                stdout = io.StringIO()
                stderr = io.StringIO()
                with (
                    patch.dict(sys.modules, {"metaflow.pylint_wrapper": wrapper}),
                    patch.object(
                        check_flows,
                        "tracked_flow_files",
                        return_value=[Path("flow.py")],
                    ),
                    redirect_stdout(stdout),
                    redirect_stderr(stderr),
                ):
                    self.assertEqual(check_flows.main(), expected)
                wrapper.PyLint.assert_called_once_with("flow.py")
                self.assertIn("flow.py", stdout.getvalue())
                if message:
                    self.assertIn(message, stderr.getvalue())
                else:
                    self.assertEqual(stderr.getvalue(), "")
                if found:
                    pylint.run.assert_called_once_with(
                        logger=check_flows.print_diagnostic, warnings=False
                    )
                else:
                    pylint.run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
