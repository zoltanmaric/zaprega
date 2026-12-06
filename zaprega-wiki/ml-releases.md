# Preparing and verifying an ML release

A release gives the serving application a stable input. Decide which work can finish before publication and which calculations depend on a request. For example, a service can prepare features once and apply a user-selected threshold at request time. Changing that threshold can reuse the features. Changing how a feature is computed calls for a new prepared release. The following are design choices a team can apply. The [public source notes](sources/tensorflow-release-checks.md) describe specific framework capabilities.

## What crosses the boundary?

Start from a request the service must answer. Publish the artifacts it needs with an explicit release version and a description of the expected inputs and outputs. Package any lookup tables or other assets the calculation reads. In a fresh serving process, load the release and answer the request using only the declared runtime dependencies. A successful read establishes portability for that reader. Rebuilding the release from its inputs is a separate test.

## Can someone explain one result?

Trace an output back through the steps that produced it. Record the input revisions each step actually read, its effective settings, the code revision, the runtime and dependency versions, and the output revision. If two runs read the same inputs with different settings, each result should lead back to its own run. A lineage record explains what ran. To claim that a workflow can skip a repeated computation, also test which changes invalidate the saved output.

For a worked pipeline example, see [following a result through Kedro](knowledge/kedro/index.md). It distinguishes evidence about a run, an artifact version and an individual record. See the [medallion guide](knowledge/medallion/index.md) for deciding which upstream handoffs to retain and how to verify reuse.

## What did validation establish?

A serving test can establish that a candidate loads and answers a request. Predictive quality and input validity require different evidence. The release owner decides which results are prerequisites for promotion.

Check the data where preparation hands it to the reader. Validate values as well as field types. For related tables, check that references resolve and that expected records are present. Define what an absent observation means before aggregating it. For example, an average of recorded values and an average that fills missing values with zero answer different questions.

Record each trial in terms of the artifact, environment, operation and observed result. A local load answers whether that reader can open that release. A representative request in the intended serving runtime can also expose missing assets and output differences. Compare its result with a known answer, stating any numerical tolerance. Predictive quality on held-out data, recovery after losing local state, and behavior under concurrent load each need their own evidence when they matter to the deployment decision.
