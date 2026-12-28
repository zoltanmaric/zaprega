"""Generate one Metaflow step per Kedro node."""

import builtins
from importlib.resources import files
from keyword import iskeyword
import re

from kedro.pipeline import Pipeline

from . import _runtime


def _identifier(*, name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_]", "_", name.replace(".", "__"))


def render(
    *, pipeline: Pipeline, pipeline_name: str, flow_name: str | None = None
) -> str:
    """Return a Python entry point for a registered pipeline or its selected nodes."""
    if flow_name is None:
        flow_name = "Kedro_" + _identifier(name=pipeline_name)
    if (
        not flow_name.isidentifier()
        or iskeyword(flow_name)
        or flow_name in vars(_runtime)
        or flow_name in vars(builtins)
    ):
        raise ValueError(f"Invalid Python flow name: {flow_name!r}")

    nodes = pipeline.nodes
    if not nodes:
        raise ValueError("Select at least one node")
    names = {node: "node_" + _identifier(name=node.name) for node in nodes}
    if len(set(names.values())) != len(nodes):
        raise ValueError("Node names must be distinct after conversion to Python names")

    # A dataset may skip a step. Keep its producer as a data input but omit
    # the redundant control edge, which Metaflow would interpret as a fork.
    dependencies = pipeline.node_dependencies
    ancestors = {}
    parents = {}
    children = {node: [] for node in nodes}
    for node in nodes:
        direct = dependencies[node]
        indirect = set().union(*(ancestors[parent] for parent in direct))
        ancestors[node] = direct | indirect
        parents[node] = direct - indirect
        for parent in parents[node]:
            children[parent].append(node)

    roots = [node for node in nodes if not parents[node]]
    leaves = [node for node in nodes if not children[node]]
    finish = "join_outputs" if len(leaves) > 1 else "end"
    lines = [
        files(__package__).joinpath("_runtime.py").read_text(encoding="utf-8"),
        "",
        f"class {flow_name}(FlowSpec):",
        '    kedro_env = Parameter("kedro-env", type=str, default=None)',
        '    runtime_params = Parameter("runtime-params", type=JSONType, default="{}")',
    ]

    def emit_step(*, method: str, incoming) -> None:
        join = len(incoming) > 1
        args = "self, inputs" if join else "self"
        lines.extend(["", "    @step", f"    def {method}({args}):"])
        if join:
            # Loading the same pre-fork value in two processes can produce
            # different serialized bytes. Take one copy before merging branches.
            shared = set.intersection(*(ancestors[parent] for parent in incoming))
            for artifact in sorted("result_" + names[parent] for parent in shared):
                lines.append(f"        self.{artifact} = inputs[0].{artifact}")
            lines.append("        self.merge_artifacts(inputs)")

    def connect(*, targets) -> None:
        refs = ["self." + names[target] for target in targets]
        lines.append(f"        self.next({', '.join(refs) or 'self.' + finish})")

    emit_step(method="start", incoming=[])
    connect(targets=roots)
    for node in nodes:
        emit_step(method=names[node], incoming=parents[node])
        lines.extend(
            [
                f"        self.result_{names[node]} = execute(",
                "            flow=self,",
                f"            pipeline_name={pipeline_name!r},",
                f"            node_name={node.name!r},",
                "            upstream=[",
            ]
        )
        for parent in sorted(names[p] for p in dependencies[node]):
            lines.append(f"                self.result_{parent},")
        lines.extend(["            ],", "        )"])
        connect(targets=children[node])
    if len(leaves) > 1:
        emit_step(method=finish, incoming=leaves)
        lines.append("        self.next(self.end)")
    emit_step(method="end", incoming=[])
    lines.extend(
        ["        pass", "", "", 'if __name__ == "__main__":', f"    {flow_name}()", ""]
    )
    return "\n".join(lines)
