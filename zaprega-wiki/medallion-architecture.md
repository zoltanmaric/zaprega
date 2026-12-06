# Medallion layers and durable intermediates

Medallion architecture organizes data by what each consumer can rely on.
Define that promise at the handoff. A change in storage layout can make data
easier to read while leaving its meaning and quality unchanged. A validation
result can add a quality guarantee while leaving the underlying data unchanged.

## Layer promises

| Layer | Consumer promise |
| --- | --- |
| Bronze | Operators can recover what the source delivered and replay processing from it. The data retains source fidelity and history. Source content can still be incomplete or invalid. |
| Silver | Downstream readers can use detailed data that meets declared validation and normalization rules. They can tell how the pipeline handles missing, invalid or duplicate records. |
| Gold | A named consumer can use data shaped for its task, with defined measures, relationships or other domain rules. Common examples include reporting summaries and inputs prepared for an application or model. Fitness is specific to the intended use. |

Databricks describes these responsibilities for lakehouse tables and calls the
pattern optional. The table above expresses them as consumer promises so a team
can decide which handoffs it needs. Each published guarantee depends on the
checks and storage behavior that enforce it. [Databricks guide](sources/databricks-medallion-guide.md)

## When an intermediate earns its cost

A durable intermediate survives the run that produced it. Persist it when a
named reader needs a stable handoff, an audit needs the exact result, or
rebuilding it would make recovery or repeated processing too slow or expensive.
A small decision record with exact input references can preserve evidence
when the payload is available through an existing versioned artifact.

Estimate the likely cost of recomputing, including access to the original
source, along with the cost of storing, securing, versioning and cleaning up
a new artifact. Also account for the work of keeping readers on a compatible
version. Cheap and reliable one-run work can stay temporary. For example, an
overnight import can retain a small reject report and rebuild a temporary parse
from the source on retry. If several independent jobs need the parsed records,
a stable versioned handoff can justify retaining them.

This decision rule is a Zaprega synthesis. The CIDR paper identifies storage,
synchronization, reliability and freshness costs in the specific case of a lake
copied into a separate warehouse. It proposes sharing access to open-format
data with managed table versions. It also retains the need to curate data.
[CIDR Lakehouse paper](sources/cidr-lakehouse-2021.md)

## Lineage, retry, reproducibility and reuse

- **Lineage** explains what actually ran and which artifacts it read and
  produced. Record actual input and output versions, effective settings, code
  and runtime versions, and the relevant validation decisions. A pointer
  should resolve to the version the run used.
- **Safe retry** means another attempt can finish after failure without
  publishing partial or duplicate effects. A recorded completion and its
  accessible output can provide a restart point. A writer can stage a result
  and expose it only after completion, with a stable identity for the same
  logical operation. Test an interruption at the publication boundary when
  readers depend on that guarantee.
- **Reproducibility** means an independent rerun can recreate a result under a
  stated comparison rule. Keep or recover the inputs, settings and environment
  needed to rerun it. Test the comparison that matters, such as exact equality
  or a stated numerical tolerance.
- **Optional reuse** skips work when an existing output meets the new run's
  requirements. Check that the completed artifact is still available and that
  its input versions, relevant code and settings, and acceptance rules are
  compatible. Reuse depends on a matching rule and invalidation policy. A
  pipeline can keep lineage and support replay with reuse disabled.

Google Cloud describes metadata that helps teams trace and compare runs,
reproduce results and resume after failure. The bullets apply that guidance
as separate design obligations. A metadata pointer helps find an output.
Safe publication, output availability and compatibility checks require their
own evidence. [Google Cloud MLOps guidance](sources/google-cloud-mlops-metadata.md)

See also [following a run in Kedro](knowledge/kedro/index.md) and
[verifying a published ML release](ml-releases.md).
