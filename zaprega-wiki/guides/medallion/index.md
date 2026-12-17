# Medallion architecture

Medallion architecture is a way to organize data into layers as it moves from source records to a finished product. Teams use the layers to tell readers what checks the data has passed and which version to use. In the [Databricks pattern](../../literature/databricks-medallion-guide.md), bronze preserves source data, silver holds validated records and gold serves a specific use such as a weekly report.

## Read by task

- [Define each layer’s promise](layers.md) — Bronze preserves source history, silver validates detailed records and gold serves a specific use. Check separately what became accessible, what changed meaning and what passed validation.
- [Decide what to keep](persistence.md) — When does an audit, downstream reader or recovery cost justify saving an intermediate? Compare keeping the full dataset with retaining the decision and exact input references.
- [Trace, retry, reproduce or reuse](execution.md) — Identify the versions a run read, prevent duplicate publication after a failure, compare an independent rerun and decide whether a changed validation policy invalidates earlier work.
- [Follow a weekly delivery report](example.md) — Trace the 92 out of 100 on-time deliveries in this example. See how a corrected reporting window, a replacement export and an interrupted publication affect recovery.
- [Check the source evidence](sources.md) — Which guarantees come from Databricks? See why the CIDR Lakehouse paper leaves retention open and where Google Cloud’s metadata guidance stops short of a retry protocol.

## Related guides

- [Following a run in Kedro](../../knowledge/kedro/index.md) — Compare what a graph, execution history and dataset preview reveal. Find the record keys and input revisions needed to explain a single value.
- [Verifying an ML release](../mlops/release.md) — Choose the artifacts a serving process needs, test a request in a fresh process and trace the result to the training run.
