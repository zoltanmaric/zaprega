"""Check Git-tracked Metaflow flow files from the repository root."""

import ast
import os
import subprocess
import sys
from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path

FLOW_SPEC_NAMES = {"metaflow.FlowSpec", "metaflow.flowspec.FlowSpec"}


def classes_in(*, source: bytes, path: Path) -> Iterator[tuple[str, set[str]]]:
    """Read module-level classes and their static base names without importing code."""
    package = path.parent.parts
    module = package if path.name == "__init__.py" else (*package, path.stem)
    bindings: dict[str, str] = {}

    for statement in ast.parse(source, filename=str(path)).body:
        if isinstance(statement, ast.Import):
            for imported in statement.names:
                first_part = imported.name.partition(".")[0]
                bindings[imported.asname or first_part] = (
                    imported.name if imported.asname else first_part
                )
        elif isinstance(statement, ast.ImportFrom):
            if statement.level > len(package):
                continue
            prefix = package[: len(package) + 1 - statement.level]
            if statement.level == 0:
                prefix = ()
            if statement.module:
                prefix = (*prefix, statement.module)
            for imported in statement.names:
                bindings[imported.asname or imported.name] = ".".join(
                    (*prefix, imported.name)
                )
        elif isinstance(statement, ast.ClassDef):
            bases = set()
            for base in statement.bases:
                if isinstance(base, ast.Subscript):
                    base = base.value
                first_part, separator, remainder = ast.unparse(base).partition(".")
                if first_part in bindings:
                    bases.add(bindings[first_part] + separator + remainder)
            name = ".".join((*module, statement.name))
            bindings[statement.name] = name
            yield name, bases


def tracked_flow_files(*, root: Path) -> list[Path]:
    """Find files that define a direct or statically resolvable FlowSpec subclass."""
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", "*.py"], cwd=root)
    definitions = []
    for filename in tracked.split(b"\0"):
        if filename:
            path = Path(os.fsdecode(filename))
            for name, bases in classes_in(source=(root / path).read_bytes(), path=path):
                definitions.append((path, name, bases))

    # An installed source root can remove leading directories from an import name.
    # Accept a shortened name only when it identifies a single tracked class name.
    class_names = {name for _, name, _ in definitions}
    suffixes: dict[str, set[str]] = defaultdict(set)
    for name in class_names:
        parts = name.split(".")
        for offset in range(1, len(parts) - 1):
            suffixes[".".join(parts[offset:])].add(name)
    aliases = {
        suffix: next(iter(matches))
        for suffix, matches in suffixes.items()
        if len(matches) == 1 and suffix not in class_names | FLOW_SPEC_NAMES
    }

    flows = set(FLOW_SPEC_NAMES)
    flow_files: set[Path] = set()
    while True:
        discovered = set()
        for path, name, bases in definitions:
            if any(aliases.get(base, base) in flows for base in bases):
                flow_files.add(path)
                discovered.add(name)
        if discovered <= flows:
            return sorted(flow_files)
        flows.update(discovered)


def print_diagnostic(line: str, *, indent: bool = False) -> None:
    print(f"  {line}" if indent else line, file=sys.stderr)


def main() -> int:
    try:
        paths = tracked_flow_files(root=Path.cwd())
    except (OSError, subprocess.CalledProcessError, SyntaxError) as error:
        print(f"Could not discover Metaflow flows: {error}", file=sys.stderr)
        return 1
    if not paths:
        print("No Metaflow flows found in tracked Python files.", file=sys.stderr)
        return 1

    try:
        from metaflow.pylint_wrapper import PyLint, PyLintWarn
    except ImportError as error:
        print(f"Could not load Metaflow's Pylint wrapper: {error}", file=sys.stderr)
        return 1

    failed = False
    for path in paths:
        print(f"Checking {path}", flush=True)
        try:
            pylint = PyLint(str(path))
            if not pylint.has_pylint():
                print("Pylint is unavailable.", file=sys.stderr)
                return 1
            checked, reason = pylint.run(
                logger=print_diagnostic,
                warnings=False,
            )
            if not checked:
                print(f"Pylint could not check {path}: {reason}", file=sys.stderr)
                failed = True
        except PyLintWarn:
            failed = True
        except Exception as error:
            print(f"Pylint could not check {path}: {error}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
