# Example: a delivery report

This hypothetical workflow prepares a weekly delivery report from event
exports. It shows how to choose layer guarantees and retention separately.

| Handoff | What changed | What the next reader can rely on | Retention decision |
| --- | --- | --- | --- |
| Original export and receipt | The received file acquired a stable reference. | An operator can retrieve the source exactly as received. | Retain the export and receipt for replay and audit. |
| Parsed records | The export became accessible as rows. | The importer can read the original fields. Validation will establish which rows are usable. | Keep parsing temporary if a retry can rebuild it from the export at acceptable cost. |
| Validated delivery events | The pipeline interprets identifiers and times, distinguishes repeats from distinct events, and records rejects under a declared rule. | Analysts can use detailed accepted events and trace rejected records. | Retain the decision record. Retain the detailed dataset when independent reports need a stable input. |
| Weekly on-time summary | A reporting rule groups eligible deliveries and defines which count as on time. | The dashboard can show a measure with an explicit numerator, denominator and reporting window. | Keep a published summary version when users need to retrieve the report they saw. |

## Follow one report through a change

A displayed rate of 92 out of 100 points to the exact report version and
the definition of on time. The report's run points to the accepted events,
their validation decision and the original export. A reader can rerun the
report and compare the numerator and denominator separately.

Suppose a correction changes the reporting window. Keep the old result
available under its original version. If the validated events cover the
new window and use the same event rules, a new report can reuse them. If a
supplier replaces the source export, record the new revision and reassess the
affected events before using them.

If the publish attempt stops after writing a temporary summary, a retry
uses the same report inputs and logical output identity. Readers see a
result only after publication completes. See [execution and recovery](execution.md).
