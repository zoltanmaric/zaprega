# What each source establishes

- [Databricks](../../literature/databricks-medallion-guide.md) describes the work of each layer. The [layer contract](layers.md) makes that work observable even when a team uses different storage.
- [The CIDR Lakehouse paper](../../literature/cidr-2021-lakehouse-paper.md) explains the cost of copying data between systems. For a particular intermediate, weigh the [cost of recomputation and the need for history](persistence.md).
- [Google Cloud](../../knowledge/google-cloud-mlops/records.md) explains which artifacts can help resume a run. [Safe reuse and publication](execution.md) also depend on what changed and which writes already took effect.
