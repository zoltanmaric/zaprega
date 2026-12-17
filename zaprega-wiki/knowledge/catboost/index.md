# CatBoost

CatBoost fits decision trees in sequence. Each new tree corrects errors in the ensemble built so far. The same fitted model can produce different scores depending on how categories were encoded, which trees were retained and whether evaluation uses raw predictions or transformed values.

- [Choose an objective](#multiquantile) and work through a three-quantile loss by hand.
- [Explain a prediction](#model-analysis) or trace the effect of training rows.
- [Train and validate](#ordering) when row order matters. Check early stopping, tuning and recovery.
- [Use Python](#pool) to load data, split time series, predict and score.
- [Move between interfaces](#columns) without changing feature identity or model outputs.

The [source inventory](sources.md) covers the English manual at 11f80dc91628 on 2026-12-17. The links below open the live reference.

## Objectives and metrics

### MultiQuantile

One row has one observed value and a prediction for each requested [quantile](https://catboost.ai/docs/en/concepts/loss-functions-regression#MultiQuantile). For probability `q`, an underestimate costs `q` times the absolute error. An overestimate costs `1 − q` times the absolute error. This asymmetric charge is called pinball loss.

For example, with `MultiQuantile:alpha=0.1,0.5,0.9`, predictions of 8, 10 and 15 and an observation of 12 give losses of 0.4, 1 and 0.3. CatBoost **sums** them to 1.7, then averages row totals using row weights. A scorer that averages over the three levels reports 1.7 / 3 for this row. Compare on the same scale and the same predictions. The formula contains no penalty for crossing levels. Sorting predictions before scoring can change the loss.

The [regression support table](https://catboost.ai/docs/en/concepts/loss-functions-regression#usage-information) lists graphics processing unit (GPU) training for `Quantile` and central processing unit (CPU) training only for `MultiQuantile`. The [general metric list](https://catboost.ai/docs/en/features/loss-functions-desc) omits `MultiQuantile` even though the dedicated table marks it optimizable.

### Targets

| What does one row describe? | What changes in the loss? |
| --- | --- |
| One number | [Regression](https://catboost.ai/docs/en/concepts/loss-functions-regression) includes squared error, absolute error and asymmetric squared error (`Expectile`). CatBoost divides absolute percentage error by at least one. Tweedie requires nonnegative labels. Survival objectives encode censoring separately through signed times or intervals. |
| Several measured outcomes | [MultiRMSE](https://catboost.ai/docs/en/concepts/loss-functions-multiregression) sums squared errors across target dimensions. Its missing-label variant normalizes each dimension by the weight observed for that dimension. |
| A distribution | [RMSEWithUncertainty](https://catboost.ai/docs/en/concepts/loss-functions-regression#RMSEWithUncertainty) fits a Gaussian mean and log standard deviation. With [virtual ensembles](https://catboost.ai/docs/en/references/uncertainty), the mean predicted variance estimates data noise and the variance of predicted means estimates model uncertainty. |
| One class or several labels | [Binary classification](https://catboost.ai/docs/en/concepts/loss-functions-classification) distinguishes hard labels from probabilities. [MultiClass](https://catboost.ai/docs/en/concepts/loss-functions-multiclassification) scores one class among alternatives. [Multilabel](https://catboost.ai/docs/en/concepts/loss-functions-multilabel-classification) scores each label separately. Classic accuracy requires the whole label vector to match. |
| Items ordered within groups | [PairLogit](https://catboost.ai/docs/en/concepts/loss-functions-ranking) weights winner–loser pairs. CatBoost can derive them from relevance labels within groups. [QueryAverage](https://catboost.ai/docs/en/references/queryaverage) averages the labels of the highest-scored items. [Normalized discounted cumulative gain](https://catboost.ai/docs/en/references/ndcg) also rewards placing relevant items earlier. |

[Metric settings](https://catboost.ai/docs/en/concepts/loss-functions) can change a comparison. Check whether each reported metric uses weights. The optimized objective always uses the applicable weights. Some training metrics are skipped for speed. For example, `AUC:hints=skip_train~false` requests the training area under the curve.

## Model analysis

| Question | Read the result this way |
| --- | --- |
| Which features move predictions? | [PredictionValuesChange](https://catboost.ai/docs/en/concepts/fstr) distributes 100 points across features. The ranking default, `LossFunctionChange`, approximates feature removal using the existing trees. It depends on the evaluation data and can be negative. |
| Why this prediction? | [Shapley additive explanations](https://catboost.ai/docs/en/concepts/shap-values) return feature contributions plus a final expected value. Sum all entries to recover the raw prediction. |
| Does one feature change the effect of another? | [Interaction strength](https://catboost.ai/docs/en/concepts/feature-interaction) compares leaf values when two splits agree or differ. Internal scores can treat a combination as a feature. |
| Why do two curves disagree? | [Feature charts](https://catboost.ai/docs/en/concepts/feature-analysis-graph) show the mean prediction for rows actually in each bin and the mean after moving **all** rows into that bin. The populations differ. |
| Which training examples matter? | [Object importance](https://catboost.ai/docs/en/concepts/ostr) estimates each training row’s effect on the optimized metric per evaluation row or averaged across rows. |

For a learning curve, [Jupyter](https://catboost.ai/docs/en/features/visualization_jupyter-notebook) can plot during fitting or read logs afterward. `MetricVisualizer(path, subdirs=True)` reads child directories and skips logs directly under `path`. [TensorBoard](https://catboost.ai/docs/en/features/visualization_tensorboard) reads the training directory.

## Training and validation

### Ordering

CatBoost can represent a category or combination by a smoothed statistic. For example, the [Borders calculation](https://catboost.ai/docs/en/concepts/algorithm-main-stages_cat-to-numberic) counts earlier rows in the same category whose target exceeded a threshold, adds a prior and divides by the earlier category count plus one. With two earlier matches, one above the threshold and a prior of 0.5, the value is 1.5 / 3 = 0.5. Categories handled by built-in one-hot encoding skip these statistics.

Earlier means earlier **in a permutation** by default. [`has_time=True`](https://catboost.ai/docs/en/references/training-parameters/common#has_time) preserves input order for categorical conversion and tree selection. A `Timestamp` column determines the order when provided. The separate `boosting_type` setting selects the boosting algorithm. Neither setting defines a validation cutoff.

[Validation and prediction](https://catboost.ai/docs/en/concepts/faq) can draw on the entire training set for target statistics. This explains why validation loss or even loss on rescored training rows can beat the training log. The [Counter statistic](https://catboost.ai/docs/en/references/training-parameters/ctr#counter_calc_method) uses frequencies alone. Its default `SkipTest` excludes validation rows, while `Full` includes their category counts.

### Splits

[Quantization](https://catboost.ai/docs/en/concepts/quantization) divides numerical values into bins, limiting the thresholds a tree can try. [Missing numerical values](https://catboost.ai/docs/en/concepts/algorithm-missing-values-processing) sort below observed values by default. `Max` puts them above. Both modes consider a split isolating them. `Forbidden` raises an error. Per-feature settings override the global mode. Category identity depends on a [stable string representation](https://catboost.ai/docs/en/concepts/faq) across training and prediction. Strings `1` and `1.0` hash differently.

Each new tree approximates the negative gradient of the loss. [Split scores](https://catboost.ai/docs/en/concepts/algorithm-score-functions) measure how well a candidate does this. The default [symmetric tree](https://catboost.ai/docs/en/references/training-parameters/common#grow_policy) applies one split across a level, giving up to 64 leaves at depth six. `Depthwise` selects separate splits per leaf. `Lossguide` splits the leaf with the largest improvement. Both alternatives restrict export to CBM and JSON and rule out `PredictionDiff`.

### Other feature types

- [Text](https://catboost.ai/docs/en/features/text-features) becomes groups of numbers. One tokenizer, three dictionaries and two [feature calculators](https://catboost.ai/docs/en/references/text-processing__feature_calcers) give six groups per text column. Bag of words flags token presence. Naive Bayes and BM25 use permutations to limit target leakage.
- [Embeddings](https://catboost.ai/docs/en/features/embeddings-features) yield projections and nearest-neighbor statistics. To split on individual coordinates, supply them separately as numeric columns.
- [Graph features](https://catboost.ai/docs/en/features/graph-aggregated-features) add the mean, minimum and maximum of each numeric feature across neighbors. See the [graph input requirements](#columns).

### Selection

- [`loss_function`](https://catboost.ai/docs/en/references/training-parameters/common) drives fitting. `eval_metric` controls model selection and overfitting detection. `custom_metric` adds diagnostics. Passing two aliases for one parameter raises an error.
- [Early stopping](https://catboost.ai/docs/en/references/training-parameters/overfitting-detection) limits training. `early_stopping_rounds` selects `Iter`, which counts rounds since the best score. Only `IncToDec` uses `od_pval`. Separately, [`use_best_model`](https://catboost.ai/docs/en/references/training-parameters/common#use_best_model) retains trees through the best validation iteration, subject to `best_model_min_trees`.
- The [tuning guide](https://catboost.ai/docs/en/concepts/parameter-tuning) starts with the validation curve. If it still improves at the tree limit, try a higher learning rate. If it deteriorates early, try a lower one. Then assess depth and leaf regularization. The [parameter reference](https://catboost.ai/docs/en/references/training-parameters/common#learning_rate) qualifies the guide's automatic rate advice. It lists automatic selection for `Logloss`, `MultiClass` and `RMSE` when leaf estimation method, iteration count for leaf estimation and `l2_leaf_reg` are all unset. For other cases it lists 0.03.

### Cost and recovery

[GPU training](https://catboost.ai/docs/en/features/training-on-gpu) can vary between runs because floating-point sums can occur in different orders. [Bayesian bootstrap](https://catboost.ai/docs/en/concepts/algorithm-main-stages_bootstrap-options) varies row weights. Bernoulli sampling reduces the rows scored. Minimum variance sampling favors large gradients. The [speed guide](https://catboost.ai/docs/en/concepts/speed-up-training) also suggests limiting categorical combinations and reusing quantized data when inputs and borders are unchanged and there are no categorical features. [`used_ram_limit`](https://catboost.ai/docs/en/references/training-parameters/performance) targets only memory for categorical statistics and can be exceeded.

[Snapshots](https://catboost.ai/docs/en/features/snapshots) resume interrupted fits with the same parameters and directory. When enabled, the default interval is 600 seconds. [Disabling file writes](https://catboost.ai/docs/en/references/training-parameters/output) disables snapshots and visualization. Skipping [final categorical statistics](https://catboost.ai/docs/en/references/training-parameters/ctr#final_ctr_computation_mode) leaves a model unusable for prediction.

## Python

### Pool

A [Pool](https://catboost.ai/docs/en/concepts/python-reference_pool) binds rows to labels, feature types, weights, groups, timestamps and starting predictions. Pass it directly to `fit` with its labels already attached. For a matrix, pass labels separately. See [column roles and ranking pairs](#columns) for file input.

[FeaturesData](https://catboost.ai/docs/en/concepts/python-features-data__desc) speeds up loading mostly numeric data by skipping checks. It puts numeric columns first, then categorical columns. For a wholly numeric matrix, a NumPy `float32` array offers similar speed. For [pre-quantized data](https://catboost.ai/docs/en/concepts/python-reference_save_quantization_borders), the example saves the training split points with `train.save_quantization_borders("borders.dat")` and applies them with `validation.quantize(input_borders="borders.dat")`.

### Validation

[Cross-validation](https://catboost.ai/docs/en/concepts/python-reference_cv) with `type="TimeSeries"` makes one more consecutive block than the fold count. With three folds, training on A predicts B, training on AB predicts C and training on ABC predicts D. The best iteration uses the mean metric across folds. Explicit `folds` take priority, so they can express gaps or unequal windows.

[Grid search](https://catboost.ai/docs/en/concepts/python-reference_catboost_grid_search) and [randomized search](https://catboost.ai/docs/en/concepts/python-reference_catboost_randomized_search) default to comparing candidates on a shuffled split, then computing cross-validation statistics for the winner. To compare candidates on supplied folds, set `search_by_train_test_split=False` and pass the splits as `cv`. The default `refit=True` fits the winner on all supplied rows.

[Fit](https://catboost.ai/docs/en/concepts/python-reference_catboost_fit) arguments override matching constructor settings. The last validation set determines [best_iteration_](https://catboost.ai/docs/en/concepts/python-reference_catboost_attributes). Early stopping can end training, while `use_best_model` determines which trees survive. Check `tree_count_` for the retained count and [get_all_params()](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_all_params) for effective settings, including defaults calculated during training. `get_params()` only reports explicit settings.

### Prediction

[Prediction](https://catboost.ai/docs/en/concepts/python-reference_catboost_predict) requires all used features in training order unless both sides supply names for matching. Tree indices start at zero and the upper bound is exclusive. For example, `ntree_end=20` with the default start uses trees 0 through 19. Zero as the end means all remaining trees. [Staged prediction](https://catboost.ai/docs/en/concepts/python-reference_catboost_staged_predict) yields growing prefixes. [Shrinking](https://catboost.ai/docs/en/concepts/python-reference_catboost_shrink) changes the model and resets its bias to zero if the retained range starts after tree 0.

The [baseline example](https://catboost.ai/docs/en/concepts/python-usages-examples) fits a linear model first. CatBoost learns a correction from its raw predictions. Predicting on a pool containing that baseline already includes it. With a plain matrix, add the linear prediction once. [sum_models](https://catboost.ai/docs/en/concepts/python-reference_sum_models) adds model contributions with unit weights by default. An equal average of four models needs four weights of 0.25.

### Scoring

[CatBoostRegressor.score](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_score) reports the coefficient of determination (R²) even when the training objective differs. [eval_metrics](https://catboost.ai/docs/en/concepts/python-reference_catboost_eval-metrics) evaluates selected metrics on a pool across tree counts. [utils.eval_metric](https://catboost.ai/docs/en/concepts/python-reference_utils_eval_metric) takes labels and raw model outputs. Its binary classification example converts a probability `p` to `log(p / (1 - p))` first. The classifier’s [threshold example](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_probability_threshold) shows how the same probability near 0.295 yields class 0 at 0.5 and class 1 at 0.275.

The [custom objective, metric and callback examples](https://catboost.ai/docs/en/concepts/python-usages-examples) separate three jobs. A scalar objective returns the negatives of the first and second derivatives for each row, accounting for weights. A metric accumulates error and weight, computes the final score and declares whether larger scores are better. A callback can stop training by returning `False` after an iteration. The first call counts one completed iteration. Metrics only update when calculated, so a callback expecting fresh values every iteration needs `metric_period=1`. The examples restrict callbacks to CPU training.

## Files and interfaces

### Columns

A [column description](https://catboost.ai/docs/en/concepts/input-data_column-descfile) changes how CatBoost interprets a delimited file. Omit the description and column 0 is the label. Supply one and every unlisted column is numeric, so declare the label explicitly. A row containing a label, sample identifier, temperature and wind direction puts wind direction in **column 3 but feature 1**. The first two fields never enter the feature count. In [extended LibSVM](https://catboost.ai/docs/en/concepts/input-data_libsvm), sparse feature numbers start at 1 and increase within each row. The first becomes feature 0 after loading.

Keep [groups](https://catboost.ai/docs/en/concepts/input-data_values-file) contiguous. Choose either row weights or a constant weight per group. A [pair](https://catboost.ai/docs/en/concepts/input-data_pairs-description) lists the winner’s zero-based row number first, then the loser’s and optionally a weight. Reordering rows changes what those numbers mean. A [graph](https://catboost.ai/docs/en/concepts/input-data_graph-description) requires group identifiers, excludes pairs and must accompany prediction and analysis if used in training.

A [baseline file](https://catboost.ai/docs/en/concepts/input-data_baseline) supplies initial raw scores in row order, with one column per class for multiclass models. Probabilities are invalid. [Border files](https://catboost.ai/docs/en/concepts/input-data_custom-borders) store one numeric split per line. A feature can override the global missing-value rule, but all its borders must agree. [Export](https://catboost.ai/docs/en/concepts/output-data_custom-borders) can omit the rule when training saw no missing values.

### Runs

[Python](https://catboost.ai/docs/en/concepts/python-installation) requires 64-bit CPython. Without a matching [wheel](https://catboost.ai/docs/en/installation/python-installation-method-pip-install), pip attempts a [native build](https://catboost.ai/docs/en/installation/python-installation-method-build-from-source). CUDA-enabled releases bundle libraries and need a compatible driver. Custom Python objectives on the graphics processor also require Numba and a CUDA installation.

- [R](https://catboost.ai/docs/en/concepts/r-reference_catboost-load_pool) detects categorical factors in a data frame. For matrix input, categorical indices start at zero even in R. [Staged predictions](https://catboost.ai/docs/en/concepts/r-reference_catboost-staged_predict) accumulate trees up to each exclusive endpoint.
- [Spark](https://catboost.ai/docs/en/concepts/spark-installation) artifacts must match both Spark and Scala versions. Set [task cores equal to executor cores](https://catboost.ai/docs/en/concepts/spark-cluster-configuration) for training. Prediction and feature analysis can share an executor. [Training limits](https://catboost.ai/docs/en/concepts/spark-known-limitations) include no graphics processor, ordered boosting, asymmetric trees, text or embeddings. Spark can apply a saved asymmetric model.
- [Command-line cross-validation](https://catboost.ai/docs/en/concepts/cli-reference_cross-validation) runs one fold per invocation. Keep the partition seed fixed, vary the fold index and aggregate separately. [Metric evaluation](https://catboost.ai/docs/en/concepts/cli-reference_eval-metrics) can score successive tree prefixes of a saved model without retraining.

Read metric arrays in the order given by the [training log](https://catboost.ai/docs/en/concepts/output-data_training-log) metadata. Its durations use seconds, whereas the [time file](https://catboost.ai/docs/en/concepts/output-data_time-info) uses milliseconds. In the [object influence matrix](https://catboost.ai/docs/en/concepts/output-data_ostr), validation rows cross training columns. A positive entry raises the metric, which is worse for a loss.

### Portability

[Spark’s native export](https://catboost.ai/docs/en/concepts/spark-quickstart-python) writes a local CatBoost model separately from Spark persistence. In [Java](https://catboost.ai/docs/en/concepts/java-reference_catboostmodel__predict) and [generated C++](https://catboost.ai/docs/en/concepts/c-plus-plus-api_applycatboostmodel), preserve training order within separate numeric and categorical arrays. Java accepts strings or hashes computed by CatBoost. The [header-only evaluator](https://catboost.ai/docs/en/concepts/c-plus-plus-api_header-only-evaluator) accepts only floating-point features.

[ONNX-ML](https://catboost.ai/docs/en/concepts/apply-onnx-ml) requires numeric features. The manual flags incorrect binary class labels in ONNX Runtime and uses probabilities instead. [PMML](https://catboost.ai/docs/en/concepts/apply-pmml) requires one-hot encoding of all categorical features during training and excludes multiclass models. Both exports target external runtimes. Keep the native model to reload in CatBoost.

[Standalone Python or C++](https://catboost.ai/docs/en/features/export-model-to-python) avoids a CatBoost runtime dependency. The Python evaluator is slower than native prediction. The manual also shows [Core ML in Xcode](https://catboost.ai/docs/en/concepts/export-coreml), [Node.js](https://catboost.ai/docs/en/concepts/apply-node-js), [Rust](https://catboost.ai/docs/en/concepts/apply-rust) and [ClickHouse](https://catboost.ai/docs/en/features/catboost-with-clickhouse).

The manual indexes [notebooks](https://catboost.ai/docs/en/concepts/tutorials), [papers](https://catboost.ai/docs/en/concepts/educational-materials-papers) and [talks](https://catboost.ai/docs/en/concepts/educational-materials-videos). [Component tests](https://catboost.ai/docs/en/concepts/development-and-contributions) distinguish a Python installation from compiled command-line and export tools. [Support](https://catboost.ai/docs/en/concepts/contacts) routes questions to Discussions and bugs to Issues.
