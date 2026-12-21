# What should a trainer write?

Suppose a trainer runs twice on Monday. A type describes what both runs have in common. A separate execution ID for each attempt lets you ask which one produced a particular model.

## Follow one write through the store

In the [guide's training example, steps 1–8](https://www.tensorflow.org/tfx/guide/mlmd#integrate_ml_metadata_into_your_ml_workflows), the writer does four things.

1. Register `DataSet` and `SavedModel` artifact types and a `Trainer` execution type. The type defines the property names and their value types. The dataset's day is an integer and its split is a string.
2. Store one dataset artifact with its URI, day and split. Keep the returned ID. Looking up artifacts by URI can return several records. A property filter can narrow the results to the relevant day.
3. Store the running trainer and link its ID to the dataset ID with an event. Register the model with its URI, version and name, then link it to the same run with another event. Check [what those event types establish](lineage.md).
4. Write the trainer again with its returned ID and the example's `state` property set to `COMPLETED`. A second attempt would need its own ID to preserve the first history.

A later question about the TensorFlow version requires additional evidence. The trainer type shown here records only state. Include the version and relevant parameters when recording the run if they must be recoverable.

## Can a partial write leave orphan metadata?

The guide's example uses separate writes. In ML Metadata 1.15.0, [`MetadataStore.put_execution`](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/metadata_store/metadata_store.py#L641-L679) writes an execution, its artifacts and events, and their context links atomically. Use a known execution ID to update that run. Reuse an existing context when appropriate. The transaction covers metadata in the store, so the writer still has to ensure that the referenced model or dataset exists.

## Which records belong to the experiment?

[Step 9](https://www.tensorflow.org/tfx/guide/mlmd#integrate_ml_metadata_into_your_ml_workflows) defines an `Experiment` context type and creates `exp1` with a note. Context names are unique within their type. An **attribution** joins the model to the context. An **association** joins the trainer to it. The [schema](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/proto/metadata_store.proto#L447-L462) shows the two different ID pairs.

`get_artifacts_by_context` finds the model. The dataset lacks that attribution. To find the declared training data, follow events from the trainer. To restrict a search to experiments named `exp1`, filter on the adjacent context's type and name. That filter examines one relationship at a time. [Data model and query examples](https://www.tensorflow.org/tfx/guide/mlmd#data_model)

## Why did the next client find nothing?

The [local example](https://www.tensorflow.org/tfx/guide/mlmd#metadata_storage_backends_and_store_connection_configuration) uses an in-memory SQLite database whose lifetime ends with the store. A file-backed SQLite connection can reopen the same file. The guide also shows MySQL and PostgreSQL connection settings, including certificate options.

With [remote gRPC](https://www.tensorflow.org/tfx/guide/mlmd#use_mlmd_with_a_remote_grpc_server), a client sends requests such as `PutArtifactType` through a service stub. Check the **server's** storage configuration. The guide warns that the default database lasts only one request. Its persistent example passes `--metadata_store_server_config_file` with a SQLite file path and open mode. Verify by reading the type from a second call and again after restart. [Server evidence and limits](sources.md)
