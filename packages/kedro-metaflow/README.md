# Kedro to Metaflow

Generate a Python flow from a registered Kedro pipeline. Each Kedro node
becomes a Metaflow step. Metaflow schedules independent branches and rejoins
them at their common consumer. The generated script contains the worker code.
It needs the Kedro project, its dependencies and Metaflow on each worker.

Install this directory into the Kedro project environment. From **that
project's root**, run the following commands. Omit the pipeline name to
select `__default__`.

```sh
kedro-metaflow sales -o build/sales.py
python build/sales.py check
python build/sales.py run
```

Use `run --kedro-env staging` for another Kedro environment. Pass runtime
parameters as a JSON object with `run --runtime-params '{"limit": 10}'`.
Metaflow records these arguments. Keep credentials in the project's
credential provider.

For a slice, use the same registry key as the complete pipeline. The selected
nodes must be available under that key when workers start.

```python
from kedro.framework.project import pipelines
from zaprega_kedro_metaflow import render

source = render(
    pipeline=pipelines["sales"].to_outputs("daily_sales"),
    pipeline_name="sales",
    flow_name="DailySales",
)
```

## Execution boundaries

Each step opens a fresh Kedro session and runs one node through
`SequentialRunner`. Downstream steps reopen persistent datasets through the
catalog. Metaflow carries outputs of `MemoryDataset` and its subclasses.
In-memory inputs supplied only by a previous process need a persistent
source or a producing node. The runner is invoked directly. Kedro pipeline, node and
dataset execution hooks do not run. Do not use this path for a project that
depends on those hooks for validation, input changes or other side effects.

Use `check` before execution. Metaflow requires structured splits and joins.
Some Kedro graphs have overlapping branches that cannot form those blocks.
Keep project code, configuration and catalog locations stable for a run and
its retries. Regenerate after changing the pipeline. Choose separate output
locations for concurrent runs.

Metaflow controls placement. Remote workers need the same project root,
configuration, packages and access to persisted datasets. The generator
does not upload project files, select worker images or infer partitioning
from the contents of a dataset.

## Development

From this directory, run `uv run --no-project --with . python -m unittest discover -s tests`.
The tests generate and execute flows in a temporary Kedro project.
