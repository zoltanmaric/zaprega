# Kedro 1.8.0

Kedro is a Python framework for building and running data pipelines. Teams connect functions through named datasets so they can repeat a calculation and follow a result back to its inputs.

## Where did this result come from?

- [Trace a result](tracing.md) — What can the graph tell you about a particular run? Follow a forecast to its training data and request, or replay a batch total from the records that contributed.
- [Reproducible product previews](previews.md) — How can a local build and a published graph show the same example? Follow one record through branches, joins and aggregates.
- [Inspect a value in Kedro-Viz](previews.md#inspecting-a-value-in-kedro-viz) — Does a sample explain a historical result? Check node inputs, column dependencies and which runs appear in Workflow.
- [Read a preview count](previews.md#what-does-previewing-first-96-rows-mean) — Why can a selected day look like the first 96 rows? Choose between the native grid and a captioned HTML table.

## How should the workflow fit together?

- [Project setup and configuration](projects.md) — Choose an embedded or scaffolded project. Trace OmegaConfigLoader overrides and typed parameters to the values a named run sees.
- [Pipeline registration and reuse](pipelines.md) — Connect functions to datasets, choose public workflows, diagnose missing discovery entries and decide when to share a function or compose a graph.
- [Naming a public step](pipelines.md#naming-a-public-step) — Can callers tell what one output row represents? See a delivery-day request expand into quarter hours and a misleading name expose a redundant step.
- [Storage and versions](catalog.md) — Which adapter and revision did the reader load? Resolve catalog factories, check a cache in a fresh process and compare Kedro versions with DVC, Delta Lake and Iceberg.
- [Validation](catalog.md#enforcing-a-contract) — Choose a Pandera catalog check or an explicit validation node. Check whether a failed gate can actually stop a downstream write.

## What happens when I run it?

- [Partial runs and runners](execution.md) — What must already exist when a pipeline starts halfway through? See why an old output survives changed parameters and compare sequential, thread and process runners.
- [Partitions and checkpoints](partitions.md) — When do files open? Compare lazy loading with incremental confirmation. See why a late file can be missed and when a rejected file will be retried.
- [Debugging and extensions](development.md) — Reproduce a failure from a real input, choose an adapter or hook and find input revisions that MLflow misses when tracking saves.
- [Deployment](deployment.md) — Check configuration archives for local files and scheduled tasks for in-memory handoffs or cycles. Compare Docker and Azure ML plugins.
- [Python API](api.md) — Distinguish an adapter from its value, inspect a project snapshot and check which session and worker hook evidence survives.

[Manual, release checks and review limits](sources.md)
