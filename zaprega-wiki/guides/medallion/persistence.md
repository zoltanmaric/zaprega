# When an intermediate earns its cost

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
[CIDR Lakehouse paper](../../literature/cidr-2021-lakehouse-paper.md)

## Choose what survives the run

| Need | What to keep | What to verify |
| --- | --- | --- |
| Replay from a source that can change or disappear | The received input and enough source metadata to identify it | A fresh run can retrieve the exact input revision. |
| Explain a validation decision | The decision, check version and exact artifact references | The reader can trace which input passed or failed and why. |
| Share expensive preparation across independent jobs | A versioned output with a documented reader contract | A separate job can load a compatible version without relying on the original run's local files. |
| Save time within one run | Temporary files or an expendable cache | Losing them leaves a practical way to repeat the work. |

If a metadata record points to data scheduled for deletion, verify that the
record still answers the question it was kept to answer. A verdict may explain
why a run stopped after its inputs expire. An exact replay needs those inputs
to remain available or recoverable. Choose retention around that distinction.
