# What should run automatically?

A delivery service receives parcel scans throughout the day. A scan changes the prediction inputs. Confirmed arrivals supply labels for a later fit. Changing the code that turns scans into elapsed minutes changes the calculation itself. Use [Google Cloud’s levels](../../knowledge/google-cloud-mlops/levels.md) to identify the manual handoff that costs the team time.

## What happened to the parcel?

| Observation | Action | Check before the next handoff |
| --- | --- | --- |
| A new scan arrives | Score the parcel with the loaded release. | Does the [request](release.md) use the expected units and the latest eligible scan? |
| Yesterday’s arrivals are complete | Evaluate the alerts customers received. Start a fit if the new labels justify it. | Can the [candidate](release.md#what-did-validation-establish) improve the service without hurting rural routes? |
| Wait times jump sixtyfold | Investigate the producer before fitting. | Does the same scan yield the same [elapsed minutes](data.md) in training and serving? |
| The conversion was wrong | Fix the transform and rebuild affected features. | Which [runs used the bad values](../../knowledge/ml-metadata/lineage.md)? Which [previous outputs](../medallion/execution.md) remain reusable? |

## Which change needs a release?

Suppose a scanner switched to seconds on Monday. If the raw timestamps survived, recalculate the affected rows from those timestamps. If only derived waits survive and the unit change cannot be dated, the affected records still need investigation. Retraining on them would preserve the error.

Take a known 300-second wait through the [registered pipeline](../../knowledge/kedro/pipelines.md) and the request path. Both should supply five minutes to the model. If only the online conversion was wrong and the training data was clean, deploying the corrected reader may be enough. If training also consumed seconds, trace the affected fits and compare a rebuilt candidate with the last known good release.

[Google’s delivery stages](../../knowledge/google-cloud-mlops/delivery.md) distinguish shipping the correction from running the updated workflow. [Check recovery](recovery.md) on the customer path even when every build and training job passed.
