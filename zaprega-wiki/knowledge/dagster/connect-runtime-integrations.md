# Choose a worker and integrate notebooks

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Choose a run launcher, an executor or an external workload

A run launcher starts a Dagster run. An executor places the steps of that run. Use [Pipes](connect-external-compute.md) inside a step when the task itself is a separate command or job. For example, start a Dagster run in its normal execution environment, then launch one container for a dependency-heavy task with `PipesDockerClient`. The client injects context through the environment and reads Pipes messages from the container log stream. Kubernetes supports the same pattern with `PipesK8sClient`. When a pod has several containers, the library reference describes the first container as the Pipes participant. [Docker API](https://dagster.io/docs/integrations/libraries/docker/dagster-docker) · [Kubernetes API](https://dagster.io/docs/integrations/libraries/k8s/dagster-k8s)

| When to choose | Integration |
| --- | --- |
| Place each full run in a container or job | `DockerRunLauncher` starts a Docker container per run. `K8sRunLauncher` starts a Kubernetes Job per run. |
| Place steps in separate containers or jobs | `docker_executor` or `k8s_job_executor`. A Kubernetes executor's `max_concurrent` is per run. Job tags configure the run, and op tags configure the step. |
| Use an existing Celery queue and worker setup | `celery_executor`. Workers and the run must agree on broker and result backend. Passing a custom task app can delegate worker computation, as in the Celery Docker and Kubernetes libraries. |
| Queue Kubernetes steps through Celery | `CeleryK8sRunLauncher` starts a run worker that submits steps to Celery queues. `celery_k8s_job_executor` delegates each step to a Kubernetes Job. |
| Run steps on a Dask cluster | `dask_executor`. If no executor-specific configuration is supplied, the docs say it creates a local Dask cluster. For remote execution, select the existing cluster or supported cluster type. |

See the full API for configuration and lifecycle status. The Docker executor is beta in the reference, and `execute_k8s_job` is superseded by `PipesK8sClient` for newly integrated tasks. [Docker](https://dagster.io/docs/integrations/libraries/docker/dagster-docker) · [Kubernetes](https://dagster.io/docs/integrations/libraries/k8s/dagster-k8s) · [Celery](https://dagster.io/docs/integrations/libraries/celery/dagster-celery) · [Celery Docker](https://dagster.io/docs/integrations/libraries/celery/dagster-celery-docker) · [Celery Kubernetes](https://dagster.io/docs/integrations/libraries/celery/dagster-celery-k8s) · [Dask](https://dagster.io/docs/integrations/libraries/dask/dagster-dask)

## Make an executed notebook reviewable

Use `define_dagstermill_asset` if the durable result is an executed notebook. Configure `ConfigurableLocalOutputNotebookIOManager` under `output_notebook_io_manager` in the tutorial's local setup. The documented UI can show the source notebook before materialization and the executed notebook after it. Use `ins` and an `AssetIn` per input to map a stored data asset to its notebook variable. Papermill injects parameters after the cell tagged `parameters`. Use `get_context()` when developing the notebook independently. The executed notebook gets a runtime context. [Dagstermill tutorial](https://dagster.io/docs/integrations/libraries/jupyter/using-notebooks-with-dagster) · [Dagstermill API](https://dagster.io/docs/integrations/libraries/jupyter/dagstermill)

For example, materialize a table from a data asset, then run one or more notebook assets from that stored input. Use `Definitions.load_asset_value` for interactive exploration of the stored data. If a notebook must yield a typed value into an op graph, use `define_dagstermill_op` with `outs` and `yield_result`. For troubleshooting, the API can save the executed notebook even if it fails when `save_notebook_on_failure` is enabled. [Dagstermill tutorial](https://dagster.io/docs/integrations/libraries/jupyter/using-notebooks-with-dagster) · [Notebook result reference](https://dagster.io/docs/integrations/libraries/jupyter/reference#results-and-custom-materializations)

## Keep an existing Prefect deployment

The preview `dagster-prefect` integration recommends `PipesPrefectDeploymentClient` when you can use a deployment. It starts a run by deployment name, waits for completion and returns a materialization with a Prefect run link on success. A flow can open a Pipes session to report metadata or checks through the Prefect logs. With the optional reporting omitted, the materialization covers completion of the whole flow. Pass a partition key using `partition_parameter` or a time interval using `partition_window_parameters`. Use the background task client only when a running task worker serves the task. Background tasks keep running when the Dagster run is terminated. For flow deployments cancellation is forwarded by default. [Prefect integration](https://dagster.io/docs/integrations/libraries/prefect)

The guide requires `dagster-pipes` 1.13.25 or later for reporting through the Prefect logs, with INFO logs sent to the Prefect API. Use shared blob storage for high-volume messages. The guide also documents incompatible SQLAlchemy requirements between Prefect 3 and Airflow 2.x. Use separate environments where both integrations are required. [Prefect transport, limits and installation](https://dagster.io/docs/integrations/libraries/prefect)

## Load an existing Spark Declarative Pipeline

The preview `SparkDeclarativePipelineComponent` keys its asset definitions from a cached `spark-pipelines dry-run` and executes through the Spark CLI. Temporary views are hidden by default. Choose refresh or full refresh through the component's run options. When a Python asset just needs direct access to an existing Spark session, use the PySpark resource or the documented [Spark Connect patterns](connect-external-compute.md). [Spark integration](https://dagster.io/docs/integrations/libraries/spark) · [PySpark API](https://dagster.io/docs/integrations/libraries/pyspark/dagster-pyspark)
