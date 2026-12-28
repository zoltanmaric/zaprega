# Metaflow

Metaflow is a Python framework for defining workflows, running tasks on
local or remote machines and retrieving versioned results. A **flow** defines
steps and transitions. A **run** executes the flow. A **task** executes one
step for one set of inputs. An **artifact** is a value saved by a task.
[Framework overview](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/introduction/what-is-metaflow.md) · [Execution model](internals.md)

[From a logical plan to a physical execution plan](../../investigations/kedro-metaflow-integration.md) — Which operations can share a worker? Compare explicit flows and generated steps, local execution and AWS Batch. See the limits of the Kedro integration trial.

## Choose how the work runs

- [Choose infrastructure](infrastructure.md) when a laptop runs out of memory, a colleague cannot find a result, or the workflow has to finish after the launcher disconnects. Find local tutorials and the Kubernetes dev stack.
- [Design and launch a flow](development.md) to split independent work, join conflicting outputs, branch on a result, or repeat one step with recorded inputs. Capture the run ID from a script or notebook.
- [Choose inputs and configuration](configuration.md) when a caller supplies a manifest, a setting changes worker resources, or a team needs shared decorators. Decide what can change on each run and what requires redeployment.
- [Size and place tasks](scaling.md) when a queue stalls or work takes too long. Distinguish split limits from concurrency, select Batch or Kubernetes, size Fargate disk and decide when workers must communicate.
- [Recreate the environment](environments.md) when an import or executable works only locally. Check the code package, image, uv lock, PyPI or Conda dependencies and how workers receive secrets.

## Move data and recover results

- [Choose artifacts or S3](data.md) to hand off a Python object, read selected partitions in parallel, budget temporary disk or write files for another system. Check what happens when two writers share a key.
- [Recover failed work](reliability.md) when a worker disappears, a task stalls or one input is invalid. Choose retries, exception handling, timeouts, exit hooks or checkpoints within a long task. For a code fix, [choose a restart point](development.md#select-a-full-run-resume-or-spin).
- [Trace a result](results.md) from an external experiment to one task attempt. Check missing runs, namespaces, tags and logs. Choose a notebook, saved card or live progress report. For experiment comparisons see [MLflow](../mlflow/index.md).

## Operate unattended workflows

- [Deploy and schedule](production.md) with Step Functions, Argo Workflows, Airflow or Kubeflow. Check external scheduler inputs, track the image and code version, isolate branches and distinguish triggering from completion.
- [Wait for data or upstream runs](events.md) when a clock schedule can race the producer. Map event payloads, combine dependencies and retrieve the actual triggering run across project branches.
- [Inspect the internals](internals.md) to locate a graph, storage or client failure and test it across interfaces. [Maintain an R flow](r.md) using the older binding and its own client syntax.

[Manual edition, coverage and checks](sources.md)
