"""Run from the Kedro project root. Regenerate after changing its pipeline."""

from pathlib import Path

from kedro.framework.project import pipelines
from kedro.framework.session import KedroSession
from kedro.framework.startup import bootstrap_project
from kedro.io import MemoryDataset
from kedro.runner import SequentialRunner
from metaflow import FlowSpec, JSONType, Parameter, step


def execute(*, flow, pipeline_name, node_name, upstream):
    """Run a single node through its catalog in this worker process."""
    bootstrap_project(project_path=Path.cwd())
    with KedroSession.create(
        env=flow.kedro_env,
        runtime_params=flow.runtime_params,
        save_on_close=False,
    ) as session:
        catalog = session.load_context().catalog
        graph = pipelines[pipeline_name].only_nodes(node_name)
        for results in upstream:
            for name, value in results.items():
                catalog.get(name, fallback_to_runtime_pattern=True).save(value)
        outputs = SequentialRunner().run(pipeline=graph, catalog=catalog)
        return {
            name: dataset.load()
            for name, dataset in outputs.items()
            if isinstance(dataset, MemoryDataset)
        }
