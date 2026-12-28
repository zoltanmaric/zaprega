# What does the graph show?

A product example should stay the same across builds of a release. To explain a specific execution, start with its [run evidence and input versions](tracing.md). A sample loaded today can differ from both.

## Reproducible product previews

Use a versioned, executable example to teach the calculation. Check that a clean development build and the published page show the same records and values at the same revision.

- **Choose one trace per workflow.** Version the example selection, configuration and sampling rules with the pipeline. Keep small redistributable inputs in Git or record an immutable source and its digest. Verify the digest before use. Identify synthetic inputs and pinned intermediate artifacts. Never read a developer’s latest run implicitly.
- **Generate the example through the registered pipeline.** Reuse its dataset previews. Follow a stable record key through joins and forks, retaining the contributing keys when a step aggregates records. Order samples deterministically. For example, pick one forecast quarter and follow its eligible prices, features, prediction and score. Taking the first rows of each table independently can lose that quarter.
- **Use one generator for development and publication.** Give contributors one command to rebuild from the working tree, including local edits. Mark such builds as local. Use the same generator in CI. Compare displayed values across clean builds and check that changing an input or transformation refreshes affected previews. Publish the graph and approved previews together. A cached or fallback release must keep its own graph, examples and revision together.
- **Check what readers see.** Show sample size separately from full dataset size. Give a reason when a resource cannot be previewed. Treat a missing required preview as a build failure and identify the affected dataset. Check the public files for restricted fields before publication.

The product owns record selection, adapters and redistribution decisions. Share generation or validation code when multiple products need the same operation.

## Check saved previews in CI

Can a reviewer reopen an intermediate table after the pipeline exits? Run the registered example in a clean output directory. Open a fresh catalog with the same configuration and data versions. An in-memory result from the run could hide a missing file.

For example, if the graph shows hourly predictions and their daily score, walk `pipeline.datasets()`, skip parameters and select the datasets promised to reviewers. From the fresh catalog, call `dataset.preview(**preview_args)` with the dataset’s configured `metadata.kedro-viz.preview_args`. Use `dataset.preview()` only when no arguments are configured. Otherwise the test could sample different rows or miss an invalid setting. [Kedro-Viz 12.6.0 preview call](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/package/kedro_viz/models/flowchart/node_metadata.py#L296-L302)

Check that the selected hour appears as a visible column value, even if the table stores it in the index. Check that the score covers the same day. Report the dataset name on failure.

For an example that should return no rows, verify the expected columns and zero rows. A failed read cannot establish that the table is empty. The CI check exercises the data behind the preview. Open the graph separately to verify what readers see.

## Inspecting a value in Kedro-Viz

Click a dataset to inspect a preview. The tabular guide shows how to set `metadata.kedro-viz.preview_args.nrows`. This changes the displayed sample. The number of rows processed is a separate measurement. A custom dataset can implement `preview()` and return a table with `columns`, `index` and `data`. For a trace, a useful adapter filters by a stable record key before taking the sample and adds observed dtypes to the column labels. Compute full dimensions separately and label them as such. [Tabular previews](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/preview_pandas_datasets.md) · [Custom dataset previews](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/preview_custom_datasets.md)

Click a function to understand its logic. A node can supply an experimental `preview_fn`. A text preview can show the declared output schema, including rules that observed column types cannot express. It has no automatic access to the actual arguments and return value of a historical invocation. To preserve those, record them or their versioned references at execution time. [Node previews in Kedro](https://docs.kedro.org/en/1.8.0/build/nodes/#how-to-add-preview-functions-to-nodes) · [Node previews in Viz](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/preview_nodes.md)

Kedro-Viz 12.6.0 documents Workflow for a full `kedro run` with `SequentialRunner`. It reads `.viz/kedro_pipeline_events.json` for the latest run. Its guide excludes partial selections and the thread and process runners. Keep identifiable run evidence separately when training, inference or independent batch stages must remain inspectable after the next execution. [Workflow view and limits](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/docs/workflow-view.md)

The [12.6.0 hook](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/package/kedro_viz/integrations/kedro/run_hooks.py#L126-L152) buffers events until completion or error. Its selection check looks for singular `pipeline_name` and `namespace`. [Kedro 1.8.0](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/framework/session/session.py#L398-L412) sends plural keys. A [named sequential test](sources.md#distributed-execution-checks) therefore wrote events despite the documented limit. Treat that as version-specific behavior. A file from one process cannot describe live progress across remote workers.

The [Jaffle Shop prototype](../../literature/jaffle-shop-lineage.md) combines the Kedro graph and the Ibis query plan inside one node to expose column dependencies. The [archived Kedro-OpenLineage plugin](../../literature/kedro-openlineage-readme.md) illustrates sending run events to a lineage service. Reproducing a row still depends on the recorded input revisions and contributor keys.

## What does “Previewing first 96 rows” mean?

Kedro-Viz 12.6.0’s [expanded table](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/src/components/preview-renderer/preview-renderer.jsx#L122-L143) counts the rows it receives. The first 96 rows of a year and 96 quarter hours selected for one day get the same caption. Check the selection rule, retained columns and full dimensions separately. Likewise, a [JSON preview](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/src/components/json-renderer/json-renderer.jsx) showing model diagnostics alone cannot establish whether the saved model includes fitted trees.

## Can I add a caption to the native table?

The [preview adapter](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/src/utils/normalize-preview.js) selects one preview type. Use a table preview for the native grid. To put the selection rule and a table together in one HTML preview, supply the table markup too. The [package exports](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/package.json) provide the app without a standalone React table component.

The [renderer refactor](https://github.com/kedro-org/kedro-viz/pull/2553) shared code between the sidebar and expanded view. Discussions about [multiple plots for one dataset](https://github.com/kedro-org/kedro-viz/discussions/1912) and [separate React components](https://github.com/kedro-org/kedro-viz/discussions/1943) describe requests. Check the exports of the release you use before designing around them.
