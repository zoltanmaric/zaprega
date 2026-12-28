# Investigate a run, limit concurrent work and monitor output

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Where did the run stop?

Open the run details and follow the step timeline. Use structured events
for step transitions, dependency loads, materialization metadata and
retry state. Use raw compute logs for stdout and stderr. To capture a
library's Python logger in structured events, add its name to
`python_logs.managed_python_loggers` in the instance configuration.
Capture the events you need, since each captured message occupies
event storage. For terminal-based local debugging,
`context.pdb.set_trace()` pauses execution at a breakpoint.
[Run details](https://dagster.io/docs/guides/operate/webserver#runs)
· [Python logging](https://dagster.io/docs/guides/log-debug/logging/python-logging)
· [Interactive debugger](https://dagster.io/docs/guides/log-debug/debugging/debugging-pdb)

Use a step `RetryPolicy` for transient execution failures. Configure
delays and backoff as appropriate. For a permanent input problem that
cannot improve on another attempt, use `Failure(allow_retries=False)`.
A step retry runs within the current run. Re-execution creates a related
run from an earlier selection and configuration. It can reuse stored
outputs when the chosen strategy supports it. Trace the parent run and
retained artifacts to confirm the intended inputs.
[Op retries](https://dagster.io/docs/guides/build/ops/op-retries)
· [Run details and re-execution](https://dagster.io/docs/guides/operate/webserver#runs)

## Which concurrency limit matches the constraint?

See [run and step placement](deploy-run-workers.md#which-limit-applies-to-a-busy-queue)
for the run queue, run tags and executor controls. Use `pool=...` on
assets or ops that share a resource across runs. For example, give the
steps that write to a single database a pool with one slot. By default
a pool counts executing ops. With run granularity, it limits in-progress
runs that contain those ops. Inspect the active slots and claim owners
when a run stays queued. A cancelled run can leave a claim in place
unless slot cleanup is configured.
[Concurrency pools](https://dagster.io/docs/guides/operate/managing-concurrency/concurrency-pools)
· [Diagnosing a blocked queue](https://dagster.io/docs/guides/operate/managing-concurrency/troubleshooting-concurrency)

## Did the data update and is it usable?

Inspect materialization success, data checks and freshness independently.
A recent successful run can still produce an invalid output. A freshness
policy can flag an asset whose materialization is overdue even when its
old output passed. Use a time-window policy for a maximum age and a cron
policy for a deadline window. In 1.13.35, the OSS daemon evaluates these policies by default.
The guide retains an older preview warning. The [upgrade notes](https://dagster.io/docs/migration/upgrading)
and [installed default](https://github.com/dagster-io/dagster/blob/1.13.35/python_modules/dagster/dagster/_core/instance/methods/settings_methods.py#L173-L175)
agree. Check that the daemon is running and that the instance has no
`freshness.enabled: false` override. The new policy became generally
available in 1.12 and supersedes the older checks for supported assets.
[Freshness policies](https://dagster.io/docs/guides/observe/asset-freshness-policies)
· [Freshness checks](https://dagster.io/docs/guides/test/data-freshness-testing)

Dagster+ can roll these signals into one health status and send
deployment-scoped alerts. An asset awaiting automatic retry can be
Warning until attempts run out. A status-change alert fires when health
changes. Use a materialization or check event policy when you need
alerts on individual failures. An alert sync applies one complete set
of code-backed policies, deleting code-backed policies omitted from
the file. App-managed policies coexist with them.
[Asset health](https://dagster.io/docs/guides/observe/asset-health-status)
· [Alert types](https://dagster.io/docs/guides/observe/alerts/alert-policy-types)
· [Alert sync](https://dagster.io/docs/guides/observe/alerts/code-backed-and-app-managed-alerts)

Use Dagster+ Insights for trends across an asset selection or deployment.
Read the metric definition for retry treatment. For example, asset
success rate excludes failed retries from its denominator while the
failure count includes retry attempts. Use a peak or point-in-time
aggregation for a queue-depth gauge and a total for usage accumulated
over a fixed period. External-cost integrations for Snowflake and
BigQuery have their own permissions, data delays and attribution setup.
[Insights metrics](https://dagster.io/docs/guides/observe/insights#supported-metrics)
· [Snowflake cost attribution](https://dagster.io/docs/guides/observe/insights/snowflake)
· [BigQuery cost attribution](https://dagster.io/docs/guides/observe/insights/google-bigquery)


## Which related features require Dagster+ early access?

Connections can catalog supported warehouse objects without a project
integration. They create their own asset keys. A code-defined asset can
depend on a Connection asset, but the Connection does not automatically
enrich a code-defined asset that refers to the same table. Webhook alerts
send event-dependent JSON to approved destinations. Dagster+ AI can read
run context and create Issues, and the preview chat guide documents
limits to its enforcement of deployment permissions.
[Connections](https://dagster.io/docs/guides/labs/connections)
· [Webhook alerts](https://dagster.io/docs/guides/labs/webhook-alerts)
· [Dagster+ AI limits](https://dagster.io/docs/guides/labs/dagster-ai/chat#limitations-during-early-access)
