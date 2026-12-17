# Consumer promises at each layer

| Layer | Consumer promise |
| --- | --- |
| Bronze | Operators can recover what the source delivered and replay processing from it. The data retains source fidelity and history. Source content can still be incomplete or invalid. |
| Silver | Downstream readers can use detailed data that meets declared validation and normalization rules. They can tell how the pipeline handles missing, invalid or duplicate records. |
| Gold | A named consumer can use data shaped for its task, with defined measures, relationships or other domain rules. Common examples include reporting summaries and inputs prepared for an application or model. Fitness is specific to the intended use. |

Databricks describes these responsibilities for lakehouse tables and calls the
pattern optional. The table above expresses them as consumer promises so a team
can decide which handoffs it needs. Each published guarantee depends on the
checks and storage behavior that enforce it. [Databricks guide](../../literature/databricks-medallion-guide.md)

## Accessibility, meaning and quality

These properties can change independently. Opening an archive makes its
members accessible. Reconciling an event identifier across feeds changes
what a record refers to. Reporting that the data passed a named set of checks
adds evidence about its quality, even when the data itself stays unchanged.

Write the contract from the reader's perspective. A source auditor needs the
original input and its source reference. An analyst needs the detail that
survived specific validation rules, including a way to account for rejected
records. A dashboard reader needs to know what a measure represents and which
records count toward it. A published summary can satisfy that last need while
the analyst continues to use the detailed dataset.

See [which handoffs to retain](persistence.md) and [the delivery report example](example.md).
