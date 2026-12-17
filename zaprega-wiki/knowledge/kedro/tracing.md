# Which records explain this result?

Each step, or node, calls a Python function. Kedro connects nodes through named datasets and uses the same graph to run the pipeline and show its dependencies. If two nodes read the same dataset, the graph shows the branch. A transformation hidden inside a function has no separate edge to inspect. [Kedro 1.8.0 pipeline introduction](https://docs.kedro.org/en/1.8.0/build/pipeline_introduction/) · [Nodes](https://docs.kedro.org/en/1.8.0/build/nodes/)

## What can a reader actually recover?

| Reader’s question | Where to look | What the answer establishes |
| --- | --- | --- |
| What can produce this dataset? | Kedro-Viz Flowchart or a project snapshot built at the relevant code revision | Declared dependencies. The snapshot can locate a node function in a project file. |
| What ran? | [Kedro-Viz Workflow](previews.md#inspecting-a-value-in-kedro-viz) for a supported run | The latest run’s node statuses, durations, dataset operations and failure traceback where available. |
| What did the reader load? | A [persisted dataset at an explicit version](catalog.md), plus its catalog settings | The artifact and how the reader interpreted it. A preview of today’s latest version can differ from the run’s input. |
| Which records explain this value? | Record keys retained across transforms, join keys or a saved mapping, and the actual input revisions | Membership of a particular result. A dataset dependency alone supplies no row-level mapping. |
| Can a later process reproduce it? | Load the identified artifacts in a fresh process, rerun with the recorded settings, then compare the result | Evidence for that replay. A successful graph inspection answers a different question. |

The first three rows describe available interfaces. The last two are verification methods a project can build on them. A project snapshot has parameter **names** and configured dataset locations. The HTTP snapshot can return a failure in a 200 response. Inspect its status before consuming the fields. [Project inspection](https://docs.kedro.org/en/1.8.0/inspect/inspect-project/) · [Serving](https://docs.kedro.org/en/1.8.0/extend/serving/) · [Dataset versions](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_configure_the_data_catalog/) · [Kedro-Viz 12.6.0 Workflow](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/workflow-view.md)

## Two ways to test the trace

**Forecast.** Pick one delivery interval and one output quantile. Follow the input revision eligible at the issue cutoff through feature construction to that prediction. At the model input, the trace forks. One branch identifies the fitted artifact, training window and training data revision. The other identifies the features supplied for this interval. If the first visible input is a prepared snapshot, trace its producer back to the original archive. To test a deployed inference boundary, start a new process and load the saved model there. [Release verification](../../guides/mlops/release.md) · [Kedro’s example training pipeline](https://docs.kedro.org/en/1.8.0/tutorials/add_another_pipeline/)

**Batch analysis.** Pick one reported measurement in a summary table. Follow its record ID through the group or join that produced it to the contributing observations, then to the source file revisions. A filename can identify a partition while a record ID identifies a row within it. If a filter discards an observation, an output-only preview cannot tell a reader why. An explicit validation result or rejected-record table can preserve that answer. The worked example reloads the original archive in a fresh process and checks both the contributor IDs and the aggregate against the stored result. [Worked batch trace](#worked-batch-trace) · [Partitioned datasets](https://docs.kedro.org/en/1.8.0/catalog-data/partitioned_and_incremental_datasets/) · [Explicit validation nodes](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/great_expectations/)

## Worked batch trace

This small batch keeps the contributing record IDs when it computes a total. A reader can see why observation A contributes 7 and observation B contributes nothing. It runs with Kedro core and the Python standard library.

```python
from csv import DictReader
from io import StringIO

from kedro.io import DataCatalog, MemoryDataset
from kedro.pipeline import Pipeline, node
from kedro.runner import SequentialRunner


def parse_archive(text):
    observations = {}
    for row in DictReader(StringIO(text)):
        key = row["id"]
        if key in observations:
            raise ValueError(f"Duplicate observation ID: {key}")
        observations[key] = int(row["value"])
    return observations


def select_records(records, rule):
    return {key: value for key, value in records.items() if value >= rule}


def summarise(records):
    return {"total": sum(records.values()), "source_ids": sorted(records)}


analysis = Pipeline([
    node(parse_archive, "archive", "observations", name="parse_archive"),
    node(
        select_records,
        {"records": "observations", "rule": "params:inclusion_rule"},
        "eligible_records",
        name="select_records",
    ),
    node(summarise, "eligible_records", "summary", name="summarise"),
])

catalog = DataCatalog({
    "archive": MemoryDataset("id,value\nA,7\nB,2\n"),
    "params:inclusion_rule": MemoryDataset(5),
})
output = SequentialRunner().run(analysis, catalog)
assert output["summary"].load() == {"total": 7, "source_ids": ["A"]}
```

In a two-process replay of this example, the producer saved the CSV archive and JSON summary using versioned `TextDataset` and `JSONDataset` adapters from `kedro-datasets` 10.0.0. It then published a second archive with A = 9 and B = 6. A fresh process ran the same nodes with the same cutoff of 5. Selecting the original archive revision reproduced the stored total of 7 and contributor A. Loading the latest archive produced 15 from A and B. The record IDs explain membership, and the archive revision establishes which values those IDs had. [Versioned datasets](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_configure_the_data_catalog/)

What if only the cutoff changes? Recover both the [effective parameters](projects.md#which-configuration-did-the-run-see) and the [archive version](catalog.md). Compare [two ways of rerunning this batch](execution.md#can-an-existing-result-be-stale) to see why B can still be absent from the saved summary.
