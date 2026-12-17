# Which model answered?

At 10:55 the registry alias moves to model 8. At 11:00 one worker still has model 7 in memory. The alias history explains the intended rollout. To explain the alert, start with the request and the version that worker actually loaded. [MLflow registry and workspace](../../knowledge/mlflow/ml-serving.md)

## Follow the alert backwards

1. **Delivery.** Find the alert the customer received, its request ID and time. Record which prediction and threshold triggered it. A retry can deliver an earlier answer.
2. **Prediction.** Recover the request features and revisions, the reader’s configuration, the loaded release and its runtime. Follow the [record keys](../../knowledge/kedro/tracing.md) back through joins to the scans that contributed.
3. **Release.** Find the approval and the [exact checkpoint and evaluation data](../../knowledge/mlflow/ml-tracking.md) behind its score. One training run can produce several checkpoints.
4. **Fit.** Follow the output artifact to its producing execution. Read that execution’s input events, parameters, code and environment. Repeat for upstream preparation until the inputs resolve to the revisions used.

[ML Metadata](../../knowledge/ml-metadata/lineage.md) distinguishes the inputs and outputs of an execution from objects grouped in the same experiment. Two fits in one experiment can read different snapshots. If all you have is experiment membership, the training snapshot for model 7 remains unknown.

## What can still be recovered?

If the scans expire but their identifiers survive, the run record may explain which files were used. A rerun needs recoverable contents. Even when the files survive, reusing an old result needs a separate check that the transformation and acceptance rules still match. Compare [lineage, replay and reuse](../medallion/execution.md) and a [rerun that retained an obsolete result](../../knowledge/kedro/execution.md#can-an-existing-result-be-stale).
