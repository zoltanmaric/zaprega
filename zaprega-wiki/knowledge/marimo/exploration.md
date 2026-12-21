# What can we learn before fitting a model?

The [MLOps guide](../../guides/mlops/data.md) asks whether a parcel scan could have informed a prediction. Use marimo to vary one assumption at a time and see which rows and conclusions change. The workflow below applies the manual to that question. The examples use invented data.

## Start with the decision

Write down the prediction time, the unit being predicted and when its outcome becomes known. Display these next to the input revision and counts with [dynamic Markdown](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/outputs.md#markdown). Keep a fixed training sample for exploration. Reserve later observations for the [predictive comparison](../../guides/mlops/release.md).

| Question | View to build | Follow a surprising result |
| --- | --- | --- |
| Who is missing? | Compare expected IDs with observed IDs by route and day. Count duplicates before joining. | Select a gap and inspect the expected record, ingestion status and exclusions. A table of received scans alone hides missing parcels. |
| Is the tail real? | Pair a histogram with a scatter plot of receipt delay against time. Colour by source. | Select a cluster and inspect units, timestamps and repeated IDs. Compare the same range on another day before proposing a cutoff. |
| Does the relationship hold within groups? | Plot the outcome rate by delay band alongside group size. Split by route and weekday. | Hold the mix fixed as in the [batch example](tables.md#did-the-readings-change-or-did-the-mix-change). Check whether the same parcels appear on both sides of a split. |
| Was the feature available? | Move the decision time and show the selected record beside the latest event. | Inspect records that disappear when receipt time is enforced. Keep unavailable values distinct from zero. |
| Where does the model fail? | Join saved predictions and outcomes by ID and decision time. Plot signed errors against predictions and time. | Compare missed cases at a fixed alert budget. Show unresolved labels and unmatched predictions separately. |
| Has the system changed? | Compare successive windows on the same path, then replay identical IDs through training and serving. | A shift across windows and a mismatch on identical records lead to [different checks](../../guides/mlops/data.md#which-differences-matter). |

## Replay a cutoff

Run each block in its own cell. Minutes start at 08:00. One parcel has two scans. The later scan occurred at 08:55 and arrived at 09:10.

```python
import marimo as mo
import pandas as pd

scans = pd.DataFrame({"event": [35, 55], "received": [37, 70]})
```

```python
cutoff = mo.ui.slider(30, 80, value=60, label="Decision minute after 08:00")
cutoff
```

```python
known = scans.loc[(scans.event <= cutoff.value) & (scans.received <= cutoff.value)]
wait = None if known.empty else cutoff.value - known.event.max()
_text = "No scan available" if wait is None else f"{wait} minutes since scan"
mo.vstack([mo.md(f"**{_text}**"), mo.ui.table(known)])
```

At 09:00 the wait is 25 minutes. An event-only join gives five. Move from minute 69 to 70. The wait drops from 34 to 15 because the second record becomes available. At 36 even the first record is still in transit. This example includes receipts exactly at the cutoff. Check that convention against the actual decision process.

## What survives the investigation?

Save the input revision, question, controls and selected record IDs with the finding. Capture a counterexample and the smallest check that distinguishes it. Here the cutoff cases can become tests of one shared feature function. The [import rules](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/reusing_functions.md) allow a single top-level function in a Python notebook cell to depend on setup imports and other top-level definitions. Pass the cutoff as an argument. Once a pipeline needs that function, import the same project implementation into the notebook.

A correct replay establishes availability. To test predictive value, compare the feature against a baseline on the same held-out cases. Track the run and input identities with [MLflow](../mlflow/index.md). If a check must stop publication, put it on the [pipeline path](../kedro/catalog.md#enforcing-a-contract). A warning in an unopened notebook cannot stop a run.
