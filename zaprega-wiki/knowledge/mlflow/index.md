# MLflow

MLflow is an open-source platform for tracking machine learning experiments, managing model versions and evaluating AI agents. It records what went into a training run and how the model performed so teams can compare versions and decide which to deploy. For an agent, MLflow can show the steps behind an answer, including which tools it called and where a request failed.

## From training to a prediction

- [Which checkpoint earned this score?](ml-tracking.md) Match model, validation data and metric. See how two different tables can share a digest.
- [What travels with a model?](ml-flavors.md) Choose a loader and find dependencies that a warm cache can hide.
- [Which version answered?](ml-serving.md) Identify the registry and workspace, catch a dropped feature and test whether a batch loses rows.
- [Why can I see a run but not load its files?](hosting.md) Diagnose storage transfers and workspace permissions, including a download that fails after listing succeeds.

## From an agent request to a quality claim

- [Why did one request produce several traces?](traces.md) Follow a tool call across services and group conversation turns.
- [Which requests are missing?](trace-coverage.md) Check whether long requests missed scoring, where raw data survives and what archival hides.
- [Can the same commit produce a different agent?](ai-versions.md) Check prompt caches, mutable model settings, tools and skills alongside code.
- [Why did the answer or bill change?](ai-gateway.md) Check routing, fallbacks and budget enforcement.
- [Did the agent improve?](ai-evaluation.md) Identify matched test cases and count usable pairs per scorer.
- [Which part of the answer failed?](ai-judges.md) Distinguish retrieval, support for an answer and correctness.

[Manual, checks and review limits](sources.md) · [ML release checks](../../guides/mlops/release.md) · [Kedro input tracking](../kedro/development.md#tracking-experiments-and-serving-results)
