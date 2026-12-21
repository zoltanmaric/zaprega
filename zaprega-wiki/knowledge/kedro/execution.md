# Which steps will run again?

Start with the [registered workflow](pipelines.md#organising-public-pipelines). For repeated selections, [choose a grouping](pipelines.md#how-to-design-a-kedro-project). In the [batch example](tracing.md#worked-batch-trace), running only `summarise` requires `eligible_records`. The archive and cutoff alone cannot supply that input unless the selection step runs too.

## Starting partway through

| Intent | Selection | Required input |
| --- | --- | --- |
| Run a named training or reporting path | `kedro run --pipelines <name>` | Every free input of that path |
| Recompute descendants of a transformation | `--from-nodes <name>` | Inputs to the selected starting nodes and other dependencies entering the slice |
| Stop at a result | `--to-outputs <name>` | Inputs to its selected upstream graph |
| Revisit one step | `--nodes <name>` | Each of its named inputs must already be loadable |
| Regenerate absent outputs | `--only-missing-outputs` | Persisted datasets whose existence the adapter can report |

When selecting from several inputs, one selected path can still produce another selected input. Inspect the resulting slice.

After a failure, look for the runner's suggested `--from-nodes` argument. It starts at the nearest nodes with persisted inputs and can include a completed step whose output only lived in memory. Before reusing saved inputs, check that they belong to the run you intend to resume. [Kedro 1.8.0 runner](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/runner/runner.py#L305-L346) · [Release check](sources.md#capability-audit)

## Can an existing result be stale?

Yes. Missing-output selection checks existence. It can skip a calculation even when its parameters changed. The [slicing tutorial](https://docs.kedro.org/en/1.8.0/build/slice_a_pipeline/) calls `run_only_missing()`. In [Kedro 1.8.0](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/runner/runner.py#L60-L101) use `run(..., only_missing_outputs=True)`. For outputs the runner returns, call `.load()` on each dataset object.

The [batch example](tracing.md#worked-batch-trace) uses a cutoff of 5. In a local check, a JSON dataset persisted the summary across three calls to `SequentialRunner.run()`. Each call used a fresh catalog. Reading the file after each call showed what a downstream reader would get.

| Cutoff | Run | Stored total | Contributors |
| --- | --- | --- | --- |
| 5 | Full | 7 | A |
| 2 | Missing outputs only | 7 | A |
| 2 | Full | 9 | A and B |

The middle call returned an empty mapping. The old file still existed. A separate one-node CLI check also kept 14 after the input to a doubling step changed from 7 to 9. A full rerun saved 18.

For new files, check the [partition checkpoint](partitions.md) separately. For a changed validation rule, decide whether the [previous result is reusable](../../guides/medallion/execution.md).

## Choosing a runner

The sequential runner is the default. The thread runner allows independent branches to progress together in one process. The process runner uses multiprocessing and a `SharedMemoryDataCatalog`. The CLI chooses the corresponding catalog. Python callers choose it themselves. Check that adapters and objects survive serialization before choosing processes, especially cloud clients and Spark objects. The guide uses the thread runner for Spark. `--runner-params` configures the runner, including worker limits. Asynchronous dataset reads and writes are a separate option for the sequential and process runners and require thread-safe adapters. [Run a pipeline](https://docs.kedro.org/en/1.8.0/build/run_a_pipeline/) · [PySpark](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/pyspark_integration/)

A generator node can stream chunks if the reader provides them and the writer can append them. A decorator that materialises the iterator changes that behavior. The guide excludes asynchronous I/O for generator nodes. An LLM context node is another special case: it builds a dataset containing a model instance, prompts and any constructed tools. A downstream node owns the model call. The graph exposes the context’s declared dependencies. [Generator nodes](https://docs.kedro.org/en/1.8.0/build/nodes/#how-to-use-generator-functions-in-a-node) · [LLM context nodes](https://docs.kedro.org/en/1.8.0/build/llm_context_node/)

If records of node execution are missing, check the [worker hook trial](api.md#where-do-the-guides-and-release-disagree) and [Workflow limits](previews.md#inspecting-a-value-in-kedro-viz) before inferring that a step never ran.
