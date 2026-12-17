# CatBoost manual inventory

The [English manual](https://catboost.ai/docs/en/) describes training, applying and interpreting boosted trees. The [practical guide](index.md) works through choices that change the meaning of predictions. Use this inventory to find a specific language binding, method or file format.

**Edition checked on 2026-12-17.** The [source tree](https://github.com/catboost/catboost/tree/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/docs/en) fixes the edition. Its [navigation file](https://github.com/catboost/catboost/blob/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/docs/en/toc.yaml) lists 450 distinct public pages in 19 sections, in addition to the landing page. The 17 supplementary references are hidden from the sidebar. The navigation labels for uncertainty and ONNX-ML parameters are reversed, so the inventory uses the page titles. Links below follow the live site and can change.

The review processed the Markdown and shared includes across all sections. Repeated text was deduplicated and some long outputs were filtered or truncated. This establishes page coverage, with no assurance that every line or illustration was examined. Internal-only material, separately hosted references, linked papers, videos and notebook contents are outside the inventory. Examples were read as documentation. No runtime tests were run.

## Installation

[Overview](https://catboost.ai/docs/en/concepts/installation)

**Python package installation**

[Overview](https://catboost.ai/docs/en/concepts/python-installation) · [pip install](https://catboost.ai/docs/en/installation/python-installation-method-pip-install) · [conda install](https://catboost.ai/docs/en/installation/python-installation-method-conda-install) · [Additional packages for data visualization support](https://catboost.ai/docs/en/installation/python-installation-additional-data-visualization-packages) · [Test CatBoost](https://catboost.ai/docs/en/installation/python-installation-test-catboost)

**Python package installation → Build from source**

[Overview](https://catboost.ai/docs/en/installation/python-installation-method-build-from-source) · [Build from source on Linux and macOS](https://catboost.ai/docs/en/installation/python-installation-method-build-from-source-linux-macos) · [Build from source on Linux and macOS using Ya Make](https://catboost.ai/docs/en/installation/python-installation-method-build-from-source-linux-macos-using-ya-make) · [Build from source on Windows](https://catboost.ai/docs/en/installation/python-installation-method-build-from-source-windows) · [Build from source on Windows using Ya Make](https://catboost.ai/docs/en/installation/python-installation-method-build-from-source-windows-using-ya-make) · [Build a wheel package](https://catboost.ai/docs/en/installation/python-installation-method-build-a-wheel-package)

**CatBoost for Apache Spark installation**

[Overview](https://catboost.ai/docs/en/concepts/spark-installation) · [For Maven projects](https://catboost.ai/docs/en/installation/spark-installation-maven) · [For sbt projects](https://catboost.ai/docs/en/installation/spark-installation-sbt) · [For PySpark](https://catboost.ai/docs/en/installation/spark-installation-pyspark) · [Build from source using Maven](https://catboost.ai/docs/en/installation/spark-installation-build-from-source-maven)

**R package installation**

[Overview](https://catboost.ai/docs/en/concepts/r-installation) · [Install the released version](https://catboost.ai/docs/en/installation/r-installation-binary-installation) · [conda install](https://catboost.ai/docs/en/installation/r-installation-conda-install) · [Build from source directly from GitHub](https://catboost.ai/docs/en/installation/r-installation-github-installation) · [Install from a local source repository copy](https://catboost.ai/docs/en/installation/r-installation-local-copy-installation) · [Install from a local source repository copy on Windows](https://catboost.ai/docs/en/installation/r-installation-local-copy-installation-windows)

**Command-line version binary**

[Overview](https://catboost.ai/docs/en/concepts/cli-installation) · [Download](https://catboost.ai/docs/en/installation/cli-installation-binaries) · [Build from a local source repository copy](https://catboost.ai/docs/en/installation/cli-installation-local-copy-installation) · [Build from a local source repository copy on Windows](https://catboost.ai/docs/en/installation/cli-installation-local-copy-installation-windows) · [Build the binary with make on Linux (CPU only)](https://catboost.ai/docs/en/installation/cli-installation-make-install) · [Build the binary with MPI support from a local source repository copy (GPU only)](https://catboost.ai/docs/en/installation/cli-installation-multi-node-installation) · [Build the binary with CMake](https://catboost.ai/docs/en/installation/cli-installation-cmake-install)

**Build from source**

[Overview](https://catboost.ai/docs/en/concepts/build-from-source)

**Build from source → Using CMake**

[Build environment setup](https://catboost.ai/docs/en/installation/build-environment-setup-for-cmake) · [Build native artifacts](https://catboost.ai/docs/en/installation/build-native-artifacts)

**Build from source → Using Ya Make (previous versions)**

[Build environment setup](https://catboost.ai/docs/en/installation/build-environment-setup-for-ya-make)

## Key Features

[Training](https://catboost.ai/docs/en/features/training) · [Training on GPU](https://catboost.ai/docs/en/features/training-on-gpu) · [Regular prediction](https://catboost.ai/docs/en/features/prediction) · [Staged prediction](https://catboost.ai/docs/en/features/staged-prediction) · [Cross-validation](https://catboost.ai/docs/en/features/cross-validation) · [Feature importances](https://catboost.ai/docs/en/features/feature-importances-calculation) · [User-defined metrics](https://catboost.ai/docs/en/features/custom-loss-functions) · [Using the overfitting detector](https://catboost.ai/docs/en/features/overfitting-detector-desc)

[Export a model to CoreML](https://catboost.ai/docs/en/features/export-model-to-core-ml) · [Pre-trained data](https://catboost.ai/docs/en/features/proceed-training) · [Calculate metrics](https://catboost.ai/docs/en/features/eval-metrics) · [Categorical features](https://catboost.ai/docs/en/features/categorical-features) · [Text features](https://catboost.ai/docs/en/features/text-features) · [Embeddings features](https://catboost.ai/docs/en/features/embeddings-features) · [Aggregated graph features](https://catboost.ai/docs/en/features/graph-aggregated-features) · [Implemented metrics](https://catboost.ai/docs/en/features/loss-functions-desc)

[Export a model to Python or C++](https://catboost.ai/docs/en/features/export-model-to-python) · [Export a model to JSON](https://catboost.ai/docs/en/features/export-model-to-json) · [Object importances](https://catboost.ai/docs/en/features/object-importances-calcution)

**Supplementary references**

[PFound](https://catboost.ai/docs/en/references/pfound) · [QueryAverage](https://catboost.ai/docs/en/references/queryaverage) · [NDCG](https://catboost.ai/docs/en/references/ndcg) · [FilteredDCG](https://catboost.ai/docs/en/references/filtereddcg) · [QueryCrossEntropy](https://catboost.ai/docs/en/references/querycrossentropy) · [ONNX-ML parameters](https://catboost.ai/docs/en/references/onnx-parameters) · [Uncertainty](https://catboost.ai/docs/en/references/uncertainty) · [PMML parameters](https://catboost.ai/docs/en/references/pmml-parameters)

[Model size regularization coefficient](https://catboost.ai/docs/en/references/model-size-reg) · [Supported metrics for overfitting detection and best model selection](https://catboost.ai/docs/en/references/eval-metric__supported-metrics) · [Supported metrics for output during the training](https://catboost.ai/docs/en/references/custom-metric__supported-metrics) · [Tokenizer options](https://catboost.ai/docs/en/references/tokenizer_options) · [Dictionaries options](https://catboost.ai/docs/en/references/dictionaries_options) · [Text processing JSON specification example](https://catboost.ai/docs/en/references/text-processing__specification-example) · [Feature calcers and corresponding options](https://catboost.ai/docs/en/references/text-processing__feature_calcers) · [Default text processing](https://catboost.ai/docs/en/references/text-processing__test-processing__default-value)

[EFStrType](https://catboost.ai/docs/en/concepts/python-efstr-type__desc)

## Training parameters

[Overview](https://catboost.ai/docs/en/references/training-parameters/index) · [Common parameters](https://catboost.ai/docs/en/references/training-parameters/common) · [CTR settings](https://catboost.ai/docs/en/references/training-parameters/ctr) · [Input settings](https://catboost.ai/docs/en/references/training-parameters/input) · [Multiclassification settings](https://catboost.ai/docs/en/references/training-parameters/multiclassification) · [Output settings](https://catboost.ai/docs/en/references/training-parameters/output) · [Overfitting detection settings](https://catboost.ai/docs/en/references/training-parameters/overfitting-detection) · [Performance settings](https://catboost.ai/docs/en/references/training-parameters/performance)

[Processing unit settings](https://catboost.ai/docs/en/references/training-parameters/processing-unit) · [Quantization settings](https://catboost.ai/docs/en/references/training-parameters/quantization) · [Text processing parameters](https://catboost.ai/docs/en/references/training-parameters/text-processing) · [Visualization settings](https://catboost.ai/docs/en/references/training-parameters/visualization)

## Python package

[Quick start](https://catboost.ai/docs/en/concepts/python-quickstart) · [cv](https://catboost.ai/docs/en/concepts/python-reference_cv) · [sample_gaussian_process](https://catboost.ai/docs/en/concepts/python-reference_sample_gaussian_process) · [sum_models](https://catboost.ai/docs/en/concepts/python-reference_sum_models) · [to_classifier](https://catboost.ai/docs/en/concepts/python-reference_to_classifier) · [to_regressor](https://catboost.ai/docs/en/concepts/python-reference_to_regressor) · [train](https://catboost.ai/docs/en/concepts/python-reference_train) · [Usage examples](https://catboost.ai/docs/en/concepts/python-usages-examples)

**CatBoost**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_catboost) · [fit](https://catboost.ai/docs/en/concepts/python-reference_catboost_fit) · [predict](https://catboost.ai/docs/en/concepts/python-reference_catboost_predict) · [Attributes](https://catboost.ai/docs/en/concepts/python-reference_catboost_attributes) · [calc_leaf_indexes](https://catboost.ai/docs/en/concepts/python-reference_catboost_calc_leaf_indexes) · [calc_feature_statistics](https://catboost.ai/docs/en/concepts/python-reference_catboost_calc_feature_statistics) · [compare](https://catboost.ai/docs/en/concepts/python-reference_catboost_modelcompare) · [copy](https://catboost.ai/docs/en/concepts/python-reference_catboost_copy)

[eval_metrics](https://catboost.ai/docs/en/concepts/python-reference_catboost_eval-metrics) · [get_all_params](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_all_params) · [get_best_iteration](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_best_iteration) · [get_best_score](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_best_score) · [get_borders](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_borders) · [get_cat_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_cat_feature_indices) · [get_embedding_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_embedding_feature_indices) · [get_text_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_text_feature_indices)

[get_evals_result](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_evals_result) · [get_feature_importance](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_feature_importance) · [get_metadata](https://catboost.ai/docs/en/concepts/python-reference_catboost_metadata) · [get_object_importance](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_object_importance) · [get_param](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_param) · [get_params](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_params) · [get_scale_and_bias](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_scale_and_bias) · [get_test_eval](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_test_eval)

[grid_search](https://catboost.ai/docs/en/concepts/python-reference_catboost_grid_search) · [is_fitted](https://catboost.ai/docs/en/concepts/python-reference_catboost_is_fitted) · [load_model](https://catboost.ai/docs/en/concepts/python-reference_catboost_load_model) · [plot_predictions](https://catboost.ai/docs/en/concepts/python-reference_catboost_plot_predictions) · [plot_tree](https://catboost.ai/docs/en/concepts/python-reference_catboost_plot_tree) · [randomized_search](https://catboost.ai/docs/en/concepts/python-reference_catboost_randomized_search) · [save_model](https://catboost.ai/docs/en/concepts/python-reference_catboost_save_model) · [save_borders](https://catboost.ai/docs/en/concepts/python-reference_catboost_save_borders)

[select_features](https://catboost.ai/docs/en/concepts/python-reference_catboost_select_features) · [set_scale_and_bias](https://catboost.ai/docs/en/concepts/python-reference_catboost_set_scale_and_bias) · [set_feature_names](https://catboost.ai/docs/en/concepts/python-reference_catboost_set_feature_names) · [set_params](https://catboost.ai/docs/en/concepts/python-reference_catboost_set_params) · [shrink](https://catboost.ai/docs/en/concepts/python-reference_catboost_shrink) · [staged_predict](https://catboost.ai/docs/en/concepts/python-reference_catboost_staged_predict) · [virtual_ensembles_predict](https://catboost.ai/docs/en/concepts/python-reference_virtual_ensembles_predict)

**CatBoostClassifier**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier) · [fit](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_fit) · [predict](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_predict) · [predict_proba](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_predict_proba) · [Attributes](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_attributes) · [calc_leaf_indexes](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_calc_leaf_indexes) · [calc_feature_statistics](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_calc_feature_statistics) · [compare](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_modelcompare)

[copy](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_copy) · [eval_metrics](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_eval-metrics) · [get_all_params](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_all_params) · [get_best_iteration](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_best_iteration) · [get_best_score](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_best_score) · [get_borders](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_borders) · [get_cat_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_cat_feature_indices) · [get_embedding_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_embedding_feature_indices)

[get_text_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_text_feature_indices) · [get_evals_result](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_evals_result) · [get_feature_importance](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_feature_importance) · [get_metadata](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_metadata) · [get_object_importance](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_object_importance) · [get_param](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_param) · [get_params](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_params) · [get_probability_threshold](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_probability_threshold)

[get_scale_and_bias](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_scale_and_bias) · [get_test_eval](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_test_eval) · [grid_search](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_grid_search) · [is_fitted](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_is_fitted) · [load_model](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_load_model) · [plot_predictions](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_plot_predictions) · [plot_tree](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_plot_tree) · [randomized_search](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_randomized_search)

[save_borders](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_save_borders) · [save_model](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_save_model) · [score](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_score) · [select_features](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_select_features) · [set_feature_names](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_set_feature_names) · [set_params](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_set_params) · [set_probability_threshold](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_set_probability_threshold) · [set_scale_and_bias](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_set_scale_and_bias)

[shrink](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_shrink) · [staged_predict](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_staged_predict) · [staged_predict_proba](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_staged_predict_proba)

**CatBoostRanker**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_catboostranker) · [fit](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_fit) · [predict](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_predict) · [Attributes](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_attributes) · [calc_leaf_indexes](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_calc_leaf_indexes) · [calc_feature_statistics](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_calc_feature_statistics) · [compare](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_modelcompare) · [copy](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_copy)

[eval_metrics](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_eval-metrics) · [get_all_params](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_all_params) · [get_best_iteration](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_best_iteration) · [get_best_score](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_best_score) · [get_borders](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_borders) · [get_cat_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_cat_feature_indices) · [get_embedding_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_embedding_feature_indices) · [get_text_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_text_feature_indices)

[get_evals_result](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_evals_result) · [get_feature_importance](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_feature_importance) · [get_metadata](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_metadata) · [get_object_importance](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_object_importance) · [get_param](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_param) · [get_params](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_params) · [get_scale_and_bias](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_scale_and_bias) · [get_test_eval](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_get_test_eval)

[grid_search](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_grid_search) · [is_fitted](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_is_fitted) · [load_model](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_load_model) · [plot_predictions](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_plot_predictions) · [plot_tree](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_plot_tree) · [randomized_search](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_randomized_search) · [save_model](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_save_model) · [save_borders](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_save_borders)

[score](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_score) · [select_features](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_select_features) · [set_scale_and_bias](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_set_scale_and_bias) · [set_feature_names](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_set_feature_names) · [set_params](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_set_params) · [shrink](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_shrink) · [staged_predict](https://catboost.ai/docs/en/concepts/python-reference_catboostranker_staged_predict) · [virtual_ensembles_predict](https://catboost.ai/docs/en/concepts/python-reference_virtual_ensemblesranker_predict)

**CatBoostRegressor**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor) · [fit](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_fit) · [predict](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_predict) · [Attributes](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_attributes) · [calc_leaf_indexes](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_calc_leaf_indexes) · [calc_feature_statistics](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_calc_feature_statistics) · [copy](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_copy) · [compare](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_modelcompare)

[eval_metrics](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_eval-metrics) · [get_all_params](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_all_params) · [get_best_iteration](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_best_iteration) · [get_best_score](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_best_score) · [get_borders](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_borders) · [get_cat_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_cat_feature_indices) · [get_embedding_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_embedding_feature_indices) · [get_text_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_text_feature_indices)

[get_evals_result](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_evals_result) · [get_feature_importance](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_feature_importance) · [get_metadata](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_metadata) · [get_object_importance](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_object_importance) · [get_param](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_param) · [get_params](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_params) · [get_scale_and_bias](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_scale_and_bias) · [get_test_eval](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_get_test_eval)

[grid_search](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_grid_search) · [is_fitted](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_is_fitted) · [load_model](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_load_model) · [plot_predictions](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_plot_predictions) · [plot_tree](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_plot_tree) · [randomized_search](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_randomized_search) · [save_borders](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_save_borders) · [save_model](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_save_model)

[score](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_score) · [select_features](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_select_features) · [set_feature_names](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_set_feature_names) · [set_params](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_set_params) · [set_scale_and_bias](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_set_scale_and_bias) · [shrink](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_shrink) · [staged_predict](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_staged_predict)

**datasets**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_datasets) · [adult](https://catboost.ai/docs/en/concepts/python-reference_datasets_uci-adult) · [amazon](https://catboost.ai/docs/en/concepts/python-reference_datasets_amazon) · [epsilon](https://catboost.ai/docs/en/concepts/python-reference_datasets_epsilon) · [higgs](https://catboost.ai/docs/en/concepts/python-reference_datasets_higgs) · [monotonic1](https://catboost.ai/docs/en/concepts/python-reference_datasets_monotonic1) · [monotonic2](https://catboost.ai/docs/en/concepts/python-reference_datasets_monotonic2) · [msrank](https://catboost.ai/docs/en/concepts/python-reference_datasets_msrank)

[msrank_10k](https://catboost.ai/docs/en/concepts/python-reference_datasets_msrank_10k) · [rotten_tomatoes](https://catboost.ai/docs/en/concepts/python-reference_datasets_rotten_tomatoes) · [titanic](https://catboost.ai/docs/en/concepts/python-reference_datasets_titanic)

**FeaturesData**

[Overview](https://catboost.ai/docs/en/concepts/python-features-data__desc) · [get_cat_feature_count](https://catboost.ai/docs/en/concepts/python-features-data_get-cat-feature-count) · [get_feature_count](https://catboost.ai/docs/en/concepts/python-features-data_get-feature-count) · [get_feature_names](https://catboost.ai/docs/en/concepts/python-features-data_get-feature-names) · [get_num_feature_count](https://catboost.ai/docs/en/concepts/python-features-data_get-num-feature-count) · [get_object_count](https://catboost.ai/docs/en/concepts/python-features-data_get-object-count)

**MetricVisualizer**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_catboostipythonwidget) · [start](https://catboost.ai/docs/en/concepts/python-reference_catboostipythonwidget_update_widget)

**Pool**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_pool) · [Attributes](https://catboost.ai/docs/en/concepts/python-reference_pool_attributes) · [get_baseline](https://catboost.ai/docs/en/concepts/python-reference_pool_get_baseline) · [get_cat_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_pool_get_cat_feature_indices) · [get_embedding_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_pool_get_embedding_feature_indices) · [get_features](https://catboost.ai/docs/en/concepts/python-reference_pool_get_features) · [get_group_id](https://catboost.ai/docs/en/concepts/python-reference_pool_get_group_id) · [get_label](https://catboost.ai/docs/en/concepts/python-reference_pool_get_label)

[get_text_feature_indices](https://catboost.ai/docs/en/concepts/python-reference_pool_get_text_feature_indices) · [get_weight](https://catboost.ai/docs/en/concepts/python-reference_pool_get_weight) · [is_quantized](https://catboost.ai/docs/en/concepts/python-reference_pool_is_quantized) · [num_col](https://catboost.ai/docs/en/concepts/python-reference_pool_num_col) · [num_row](https://catboost.ai/docs/en/concepts/python-reference_pool_num_row) · [quantize](https://catboost.ai/docs/en/concepts/python-reference_pool_quantized) · [save](https://catboost.ai/docs/en/concepts/python-reference_pool_save) · [save_quantization_borders](https://catboost.ai/docs/en/concepts/python-reference_save_quantization_borders)

[set_baseline](https://catboost.ai/docs/en/concepts/python-reference_pool_set_baseline) · [set_feature_names](https://catboost.ai/docs/en/concepts/python-reference_pool_set_feature_names) · [set_group_id](https://catboost.ai/docs/en/concepts/python-reference_pool_set_group_id) · [set_group_weight](https://catboost.ai/docs/en/concepts/python-reference_pool_set_group_weight) · [set_pairs](https://catboost.ai/docs/en/concepts/python-reference_pool_set_pairs) · [set_pairs_weight](https://catboost.ai/docs/en/concepts/python-reference_pool_set_pairs_weight) · [set_subgroup_id](https://catboost.ai/docs/en/concepts/python-reference_pool_set_subgroup_id) · [set_timestamp](https://catboost.ai/docs/en/concepts/python-reference_pool_set_timestamp)

[set_weight](https://catboost.ai/docs/en/concepts/python-reference_pool_set_weight) · [slice](https://catboost.ai/docs/en/concepts/python-reference_pool_slice) · [Pool initialization](https://catboost.ai/docs/en/concepts/python-data-processing)

**Text processing**

[Overview](https://catboost.ai/docs/en/concepts/python-text-processing)

**Text processing → Tokenizer**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_tokenizer) · [tokenize](https://catboost.ai/docs/en/concepts/python-reference_tokenizer_tokenize)

**Text processing → Dictionary**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_dictionary) · [fit](https://catboost.ai/docs/en/concepts/python-reference_dictionary_fit) · [apply](https://catboost.ai/docs/en/concepts/python-reference_dictionary_apply) · [size](https://catboost.ai/docs/en/concepts/python-reference_dictionary_size) · [get_token](https://catboost.ai/docs/en/concepts/python-reference_dictionary_get_token) · [get_tokens](https://catboost.ai/docs/en/concepts/python-reference_dictionary_get_tokens) · [get_top_tokens](https://catboost.ai/docs/en/concepts/python-reference_dictionary_get_top_tokens) · [unknown_token_id](https://catboost.ai/docs/en/concepts/python-reference_dictionary_unknown_token_id)

[end_of_sentence_token_id](https://catboost.ai/docs/en/concepts/python-reference_dictionary_end_of_sentence_token_id) · [min_unused_token_id](https://catboost.ai/docs/en/concepts/python-reference_dictionary_min_unused_token_id) · [load](https://catboost.ai/docs/en/concepts/python-reference_dictionary_load) · [save](https://catboost.ai/docs/en/concepts/python-reference_dictionary_save)

**utils**

[Overview](https://catboost.ai/docs/en/concepts/python-reference_utils) · [create_cd](https://catboost.ai/docs/en/concepts/python-reference_utils_create_cd) · [eval_metric](https://catboost.ai/docs/en/concepts/python-reference_utils_eval_metric) · [get_confusion_matrix](https://catboost.ai/docs/en/concepts/python-reference_utils_get_confusion_matrix) · [get_gpu_device_count](https://catboost.ai/docs/en/concepts/python-reference_utils_get_gpu_device_count) · [get_fnr_curve](https://catboost.ai/docs/en/concepts/python-reference_utils_get_fnr_curve) · [get_fpr_curve](https://catboost.ai/docs/en/concepts/python-reference_utils_get_fpr_curve) · [get_roc_curve](https://catboost.ai/docs/en/concepts/python-reference_utils_get_roc_curve)

[quantize](https://catboost.ai/docs/en/concepts/python-reference_utils_quantize) · [select_threshold](https://catboost.ai/docs/en/concepts/python-reference_utils_select_threshold)

## CatBoost for Apache Spark

[Overview](https://catboost.ai/docs/en/concepts/spark-overview) · [Spark cluster configuration](https://catboost.ai/docs/en/concepts/spark-cluster-configuration) · [API documentation](https://catboost.ai/docs/en/concepts/spark-api-documentation) · [Known limitations](https://catboost.ai/docs/en/concepts/spark-known-limitations)

**Quick start**

[Scala](https://catboost.ai/docs/en/concepts/spark-quickstart-scala) · [Python](https://catboost.ai/docs/en/concepts/spark-quickstart-python)

**Usage examples**

[Scala](https://catboost.ai/docs/en/concepts/spark-usages-examples-scala) · [Python](https://catboost.ai/docs/en/concepts/spark-usages-examples-python)

## R package

[Quick start](https://catboost.ai/docs/en/concepts/r-quickstart) · [catboost.load_pool](https://catboost.ai/docs/en/concepts/r-reference_catboost-load_pool) · [catboost.save_pool](https://catboost.ai/docs/en/concepts/r-reference_catboost-save_pool) · [catboost.train](https://catboost.ai/docs/en/concepts/r-reference_catboost-train) · [catboost.load_model](https://catboost.ai/docs/en/concepts/r-reference_catboost-load_model) · [catboost.save_model](https://catboost.ai/docs/en/concepts/r-reference_catboost-save_model) · [catboost.predict](https://catboost.ai/docs/en/concepts/r-reference_catboost-predict) · [catboost.shrink](https://catboost.ai/docs/en/concepts/r-reference_catboost-shrink)

[catboost.staged_predict](https://catboost.ai/docs/en/concepts/r-reference_catboost-staged_predict) · [catboost.get_feature_importance](https://catboost.ai/docs/en/concepts/r-reference_catboost-get_feature_importance) · [catboost.get_object_importance](https://catboost.ai/docs/en/concepts/r-reference_catboost-get_object_importance) · [catboost.get_model_params](https://catboost.ai/docs/en/concepts/r-reference_catboost-get_model_params) · [Attributes](https://catboost.ai/docs/en/concepts/r-reference) · [Usage examples](https://catboost.ai/docs/en/concepts/r-usages-examples)

## Command-line version

[Train a model](https://catboost.ai/docs/en/concepts/cli-reference_train-model) · [Cross-validation](https://catboost.ai/docs/en/concepts/cli-reference_cross-validation) · [Scale and bias](https://catboost.ai/docs/en/concepts/cli-reference_normalize-model) · [Apply a model](https://catboost.ai/docs/en/concepts/cli-reference_calc-model) · [Calculate metrics](https://catboost.ai/docs/en/concepts/cli-reference_eval-metrics) · [Calculate feature importance](https://catboost.ai/docs/en/concepts/cli-reference_fstr-calc) · [Calculate object importance](https://catboost.ai/docs/en/concepts/cli-reference_ostr-calc) · [Metadata manipulation](https://catboost.ai/docs/en/concepts/cli-reference_metadata-manipulation)

[Select features](https://catboost.ai/docs/en/concepts/cli-select-features) · [Sum models](https://catboost.ai/docs/en/concepts/cli-sum-models) · [Distributed learning](https://catboost.ai/docs/en/concepts/cli-distributed-learning) · [Usage examples](https://catboost.ai/docs/en/concepts/cli-usages-examples)

## Applying models

[Overview](https://catboost.ai/docs/en/concepts/applying__models) · [CoreML](https://catboost.ai/docs/en/concepts/export-coreml) · [Node.js](https://catboost.ai/docs/en/concepts/apply-node-js) · [ONNX](https://catboost.ai/docs/en/concepts/apply-onnx-ml) · [Rust](https://catboost.ai/docs/en/concepts/apply-rust) · [.NET](https://catboost.ai/docs/en/concepts/apply-dotnet) · [Applying the model in ClickHouse](https://catboost.ai/docs/en/features/catboost-with-clickhouse) · [PMML](https://catboost.ai/docs/en/concepts/apply-pmml)

**C/C++**

[Overview](https://catboost.ai/docs/en/concepts/c-plus-plus-api) · [Evaluation library](https://catboost.ai/docs/en/concepts/c-plus-plus-api_dynamic-c-pluplus-wrapper) · [Standalone evaluator](https://catboost.ai/docs/en/concepts/c-plus-plus-api_header-only-evaluator) · [Carrying model](https://catboost.ai/docs/en/concepts/c-plus-plus-api_carrying_model)

**Java**

[Overview](https://catboost.ai/docs/en/concepts/java-package) · [Build from source using Maven](https://catboost.ai/docs/en/installation/java-installation-build-from-source-maven)

**Java → CatBoostModel**

[Overview](https://catboost.ai/docs/en/concepts/java-reference_catboostmodel) · [loadModel](https://catboost.ai/docs/en/concepts/java-reference_catboostmodel__loadmodel) · [getPredictionDimension](https://catboost.ai/docs/en/concepts/java-reference_catboostmodel__getpredictiondimension) · [getTreeCount](https://catboost.ai/docs/en/concepts/java-reference_catboostmodel__gettreecount) · [getUsedCategoricFeatureCount](https://catboost.ai/docs/en/concepts/java-reference_catboostmodel__getusedcategoricfeaturecount) · [getUsedNumericFeatureCount](https://catboost.ai/docs/en/concepts/java-reference_catboostmodel__getusednumericfeaturecount) · [predict](https://catboost.ai/docs/en/concepts/java-reference_catboostmodel__predict) · [close](https://catboost.ai/docs/en/concepts/java-reference_catboostmodel__close)

**Java → CatBoostPredictions**

[Overview](https://catboost.ai/docs/en/concepts/java-reference_catboostpredictions) · [copyRowMajorPredictions](https://catboost.ai/docs/en/concepts/java-reference_catboostpredictions__copyrowmajorpredictions) · [copyObjectPredictions](https://catboost.ai/docs/en/concepts/java-reference_catboostpredictions__copyobjectpredictions) · [get](https://catboost.ai/docs/en/concepts/java-reference_catboostpredictions__get) · [getObjectCount](https://catboost.ai/docs/en/concepts/java-reference_catboostpredictions__getobjectcount) · [getPredictionDimension](https://catboost.ai/docs/en/concepts/java-reference_catboostpredictions__getpredictiondimension)

**Models exported as code**

[C++](https://catboost.ai/docs/en/concepts/c-plus-plus-api_applycatboostmodel) · [Python](https://catboost.ai/docs/en/concepts/python-reference_apply_catboost_model)

## Objectives and metrics

[Overview](https://catboost.ai/docs/en/concepts/loss-functions) · [Variables used in formulas](https://catboost.ai/docs/en/concepts/loss-functions-variables-used) · [Regression](https://catboost.ai/docs/en/concepts/loss-functions-regression) · [Multiregression](https://catboost.ai/docs/en/concepts/loss-functions-multiregression) · [Classification](https://catboost.ai/docs/en/concepts/loss-functions-classification) · [Multiclassification](https://catboost.ai/docs/en/concepts/loss-functions-multiclassification) · [Multilabel Classification](https://catboost.ai/docs/en/concepts/loss-functions-multilabel-classification) · [Ranking](https://catboost.ai/docs/en/concepts/loss-functions-ranking)

## Model analysis

[Overview](https://catboost.ai/docs/en/concepts/model-analysis) · [Feature importance](https://catboost.ai/docs/en/concepts/fstr) · [ShapValues](https://catboost.ai/docs/en/concepts/shap-values) · [Feature analysis charts](https://catboost.ai/docs/en/concepts/feature-analysis-graph) · [Feature interaction](https://catboost.ai/docs/en/concepts/feature-interaction) · [Object importance](https://catboost.ai/docs/en/concepts/ostr)

## Data format description

**Input data**

[Overview](https://catboost.ai/docs/en/concepts/input-data) · [Columns description](https://catboost.ai/docs/en/concepts/input-data_column-descfile) · [Dataset in delimiter-separated values format](https://catboost.ai/docs/en/concepts/input-data_values-file) · [Dataset in extended libsvm format](https://catboost.ai/docs/en/concepts/input-data_libsvm) · [Pairs data](https://catboost.ai/docs/en/concepts/input-data_pairs-description) · [Custom quantization borders and missing value modes](https://catboost.ai/docs/en/concepts/input-data_custom-borders) · [Group weights](https://catboost.ai/docs/en/concepts/input-data_group-weights) · [Baseline](https://catboost.ai/docs/en/concepts/input-data_baseline)

[Graph data](https://catboost.ai/docs/en/concepts/input-data_graph-description)

**Output data**

[Overview](https://catboost.ai/docs/en/concepts/output-data) · [Model values](https://catboost.ai/docs/en/concepts/output-data_model-value-output) · [Features selection result](https://catboost.ai/docs/en/concepts/output-data_features-selection) · [Frequency Based Dictionary](https://catboost.ai/docs/en/concepts/output-data_frequency-based-dict) · [BPE Dictionary](https://catboost.ai/docs/en/concepts/output-data_bpe-dict) · [Objects strength](https://catboost.ai/docs/en/concepts/output-data_ostr) · [Metrics and time information](https://catboost.ai/docs/en/concepts/output-data_training-log) · [Profiler information](https://catboost.ai/docs/en/concepts/output-data_profiler)

[Metric](https://catboost.ai/docs/en/concepts/output-data_loss-function) · [Time information](https://catboost.ai/docs/en/concepts/output-data_time-info) · [stdout](https://catboost.ai/docs/en/concepts/output-data_stdout) · [Custom quantization borders and missing value modes](https://catboost.ai/docs/en/concepts/output-data_custom-borders) · [ROC curve points](https://catboost.ai/docs/en/concepts/output-data_roc-curve-points)

**Output data → Feature analysis**

[Overview](https://catboost.ai/docs/en/concepts/output-data_feature-analysis) · [Feature importance](https://catboost.ai/docs/en/concepts/output-data_feature-analysis_feature-importance) · [Feature interaction strength](https://catboost.ai/docs/en/concepts/output-data_feature-analysis_feature-interaction-strength) · [ShapValues](https://catboost.ai/docs/en/concepts/output-data_feature-analysis_shap-values)

## Parameter tuning

[Parameter tuning](https://catboost.ai/docs/en/concepts/parameter-tuning)

## Speeding up the training

[Speeding up the training](https://catboost.ai/docs/en/concepts/speed-up-training)

## Data visualization

[Overview](https://catboost.ai/docs/en/features/visualization) · [Jupyter Notebook](https://catboost.ai/docs/en/features/visualization_jupyter-notebook) · [TensorBoard](https://catboost.ai/docs/en/features/visualization_tensorboard)

## Algorithm details

**How training is performed**

[Overview](https://catboost.ai/docs/en/concepts/algorithm-main-stages) · [Preliminary calculation of splits](https://catboost.ai/docs/en/concepts/algorithm-main-stages_pre-count) · [Transforming categorical features to numerical features](https://catboost.ai/docs/en/concepts/algorithm-main-stages_cat-to-numberic) · [Transforming text features to numerical features](https://catboost.ai/docs/en/concepts/algorithm-main-stages_text-to-numeric) · [Transforming embedding features to numerical features](https://catboost.ai/docs/en/concepts/algorithm-main-stages_embedding-to-numeric) · [Choosing the tree structure](https://catboost.ai/docs/en/concepts/algorithm-main-stages_choose-tree-structure) · [Bootstrap options](https://catboost.ai/docs/en/concepts/algorithm-main-stages_bootstrap-options) · [Unbiased boosting](https://catboost.ai/docs/en/concepts/algorithm-main-stages_fighting-biases)

[Quantization](https://catboost.ai/docs/en/concepts/quantization) · [Overfitting detector](https://catboost.ai/docs/en/concepts/overfitting-detector) · [Recovering training after an interruption](https://catboost.ai/docs/en/features/snapshots) · [Missing values processing](https://catboost.ai/docs/en/concepts/algorithm-missing-values-processing) · [Score functions](https://catboost.ai/docs/en/concepts/algorithm-score-functions)

## FAQ

[FAQ](https://catboost.ai/docs/en/concepts/faq)

## Educational materials

[Tutorials](https://catboost.ai/docs/en/concepts/tutorials) · [Reference papers](https://catboost.ai/docs/en/concepts/educational-materials-papers) · [Videos](https://catboost.ai/docs/en/concepts/educational-materials-videos)

## Development and contributions

[Development and contributions](https://catboost.ai/docs/en/concepts/development-and-contributions)

## Contacts

[Contacts](https://catboost.ai/docs/en/concepts/contacts)
