import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from check_policy import violations


class PolicyTests(unittest.TestCase):
    def test_ini_keeps_project_options_and_other_plugins(self) -> None:
        with TemporaryDirectory() as directory:
            config = Path(directory) / "mypy.ini"
            config.write_text("""[mypy]
files = src, tests
plugins = pandera.mypy, other.plugin, pydantic.mypy
disallow_untyped_defs = True
check_untyped_defs = True
warn_unused_ignores = True
[pydantic-mypy]
init_typed = True
warn_required_dynamic_aliases = True
[mypy-example.*]
ignore_missing_imports = True
""")
            self.assertEqual(violations(config=config), [])

    def test_toml_reports_missing_plugin_disabled_check_and_missing_option(
        self,
    ) -> None:
        with TemporaryDirectory() as directory:
            config = Path(directory) / "pyproject.toml"
            config.write_text("""[tool.mypy]
plugins = ["pandera.mypy"]
disallow_untyped_defs = true
check_untyped_defs = false
warn_unused_ignores = true
[tool.pydantic-mypy]
init_typed = true
""")
            self.assertCountEqual(
                violations(config=config),
                [
                    "Add pydantic.mypy to mypy plugins",
                    "Enable mypy.check_untyped_defs",
                    "Enable pydantic-mypy.warn_required_dynamic_aliases",
                ],
            )

    def test_toml_requires_exact_pydantic_keys_and_boolean_values(self) -> None:
        with TemporaryDirectory() as directory:
            config = Path(directory) / "pyproject.toml"
            config.write_text("""[tool.mypy]
plugins = ["pandera.mypy", "pydantic.mypy"]
disallow_untyped_defs = true
check_untyped_defs = true
warn_unused_ignores = true
[tool.pydantic-mypy]
INIT_TYPED = true
warn_required_dynamic_aliases = "true"
""")
            self.assertCountEqual(
                violations(config=config),
                [
                    "Enable pydantic-mypy.init_typed",
                    "Enable pydantic-mypy.warn_required_dynamic_aliases",
                ],
            )
