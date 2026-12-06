# Medallion architecture

Use medallion layers to describe what readers can rely on as data moves from
source evidence to a validated dataset and then to a product for a specific
use. Databricks describes bronze, silver and gold as a recommended pattern
for lakehouse tables. Start by naming the reader and the guarantee it needs.
Choose storage and execution boundaries after that. [Databricks guide](sources.md#databricks-medallion-guide)

## Read by task

- [Define what each layer promises](layers.md).
- [Decide which intermediate artifacts to keep](persistence.md).
- [Trace a result, recover a failed run and decide when to reuse work](execution.md).
- [Follow a delivery report from source to publication](example.md).
- [Read the source digests and their limits](sources.md).

For implementation context, see [following a run in Kedro](../kedro/index.md)
and [verifying a published ML release](../../ml-releases.md).
