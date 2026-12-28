"""Run generated Python in a separate project using the real Metaflow CLI."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class FlowNameTest(unittest.TestCase):
    def test_rejects_names_that_replace_worker_dependencies(self):
        from kedro.pipeline import Pipeline
        from zaprega_kedro_metaflow import render

        for name in ("execute", "KedroSession", "isinstance"):
            with (
                self.subTest(name=name),
                self.assertRaisesRegex(ValueError, "Invalid Python flow name"),
            ):
                render(pipeline=Pipeline([]), pipeline_name="example", flow_name=name)


class GenerateTest(unittest.TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        package = self.root / "src/example"
        package.mkdir(parents=True)
        (package / "__init__.py").touch()
        (package / "settings.py").touch()
        shutil.copy(Path(__file__).with_name("pipeline_registry.py"), package)
        (self.root / "pyproject.toml").write_text(
            '[tool.kedro]\npackage_name="example"\nproject_name="Example"\n'
            'kedro_init_version="1.8.0"\n'
        )
        base = self.root / "conf/base"
        base.mkdir(parents=True)
        (self.root / "conf/local").mkdir()
        (self.root / "conf/other").mkdir()
        (self.root / "conf/other/parameters.yml").write_text("value: 7\n")
        (base / "parameters.yml").write_text("value: 4\n")
        (base / "catalog.yml").write_text(
            "stored:\n  type: example.pipeline_registry.JsonFile\n  filepath: seed\n"
            "result:\n  type: example.pipeline_registry.JsonFile\n  filepath: total\n"
            "double:\n  type: MemoryDataset\n"
        )

    def command(self, *args):
        process = subprocess.run(
            [sys.executable, *args],
            cwd=self.root,
            env={**os.environ, "KEDRO_DISABLE_TELEMETRY": "1"},
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)

    def test_skip_edge_shared_input_and_branch_artifacts(self):
        self.command("-m", "zaprega_kedro_metaflow")
        self.command("flow.py", "check")
        self.command("flow.py", "run")
        self.assertEqual((self.root / "seed").read_text(), "4")
        self.assertEqual(int((self.root / "total").read_text()), 4 + 5 + 8)
        self.command(
            "flow.py", "run", "--kedro-env", "other", "--runtime-params", '{"value": 9}'
        )
        self.assertEqual(int((self.root / "total").read_text()), 9 + 10 + 18)

    def test_independent_roots_and_leaves(self):
        self.command("-m", "zaprega_kedro_metaflow", "independent", "-o", "pair.py")
        self.command("pair.py", "run", "--kedro-env", "other")
        self.assertEqual((self.root / "seed").read_text(), "7")
        self.assertEqual((self.root / "total").read_text(), "8")
