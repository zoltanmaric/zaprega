# What survives a change of Dagster deployment?

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

Track four things separately. Definitions describe the graph. The instance records runs and events. Automation holds state such as cursors. Storage holds actual output values. A working graph at the destination proves only that the definitions loaded.

| Move | What to expect | What to check |
| --- | --- | --- |
| [OSS to Dagster+](https://dagster.io/docs/migration/oss-to-dagster-plus) | Deploy code to the new organization after setting up identity and the execution environment. Its metadata starts empty. | Choose a history start date or replay selected materialization metadata. Check automation before transferring schedule ownership. Retain the prior instance if its original records matter. |
| [Serverless to Hybrid](https://dagster.io/docs/migration/serverless-to-hybrid) in the same deployment | Dagster describes continuity of metadata and run history, with downtime during the agent change. | Verify agent health, per-location images and access to storage. Replace Serverless-specific build steps. A preserved event can still point to data the new worker cannot load. |
| [US to EU](https://dagster.io/docs/migration/dagster-plus-us-to-eu) | Separate organizations and control planes. No automatic transfer of runs or operational state. | Recreate users, teams, sign-in and provisioning, tokens, network rules, deployment endpoint, secrets, alerts and settings. Verify the Hybrid agent against the new organization. Reconcile sensor cursors, toggles and first ticks. The example secret export writes plaintext. Prefer restoring from the original secret store. |
| [Leaving Dagster+](https://dagster.io/docs/about/data-portability) | Dagster describes a switching request through the account manager. It lists customer data and configuration as potentially exportable in CSV, JSON or Parquet. It explicitly excludes raw platform event data. | Establish which records are available before relying on an export for replay. The estimate of 1–25 business days after a complete request is conditional. The recipient owns import. |

## Recover values or report an event

For an I/O manager change, compare the cost of recomputing with copying existing values. The [Hybrid transition guide](https://dagster.io/docs/migration/serverless-to-hybrid) describes `migrate_io_storage`. While the source manager still has access, identify the definitions and instance or use an op's context. Supply the destination manager. Use partition batches only if the managers handle ranges. Use a transform if in-memory types differ. Check the failure list and load a known partition from the destination before retiring the source.

To populate history, [reporting materializations](api-remote.md) can convey asset and partition evidence. Such an event does not recreate a worker, step timeline, retry lineage or stored object. Keep the original run ID and time as explicit metadata if needed. Verify which timestamps the recipient actually displays. Test automation on the receiving side before replaying a large set of events.

These are documented procedures and operational inferences. No hosted account, export or migration was tested.
