# Lineage, retry, reproducibility and reuse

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
own evidence. [Google Cloud MLOps guidance](../../knowledge/google-cloud-mlops/records.md)

## Choose the operation explicitly

| Situation | What to establish before proceeding |
| --- | --- |
| A run stopped while publishing an output | Determine whether a complete result was committed. If it was, a retry can recognize the completed operation. If it was incomplete, rebuild from the same input and publish one complete result. |
| A reader questions a historical report | Find the report's input revisions, effective settings, and run and validation records. An independent rerun needs the original inputs and a stated comparison rule. |
| A new run requests the same preparation | Compare the inputs, transformation and acceptance rules that determine the output. Reuse an available result only when those match the new run's requirements. |
| A validation policy changes on identical input | Reassess the changed guarantee. The stored input can still be read, while the old decision remains evidence about the previous policy. |

A retry handles the effects of another attempt at the same operation. A
reproducibility check deliberately runs the operation again and compares
results. A reuse check decides whether an earlier result can satisfy a new
request. Record which operation happened so a later reader can interpret it.
