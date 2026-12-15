# Medallion architecture

Use medallion layers to describe what readers can rely on as data moves from
source evidence to a validated dataset and then to a product for a specific
use. Databricks describes bronze, silver and gold as a recommended pattern
for lakehouse tables. Start by naming the reader and the guarantee it needs.
Choose storage and execution boundaries after that. [Databricks guide](sources.md#databricks-medallion-guide)

## Read by task

- [Define each layer’s promise](layers.md) — Bronze preserves source history, silver validates detailed records and gold serves a specific use. Check separately what became accessible, what changed meaning and what passed validation.
- [Decide what to keep](persistence.md) — When does an audit, downstream reader or recovery cost justify saving an intermediate? Compare keeping the full dataset with retaining the decision and exact input references.
- [Trace, retry, reproduce or reuse](execution.md) — Identify the versions a run read, prevent duplicate publication after a failure, compare an independent rerun and decide whether a changed validation policy invalidates earlier work.
- [Follow a weekly delivery report](example.md) — Trace the 92 out of 100 on-time deliveries in this example. See how a corrected reporting window, a replacement export and an interrupted publication affect recovery.
- [Check the source evidence](sources.md) — Which guarantees come from Databricks? See why the CIDR Lakehouse paper leaves retention open and where Google Cloud’s metadata guidance stops short of a retry protocol.

## Related guides

- [Following a run in Kedro](../kedro/index.md) — Compare what a graph, execution history and dataset preview reveal. Find the record keys and input revisions needed to explain a single value.
- [Verifying an ML release](../../ml-releases.md) — Choose the artifacts a serving process needs, test a request in a fresh process and trace the result to the training run.
