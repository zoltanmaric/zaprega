# CatBoost

CatBoost is a machine learning library for making predictions from tables, such as estimating a sale price or predicting whether a customer will renew. It can learn directly from categories such as product type. It [builds decision trees in sequence](boosting.md), with each tree correcting errors in the predictions so far.

## Why did the score change?

- [Categorical features](categorical-features.md) — Why can validation loss beat training loss? Work through a category count and check which rows contribute to it.
- [Validation](validation.md) — Does preserving time order prevent leakage? Choose folds, leave gaps for delayed labels and check how a parameter search uses them.
- [Model selection](model-selection.md) — Why did fewer trees survive than the training log shows? Separate early stopping from choosing the saved iteration.
- [Scoring](scoring.md) — Compare raw scores, probabilities and classes. Check weights, callbacks and why `score()` returns R² for Quantile but fails for multiple quantile levels.

## What should the model learn?

- [Objectives](objectives.md) — Match a label to a loss for regression, classification, multiple outputs or ranking. Distinguish the training objective from metrics used to select a model.
- [Quantiles](quantiles.md) — Reproduce MultiQuantile by hand, see why the reported metric averages where the manual sums and see how crossing levels affect the score.
- [Uncertainty](uncertainty.md) — Check interval coverage on later observations or separate data noise from disagreement between virtual ensembles.
- [Feature selection](feature-selection.md) — Reduce six candidate features to two without using test labels. Resolve conflicting defaults for `train_final_model` and avoid refitting an already fitted estimator.
- [Explanations](explanations.md) — Trace a single prediction, compare global feature scores and check when feature charts and training-row influence scores are available.

## What must stay consistent between training and use?

- [Input data](inputs.md) — Match Pool columns, ranking pairs and graph edges to the right rows. Find out what survives text and embedding transformations.
- [Quantization](quantization.md) — Reuse training borders and check where missing numbers fall. Understand why equal-width and equal-count bins yield different splits.
- [Boosting and tree growth](boosting.md) — Follow one tree from loss to leaf. Check how tree shape limits export and affects prediction speed.
- [Training cost and recovery](performance.md) — Choose sampling and hardware, interpret memory limits and recover an interrupted fit without losing a usable model.
- [Prediction](prediction.md) — Reproduce a tree prefix, account for a baseline exactly once and distinguish averaging models from adding their outputs.
- [Deployment](deployment.md) — Check Python, R, Spark and command-line differences. Choose an export format that preserves the required features.

[Manual edition and evidence](sources.md) · [Verifying an ML release](../../guides/mlops/release.md)
