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
    parser = ConfigParser(interpolation=None)
    with config.open(encoding="utf-8") as source:
        if config.suffix == ".toml":
            sections = tomllib.loads(source.read()).get("tool", {})
            mypy = sections.get("mypy", {})
            if isinstance(mypy.get("plugins"), list):
                mypy["plugins"] = ",".join(mypy["plugins"])
            parser.read_dict({name: sections.get(name, {}) for name in REQUIRED})
        else:
            parser.read_file(source)

    plugins = [
        name.strip() for name in parser.get("mypy", "plugins", fallback="").split(",")
    ]
    errors = [
        f"Add {name} to mypy plugins" for name in sorted(PLUGINS.difference(plugins))
    ]
    errors.extend(
        f"Enable {section}.{key}"
        for section, keys in REQUIRED.items()
        for key in keys
        if not parser.getboolean(section, key, fallback=False)
    )
    return errors


if __name__ == "__main__":
    path = Path(sys.argv[1])
    if errors := violations(config=path):
        sys.exit(f"{path}:\n" + "\n".join(errors))
