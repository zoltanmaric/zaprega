# How does a code change reach a customer?

In [Figure 5](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#characteristics_3), one pipeline delivers another. Continuous integration (CI) tests and packages a change. Continuous delivery (CD) puts that package into an environment. Continuous training (CT) runs the installed training workflow on eligible data. The resulting model has its own path to serving.

## Follow one correction

Suppose a developer fixes the [30-day return calculation](records.md). The team has pipeline P3 and model M8 in production.

| Stage | What the next stage receives | What could still be old? |
| --- | --- | --- |
| Experiment | Reviewed source for the new calculation | The published build |
| CI | Tested components and pipeline package P4 | The installed workflow |
| Pipeline delivery | P4 available to the scheduler | The active model M8 |
| Training trigger | A registered candidate M9 after a run of P4 | The model answering requests |
| Model delivery | A service routing some requests to M9 | Workers or traffic still on M8 |
| Monitoring | Evidence for another run or a new experiment | Outcomes for open orders |

A deployment record for P4 cannot answer which model handled a particular order. If the next fit fails, M8 can still serve every request. If the rollout is partial, even the most recent registered candidate is ambiguous.

## Which tests belong where?

[During integration](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#continuous_integration), feed the transform a return exactly on the window boundary and one just outside. Exercise the no-orders case to catch division by zero. Check that training can learn a tiny, deliberately easy sample and that loss remains finite. A model that memorizes the sample has passed a wiring check. Its generalization still needs [held-out evaluation](validation.md).

Run the components together. A vocabulary writer and a model reader can each pass their own tests while disagreeing on the file format. Have the reader consume the actual output.

[During delivery](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#continuous_delivery), check packages, memory and accelerators in the target environment. Send a known request, compare the response and measure latency and throughput under load. Validate input data for batch predictions too. Google illustrates automatic deployment to test, reviewed promotion to preproduction and manual production deployment after successful runs.

## How does Google map this onto its platform?

The article’s [operational design](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#operational_efficiency) pairs Cloud Build with Artifact Registry for build outputs. Cloud Deploy promotes releases. The article uses a [custom target](https://docs.cloud.google.com/deploy/docs/custom-targets) to supply the deployment action for Agent Platform while retaining Cloud Deploy’s promotion and approval features.

Use [Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction#track_the_lineage_of_ml_artifacts) to orchestrate continuous training and obtain an execution graph of the parameters and artifacts the run consumed or produced. Use Experiments to compare metrics across development runs. Model Registry tracks trained candidates. [Source scope](sources.md#targeted-product-reference-checks)

[Model Monitoring and endpoint traffic splits](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#reliability) cover different decisions. Split traffic to expose a candidate gradually or run a comparison. Route a drift alert through Cloud Monitoring and Pub/Sub when it should trigger training. If investigation reveals a broken calculation, send the evidence back to development. Another run of the broken version would repeat the defect.

[Access and verification](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#security_privacy_and_compliance) depend on the target. Google describes separate build and pipeline identities, image scanning and deployment attestations for Kubernetes or Cloud Run. For direct managed endpoint deployments it puts verification in the deployment script. A scanned image alone leaves the identity of the selected model open.
