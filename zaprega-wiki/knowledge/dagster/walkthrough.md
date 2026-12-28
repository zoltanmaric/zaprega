# Review a graph before and after a run

Status: worked example and local evidence · Review: unreviewed · Updated: 2026-12-28

A reviewer wants to know which numbers were excluded and whether doubling produced the right rows. Use this small synthetic example to see where each answer lives. It uses Dagster OSS 1.13.35. No external data or account is required.

## Make the output and its operations visible

Save this as `example.py` in an empty directory in an environment with `dagster` and `dagster-webserver` 1.13.35. The input and result are assets. Filtering and doubling are distinct steps behind the result. The sample contains at most five rows, in output order. It goes into the event log, so choose safe fields before emitting it. See [graph-backed assets](https://dagster.io/docs/guides/build/assets/graph-backed-assets) and [metadata types](https://dagster.io/docs/api/dagster/metadata).

```python
import dagster as dg


@dg.asset
def integers() -> list[int]:
    return [-1, 0, 2, 3, 4]


@dg.op
def keep_positive(integers: list[int]) -> list[int]:
    return [n for n in integers if n > 0]


@dg.op
def double(context: dg.OpExecutionContext, values: list[int]) -> list[int]:
    result = [2 * n for n in values]
    schema = dg.TableSchema(columns=[dg.TableColumn(name="twice", type="int")])
    context.add_output_metadata(
        metadata={
            "dagster/row_count": len(result),
            "dagster/column_schema": dg.MetadataValue.table_schema(schema),
            "Sample": dg.MetadataValue.table(
                records=[dg.TableRecord({"twice": n}) for n in result[:5]],
                schema=schema,
            ),
        }
    )
    return result


@dg.graph_asset
def doubled_positives(integers):
    return double(keep_positive(integers))


defs = dg.Definitions(
    assets=[integers, doubled_positives],
    jobs=[dg.define_asset_job(name="review", selection=dg.AssetSelection.all())],
)
```

From that directory, choose an unused port. This shell example uses a separate local history directory so the runs survive restarts.

```sh
export DAGSTER_HOME="$PWD/history"
mkdir -p "$DAGSTER_HOME"
dagster dev -f example.py -h 127.0.0.1 -p 41031
```

1. **Before running**, open Assets and global lineage. Expect one edge from `integers` to `doubled_positives`. Open the job `review`, turn off **View as Asset Graph** and enable **Explode graphs**. Look for `keep_positive` before `double`. The graph tells you the declared order. The name alone cannot establish what happens to zero.
2. **Launch the entire job** through Launchpad. In the run, follow the steps and open the output materialization event. The expected count is three, with 4, 6 and 8. The input asset has no sample metadata. Its missing sample says nothing about the number of input rows.
3. **Check the empty case.** Replace the input list with `[-1, 0]`, reload the code location and launch the whole job again. Expect count zero with the same column schema. Use the event for each run to compare them. In the [five-asset browser trial](trial.md), a historical Overview displayed a newer sample.
4. **Decide which questions remain.** If the filtered rows deserve their own history, make them a separate asset. If they only need a separate retry step, the op already provides that boundary. For a changing number of branches, see [work units](build-work-units.md).

Local verification used `Definitions.validate_loadable`, `execute_in_process` for the first input and `materialize` with a replacement input for the second. Both succeeded. The recorded counts, schema and rows matched the expectations above. The separate browser trial used a larger example with a fork, a join and a second job with mapped steps. See [review choices](build-review.md) and [execution boundaries](api-execution.md).
