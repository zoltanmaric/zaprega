# What reaches production at each level?

The same application can keep returning valid responses while its predictions get worse. For example, a shop introduces free returns and the old model continues to predict behaviour under the previous policy. A passing software build tells the team little about that change. Google extends [DevOps to machine learning](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#devops_versus_mlops) by bringing data, the fitted model and the training process into testing and deployment.

## Start with one experiment

Suppose the shop reserves inspection capacity for predicted returns. Before fitting anything, decide what a missed return costs and how much spare capacity is available. That choice determines how a score will be used.

1. Extract orders and outcomes. Examine the schema and the delay before an outcome is known. In this example, yesterday's open orders cannot yet supply reliable negatives.
2. Clean and split the examples. Derive features from what was available at order time. Train several candidates and tune on validation data. Keep a test set apart.
3. Evaluate on held-out orders. The result is a measurement. [Validation](validation.md) asks whether that measurement and the service checks justify deployment.
4. Serve predictions. A nightly capacity plan can use a batch. A checkout decision may need an online request. Google also describes embedding a model on a device. Connect the decisions to later outcomes so the team can detect deterioration.

These are the [data science steps](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#data_science_steps_for_ml). Their purpose stays the same as the handoffs change.

## Level 0

A researcher runs scripts or notebooks and sends a fitted model to engineers. An automated system might already deploy the service. When more labels arrive, someone still has to recreate the fit and hand it over. For a stable problem with rare releases, that cost may be small.

One risk is the second implementation of a feature. The researcher counts orders in the past 30 days. The serving engineer uses the previous calendar month. Both values are integers and the endpoint can be healthy while the predictions diverge. [Figure 2 and its challenges](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#mlops_level_0_manual_process)

## Level 1

Deploy a repeatable training workflow. Once enough returns have settled, a [trigger](validation.md) can start another run. Preparation, fitting, validation and delivery of a passing model proceed without rebuilding the workflow by hand. A failed candidate leaves the previous model available in this example.

Google calls for the same pipeline implementation in experiments and operations. Exploration can stay in a notebook. The reusable steps need defined inputs and outputs so that a researcher can exercise the same calculation with a smaller dataset. Separate containers can isolate conflicting library versions. A container still needs the [data and parameters for that run](records.md). [Figure 3](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#mlops_level_1_ml_pipeline_automation)

## Level 2

Now the shop changes the definition of a return. Running the old workflow more frequently would keep learning the old target. The team changes the code, tests its components together and delivers a new workflow. That workflow can produce many model versions before the next code release. [Figures 4 and 5](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#mlops_level_2_cicd_pipeline_automation)

Ask what happens after a developer commits the change. If an operator still assembles and installs the training pipeline manually, that handoff remains manual even with daily automated fits. In contrast, a [tested promotion path](delivery.md) can include a human production approval. Google allows gradual adoption. A single level for the whole company can hide which handoff needs work.
