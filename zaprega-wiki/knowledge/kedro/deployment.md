# Deploying Kedro 1.8.0

The deployment guides describe patterns, not evidence that a particular deployment works. A separate process or batch job must have the right code and dependencies, configuration, parameters, storage access, and a way to identify the intended dataset version. A `MemoryDataset` in the producer's process is not an output another process can load. Persist every dataset crossing the task boundary to storage both tasks can reach. The orchestrator must schedule dependencies, pass run selection and configuration, track failures and retries, and make outputs available to consumers. [Distributed deployment](https://docs.kedro.org/en/1.8.0/deploy/distributed/), [Airflow](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/airflow/).

A single machine can run a container, an installed project package, or a checkout with the CLI. `kedro package` produces a wheel and a separate configuration archive. The default wheel omits `conf/` and `data/`. Provide data access on the destination and use `python -m <package_name> --conf-source <archive>` to select the packaged configuration. [Single machine](https://docs.kedro.org/en/1.8.0/deploy/single_machine/) · [Packaging](https://docs.kedro.org/en/1.8.0/deploy/package_a_project/)

**Check the configuration archive before sharing it.** The guide says the archive excludes everything inside `local/`. The 1.8.0 command passes the narrower `--exclude=local/*.yml` pattern to tar. In a check with three harmless files under `conf/local/`, the archive contained the `.yaml` and `.json` files. Keep secrets outside the configuration being packaged and inspect the archive with `tar -tzf <archive>` before publishing. [1.8.0 packaging command](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/framework/cli/project.py#L143-L154)

## Choose and validate task boundaries

For an existing file-based workflow, choose a handoff that another process can already repeat. For example, a batch job reads a manifest, calls a command-line tool and writes one result file per input. Kedro can describe those files and the Python step that reads them. If a reader must see inside the tool invocation, retain the tool version, arguments, input IDs, exit status and output identifiers alongside that job. The same handoff works between a training job that publishes a model and an inference job that reads it. This is a design option for an existing scheduler. The manual’s distributed recipe maps Kedro groups to platform tasks and passes parameters into those tasks. [Distributed deployment](https://docs.kedro.org/en/1.8.0/deploy/distributed/)

After [choosing how to group nodes](pipelines.md#how-to-design-a-kedro-project), check which dependencies cross scheduled tasks. Pipeline-level namespaces can change catalog and parameter names, with explicit mappings or `prefix_datasets_with_namespace=False` controlling exposure. `Pipeline.group_nodes_by("namespace")` groups by top-level namespace and makes each unnamespaced node its own group. Use group dependencies to schedule, not the list order. [Grouping guide](https://docs.kedro.org/en/1.8.0/deploy/nodes_grouping/), [release implementation](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/pipeline/pipeline.py#L567-L625).

The grouping guide says only one namespace can run at a time, but its own example passes multiple names. The 1.8.0 CLI splits `--namespaces` and pipeline selection matches each requested namespace and its descendants. It deduplicates overlapping selections and rejects unmatched names. Selection does not itself execute a dependency graph across separate jobs. [Grouping guide](https://docs.kedro.org/en/1.8.0/deploy/nodes_grouping/), [CLI](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/framework/cli/project.py#L223-L229), [selection implementation](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/pipeline/pipeline.py#L669-L710).

Use the deployment environment’s catalog and match the scheduler’s task boundaries. `validate_deployment_grouping(pipeline, catalog)` checks namespace groups by default. Pass `group_by=None` for one task per node or `groups=actual_groups` for a custom partition. Two nodes can safely share an in-memory intermediate inside one namespace task and lose it when scheduled separately. The check resolves catalog configuration and factory patterns without loading data or importing dataset classes. It reports issues but does not stop deployment. `raise_if_failed()` raises on errors, while warnings need separate attention. A passing result is not proof of storage access, valid credentials, data availability, or a successful run. [Grouping guide](https://docs.kedro.org/en/1.8.0/deploy/nodes_grouping/).

Custom subclasses can escape the first check. In a [two-node test](sources.md#distributed-execution-checks), resolving the custom dataset with `catalog[name]` exposed an in-memory boundary. Check the actual consumer in a fresh catalog before relying on a saved preview.

| Code | Severity | Meaning |
| --- | --- | --- |
| `invalid_grouping` | error | Missing, repeated, unknown or empty group membership, or duplicate group names. Other checks are skipped. |
| `group_cycle` | error | Groups depend on one another in a cycle. |
| `ephemeral_boundary` | error | A dataset needed across groups exists only in memory. |
| `local_boundary` | warning | Cross-group data uses local disk. The guide excludes Databricks `/dbfs/` and `/Volumes/` paths. |
| `single_node_groups` | info | A group contains one node. |

For the platform recipes, plugin names and release-specific caveats, see the [Kedro 1.8.0 deployment guide](https://docs.kedro.org/en/1.8.0/deploy/).

## Deployment plugins

[Kedro-Docker 0.7.0](../../literature/kedro-docker-release.md) can build an image for selected pipelines. Its generated Dockerfile installs from uv or requirements files. A project that uses another dependency lock needs a build that consumes that lock.

[Kedro AzureML Pipeline](../../literature/kedro-azureml-pipeline-package.md) defines named jobs that reuse the same pipeline selection and compute settings for manual and scheduled submissions. It translates Kedro nodes into Azure ML steps. Review the resulting task boundaries and the datasets those steps exchange.

## Who selects the runner?

In Kedro 1.8.0, `--env` selects session configuration. The CLI constructs
the runner separately from `--runner` and `--runner-params`. It defaults to
`SequentialRunner`. Naming an environment `aws` has no built-in scheduling
effect. The [CLI](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/framework/cli/project.py#L291-L320)
passes the runner to the session. The [session](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/framework/session/session.py#L398-L449)
passes the filtered pipeline, catalog, hooks, run ID and missing-output
option to the runner. A remote process still needs its own project and
effective configuration.

The [AWS Batch recipe](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/aws_batch/)
builds a custom runner to submit named groups from a driver. Batch can
[order jobs by prerequisites](https://docs.aws.amazon.com/batch/latest/userguide/job_dependencies.html),
[run arrays](https://docs.aws.amazon.com/batch/latest/userguide/array_jobs.html)
and [retry failed attempts](https://docs.aws.amazon.com/batch/latest/userguide/job_retries.html).
When a prerequisite fails permanently, dependent jobs fail too. Repeating
just the invalid part of a historical workflow after a code change requires
a record of inputs, completed outputs and dependencies. See
[Batch job search](https://docs.aws.amazon.com/batch/latest/userguide/searching-filtering-jobs.html)
for queue scope and the seven-day limit on searches for finished jobs.

## What do deployment integrations generate?

- [Kedro-Airflow](https://docs.kedro.org/en/stable/deploy/supported-platforms/airflow/)
  generates tasks per node, with grouping by memory or namespace. The
  [0.11.0 template](https://pypi.org/project/kedro-airflow/0.11.0/)
  calls a Kedro session inside each task. Sending that work to Batch
  requires a further choice of execution environment or operator.
  Airflow’s [BatchOperator](https://airflow.apache.org/docs/apache-airflow-providers-amazon/stable/_api/airflow/providers/amazon/aws/operators/batch/index.html)
  can wait for completion. [Backfills](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/backfill.html)
  create runs for past scheduled intervals.
- The [Kedro 1.8.0 Prefect example](https://docs.kedro.org/en/1.8.0/deploy/supported-platforms/prefect/)
  builds a Prefect 2 flow with a script. Check the [migration from
  Deployment.build_from_flow to flow.deploy](https://www.prefect.io/docs/v3/how-to-guides/migrate/upgrade-agents-to-workers)
  for Prefect 3. [Task mapping](https://www.prefect.io/docs/v3/concepts/task-runners)
  submits work concurrently. The [AWS Batch submission helper](https://reference.prefect.io/prefect_aws/batch/)
  returns a job ID. A caller that needs the result must also follow completion.
- The [distributed guide](https://docs.kedro.org/en/1.8.0/deploy/distributed/)
  describes converting dependencies and selecting node groups. The
  [source check](sources.md#distributed-execution-checks) found no dedicated
  Metaflow integration in Kedro 1.8.0. See the [Kedro and Metaflow integration study](../../investigations/kedro-metaflow-integration.md)
  for the tradeoff between explicit orchestration and generation.
