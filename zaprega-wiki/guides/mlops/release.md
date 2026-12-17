# Preparing and verifying an ML release

A model release is the versioned set of files and settings that lets a reader make a prediction. In the [delivery example](index.md), model 8 estimates the chance of a late parcel. The service alerts a customer when that probability reaches a threshold. Training, approval and use can occur hours apart.

## What crosses the boundary?

Publish the fitted model, preprocessing rules, lookup assets and expected input and output formats together. Record runtime dependencies and versions. Prepare reusable features before publication when the required inputs are available. Apply a customer-selected threshold at request time. Changing the threshold can reuse the prediction. Changing the feature calculation requires compatible inputs and a new check of the model.

Load the release in a fresh process. For [SavedModel](../../knowledge/tensorflow-savedmodel/signatures.md), inspect the exported signature keys, tensor names, shapes and types with `saved_model_cli show --dir MODEL_DIR --all`. A callable restored in Python can lack the named signature the server expects. Adding a second eligible function can change automatic selection. Export the intended signature explicitly and call it in the target reader. For [CatBoost](../../knowledge/catboost/deployment.md), first check whether the export format supports the model’s features.

## Can someone explain one result?

Keep the input revisions, effective settings, code, runtime, dependencies and outputs for each step. Two runs can use the same inputs with different settings. Follow the [loaded release back to its fit](lineage.md) and [one output to its contributing records](../../knowledge/kedro/tracing.md). A fresh load tests portability for that reader. Rebuilding the artifact and [reusing saved work](../medallion/execution.md) require separate evidence.

## What did validation establish?

| Check | Evidence needed to pass |
| --- | --- |
| Input validity | [Required fields and units](data.md), references across tables and expected records. Treat absent values explicitly. Averaging observed waits gives a different result from filling missing waits with zero. |
| Server compatibility | Load in the intended environment and send representative requests. Record the server version, resources and actual requests served. |
| Numerical agreement | Compare outputs with known answers under a stated tolerance. Test decisions on both sides of the action threshold. |
| Predictive quality | Compare the candidate and incumbent on identical held-out cases. Check relevant groups and uncertainty as well as overall loss. |
| Operational readiness | Measure latency and throughput under expected load. Exercise [rollback and recovery](recovery.md) through the consumer interface. |

[InfraValidator](../../knowledge/tfx-infravalidator/requests.md) separates `LOAD_ONLY` from `LOAD_AND_QUERY`. A client that sends two numeric tensors can work even when the validation request builder rejects the signature. Test that client directly. A successful query can still return the wrong number. If the expected probability is 0.801 and the server returns 0.799, an absolute tolerance of 0.005 passes. At a threshold of 0.800 the customer misses an alert. Test the action as well as the score.

Suppose model 8 makes 6 errors on 90 urban deliveries and 4 on 10 rural deliveries. Model 7 made 10 and 1 on those same groups. Total errors fall from 11 to 10, but rural errors rise from 10% to 40%. If the release requires no observed increase for either group, keep model 7. Ten rural cases leave the size of the underlying difference uncertain. Define the decision rule before comparing candidates. [Google Cloud validation guidance](../../knowledge/google-cloud-mlops/validation.md)
