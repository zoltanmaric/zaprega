# Following a result through a Kedro pipeline

Kedro builds a graph from the same declarations its runner executes. A node calls a Python function. Its named inputs and outputs are datasets. If two nodes read the same dataset, the graph shows the branch. A transformation hidden inside a function has no separate edge to inspect. Those properties make Kedro useful for explaining both model predictions and results assembled from many source files. [Kedro 1.8.0 pipeline introduction](https://docs.kedro.org/en/1.8.0/build/pipeline_introduction/) · [Nodes](https://docs.kedro.org/en/1.8.0/build/nodes/)

## What can a reader actually recover?

| Reader’s question | Where to look | What the answer establishes |
| --- | --- | --- |
| What can produce this dataset? | Kedro-Viz Flowchart or a project snapshot built at the relevant code revision | Declared dependencies. The snapshot can locate a node function in a project file. |
| What ran? | Kedro-Viz Workflow for a supported run | The latest run’s node statuses, durations, dataset operations and failure traceback where available. |
| What did the reader load? | A persisted dataset at an explicit version, plus its catalog settings | The artifact and how the reader interpreted it. A preview of today’s latest version can differ from the run’s input. |
| Which records explain this value? | Record keys retained across transforms, join keys or a saved mapping, and the actual input revisions | Membership of a particular result. A dataset dependency alone supplies no row-level mapping. |
| Can a later process reproduce it? | Load the identified artifacts in a fresh process, rerun with the recorded settings, then compare the result | Evidence for that replay. A successful graph inspection answers a different question. |

The first three rows describe available interfaces. The last two are verification methods a project can build on them. A project snapshot has parameter **names** and configured dataset locations. The HTTP snapshot can return a failure in a 200 response. Inspect its status before consuming the fields. [Project inspection](https://docs.kedro.org/en/1.8.0/inspect/inspect-project/) · [Serving](https://docs.kedro.org/en/1.8.0/extend/serving/) · [Dataset versions](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_configure_the_data_catalog/) · [Kedro-Viz 12.6.0 Workflow](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/workflow-view.md)

## Two ways to test the trace

**Forecast.** Pick one delivery interval and one output quantile. Follow the input revision eligible at the issue cutoff through feature construction to that prediction. At the model input, the trace forks. One branch identifies the fitted artifact, training window and training data revision. The other identifies the features supplied for this interval. If the first visible input is a prepared snapshot, trace its producer back to the original archive. To test a deployed inference boundary, start a new process and load the saved model there. [Release verification](../../ml-releases.md) · [Kedro’s example training pipeline](https://docs.kedro.org/en/1.8.0/tutorials/add_another_pipeline/)

**Batch analysis.** Pick one reported measurement in a summary table. Follow its record ID through the group or join that produced it to the contributing observations, then to the source file revisions. A filename can identify a partition while a record ID identifies a row within it. If a filter discards an observation, an output-only preview cannot tell a reader why. An explicit validation result or rejected-record table can preserve that answer. The worked example reloads the original archive in a fresh process and checks both the contributor IDs and the aggregate against the stored result. [Worked batch trace](pipelines.md) · [Partitioned datasets](https://docs.kedro.org/en/1.8.0/catalog-data/partitioned_and_incremental_datasets/) · [Explicit validation nodes](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/great_expectations/)

## Reproducible product previews

A product graph teaches the calculation with a versioned, executable example. At the same revision, a clean development build and the published page show the same records and values. A run inspector answers a different question. It shows evidence tied to a specific execution and identifies that run.

- **Choose one trace per workflow.** Version the example selection, configuration and sampling rules with the pipeline. Keep small redistributable inputs in Git or record an immutable source and its digest. Verify the digest before use. Identify synthetic inputs and pinned intermediate artifacts. Never read a developer’s latest run implicitly.
- **Generate the example through the registered pipeline.** Reuse its dataset previews. Follow a stable record key through joins and forks, retaining the contributing keys when a step aggregates records. Order samples deterministically. For example, pick one forecast quarter and follow its eligible prices, features, prediction and score. Taking the first rows of each table independently can lose that quarter.
- **Use one generator for development and publication.** Give contributors one command to rebuild from the working tree, including local edits. Mark such builds as local. Use the same generator in CI. Compare displayed values across clean builds and check that changing an input or transformation refreshes affected previews. Publish the graph and approved previews together. A cached or fallback release must keep its own graph, examples and revision together.
- **Check what readers see.** Show sample size separately from full dataset size. Give a reason when a resource cannot be previewed. Treat a missing required preview as a build failure and identify the affected dataset. Check the public files for restricted fields before publication.

The product owns record selection, adapters and redistribution decisions. Share generation or validation code when multiple products need the same operation.

## Inspecting a value in Kedro-Viz

Click a dataset to inspect a preview. The tabular guide shows how to set `metadata.kedro-viz.preview_args.nrows`. This changes the displayed sample. The number of rows processed is a separate measurement. A custom dataset can implement `preview()` and return a table with `columns`, `index` and `data`. [Tabular previews](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/preview_pandas_datasets.md) · [Custom dataset previews](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/preview_custom_datasets.md)

**What does “Previewing first 96 rows” mean?** In Kedro-Viz 12.6 the [expanded table](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/src/components/preview-renderer/preview-renderer.jsx) counts the rows it receives. A sample selected by date gets the same caption as the first 96 records. It tells you neither the selection rule nor which columns survived. A JSON viewer likewise counts the keys it received. Model diagnostics alone cannot tell you whether the fitted trees were included.

The [preview adapter](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/src/utils/normalize-preview.js) selects one renderer per preview. HTML can carry a caption and a custom table. It cannot mount the native React table inside that HTML. The [package exports](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/package.json) expose the app as a whole. Upstream discussed [multiple plots for one dataset](https://github.com/kedro-org/kedro-viz/discussions/1912) and [separate React components](https://github.com/kedro-org/kedro-viz/discussions/1943). The [renderer refactor](https://github.com/kedro-org/kedro-viz/pull/2553) shares rendering code internally.

Click a function to understand its logic. A node can supply an experimental `preview_fn`. A text preview can show the declared output schema, including rules that observed column types cannot express. It has no automatic access to the actual arguments and return value of a historical invocation. To preserve those, record them or their versioned references at execution time. [Node previews in Kedro](https://docs.kedro.org/en/1.8.0/build/nodes/#how-to-add-preview-functions-to-nodes) · [Node previews in Viz](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/preview_nodes.md)

Kedro-Viz 12.6.0 documents Workflow for a full `kedro run` with `SequentialRunner`. It reads `.viz/kedro_pipeline_events.json` for the latest run. Its guide excludes partial selections and the thread and process runners. Keep identifiable run evidence separately when training, inference or independent batch stages must remain inspectable after the next execution. [Workflow view and limits](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/workflow-view.md)

The [Jaffle Shop prototype](../../sources/jaffle-shop-lineage.md) combines the Kedro graph and the Ibis query plan inside one node to expose column dependencies. The [archived Kedro-OpenLineage plugin](../../sources/kedro-openlineage-readme.md) illustrates sending run events to a lineage service. Reproducing a row still depends on the recorded input revisions and contributor keys.

## Read by task

- [Set up a project](projects.md) — Compare embedded Kedro with a minimal project and the Spaceflights starter. Diagnose missing settings after an OmegaConfigLoader override, validate typed parameters and migrate older configurations.
- [Organise public pipelines](pipelines.md#organising-public-pipelines) — Choose where to register a workflow, when to import a shared function and when to reuse a graph with different dataset names.
- [Name a public step](pipelines.md#naming-a-public-step) — Read the verb alongside its input and result types. Check that callers can tell what one output row represents.
- [Declare and run a graph](pipelines.md) — Bind function arguments to datasets, select a partial run and compare runners. The [worked batch trace](pipelines.md#worked-batch-trace) shows why one observation contributes to a total and another drops out.
- [Store and validate datasets](catalog.md) — Resolve catalog factories and apply Pandera checks on load or save. Inspect [lazy partition loaders and `IncrementalDataset` checkpoints](catalog.md#processing-a-directory-of-inputs). Loading leaves checkpoints unchanged. Downstream `confirms` advances them. Compare Kedro versions with DVC and Delta Lake.
- [Debug and extend a project](development.md) — Reproduce a failure from a real input, choose an extension, test notebook conversion and find the limits of MLflow tracking for unchanged inputs.
- [Deploy across processes](deployment.md) — Check the configuration archive for unexpected local files. Use deployment grouping diagnostics to find cycles and in-memory handoffs before scheduling tasks. Compare [Docker and Azure ML plugins](deployment.md#deployment-plugins).
- [Check a Python API contract](api.md) — What does a snapshot expose? Compare catalog lookup with loading, check which state survives a session and find the process-runner hook trial.
- [Find a page in the 1.8.0 manual](sources.md) — Browse 160 pages by subject, including class and exception references, integration recipes, migration guidance and execution diagrams found through the sitemap.
