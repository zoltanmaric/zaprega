"""Write a Metaflow entry point from the current Kedro project."""

from argparse import ArgumentParser
from pathlib import Path

from kedro.framework.project import pipelines
from kedro.framework.startup import bootstrap_project

from . import render


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pipeline", nargs="?", default="__default__")
    parser.add_argument("-o", "--output", type=Path, default=Path("flow.py"))
    args = parser.parse_args()
    bootstrap_project(project_path=Path.cwd())
    source = render(pipeline=pipelines[args.pipeline], pipeline_name=args.pipeline)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(source, encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()
