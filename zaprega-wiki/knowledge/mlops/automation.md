# What should run automatically?

Ask what changed. The delivery service receives new parcel scans throughout the day. A scan changes the prediction inputs. Confirmed arrivals supply labels for a later fit. Changing the code that turns scans into elapsed minutes changes the training pipeline itself.

## Which handoff needs to change?

[Google Cloud’s maturity levels](sources.md#google-cloud) describe which work a team automates. They allow different parts of a service to progress at different rates.

| Level | What reaches production | A useful test |
| --- | --- | --- |
| 0 · Manual | A person hands off a fitted model. The serving team might already automate API deployment. | Can a second person reproduce the approved prediction from the published files? |
| 1 · Automated training pipeline | A deployed workflow prepares data, trains, validates and delivers approved models repeatedly. | Can a bad input stop a fit and a bad candidate leave model 7 serving? |
| 2 · Automated pipeline delivery | A code change builds and tests a new version of that workflow and delivers it to an environment. | Can the changed feature calculation reach staging, produce a candidate and pass the same checks as production? |

A daily prediction job can use the same model for months. Automate retraining when new labels, degradation or recurring manual effort justify it. Automate pipeline delivery when changes to the implementation need repeatable testing and rollout. A person can still authorize production deployment.

## What triggers the next step?

- **Continuous integration (CI)** checks code changes. Test the transform on known cases, including missing timestamps. On a small fixture check that training learns, produces finite outputs and writes an artifact the next step can open. Exercise the components together through the [registered graph](../kedro/pipelines.md).
- **Continuous delivery (CD)** moves a tested build through environments. Check the dependencies, resources, request formats, throughput and latency where it will run. Record who can publish a build and who can promote a model. Keep build and execution permissions separate.
- **Continuous training (CT)** runs the deployed training workflow again. A schedule, new training data, manual request, a change in input distribution or measured quality loss can start an investigation or a run. Check [input validity](data.md) before fitting and [release evidence](../../ml-releases.md) before switching traffic.

If the conversion to minutes is wrong, correct the transform and rebuild affected data. Repeated fits on the same misinterpreted values preserve the error. If the code is sound but journeys have become longer, compare a new fit with the deployed model on recent completed deliveries. [Monitor the rollout](recovery.md) against the original problem.
