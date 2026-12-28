# Connect assets across tools

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

Source scope: Dagster 1.13.35 stable documentation and its example code.
The examples provide design patterns. Their snippets have independent
prerequisites, and some use simulated data.

## Which tool should own the compute?

Keep established transformation or ingestion code in its tool. Prefer a
maintained Dagster integration that discovers its data products. If there
is no connector, wrap the external client in a resource and describe the
named products as assets. One external invocation may still produce
several assets. The IBM DataStage example runs one replication job, uses a
translator to generate one asset spec per table and emits materialization
and check results per table from a single multi-asset step. Its demo mode
simulates results without the external CLI.
[DataStage example](https://dagster.io/docs/examples/full-pipelines/datastage/defining-assets)

| Work | Starting point | Boundary to inspect |
| --- | --- | --- |
| Replicate database tables or files | `SlingReplicationCollectionComponent` | Each stream generates an asset. Choose full refresh or an incremental update key per stream. |
| Load data from an API | `DltLoadCollectionComponent` | Each dlt resource generates an asset. Choose the write behavior and primary key in the dlt resource. |
| Run a SQL file with explicit lineage | `TemplatedSqlComponent` | Declare the output key, input `deps` and connection. The DuckDB example supplies its own SQL client. |
| Expose dbt transformations and tests | `DbtProjectComponent` | Translate the dbt source keys to match the ingestion assets. Check that the component sees the intended manifest and registers the expected checks. |
| Show a dashboard in lineage | Evidence component or an integration such as Power BI | The Evidence example models one deployment asset. The Power BI example maps semantic models to upstream table keys with a translator. |

[Sling example](https://dagster.io/docs/examples/full-pipelines/elt-pipeline/sling-ingest)
· [dlt example](https://dagster.io/docs/examples/full-pipelines/elt-pipeline/dlt-ingest)
· [Templated SQL example](https://dagster.io/docs/examples/full-pipelines/elt-pipeline/transform)
· [dbt example](https://dagster.io/docs/examples/full-pipelines/dbt/dbt-assets)
· [dbt checks](https://dagster.io/docs/examples/full-pipelines/dbt/dbt-tests)
· [Evidence example](https://dagster.io/docs/examples/full-pipelines/etl-pipeline/visualize-data)
· [Power BI example](https://dagster.io/docs/examples/full-pipelines/bluesky/dashboard)

## How do I check that lineage crosses the boundary?

Match the asset key generated for a dbt source to the existing Dagster asset
that writes the same table. Check upstream edges after loading the
definitions. Reference the generated asset key from Python outputs further
downstream. The connection configuration must refer to the same physical
data as the asset keys. A matching name alone cannot establish that the
tools read the same storage. For incremental models, pass the active
partition window into dbt variables and use those variables in the
incremental SQL. Test the window endpoints. The taxi example separates
monthly ingestion from daily transforms and uses the graph to track
both granularities.
[dbt assets](https://dagster.io/docs/examples/full-pipelines/dbt/dbt-assets)
· [Incremental dbt assets](https://dagster.io/docs/examples/full-pipelines/dbt/dbt-assets-incremental)
· [Managing a dbt project](https://dagster.io/docs/examples/full-pipelines/dbt/managing-the-project)

## What do I control when fetching from an external API?

Handle page retries and backoff in the client or resource. Limit concurrent
calls across work units in Dagster with a concurrency pool. Use an external
cache for state that must survive a process restart or be available to
multiple workers. The Bluesky example discovers profile IDs in one asset,
adds them to a named dynamic partition set and fetches each profile through
a separate partition. Static and dynamic partitions express scope.
The pool controls load and the retry logic handles individual failures.
[Bluesky ingestion](https://dagster.io/docs/examples/full-pipelines/bluesky/ingestion)
· [Rate limiting example](https://dagster.io/docs/examples/full-pipelines/bluesky/rate-limiting)
· [Resource caching choices](https://dagster.io/docs/examples/best-practices/resource-caching)

## When should I trigger work that reads a foreign refresh?

An external asset can receive observations from a sensor without being
materialized by Dagster. Use a virtual asset, a preview feature, for a non-executable
transformation whose upstream lineage matters. A synchronous view can
use `resolve_through_virtual()` so a downstream condition notices a
change in the view's source. An asynchronously refreshed table needs a
completion signal from the external system. In the Snowflake example,
a sensor records each table's latest completed refresh and requests a run
when either advances after both tables have finished an initial refresh.
The cursor tracks the previous pair of timestamps. The run key deduplicates
the pair. Each table may still reflect a different source snapshot.
[Virtual assets example](https://dagster.io/docs/examples/full-pipelines/snowflake-dynamic-tables/virtual-assets)
· [Refresh trigger example](https://dagster.io/docs/examples/full-pipelines/snowflake-dynamic-tables/automation)

## Which examples show how to organize model workflows?

- The [digit classifier](https://dagster.io/docs/examples/full-pipelines/ml)
  uses assets for data preparation, training, evaluation and deployment.
  Use an evaluation artifact and identify the specific model it evaluated.
- The [fine-tuning workflow](https://dagster.io/docs/examples/full-pipelines/llm-fine-tuning)
  makes input files, validates them, uploads them, submits a remote job and
  checks the returned model. Record the external job and result IDs.
- The [DSPy workflow](https://dagster.io/docs/examples/full-pipelines/dspy)
  shows versionable configuration for a pipeline that trains and evaluates
  a baseline and an optimized model.
- The [RAG example](https://dagster.io/docs/examples/full-pipelines/rag/embeddings)
  partitions ingestion and embeddings independently of ad hoc query
  settings. Use partition-aware artifact paths and stable vector identifiers
  if older batches must remain readable or overwritable.
