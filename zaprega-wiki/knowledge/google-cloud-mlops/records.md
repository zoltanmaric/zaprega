# What evidence survives a training run?

A feature store answers “what values can I use for this customer?” Execution metadata answers “how did this run produce that model?” A model registry answers “which candidate do I want to deploy?” Google's [level 2 architecture](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#mlops_level_2_cicd_pipeline_automation) gives these responsibilities different places.

## One feature, three readers

The shop defines a customer's return rate over the previous 30 days. A [feature store](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#feature_store) can help teams discover that definition and reuse it.

- An experiment needs a historical extract for many orders.
- A recurring fit reads a batch of values for the training population.
- An online request needs the relevant values for one customer quickly. Fetching related features together avoids a separate network call for each value.

Suppose the customer had one return in ten eligible orders at checkout. A second order from the same ten was returned later. Reading the latest value during replay could supply 2/10 instead of 1/10. Sharing the definition resolves only part of the problem. In this example a replay needs the original values or enough timestamped history to reconstruct them. Google describes the store as optional. Its presence alone proves no historical retention policy.

On Google Cloud, [offline serving](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-historical-features) is a Preview capability for looking up historical values in a registered BigQuery source by entity and timestamp. Keep historical rows and check that their timestamps reflect when the values became available to the decision. [Source scope](sources.md#targeted-product-reference-checks)

## Reconstruct a failed run

The article's [metadata section](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#metadata_management) gives the operator a way to narrow a failure. Consider a fit that stopped after preparation.

| Question | Execution evidence |
| --- | --- |
| What ran and who started it? | Pipeline and component versions, executor, supplied parameters |
| Where did it stop? | Step start and end times, durations and which outputs completed |
| What can I inspect? | References to prepared rows, statistics, anomalies and the learned category vocabulary |
| Which comparison was made? | Training and test metrics, a reference to the previous model and the evaluation inputs |

If the fit exhausted memory, an intact prepared dataset can save another extraction. If a developer corrected the return-window calculation, those same saved rows contain the old values. Rebuild them before fitting. The second decision depends on knowing what the preparation step means.

The previous model reference also lets the operator rescore the incumbent on the candidate's test set. Comparing last month's recorded score with this month's score would confound model changes with changes in the orders. A pointer helps only while the artifact remains readable.

For the additional conditions on retrying a write after a timeout, see [Medallion recovery](../../guides/medallion/execution.md).
