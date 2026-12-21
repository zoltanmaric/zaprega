# What should run automatically?

## How much automation is useful?

Start with the handoff that slows the team down. [Google Cloud’s levels](../../knowledge/google-cloud-mlops/levels.md) distinguish three choices.

- When releases are rare and the problem is stable, a [manual fit and handoff](../../knowledge/google-cloud-mlops/levels.md#level-0) can be enough.
- When fresh labels repeatedly justify another fit with the same logic, [automate the training pipeline](../../knowledge/google-cloud-mlops/levels.md#level-1). [Validate inputs and candidates](../../knowledge/google-cloud-mlops/validation.md) before promotion.
- When the workflow itself changes frequently, [automate testing and delivery of the pipeline](../../knowledge/google-cloud-mlops/levels.md#level-2). Production approval can remain manual.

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
