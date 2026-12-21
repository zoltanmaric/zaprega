# ML Metadata evidence

Read the English [TFX ML Metadata guide](https://www.tensorflow.org/tfx/guide/mlmd), updated 6 September 2024, from the introduction through Resources, including all code blocks. The [store walkthrough](store.md) covers backend choices, registration, updates, grouping, filters and gRPC. The [lineage walkthrough](lineage.md) applies its retrieval and reuse cases to two illustrative fits.

## Static checks against ML Metadata 1.15.0

- The [event definition](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/proto/metadata_store.proto#L238-L277) separates the declarations actually written in the example from other event types. The [context relationships](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/proto/metadata_store.proto#L447-L462) confirm `Association`, despite the word “assertions” in step 9.
- The [Python store](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/metadata_store/metadata_store.py#L1882-L1935) provides lookups by either endpoint. Neither lookup establishes which event kinds an integration emits.
- The tagged store also exposes [`get_lineage_subgraph`](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/metadata_store/metadata_store.py#L815-L860) for the article's graph queries and [`put_execution`](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/metadata_store/metadata_store.py#L641-L679) for writing the run and its links together. The [direction filter](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/metadata_store/rdbms_metadata_access_object.cc#L467-L519) includes more than reported use.
- The [server fallback](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/metadata_store/metadata_store_server_main.cc#L388-L410) selects a fake database without a connection configuration. The per-request lifetime comes from the article. No server, migration or training job was run.

Scope excludes the linked tutorials, filtering manual, cloud setup guides and diagram contents. [Topic index](index.md)
