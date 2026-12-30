# How do I build and share a pipeline?

A node binds a callable to dataset names. A list of input names supplies positional arguments. A dictionary maps Python argument names to catalog names. For a dictionary output, the keys refer to the function’s returned mapping and the values name the output datasets. One side may be empty, for example when reading an external service. If a reader needs to see the service response, give it a named output and declare its downstream consumers. Kedro derives order from those dependencies. Two producers claiming the same logical output, or a cycle, make the pipeline invalid. [Nodes](https://docs.kedro.org/en/1.8.0/build/nodes/) · [Pipeline API](https://docs.kedro.org/en/1.8.0/api/pipeline/kedro.pipeline.Pipeline/)

## How to design a Kedro project

Start with what needs to run together. Kedro’s [node grouping guide](https://docs.kedro.org/en/1.8.0/deploy/nodes_grouping/) compares pipelines, tags and namespaces. A workflow can use all three.

- **Compose related steps** as a [pipeline](#sharing-functions-and-composing-graphs) when they share dependencies. [Register it](#organising-public-pipelines) when callers need a named entry point. Internal pipelines can stay unregistered.
- **Select overlapping work** with tags. A node can have several tags. Inspecting a tag in Viz runs nothing. Running a tag selection executes each selected node in full. If callers need only part of its calculation, separate that work into another node. [How to slice a pipeline](https://docs.kedro.org/en/1.8.0/build/slice_a_pipeline/)
- **Show a hierarchy** that expands in Viz or reuse a graph with different names and parameters through [namespaces](#sharing-functions-and-composing-graphs). For a [partial run](deployment.md#choose-and-validate-task-boundaries), `--namespaces` selects a group and its descendants.
- **Show the processing stage of a dataset** with a [Viz layer](https://docs.kedro.org/projects/kedro-viz/en/stable/kedro-viz_visualisation/#visualise-layers) in its catalog metadata. Layers describe data and do not select nodes for execution.

Before [running a subset](execution.md), check that inputs from skipped steps can be loaded. When groups run in separate processes, persist the handoffs and [validate the actual task boundaries](deployment.md#choose-and-validate-task-boundaries). An in-memory connection that works in the full graph can fail across jobs.

## Naming a public step

Read the typed signature as a sentence. Given these inputs, what does the function do, and what can its caller assume about the result? For a collection or table, ask what one item or row represents. A pure function can use a precise verb such as `select`. A result type can carry the unit or state that gives the operation meaning. [Naming research and functional domain modeling](../../guides/naming-functions-and-types.md)

Copper Sushi's historical feature requests illustrate two questions a caller can answer from a signature. The date arguments stay the same in all three versions (abbreviated below).

| Signature | What the caller learns |
| --- | --- |
| `historical_issues(...) -> tuple[FeatureIssue, ...]` | “Issue” leaves it unclear whether a forecast has already been issued. |
| `historical_feature_requests(...) -> tuple[FeatureRequest, ...]` | The function constructs requests for historical feature inputs. |
| `historical_feature_requests(...) -> list[DeliveryDayFeatureRequest]` | The element type identifies one request per delivery day. The outer type also changed from tuple to list. |

At the second revision, the registered training step passes those requests to `requested_quarters`, which expands each day into quarter-hour intervals. That distinction between a request and the rows it produces matters at the point of use. [First rename](https://github.com/zoltanmaric/coppersushi/commit/f990fd684d8b33b68035ab36a5fce3062553eefb) · [Second rename](https://github.com/zoltanmaric/coppersushi/commit/37a431fb12f6cbc0e0874c0292e3d71a12836660) · [Training consumer](https://github.com/zoltanmaric/coppersushi/blob/37a431fb12f6cbc0e0874c0292e3d71a12836660/forecasts/pipelines/training/pipeline.py#L22-L32)

The three forecast products later shared one `prepare_delivery_intervals` namespace. Expanding it reveals a product-specific wrapper, its `delivery_day_feature_requests` output, and the shared `build_delivery_intervals` function. Training supplies a window. Inference supplies a delivery date and an optional issue time that changes the information cutoff. Both wrappers call the same request builder. The wrapper source shows that call, while the graph exposes the requests that a reader can inspect. Product-qualified dataset keys distinguish the values each product produced. [Shared graph and product wrappers](https://github.com/zoltanmaric/coppersushi/commit/4841ec76b4bf1e4456a94486b52d9eb6198e44ab)

A confusing name can expose a redundant step. An early evaluator called a compatibility check `pin_model_versions` and returned the bundle it received. The revised evaluator selects and validates the versions serving each delivery day once. Forecasting and scoring both read its `scheduled_model_versions` result. Backtest calls this evaluator after training, and a standalone entry point supplies saved versions and features. [Earlier handoff](https://github.com/zoltanmaric/coppersushi/blob/22ebce088771171b484528cff77345d8376ef40c/forecasts/pipelines/evaluate_model_versions/pipeline.py) · [Shared evaluation graph](https://github.com/zoltanmaric/coppersushi/blob/b9b1bfcffd2c877d9d3392797452907e7401c384/forecasts/pipelines/evaluate_model_versions/pipeline.py)

## Organising public pipelines

Keep the executable graph with the component that owns the workflow. An explicit registry lets you import the graph factory from that component. Kedro’s discovery scaffold gives each public workflow its own package under `src/<package>/pipelines/`. For example, `kedro pipeline create reporting` scaffolds `pipelines/reporting/` with the following files, plus a parameters file and test structure. One folder per pipeline is Kedro's recommended layout. [Kedro 1.8.0 modular pipelines](https://docs.kedro.org/en/1.8.0/build/modular_pipelines/)

| File in `pipelines/reporting/` | Responsibility |
| --- | --- |
| `nodes.py` | Define the workflow's node functions. |
| `pipeline.py` | Define `create_pipeline()`, which returns a `Pipeline` with the node and dataset wiring. |
| `__init__.py` | Export the factory with `from .pipeline import create_pipeline`. |

An explicit `register_pipelines()` maps public CLI names to graphs and chooses `__default__`. Build graphs before returning the mapping. For example, assign `sales_report_pipeline = create_sales_report_pipeline()` and return `{"reporting": sales_report_pipeline, "__default__": sales_report_pipeline}`. Readers can see which aliases share a graph. Keep a name used only as a registry key in that mapping. Readers can follow each public name to the factory that builds the graph. For a project where every workflow package is public, Kedro also provides `find_pipelines()`. Discovery imports the workflow package, calls the exposed factory, checks that it returns a `Pipeline`, and uses the folder name as the registry key. Discovery warns and skips invalid imports by default. Use `raise_errors=True` when a missing pipeline must fail the inventory check. [Registry](https://docs.kedro.org/en/1.8.0/build/pipeline_registry/)

`kedro registry list` shows the key and `kedro registry describe reporting` lists the registered nodes. Run it with `kedro run --pipelines reporting`. Plain `kedro run` selects `__default__`, whose composition is set by the registry. A workflow outside that composition requires explicit selection. Selective discovery saves imports when registration uses `find_pipelines()` and avoids eager module-level imports. [Execution](https://docs.kedro.org/en/1.8.0/build/run_a_pipeline/) · [CLI reference](https://docs.kedro.org/en/1.8.0/getting-started/commands_reference/#kedro-registry)

## Sharing functions and composing graphs

When two workflows need the same calculation with different inputs, import the function from the component that owns the calculation. For example, live issuance and historical evaluation can both call the model component’s prediction function while selecting their own inputs. Each workflow wires it into its own node. Give both node declarations distinct names and output datasets if they will run together.

When workflows need the same upstream graph, compose it as a `Pipeline`, for example `Pipeline([prepare, reporting])`. If `prepare` writes `clean_records` and `reporting` reads it, that name connects them. The composed run produces `clean_records` before reporting. Running the reporting pipeline alone requires that input to be loadable through the catalog. An internal subgraph can stay with its owner and be composed without a separate registry entry. [Pipeline objects](https://docs.kedro.org/en/1.8.0/build/pipeline_introduction/#how-to-merge-multiple-pipelines)

A factory dedicated to a single named stage can use the same name as its namespace. For example, `evaluate_forecasts()` builds the `evaluate_forecasts` stage, so a reader can search for the label shown in Viz. When several Python callers refer to the same public name, a constant defined by its owner gives them one definition to follow. This is a project naming convention. The public discovery factory stays `create_pipeline()`. When you expand two workflows, can you recognize the operation they share? Place the shared name inside the caller’s namespace. For example, `Pipeline(nodes, namespace="build_price_features", prefix_datasets_with_namespace=False)` groups the feature nodes in Viz while retaining their dataset names for connections, catalog entries and saved previews. The enclosing training or inference stage supplies the context.

To run the same graph twice, wrap it in a `Pipeline` with a different namespace for each instance. Use the built-in `inputs`, `outputs` and `parameters` mappings to connect each copy to its caller. Inputs can map only free inputs. Outputs can also expose an intermediate. Unmapped datasets and individual parameter names get the prefix by default. A node that reads the entire `parameters` dataset still receives the full mapping. Keep the default prefix when copies need distinct internal keys. Use `prefix_datasets_with_namespace=False` when grouping should preserve existing catalog keys. [Modular pipelines](https://docs.kedro.org/en/1.8.0/build/modular_pipelines/) · [Namespaces](https://docs.kedro.org/en/1.8.0/build/namespaces/) · [Release check](sources.md#capability-audit)

See the [batch trace](tracing.md#worked-batch-trace) for a runnable example of named inputs.
