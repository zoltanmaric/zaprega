# Find a Dagster library by the job it does

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

Start with the handoff. If a team wants a dashboard to show the last refresh,
it may need the run status, a table written to a warehouse, or a request
to rebuild the dashboard. Each requires a different integration.
These routes cover all 87 library families in the [library index](https://dagster.io/docs/integrations/libraries).
Package ownership and support vary. Some community pages give only an
installation command and a project link. Check [release status](releases.md)
and provider permissions before using a package. These are documentation findings.

## Read, write or validate data

- To discover existing jobs or syncs, see [Airbyte and Airlift](connect-airbyte-airflow.md)
  and [dlt, Sling, Fivetran, Census and Hightouch](connect-data-ingestion.md).
  For Singer pipelines, see [Meltano](https://dagster.io/docs/integrations/libraries/meltano). For direct source access, see
  [Salesforce](https://dagster.io/docs/integrations/libraries/salesforce), [SharePoint](https://dagster.io/docs/integrations/libraries/sharepoint) and [SFTP](https://dagster.io/docs/integrations/libraries/sftp).
- Choose [typed table storage](connect-tabular-storage.md) for BigQuery, DuckDB,
  MotherDuck, Snowflake, ClickHouse, Iceberg, Delta Lake or Elasticsearch.
  To issue queries from a resource, see [ADBC](https://dagster.io/docs/integrations/libraries/adbc), [MySQL](https://dagster.io/docs/integrations/libraries/mysql/dagster-mysql)
  and [Teradata](https://dagster.io/docs/integrations/libraries/teradata/teradata-reference). To load SQL Server with a bulk
  copy I/O manager, see [MSSQL BCP](https://dagster.io/docs/integrations/libraries/mssql-bulk-copy-tool).
  The [Postgres storage reference](https://dagster.io/docs/integrations/libraries/postgres/dagster-postgres) describes
  Dagster instance state. Storing run history there does not store asset values.
- For object storage, compare [AWS services](connect-aws-services.md),
  [Azure and GCP](connect-tabular-storage.md#keep-object-storage-roles-clear)
  and [obstore](https://dagster.io/docs/integrations/libraries/obstore). Use [lakeFS](https://dagster.io/docs/integrations/libraries/lakefs) when the question is which version
  of the data a run used.
- Compare [Pandas, Polars, Pandera and Soda](connect-tabular-storage.md#load-polars-lazily-and-choose-where-validation-occurs)
  with the [Great Expectations validation op](https://dagster.io/docs/integrations/libraries/great-expectations/dagster-ge).
  If a failed result should prevent publication, check [downstream behavior](verification.md).

## Start work or attach events to it

- For transformation and execution, see [dbt](connect-dbt.md), [Databricks](connect-databricks.md),
  [Docker, Kubernetes, Dask, Celery, Spark, PySpark, Prefect and Jupyter](connect-runtime-integrations.md).
  Check the [run launcher and executor](deploy-run-workers.md) separately.
- To send context and receive events, start with [Pipes](connect-external-compute.md).
  Check the actual worker language and protocol. See [Python](https://dagster.io/docs/integrations/libraries/pipes/dagster-pipes),
  [Java](https://dagster.io/docs/integrations/libraries/java), [Rust](https://dagster.io/docs/integrations/libraries/rust) and [TypeScript](https://dagster.io/docs/integrations/libraries/typescript).
- Other compute options include [Ray](https://dagster.io/docs/integrations/libraries/ray), [SLURM](https://dagster.io/docs/integrations/libraries/slurm), [Nomad](https://dagster.io/docs/integrations/libraries/hashicorp-nomad),
  [Modal](https://dagster.io/docs/integrations/libraries/modal) and [PERIAN](https://dagster.io/docs/integrations/libraries/perian). A successful submission may precede the
  remote result. Check completion, cancellation and how to identify a repeated
  request. The [SSH resource](https://dagster.io/docs/integrations/libraries/ssh/dagster-ssh) runs commands on a remote host.
  The [Vault integration](https://dagster.io/docs/integrations/libraries/hashicorp) retrieves secrets. The [GitHub Apps library](https://dagster.io/docs/integrations/libraries/github)
  is deprecated in this edition.

## Publish and observe the outcome

- For Tableau, Power BI, Looker, Sigma, Omni and OpenLineage, see
  [reporting and lineage](connect-lineage-and-reports.md).
  See also [Cube](https://dagster.io/docs/integrations/libraries/cube), [Evidence](https://dagster.io/docs/integrations/libraries/evidence) and [Hex](https://dagster.io/docs/integrations/libraries/hex).
  To send metadata to another catalog or ingest it there, compare
  [Atlan](https://dagster.io/docs/integrations/libraries/atlan), [DataHub](https://dagster.io/docs/integrations/libraries/datahub/dagster-datahub), [OpenMetadata](https://dagster.io/docs/integrations/libraries/open-metadata)
  and [Secoda](https://dagster.io/docs/integrations/libraries/secoda). Check the direction of transfer and the deployment
  each connector expects.
- For metrics see [Datadog](https://dagster.io/docs/integrations/libraries/datadog) and [Prometheus Pushgateway](https://dagster.io/docs/integrations/libraries/prometheus).
  For log forwarding see [Papertrail](https://dagster.io/docs/integrations/libraries/papertrail/dagster-papertrail).
  To notify a person, choose the event first. A failed attempt can recover
  before the run ends. Compare [hosted alerts](build-operate.md) with
  [PagerDuty](https://dagster.io/docs/integrations/libraries/pagerduty), [Slack](https://dagster.io/docs/integrations/libraries/slack), [Microsoft Teams](https://dagster.io/docs/integrations/libraries/msteams), [Twilio](https://dagster.io/docs/integrations/libraries/twilio),
  [DingTalk](https://dagster.io/docs/integrations/libraries/dingtalk) and [Apprise](https://dagster.io/docs/integrations/libraries/apprise).

## Track a model and its inputs

Use [Hugging Face Datasets](https://dagster.io/docs/integrations/libraries/hf-datasets) for dataset assets.
The [MLflow resource](https://dagster.io/docs/integrations/libraries/mlflow/dagster-mlflow) shares an experiment run across steps.
[Weights & Biases](https://dagster.io/docs/integrations/libraries/wandb) supports artifact storage. Keep the specific model
and dataset versions beside the measured results. A mutable alias alone
cannot identify the evaluated pair.

For calls to model providers, see [Anthropic](https://dagster.io/docs/integrations/libraries/anthropic), [Gemini](https://dagster.io/docs/integrations/libraries/gemini) and
[OpenAI](https://dagster.io/docs/integrations/libraries/openai). [Not Diamond](https://dagster.io/docs/integrations/libraries/notdiamond) helps select a provider.
For vector search, see [Chroma](https://dagster.io/docs/integrations/libraries/chroma), [Qdrant](https://dagster.io/docs/integrations/libraries/qdrant) and [Weaviate](https://dagster.io/docs/integrations/libraries/weaviate).
Record the collection and version used when new writes may change later results.
