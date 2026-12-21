# Can we trust the inputs?

The delivery model predicts whether a parcel will arrive late. Its training rows need a final arrival time to establish the outcome. A live request cannot supply that outcome. Both paths need the promised time and the scans available when the decision is made.

## What can a scan tell us at prediction time?

Use [exploratory data analysis (EDA)](../../knowledge/google-cloud-mlops/levels.md#start-with-one-experiment) to understand what the fields mean, how values vary and which features the data can support. For example, plot the delay between scan and receipt by route in the training data. Suppose a depot records a scan at 08:55 but uploads it at 09:10. A historical join on scan time alone would give a 09:00 prediction information the service lacked.

- **Explore.** Profile unfamiliar columns with [marimo’s table tools](../../knowledge/marimo/tables.md). Use a [reactive chart selection](../../knowledge/marimo/widgets.md#how-do-i-link-plots-and-tables) to inspect the scans behind an unusual group. For feature availability, [move the cutoff](../../knowledge/marimo/exploration.md#replay-a-cutoff) and see which scan qualifies.
- **Prepare.** Keep both timestamps. In a [shared calculation called by the notebook and pipeline](../../knowledge/kedro/pipelines.md#sharing-functions-and-composing-graphs), keep only scans that occurred and were received by the decision time, select the most recent by scan time and compute minutes since it occurred. If none qualifies, leave the wait missing. Zero would mean a scan just happened.
- **Check the data.** Automatically flag any selected scan with either timestamp after the cutoff. Test that replaying the 09:00 decision excludes the 08:55 scan.
- **Evaluate predictions.** Compare models trained with and without the feature on the [same held-out deliveries](release.md#what-did-validation-establish). Count missed late arrivals by route at the same alert budget. Passing the cutoff check leaves the feature’s value an open question.

## Which differences matter?

| Question | Compare | What to do next |
| --- | --- | --- |
| Is the record usable? | Fields, ranges, keys and units against the contract for this stage | Allow the missing outcome at serving. Stop or isolate a missing promised time under the declared policy. |
| Is there training-serving skew? | Inputs used in training with those reaching serving for a comparable population | Replay the same parcel at the same cutoff through both feature paths. Check joins, time zones and missing-value handling. |
| Has the population drifted? | One time window with another on the same path | Inspect changes by route and day. Look for an upstream change before attributing the shift to customers. |
| Has predictive quality fallen? | Predictions with outcomes once the promised window closes | Compare on the same resolved cases and report how many outcomes are still missing. |

[TensorFlow Data Validation](../../knowledge/tensorflow-data-validation/schema.md) can derive a draft schema from observed data. Review it against the intended contract. A schema learned from a broken batch can accept the same error again. Use [an explicit validation dependency](../../knowledge/kedro/catalog.md#enforcing-a-contract) when failure must stop publication. Decide separately [what happens to rejected records](../../knowledge/kedro/partitions.md#will-a-rejected-file-be-retried).

## How can distributions match while features are wrong?

Two parcels have waited 5 and 45 minutes. A join swaps the two values. Both datasets still contain the same two numbers. Their means, histograms and missing counts agree. A comparison keyed by parcel and decision time finds two errors. Keep that test alongside [distribution checks](../../knowledge/tensorflow-data-validation/comparisons.md). Even a correct join can hide missing scans on one route. [Validate that group separately](../../knowledge/tensorflow-data-validation/statistics.md) if it has its own service commitment.

A feature store can help share definitions and supply values to batch and online readers. A shared definition alone cannot tell a historical reader which revision existed at 09:00. Start with a [versioned handoff](../medallion/persistence.md) and compare an [optional feature store](../../knowledge/google-cloud-mlops/records.md#one-feature-three-readers) when several consumers need to discover shared definitions or fetch values online with low latency. For a time-ordered fit, [check label availability and validation boundaries](../../knowledge/catboost/validation.md).
