"""Small project fixture for process boundaries, forks and catalog conversions."""

import json
from pathlib import Path

from kedro.io import AbstractDataset
from kedro.pipeline import Pipeline, node


class JsonFile(AbstractDataset[str, object]):
    def __init__(self, *, filepath: str):
        self.path = Path(filepath)

    def save(self, data: str):
        self.path.write_text(data)

    def load(self) -> object:
        return json.loads(self.path.read_text())

    def _describe(self):
        return {"filepath": self.path}


def register_pipelines() -> dict[str, Pipeline]:
    return {
        "__default__": Pipeline(
            [
                node(
                    lambda value: str(value),
                    "params:value",
                    "stored",
                    name="store",
                ),
                node(
                    lambda n: {str(i) for i in range(n)},
                    "stored",
                    "items",
                    name="sample.prepare-items",
                ),
                node(
                    lambda items: len(items) + 1,
                    "items",
                    "increment",
                    name="increment",
                ),
                node(
                    lambda items: len(items) * 2,
                    "items",
                    "double",
                    name="double",
                ),
                node(
                    lambda items, a, b: str(len(items) + a + b),
                    ["items", "increment", "double"],
                    "result",
                    name="combine",
                ),
            ],
        ),
        "independent": Pipeline(
            [
                node(
                    lambda n: str(n),
                    "params:value",
                    "stored",
                    name="start",
                ),
                node(
                    lambda n: str(n + 1),
                    "params:value",
                    "result",
                    name="end",
                ),
            ],
        ),
    }
