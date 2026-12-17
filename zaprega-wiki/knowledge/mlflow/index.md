# MLflow

To explain a prediction, follow the evidence from the data to the model that actually ran. A training run can produce several checkpoints. A deployment alias can move while a worker still serves the old version. For an agent, the same code can call a different prompt, tool or provider on the next request.

## From training to a prediction

- [Which checkpoint earned this score?](ml-tracking.md) Match model, validation data and metric. See how two different tables can share a digest.
- [What travels with a model?](ml-flavors.md) Choose a loader and find dependencies that a warm cache can hide.
- [Which version answered?](ml-serving.md) Resolve an alias, catch a dropped feature and test a request through the serving interface.
- [Why can I see a run but not load its files?](hosting.md) Check the database, experiment location and permissions after a move.

## From an agent request to a quality claim

- [Why did one request produce several traces?](traces.md) Follow a tool call across services and group conversation turns.
- [Which requests are missing?](trace-coverage.md) Separate sampling, export loss, masking and search limits.
- [Can the same commit produce a different agent?](ai-versions.md) Track prompts, tools and skills alongside code.
- [Why did the answer or bill change?](ai-gateway.md) Check routing, fallbacks and budget enforcement.
- [Did the agent improve?](ai-evaluation.md) Identify matched test cases and count usable pairs per scorer.
- [Which part of the answer failed?](ai-judges.md) Distinguish retrieval, support for an answer and correctness.

[Manual, checks and review limits](sources.md) · [ML release checks](../../ml-releases.md) · [Kedro input tracking](../kedro/development.md#tracking-experiments-and-serving-results)
