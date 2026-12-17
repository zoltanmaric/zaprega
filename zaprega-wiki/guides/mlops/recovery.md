# What if the release goes wrong?

Start with a small share of eligible traffic and retain a way to restore the previous release. Record which requests went to each version. The checks below apply [Google Cloud’s guidance on staged delivery and monitoring](../../knowledge/google-cloud-mlops/delivery.md) to the delivery example.

## What can we tell before the labels arrive?

At 11:00 model 8 returns fewer alerts than model 7. Count requests, missing predictions, errors and latency by version. Compare the incoming routes and [feature values](data.md). An overloaded worker can lose requests from the longest routes. A lower alert rate alone cannot distinguish that failure from a better model.

If both versions can score the same requests, compare their outputs without sending duplicate alerts. To estimate what alerts change for customers, use a controlled rollout that records which action each customer received. Once arrivals are known, measure errors on comparable cases and check important groups separately. Report unresolved outcomes alongside the scores.

## Did rollback restore service?

Suppose version 8 reads elapsed seconds and version 7 expects minutes. Moving an alias back to 7 while leaving the new transform in place can produce plausible but wrong numbers.

1. Restore the compatible model, feature transformation, lookup versions and serving configuration. Check [what each worker loaded](lineage.md).
2. Send a [known request](release.md#what-did-validation-establish) through the customer interface. Confirm that the expected action is visible within the deadline. Check both new and cached responses.
3. Identify the affected requests and versions. Reconcile already delivered alerts before replaying work. A restored worker cannot retract a previous delivery. See [safe retry and publication](../medallion/execution.md).

Record which step recovered, when and for whom. A successful local load leaves the customer path untested.
