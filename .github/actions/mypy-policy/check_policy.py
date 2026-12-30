"""Check global mypy settings without changing project targets or overrides."""

import sys
import tomllib
from configparser import ConfigParser
from pathlib import Path

PLUGINS = {"pydantic.mypy", "pandera.mypy"}
REQUIRED = {
    "mypy": ("disallow_untyped_defs", "check_untyped_defs", "warn_unused_ignores"),
    "pydantic-mypy": ("init_typed", "warn_required_dynamic_aliases"),
}


def violations(*, config: Path) -> list[str]:
    """List missing plugins and disabled global checks in the project's config."""
    checks = [(section, key) for section, keys in REQUIRED.items() for key in keys]
    with config.open(encoding="utf-8") as source:
        if config.suffix == ".toml":
            sections = tomllib.loads(source.read()).get("tool", {})
            plugins = sections.get("mypy", {}).get("plugins", [])
            disabled = [
                (section, key)
                for section, key in checks
                if sections.get(section, {}).get(key) is not True
            ]
        else:
            parser = ConfigParser(interpolation=None)
            parser.read_file(source)
            plugins = parser.get("mypy", "plugins", fallback="")
            disabled = [
                (section, key)
                for section, key in checks
                if not parser.getboolean(section, key, fallback=False)
            ]

    if isinstance(plugins, str):
        plugins = [name.strip() for name in plugins.split(",")]
    errors = [
        f"Add {name} to mypy plugins" for name in sorted(PLUGINS.difference(plugins))
    ]
    errors.extend(f"Enable {section}.{key}" for section, key in disabled)
    return errors


if __name__ == "__main__":
    path = Path(sys.argv[1])
    if errors := violations(config=path):
        sys.exit(f"{path}:\n" + "\n".join(errors))
