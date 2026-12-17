# What travels with an MLflow model?

The `MLmodel` file describes one or more **flavors**, ways to load the same package. A native loader restores framework methods. The Python function flavor (PyFunc) gives serving tools a common `predict` interface. Check which flavors the package contains before choosing a loader. [Model format](https://mlflow.org/docs/latest/ml/model/#storage-format)

## Do I need probabilities or labels?

A scikit-learn classifier can expose `predict_proba` through the native loader. Calling that method on the PyFunc wrapper can fail. For a service, define what `predict` returns and test it through the wrapper. A custom `PythonModel` can load a lookup table once in `load_context` and apply it to each batch in `predict`. [Classifier example](https://mlflow.org/docs/latest/ml/traditional-ml/tutorials/creating-custom-pyfunc/notebooks/override-predict/) · [PythonModel](https://mlflow.org/docs/latest/ml/model/python_model/#define-a-custom-pythonmodel)

## Can the destination load it offline?

- **Runtime.** Even when a caller sends pandas rows, the [Spark flavor](https://mlflow.org/docs/latest/ml/traditional-ml/sparkml/) still needs Spark. Test the recorded environment on the destination.
- **Weights.** Logging a local Transformers checkpoint by path saves memory while copying weights. With `save_pretrained=False`, MLflow records a Hub repository and revision and needs access at load time. For the open-source registry, persist weights with `persist_pretrained_model` before registration. Unity Catalog registration handles this step automatically. [Large models](https://mlflow.org/docs/latest/ml/deep-learning/transformers/large-models/#registering-reference-only-models-for-production)
- **Adapters.** The [Diffusers flavor](https://mlflow.org/docs/latest/ml/deep-learning/diffusers/) stores LoRA adapter weights and looks up the base model separately. Test a cold start without the training machine’s cache.

**Pin components too.** The [multi-model tutorial](https://mlflow.org/docs/latest/ml/traditional-ml/tutorials/serving-multiple-models-with-pyfunc/notebooks/MME_Tutorial/) loads a model per weekday using `/latest`. Restarting the same wrapper can load different components. Its signature also defaults `dow` to 1 (Tuesday). Test what happens when the request omits the day.

## Does loading run supplied code?

[Models From Code](https://mlflow.org/docs/latest/ml/model/models-from-code/) saves readable Python scripts. Review them before logging or loading because those steps execute code. A pickle-free file can still depend on executable Python. The [loading controls](https://mlflow.org/docs/latest/ml/tracking/pickle-free-models/#global-configuration-to-refuse-model-code-execution) vary by release and runtime, including exceptions on Databricks.

[Check the serving contract](ml-serving.md) · [Sources](sources.md)
