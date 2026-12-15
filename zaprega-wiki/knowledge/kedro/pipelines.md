# Declaring and executing the graph

A node binds a callable to dataset names. A list of input names supplies positional arguments. A dictionary maps Python argument names to catalog names. For a dictionary output, the keys refer to the function’s returned mapping and the values name the output datasets. One side may be empty, for example when reading an external service. If a reader needs to see the service response, give it a named output and declare its downstream consumers. Kedro derives order from those dependencies. Two producers claiming the same logical output, or a cycle, make the pipeline invalid. [Nodes](https://docs.kedro.org/en/1.8.0/build/nodes/) · [Pipeline API](https://docs.kedro.org/en/1.8.0/api/pipeline/kedro.pipeline.Pipeline/)

## Naming a public step

Read the typed signature as a sentence. Given these inputs, what does the function do, and what can its caller assume about the result? For a collection or table, ask what one item or row represents. A pure function can use a precise verb such as `select`. A result type can carry the unit or state that gives the operation meaning. [Naming research and functional domain modeling](../../sources/naming-functions-and-types.md)

Copper Sushi's historical feature requests illustrate two questions a caller can answer from a signature. The date arguments stay the same in all three versions (abbreviated below).

| Signature | What the caller learns |
| --- | --- |
| `historical_issues(...) -> tuple[FeatureIssue, ...]` | “Issue” leaves it unclear whether a forecast has already been issued. |
| `historical_feature_requests(...) -> tuple[FeatureRequest, ...]` | The function constructs requests for historical feature inputs. |
| `historical_feature_requests(...) -> list[DeliveryDayFeatureRequest]` | The element type identifies one request per delivery day. The outer type also changed from tuple to list. |

At the second revision, the registered training step passes those requests to `requested_quarters`, which expands each day into quarter-hour intervals. That distinction between a request and the rows it produces matters at the point of use. [First rename](https://github.com/zoltanmaric/coppersushi/commit/f990fd684d8b33b68035ab36a5fce3062553eefb) · [Second rename](https://github.com/zoltanmaric/coppersushi/commit/37a431fb12f6cbc0e0874c0292e3d71a12836660) · [Training consumer](https://github.com/zoltanmaric/coppersushi/blob/37a431fb12f6cbc0e0874c0292e3d71a12836660/forecasts/pipelines/training/pipeline.py#L22-L32)

The three forecast products later shared one `prepare_delivery_intervals` namespace. Expanding it reveals a product-specific wrapper, its `delivery_day_feature_requests` output, and the shared `build_delivery_intervals` function. Training supplies a window. Inference supplies a delivery date and an optional issue time that changes the information cutoff. Both wrappers call the same request builder. The wrapper source shows that call, while the graph exposes the requests that a reader can inspect. Product-qualified dataset keys distinguish the values each product produced. [Shared graph and product wrappers](https://github.com/zoltanmaric/coppersushi/commit/4841ec76b4bf1e4456a94486b52d9eb6198e44ab)

A confusing name can expose a redundant step. An early evaluator called a compatibility check `pin_model_versions` and returned the bundle it received. The revised evaluator selects and validates the versions serving each delivery day once. Forecasting and scoring both read its `scheduled_model_versions` result. Backtest calls this evaluator after training, and a standalone entry point supplies saved versions and features. [Earlier handoff](https://github.com/zoltanmaric/coppersushi/blob/22ebce088771171b484528cff77345d8376ef40c/forecasts/pipelines/evaluate_model_versions/pipeline.py) · [Shared evaluation graph](https://github.com/zoltanmaric/coppersushi/blob/b9b1bfcffd2c877d9d3392797452907e7401c384/forecasts/pipelines/evaluate_model_versions/pipeline.py)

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

## Organising public pipelines

Keep the executable graph with the component that owns the workflow. An explicit registry lets you import the graph factory from that component. Kedro’s discovery scaffold gives each public workflow its own package under `src/<package>/pipelines/`. For example, `kedro pipeline create reporting` scaffolds `pipelines/reporting/` with the following files, plus a parameters file and test structure. One folder per pipeline is Kedro's recommended layout. [Source inventory](sources.md#building-pipelines) · [Kedro 1.8.0 modular pipelines](https://docs.kedro.org/en/1.8.0/build/modular_pipelines/)

| File in `pipelines/reporting/` | Responsibility |
| --- | --- |
| `nodes.py` | Define the workflow's node functions. |
| `pipeline.py` | Define `create_pipeline()`, which returns a `Pipeline` with the node and dataset wiring. |
| `__init__.py` | Export the factory with `from .pipeline import create_pipeline`. |

An explicit `register_pipelines()` maps public CLI names to graphs and chooses `__default__`. For one entry, use `"reporting": create_reporting_pipeline()`. If the default also uses that graph, build it once with `reporting = create_reporting_pipeline()` and reuse `reporting` in both entries. Keep a name used only as a registry key in that mapping. Readers can follow each public name to the factory that builds the graph. For a project where every workflow package is public, Kedro also provides `find_pipelines()`. Discovery imports the workflow package, calls the exposed factory, checks that it returns a `Pipeline`, and uses the folder name as the registry key. Discovery warns and skips invalid imports by default. Use `raise_errors=True` when a missing pipeline must fail the inventory check. [Registry](https://docs.kedro.org/en/1.8.0/build/pipeline_registry/)

`kedro registry list` shows the key and `kedro registry describe reporting` lists the registered nodes. Run it with `kedro run --pipelines reporting`. Plain `kedro run` selects `__default__`, whose composition is set by the registry. A workflow outside that composition requires explicit selection. Selective discovery saves imports when registration uses `find_pipelines()` and avoids eager module-level imports. [Execution](https://docs.kedro.org/en/1.8.0/build/run_a_pipeline/) · [CLI reference](https://docs.kedro.org/en/1.8.0/getting-started/commands_reference/#kedro-registry)

## Sharing functions and composing graphs

When two workflows need the same calculation with different inputs, import the function from the component that owns the calculation. For example, live issuance and historical evaluation can both call the model component’s prediction function while selecting their own inputs. Each workflow wires it into its own node. Give both node declarations distinct names and output datasets if they will run together.

When workflows need the same upstream graph, compose it as a `Pipeline`, for example `Pipeline([prepare, reporting])`. If `prepare` writes `clean_records` and `reporting` reads it, that name connects them. The composed run produces `clean_records` before reporting. Running the reporting pipeline alone requires that input to be loadable through the catalog. An internal subgraph can stay with its owner and be composed without a separate registry entry. [Pipeline objects](https://docs.kedro.org/en/1.8.0/build/pipeline_introduction/#how-to-merge-multiple-pipelines)

A factory dedicated to a single named stage can use the same name as its namespace. For example, `evaluate_forecasts()` builds the `evaluate_forecasts` stage, so a reader can search for the label shown in Viz. When several Python callers refer to the same public name, a constant defined by its owner gives them one definition to follow. This is a project naming convention. The public discovery factory stays `create_pipeline()`. When you expand two workflows, can you recognize the operation they share? Place the shared name inside the caller’s namespace. For example, `Pipeline(nodes, namespace="build_price_features", prefix_datasets_with_namespace=False)` groups the feature nodes in Viz while retaining their dataset names for connections, catalog entries and saved previews. The enclosing training or inference stage supplies the context.

Use a pipeline namespace to instantiate the same calculation with different data or parameters. Expose or map inputs and outputs that connect to the enclosing graph. Node names stay distinct, and the viewer can collapse the nested graph. Node-level namespaces group labels visually. Tags select overlapping sets of nodes. For deployment, check the actual dependencies and storage at every group boundary. [Namespaces](https://docs.kedro.org/en/1.8.0/build/namespaces/) · [Deployment](deployment.md)

## Starting partway through

| Intent | Selection | Required input |
| --- | --- | --- |
| Run a named training or reporting path | `kedro run --pipelines <name>` | Every free input of that path |
| Recompute descendants of a transformation | `--from-nodes <name>` | Inputs to the selected starting nodes and other dependencies entering the slice |
| Stop at a result | `--to-outputs <name>` | Inputs to its selected upstream graph |
| Revisit one step | `--nodes <name>` | Each of its named inputs must already be loadable |
| Regenerate absent outputs | `--only-missing-outputs` | Persisted datasets whose existence the adapter can report |

When selecting from several inputs, one selected path can still produce another selected input. Inspect the resulting slice. Missing-output selection uses existence. If code, parameters or source contents change under the same name, an old output can still exist. The slicing tutorial shows an older `run_only_missing()` call. The tagged runner implements `run(..., only_missing_outputs=True)` and returns output **dataset objects**. Call `.load()` for their values. In a one-node 1.8.0 check, doubling 7 saved 14 to JSON. Changing the parameter to 9 and setting `--only-missing-outputs` kept 14. A normal rerun saved 18. [Slicing](https://docs.kedro.org/en/1.8.0/build/slice_a_pipeline/) · [1.8.0 runner implementation](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/runner/runner.py#L60-L101)

## Choosing a runner

The sequential runner is the default. The thread runner allows independent branches to progress together in one process. The process runner uses multiprocessing and a `SharedMemoryDataCatalog`. The CLI chooses the corresponding catalog. Python callers choose it themselves. Check that adapters and objects survive serialization before choosing processes, especially cloud clients and Spark objects. The guide uses the thread runner for Spark. `--runner-params` configures the runner, including worker limits. Asynchronous dataset reads and writes are a separate option for the sequential and process runners and require thread-safe adapters. [Run a pipeline](https://docs.kedro.org/en/1.8.0/build/run_a_pipeline/) · [PySpark](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/pyspark_integration/)

A generator node can stream chunks if the reader provides them and the writer can append them. A decorator that materialises the iterator changes that behavior. The guide excludes asynchronous I/O for generator nodes. An LLM context node is another special case: it builds a dataset containing a model instance, prompts and any constructed tools. A downstream node owns the model call. The graph exposes the context’s declared dependencies. [Generator nodes](https://docs.kedro.org/en/1.8.0/build/nodes/#how-to-use-generator-functions-in-a-node) · [LLM context nodes](https://docs.kedro.org/en/1.8.0/build/llm_context_node/)
