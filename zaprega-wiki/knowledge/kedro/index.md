# Kedro 1.8.0

Kedro is a Python framework for building and running data pipelines. Teams connect functions through named datasets so they can repeat a calculation and follow a result back to its inputs.

## Where did this result come from?

- [Trace a result](tracing.md) — What can the graph tell you about a particular run? Follow a forecast to its training data and request, or replay a batch total from the records that contributed.
- [Reproducible product previews](previews.md) — How can a local build and a published graph show the same example? Follow one record through branches, joins and aggregates.
- [Check saved previews in CI](previews.md#check-saved-previews-in-ci) — Can a fresh catalog reopen intermediate tables with the same preview settings after the pipeline exits?
- [Inspect a value in Kedro-Viz](previews.md#inspecting-a-value-in-kedro-viz) — Does a sample explain a historical result? Check node inputs, column dependencies and which runs appear in Workflow.
- [Read a preview count](previews.md#what-does-previewing-first-96-rows-mean) — Why can a selected day look like the first 96 rows? Choose between the native grid and a captioned HTML table.

## How should the workflow fit together?

- [Logical plan and physical execution plan](../../investigations/kedro-metaflow-integration.md) — Review the Kedro graph and trace its operations to parallel tasks. See the provisional division of work with Metaflow and when to reconsider it.

- [Project setup and configuration](projects.md) — Choose an embedded or scaffolded project. Trace OmegaConfigLoader overrides and typed parameters to the values a named run sees.
- [How to design a Kedro project](pipelines.md#how-to-design-a-kedro-project) — Choose pipelines, tags, namespaces or dataset layers. Decide what to register and persist, diagnose missing discovery entries and reuse graphs with different settings.
- [Naming a public step](pipelines.md#naming-a-public-step) — Can callers tell what one output row represents? See a delivery-day request expand into quarter hours and a misleading name expose a redundant step.
- [Type multiple outputs](catalog.md#type-the-values-of-a-multi-output-node) — Match a TypedDict to node outputs. Check table contents with Pandera and restore Pydantic records after reading JSON.
- [Keep a report alongside a table](catalog.md#keep-a-report-alongside-a-table) — Choose separate adapters for named outputs. Check what survives a fresh read and when HTML needs its linked assets.
- [Storage and versions](catalog.md) — Avoid repeating catalog entries with dataset factories and inspect which rule or exception matched a name. Check a cache in a fresh process and trace which version a reader loaded.
- [Validation](catalog.md#enforcing-a-contract) — Choose a Pandera catalog check or an explicit validation node. Check whether a failed gate can actually stop a downstream write.

## What happens when I run it?

- [Partial runs and runners](execution.md) — Recover a failed run using its suggested restart point. Check what must exist when starting partway through and why old outputs survive changed parameters. Compare sequential, thread and process runners.
- [Partitions and checkpoints](partitions.md) — Open only selected files or pick up after a saved checkpoint. Compare lazy loading and incremental confirmation. Check when a late or rejected file can be skipped and how custom ordering can repeat a file.
- [Debugging and extensions](development.md) — Reproduce a failure from a real input, choose an adapter or hook and find input revisions that MLflow misses when tracking saves.
- [Deployment](deployment.md) — Check configuration archives for local files and scheduled tasks for in-memory handoffs or cycles. Compare Docker and Azure ML plugins.
- [Python API](api.md) — Distinguish an adapter from its value, inspect a project snapshot and check which session and worker hook evidence survives.

[Manual, release checks and review limits](sources.md)
