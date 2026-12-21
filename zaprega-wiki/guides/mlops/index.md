# Machine learning operations (MLOps)

MLOps helps teams put a model into use and keep its predictions reliable as data, software and user needs change. A team can ship a new pipeline, fit a model or issue a prediction. Each action can succeed while the next one fails.

Suppose a delivery service predicts late arrivals. At 09:00 workers load model 7. At 10:00 training produces model 8. At 11:00 a customer receives an alert. The training log alone cannot tell you which model made that call.

- [What should run automatically?](automation.md) Separate a code release, retraining and a prediction. Choose when to keep a manual handoff, automate repeated fits or automate delivery of a changed pipeline.
- [Can we trust the inputs?](data.md) Use exploratory data analysis (EDA) to choose a feature and a cutoff check. Compare training with serving and catch a feature swap that leaves the distribution unchanged.
- [Which model answered?](lineage.md) Trace the alert through the worker, loaded model and training run to the records it used. Check what remains knowable when an alias moves or an input expires.
- [Should we release the candidate?](release.md) Decide what to package, compare the candidate with the incumbent on the same cases and distinguish server compatibility from numerical agreement and predictive quality.
- [What if the release goes wrong?](recovery.md) Decide what to measure before labels arrive. Test a limited rollout, recognize partial rollback and check what the customer can retrieve after recovery.

## Where does each tool fit?

- [marimo](../../knowledge/marimo/exploration.md) helps inspect the records behind a chart, move a prediction cutoff and decide which observation should become a repeatable check.
- [Kedro](../../knowledge/kedro/pipelines.md#sharing-functions-and-composing-graphs) connects reusable calculations to training and serving workflows. [Medallion](../medallion/persistence.md) helps decide which input versions to retain.
- [CatBoost](../../knowledge/catboost/validation.md) helps check training and validation boundaries. [MLflow](../../knowledge/mlflow/ml-tracking.md) connects a score to a checkpoint and dataset, and its [registry](../../knowledge/mlflow/ml-serving.md) provides numbered deployment candidates.

## Read the original approaches

- [Google Cloud’s MLOps framework](../../knowledge/google-cloud-mlops/index.md) explains why a change to the training pipeline and a run of that pipeline have different release paths.
- [TensorFlow Data Validation](../../knowledge/tensorflow-data-validation/index.md) checks data against a schema. [ML Metadata](../../knowledge/ml-metadata/index.md) records which execution used that data.
- [SavedModel](../../knowledge/tensorflow-savedmodel/index.md) defines what a caller can invoke. [InfraValidator](../../knowledge/tfx-infravalidator/index.md) tests whether the intended server can handle it.
