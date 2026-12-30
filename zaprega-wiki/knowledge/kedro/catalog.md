# Storing, versioning and validating datasets

A catalog key names a value in the graph. Its entry chooses the adapter that will load or save it and can supply a path, reader and writer options, filesystem arguments and a credentials reference. Most file and service adapters ship in the separately versioned `kedro-datasets` package. This lets a function consume the same Python representation when its storage location changes. Keep the resolved entry and version with the run if the original bytes will matter later. [Data Catalog](https://docs.kedro.org/en/1.8.0/catalog-data/data_catalog/) · [Configuration recipes](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_configure_the_data_catalog/)

| Storage choice | What a later reader can recover |
| --- | --- |
| Undeclared intermediate | The runner can create a memory dataset. Values can be released after consumption. Name the intermediate in persistent storage if another process or a later inspection needs it. |
| File or table | A fresh reader can use the configured adapter and path. A subsequent overwrite can change what the same name returns. |
| `versioned: true` | With a supporting adapter, versions are stored under the configured path. Latest is the default on load. `--load-versions name:timestamp` selects an earlier version. `list_versions(full_path=False)` lists identifiers. |
| `CachedDataset` | Saves write through to the backing adapter. A same-process load can return an in-memory object that conceals changes made by serialization, such as a changed column type. Verify a fresh read when testing a handoff. |
| Transcoded dataset | Entries such as `table@spark` and `table@pandas` give two readers access to the same stored representation. The graph resolves dependencies on `table`. Inconsistent paths or two producers for the same base name break that interpretation. |

A Kedro timestamp identifies a stored version. A content digest identifies bytes. A record key identifies a member of the dataset. One cannot stand in for the others when answering which input produced a particular result. [Versioning in configuration](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_configure_the_data_catalog/) · [Cache and transcoding examples](https://docs.kedro.org/en/1.8.0/catalog-data/data_catalog_yaml_examples/) · [Catalog in Python](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_access_the_data_catalog_in_code/)

## Type the values of a multi-output node

Kedro uses the [output mapping](pipelines.md) to distribute values. The function
can return a plain dictionary with a `TypedDict` annotation. Its field names
match the keys of `outputs`. The catalog names can differ.

```python
class Outputs(TypedDict):
    table: DataFrame[Counts]
    summary: Summary
    title: str
```

Here `Counts` is a Pandera schema for a table of nonnegative counts.
`Summary` is a Pydantic model with a required integer total. The title is a
string. For a saved report, use a Pydantic reference with its location and
checksum. The file stays in its native format.

The annotation lets mypy check the shape of the return value. It cannot
check a count read at runtime. Validate the frame with `Counts.validate` or
a configured [catalog validator](#enforcing-a-contract). Construct the summary
as a model. At a JSON boundary, write `summary.model_dump(mode="json")` and
parse the loaded document with `Summary.model_validate`. A fresh read crosses
a new boundary even if the producer validated the original value.
[Local check and limits](sources.md#what-the-checks-establish)

## Keep a report alongside a table

A tool produces measurements for another calculation and an HTML report for a reader.
Give each its own [node output](pipelines.md). The following adapter test compared
serialized values. It tested an existing Polars adapter and made no performance
comparison. Use pandas by default for new tables.

| Catalog name | Value and adapter | What a fresh reader recovered in a local test |
| --- | --- | --- |
| `results` | Polars frame via `polars.EagerPolarsDataset` with `file_format: parquet` | The same row and a table preview |
| `summary` | Counts via `json.JSONDataset` | The same document and a JSON preview |
| `html` | Self-contained HTML via `text.TextDataset` | The same string. This adapter had no `preview()` method. |

A text adapter only saves the string. If the HTML links to local images or styles,
publish the files together with their relative paths intact. Keep an original ZIP
when the tool supplies one. A temporary worker path stops working when the worker
exits. Pass a reference once the reader can reach the durable copy.

Reopen each promised output from a fresh catalog and compare it with the original
value. Check [preview support](previews.md#check-saved-previews-in-ci) separately.
See the [test versions and limits](sources.md#what-the-checks-establish).

## Finding the effective entry

When many graph datasets follow one naming convention, use a dataset factory instead of generating catalog entries in Python. A pattern such as `outputs.{name}` can reuse `{name}` in its filepath and other configuration values. Use an explicit entry for an exception, such as a different path for `outputs.special`. Explicit entries take precedence. [Factory guide](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_use_dataset_factories/) · [Release check](sources.md#capability-audit)

Configured adapters are constructed on demand. A name can resolve through an explicit entry, a factory pattern, a single user catch-all, or the runner’s in-memory fallback. For overlapping factories, the most literal text wins, then the greater number of placeholders, then alphabetical order. The code and factory guides disagree on an unmatched name. With an empty 1.8.0 catalog, `catalog.get("absent")` returned `None`, while `catalog["absent"]` raised `DatasetNotFoundError`. The runtime fallback needs an explicit opt-in when calling `get()`. Use `kedro catalog describe-datasets` to distinguish explicit names, factory matches and defaults. Use `list-patterns` for precedence and `resolve-patterns` for the resulting configuration. A graph may contain a dataset that static inspection cannot list as a configured adapter. [Factory rules](https://docs.kedro.org/en/1.8.0/catalog-data/kedro_dataset_factories/) · [Factory inspection](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_use_dataset_factories/) · [Lazy construction](https://docs.kedro.org/en/1.8.0/catalog-data/lazy_loading/)

For a directory of files, [compare partition loaders with incremental checkpoints](partitions.md). A late file can sort below the saved checkpoint.

## Enforcing a contract

A catalog entry can declare a dotted `validator` pointing to an existing Pandera schema. By default the catalog checks on both load and save, so notebooks and non-pipeline callers using the catalog get the same contract. The long form chooses the operation, error or warning severity, and validation options. One validator is supported per entry. A class validator returns the data the next stage receives. A plain function may return `None` to pass the original through. Pandas and Polars are supported Pandera backends. [Dataset validation](https://docs.kedro.org/en/1.8.0/catalog-data/dataset_validation/)

When a check fails, `DataValidationError.failures` contains structured check failures. The underlying Pandera report is available through the exception cause, including its full failure cases. Keep affected record keys when reporting the error. A five-row preview or a validator configured to check only the head cannot establish that a whole batch passed. Explicit `validate_dataset` and `validate_catalog` return statuses including skipped and errored. An explicit validation **node** is appropriate when readers need to see the gate and consume its validated output. [Validation results](https://docs.kedro.org/en/1.8.0/catalog-data/dataset_validation/) · [Pandera alternatives](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/pandera/) · [Great Expectations gates](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/great_expectations/)

**Check the edge leaving a validation node.** The Pandera and Great Expectations examples place a validator with `outputs=None` before other nodes in a Python list. A consumer that reads the same raw input can still start independently. On Kedro 1.8.0, inspecting `Pipeline.node_dependencies` for that consumer returned no upstream validation node. Returning a dataset named `validated` and making the consumer read it produced the expected dependency. This matters when validation must stop a later write or checkpoint. [Pandera node example](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/pandera/#validating-inside-a-kedro-node) · [Great Expectations pipeline example](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/great_expectations/)

## Existing version systems

DVC can keep the data hash and path in Git while storing bytes elsewhere. Its stage definitions can track declared code, parameters and outputs for change-based reruns. Delta Lake uses transaction versions, and the guide loads a chosen version through the reader arguments. A Delta update performed inside a node bypasses Kedro dataset-save hooks. A completion signal can order downstream work but does not identify the changed rows. The Iceberg guide implements a custom adapter and selects the table snapshot with `scan_args.snapshot_id`. When using the adapter as printed, omit the example’s `table_type` key, which its constructor does not accept. Record the identifier that the chosen storage system actually reads. [DVC](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/dvc/) · [Delta Lake](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/deltalake_versioning/) · [Iceberg](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/iceberg_versioning/)
