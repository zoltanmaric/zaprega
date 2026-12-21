# Which files enter the next batch?

`PartitionedDataset.load()` gives a mapping from relative partition IDs to **loader functions**. The node can select partitions before opening files. The listing is cached until release. A configured filename suffix is removed from the ID. With lazy saving, callable partition outputs execute during save, after the node hook. A successful function return therefore cannot establish that the files were written. Reusing an existing partition ID may overwrite its data. [Partition model](https://docs.kedro.org/en/1.8.0/catalog-data/partitioned_and_incremental_datasets/) · [Partition recipes](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_use_partitioned_and_incremental_datasets/)

`IncrementalDataset` returns the **loaded values** for partitions beyond a checkpoint. If there are no new partitions it returns an empty dictionary. By default it compares string IDs with `operator.gt`. Choose IDs that sort in processing order if that is the intended policy. Loading data does not advance the checkpoint. A downstream node declares `confirms` and can defer acknowledgement until validation and output writes succeed. Only one node may confirm a given dataset in a pipeline. For a replay, the checkpoint can be forced. A later correction to an older partition requires its own revision or reprocessing policy. [Incremental checkpoints](https://docs.kedro.org/en/1.8.0/catalog-data/partitioned_and_incremental_datasets/)

## A late file below the checkpoint

A local check with `kedro-datasets` 10.0.0 used text files whose names were their partition IDs. Each read used a fresh adapter with the default comparison.

| Action | IDs returned on the next load |
| --- | --- |
| Supply `01` and `03` | `01`, `03` |
| Read again before confirmation | `01`, `03` |
| Confirm that batch, then add `02` | None |
| Add `04` | `04` |

The checkpoint records the last ID, so the gap at `02` is invisible to the next comparison. An empty batch can coexist with an unread file. If IDs can arrive out of order, use `PartitionedDataset` to select from the listing against a record of what was accepted. [Checkpoint model](https://docs.kedro.org/en/1.8.0/catalog-data/partitioned_and_incremental_datasets/)

A custom `checkpoint.comparison_func` controls which IDs qualify. Confirmation still chooses the last ID in the sorted listing. With a numeric comparator and partition IDs `1`, `2`, and `10`, confirmation recorded `2` and the next load returned `10` again. Use sortable IDs, such as zero-padded sequence numbers, when a single checkpoint represents all earlier files. [Checkpoint configuration](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_use_partitioned_and_incremental_datasets/#how-to-configure-incremental-dataset-checkpoints) · [Release check](sources.md#capability-audit)

## Will a rejected file be retried?

It depends on whether the confirming node succeeds. In a separate local test, a [validation node](catalog.md#enforcing-a-contract) read valid file `01` and invalid file `03`. Its consumer returned the accepted IDs and declared `confirms` on the input dataset.

| Validation outcome | Checkpoint | Next load |
| --- | --- | --- |
| Raised an error before the consumer could run | None | Both files |
| Filtered out `03` and passed only `01` to the consumer | `03` | Empty |

Confirmation covered the input batch, including the filtered file. To retry invalid files, either stop the batch before confirmation or record the rejects for separate processing. [Test scope](sources.md)
