"""PR diagrams should still open the files and folders from each reviewed revision."""

from pathlib import Path
import runpy
import unittest


SCRIPT = (
    Path(__file__).resolve().parents[2]
    / ".apm/skills/system-design-diagram"
    / "scripts/architecture_delta.py"
)


class DiagramRevisionTest(unittest.TestCase):
    def test_before_and_after_links_use_their_own_revision(self):
        section = runpy.run_path(str(SCRIPT))["section"]
        repo = "https://github.com/example/project"
        other = "https://github.com/example/library/tree/main/docs"

        def diagram(folder):
            return (
                f'click component "{repo}/tree/main/{folder}"\n'
                f'click readme "{repo}/blob/main/README.md#overview"\n'
                f'click library "{other}"'
            )

        output = section(
            {"README.md": diagram("old")},
            {"README.md": diagram("new")},
            "base-sha",
            "head-sha",
            repo,
        )
        before, after = output.split("**After**")
        for block, revision, folder in [
            (before, "base-sha", "old"),
            (after, "head-sha", "new"),
        ]:
            self.assertIn(f"{repo}/tree/{revision}/{folder}", block)
            self.assertIn(f"{repo}/blob/{revision}/README.md#overview", block)
            self.assertIn(other, block)
