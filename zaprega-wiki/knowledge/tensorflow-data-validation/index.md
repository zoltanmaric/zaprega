# TensorFlow Data Validation

TensorFlow Data Validation (TFDV) summarizes datasets, proposes a schema and reports deviations from expected values or distributions. Use it to investigate training batches and the inputs models receive in service.

- [How do I profile a new source?](statistics.md) Choose a reader, connect Arrow batches to Beam, run on Dataflow and check a country that disappeared in the totals.
- [Is the missing value an error?](schema.md) Review inferred shapes, distinguish presence from value count, sample rows with an unfamiliar payment code and allow a training label to be absent in service.
- [Has the population changed?](comparisons.md) Calculate categorical distance, choose a numerical comparison and separate training-serving skew from drift across training days.
- [What did the examples verify?](sources.md) Locate article coverage, the repeated skew note and the 1.15.1 checks for slice selection, environments and comparison arguments.

See the [MLOps guide](../../guides/mlops/index.md) for what to do with a validation result.
