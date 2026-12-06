# Google Cloud guidance on MLOps metadata

Read **Metadata management** and **Feature store** in the level 1 pipeline
automation section of the Cloud Architecture Center guide, last updated
2024-08-28. [MLOps: Continuous delivery and automation pipelines in machine learning](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#metadata_management)

Google Cloud recommends recording the pipeline and component versions,
parameters, executor, step timings and references to outputs. Examples of
outputs include prepared data, validation anomalies and computed statistics.
The guide describes how these records help with lineage, reproduction,
comparison and debugging. It says tracking step outputs helps a pipeline
resume after a failure without rerunning steps that already completed.

The guide also describes an optional feature store, which helps consumers
find and reuse defined features. This is a separate capability from resuming
one failed run. The metadata guidance describes what to track and why. It
provides no protocol for retrying side effects or matching cached outputs
across independent runs.
