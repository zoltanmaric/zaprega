# ML Metadata

ML Metadata (MLMD) records what ran in a machine learning workflow and how its inputs and outputs connect. Use it with TensorFlow Extended (TFX) or independently to investigate a model's history.

- [What should a trainer write?](store.md) Register types, write related run metadata atomically, group records in an experiment and choose persistent storage.
- [Which models used a suspect dataset?](lineage.md) Query a bounded upstream or downstream graph from an artifact or execution. Separate declarations from reported use, check a proposed cache hit and see why an experiment query misses an input.
- [What did the guide demonstrate?](sources.md) Compare the nine-step example and remote server instructions with the 1.15.0 schema, query methods and server configuration.

For the wider question of what to keep for recovery, see the [MLOps guide](../../guides/mlops/index.md).
