# MLflow

MLflow is an open-source platform for tracking machine learning experiments, managing model versions and evaluating AI agents. It records what went into a training run and how the model performed so teams can compare versions and decide which to deploy. For an agent, MLflow can show the steps behind an answer, including which tools it called and where a request failed.

[Which run should I compare?](ml-tracking.md#which-run-should-i-compare) — Distinguish an experiment from a scheduler retry and connect the measured result to the execution that produced it.

## From training to a prediction

- [Record a fit and compare tuning trials](ml-tracking.md#what-can-i-capture-from-an-existing-fit) Choose framework autologging or explicit logging for a custom loop. Find candidate runs and the full search results, and capture CPU, memory and GPU metrics during training.
- [Find the checkpoint that earned a score](ml-tracking.md#what-should-identify-a-result) Choose a run, logged model or registry version. Match model, validation data and metric before applying a release threshold. Check what a dataset digest misses and score saved predictions when labels arrive.
- [What travels with a model?](ml-flavors.md) Choose a loader and find dependencies that a warm cache can hide.
- [Which version answered?](ml-serving.md) Identify the registry and workspace, catch a dropped feature and test whether a batch loses rows.
- [Choose tracking storage and diagnose access](hosting.md) Check SQLite and legacy file-store startup, artifact proxy and direct downloads, and workspace permissions.

## From an agent request to a quality claim

- [Trace an agent across services](traces.md) Choose framework instrumentation or record custom steps. Follow calls across threads and services, group conversation turns, and send or receive OpenTelemetry traces.
- [Which requests are missing?](trace-coverage.md) Check whether long requests missed scoring, where raw data survives and what archival hides.
- [Can the same commit produce a different agent?](ai-versions.md) Check prompt caches, mutable model settings, tools and skills alongside code.
- [Why did the answer or bill change?](ai-gateway.md) Check routing, fallbacks and budget enforcement.
- [Did the agent improve?](ai-evaluation.md) Identify matched test cases and count usable pairs per scorer.
- [Which part of the answer failed?](ai-judges.md) Distinguish retrieval, support for an answer and correctness.

[Manual, checks and review limits](sources.md) · [ML release checks](../../guides/mlops/release.md) · [Kedro input tracking](../kedro/development.md#tracking-experiments-and-serving-results)
