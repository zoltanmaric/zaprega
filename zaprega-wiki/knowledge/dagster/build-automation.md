# Choose when work runs and explain why it ran

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Which trigger fits the work?

| Requirement | Start with | What to verify |
| --- | --- | --- |
| Run a named set of assets or ops together on a timetable | `ScheduleDefinition` on a job | The timezone, selection and next tick. UTC is the default. |
| Supply configuration from the scheduled time | `@schedule` with a `RunRequest` | Use `context.scheduled_execution_time` so a delayed tick still represents its scheduled time. |
| Process each completed time partition at its cadence | `build_schedule_from_partitioned_job` | The default targets the latest completed window. An `end_offset` changes the available window. |
| Update after any upstream asset updates | `AutomationCondition.eager()` | Missing inputs and in-progress runs can hold the request. |
| Wait for updates from all upstream assets in a shared time window | `AutomationCondition.on_cron(...)` | An asset can skip a window if one input arrives late. |
| Fill in a new missing partition once all required inputs are available | `AutomationCondition.on_missing()` | The condition considers partitions added after it was enabled. |
| React to an external event or choose configuration from a specific event payload | `@sensor` | Make the event identity and replay behavior explicit. |
| React to an asset event or a run outcome for a side effect | An asset sensor or a run status sensor | Filter the observed jobs so follow-up runs cannot trigger themselves. |

[Automation methods](https://dagster.io/docs/guides/automate)
· [Schedule configuration](https://dagster.io/docs/guides/automate/schedules/configuring-job-behavior)
· [Partitioned schedules](https://dagster.io/docs/guides/automate/schedules/constructing-schedules-for-partitioned-assets-and-jobs)
· [Automation conditions](https://dagster.io/docs/guides/automate/declarative-automation)
· [Run status sensors](https://dagster.io/docs/guides/automate/sensors/run-status-sensors)

## Which edge cases matter for asset conditions?

Start with a built-in condition and customize it when the graph's
semantics require a change. The manual uses the graph and partition
mappings for dependency-aware evaluation. By default, the built-in
conditions target the latest time partition. Use a historical backfill
for initial loads, or adjust the lookback explicitly. The condition sensor
can group eligible steps into one run when dependencies can run together.
Use a job and schedule for deliberate run boundaries. Job-level
`automation_condition` is a preview feature that evaluates any or all
of the job's roots and then requests the whole selection.
[Condition evaluation and grouping](https://dagster.io/docs/guides/automate/declarative-automation/automation-condition-reference)
· [Customizing eager](https://dagster.io/docs/guides/automate/declarative-automation/customizing-automation-conditions/customizing-eager-condition)
· [Automating jobs](https://dagster.io/docs/guides/automate/declarative-automation/automating-jobs)

Use a shared clock boundary when independent sources must update for
the same cycle. A rule that waits for every source to update since the last
downstream run can pair an old backfill with a current refresh. A cron
boundary prevents updates from a prior window from counting. It still
takes explicit partition mapping or event identity to match inputs that
arrived in the same window and represent different data periods. When a
downstream condition needs good upstream data, use an asset check and
`all_deps_blocking_checks_passed()` to gate on blocking checks. For an
external process, consider having a sensor report updates to an external
asset and leaving downstream triggering to the graph.
[Migrating from sensors](https://dagster.io/docs/guides/automate/declarative-automation/migrating-from-sensors)
· [Customizing on_cron](https://dagster.io/docs/guides/automate/declarative-automation/customizing-automation-conditions/customizing-on-cron-condition)

## What can I review before enabling automation?

Enable the automation condition sensor in the code location. Inspect
evaluation history on an asset to see which subconditions held or failed.
Label custom expressions with `with_label()` where it explains intent.
Preview targets before reactivating a sensor after a pause. The default
condition can request work that became eligible while it was off. The
reactivation guide gives a cron-bound lookback pattern for restricting
new work.
[Automation condition sensors](https://dagster.io/docs/guides/automate/declarative-automation/automation-condition-sensors)
· [Labels](https://dagster.io/docs/guides/automate/declarative-automation/customizing-automation-conditions/describing-conditions-with-labels)
· [Reactivation](https://dagster.io/docs/guides/automate/declarative-automation/customizing-automation-conditions/preventing-runs-on-reactivation)

For a schedule, preview a tick at a selected time and inspect the proposed
configuration and tags. For a sensor, preview with a chosen cursor. A
preview executes the evaluation function. Put external side effects
behind an explicitly launched run or use a fake resource in Python tests.
The preview's launch action commits the tick and starts proposed runs.
Use a cursor to limit how far back a sensor scans. Use a `run_key` to
deduplicate requests per sensor. Resetting the cursor leaves existing run
keys in effect.
[Testing schedules](https://dagster.io/docs/guides/automate/schedules/testing-schedules)
· [Testing sensors](https://dagster.io/docs/guides/automate/sensors/testing-sensors)
· [Sensor cursors and run keys](https://dagster.io/docs/guides/automate/sensors#preventing-duplicate-runs)

When scheduled work goes missing, inspect enablement, failed ticks, the
timezone, and code-location loading. In open source, inspect daemon
heartbeats and verify that it and the webserver read the same workspace.
[Schedule troubleshooting](https://dagster.io/docs/guides/automate/schedules/troubleshooting-schedules)
