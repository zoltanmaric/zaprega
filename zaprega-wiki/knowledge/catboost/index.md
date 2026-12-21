# CatBoost

CatBoost is a machine learning library for making predictions from tables, such as estimating a sale price or predicting whether a customer will renew. It can learn directly from categories such as product type. It [builds decision trees in sequence](boosting.md), with each tree correcting errors in the predictions so far.

## How should I prepare the data?

- [Categorical features](categorical-features.md#should-i-encode-categories-before-fitting) — Pass product codes directly using `cat_features`. Compare built-in one-hot encoding with category statistics, and explain why validation loss can beat training loss.
- [Input data](inputs.md) — Bind types, weights, ranking pairs and graph edges to the right rows with `Pool`. Use CatBoost’s text and embedding transformations and choose a faster input representation.
- [Quantization](quantization.md) — Handle missing numbers, reuse training borders across splits and save pre-binned numeric data for repeated fits.

## Why did the score change?

- [Validation](validation.md) — Does preserving time order prevent leakage? Choose a fixed cutoff, expanding windows or custom folds for delayed labels. Check which split a parameter search actually uses.
- [Model selection](model-selection.md) — Why did fewer trees survive than the training log shows? Separate early stopping from choosing the saved iteration.
- [Scoring](scoring.md) — Compare two saved models on the same rows without refitting. Get the original learning curve or recompute metrics across tree counts. Check raw scores, weights, callbacks and `score()` for quantile outputs.

## What should the model learn?

- [Objectives](objectives.md) — Match a label to a loss for regression, classification, multiple outputs or ranking. Distinguish the training objective from metrics used to select a model.
- [Quantiles](quantiles.md) — Reproduce MultiQuantile by hand, see why the reported metric averages where the manual sums and see how crossing levels affect the score.
- [Uncertainty](uncertainty.md) — Check interval coverage on later observations or separate data noise from disagreement between virtual ensembles.
- [Feature selection](feature-selection.md) — Reduce six candidate features to two without using test labels. Resolve conflicting defaults for `train_final_model` and avoid refitting an already fitted estimator.
- [Explanations](explanations.md) — Trace a single prediction, compare global feature scores and check when feature charts and training-row influence scores are available.

## What must stay consistent between training and use?

- [Boosting and tree growth](boosting.md) — Require predictions to move in one direction or discourage costly inputs. Check how tree shape limits export and affects prediction speed.
- [Training cost and recovery](performance.md) — Choose sampling and hardware and interpret memory limits. Resume an interrupted fit or add trees to a completed model.
- [Prediction](prediction.md) — Reproduce a tree prefix, account for a baseline exactly once and distinguish averaging models from adding their outputs.
- [Deployment](deployment.md) — Check Python, R, Spark and command-line differences. Choose an export format that preserves the required features.

[Manual edition and evidence](sources.md) · [Verifying an ML release](../../guides/mlops/release.md)
