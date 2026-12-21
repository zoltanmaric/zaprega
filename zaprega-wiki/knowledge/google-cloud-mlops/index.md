# Google Cloud’s MLOps framework

Google Cloud describes machine learning operations (MLOps) as the work of getting models into use and keeping them effective as code and data change. Its three levels help locate the step that limits how quickly a team can respond. Start with the thing a person still has to hand over.

Imagine a shop that predicts which orders will be returned. Each morning it scores new orders. Each month a new group of orders finishes its return window. Occasionally a developer changes how the system calculates a customer's return rate. Those three events call for different work.

- [Which level describes this system?](levels.md) See how exploratory data analysis shapes the shop’s training examples and what becomes reusable at Level 1. See why an automated endpoint can coexist with a manual training process and where continuous training begins.
- [Should a new batch start training or stop it?](validation.md) Distinguish an invalid input from a changing population. Compare the candidate with the incumbent, then test it on a share of live traffic.
- [What belongs in each store?](records.md) Reconstruct the customer's features, the execution that produced a model and the version that could replace it. Find where recovery evidence ends.
- [What happens after a code change?](delivery.md) Follow the build through staging, the next fit and a limited rollout. Identify failures a unit test, a load test and production monitoring each catch.
- [Article, edition and coverage](sources.md) Locate Google's five figures and the limits of the worked example.

For decisions that also draw on TensorFlow, Kedro and MLflow, see [Zaprega’s MLOps guide](../../guides/mlops/index.md).
