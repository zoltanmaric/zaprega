# Exploring an unfamiliar table

Start with one question about a row. Does it describe an interval, an individual sample or a repeat measurement? Check the units, candidate key, missing values and number of records per key before comparing groups. A repeated ID may be a valid replicate. Dropping it can change the question.

## Which rows reach the next cell?

Display a DataFrame as the last expression in a cell. In the [column explorer](sources.md#tables-and-queries), look for gaps, unexpected categories and long tails. Open the row viewer to inspect a suspicious value alongside its ID and units. Use the chart builder to try a distribution split by group. The column explorer's chart shortcut adds Python code to the notebook. It needs Altair and, for large inputs, VegaFusion. The row viewer also works in app mode. Save the charts readers need as cells because the editor's chart builder and column explorer are absent there. Display formatting can round a number without changing its value or its download.

| Question | Create and display in one cell | Read in a later cell |
| --- | --- | --- |
| What if I filter, group or sort? | `trial = mo.ui.dataframe(df)` then `trial` | `trial.value` holds the transformed frame. Copy the generated code into a cell once the definition matters. |
| Which individual records look odd? | `picked = mo.ui.table(df)` then `picked` | `picked.value` holds selected rows. With no selection the tested pandas table returned zero rows. |
| Which observations lie in this region? | Wrap an Altair scatter plot in `mo.ui.altair_chart(plot)` | Inspect `chart.value` after assigning the widget to `chart`. For an aggregate mark, [recover the source keys](execution.md#from-a-heatmap-to-records). |

A table sorted to put extremes first can still have an empty selection. Keep the population and the selected records in different variables. Label both counts. If the question concerns every filtered record, feed the transformed frame into the calculation.

## Did the readings change or did the mix change?

Try this synthetic example in a notebook with pandas. Each row represents a reading. The slider changes the share of high-range readings in B. Put each block in its own cell.

```python
import marimo as mo
import pandas as pd
```

```python

high = mo.ui.slider(0, 10, value=9, label="High-range rows in B")
high
```

```python
df = pd.DataFrame({
    "batch": ["A"] * 10 + ["B"] * 10,
    "range": ["low"] * 9 + ["high"] + ["low"] * (10 - high.value) + ["high"] * high.value,
    "reading": [2] * 9 + [12] + [1] * (10 - high.value) + [11] * high.value,
})
df
```

```python
overall = df.groupby("batch").reading.agg(["size", "mean"])
within = df.groupby(["range", "batch"]).reading.agg(["size", "mean"])
mo.vstack([overall, within])
```

At nine, B averages 10 and A averages 3. Yet B reads one unit lower in each range. Set the slider to one to match the mix. B now averages 2. At zero, B has no high-range observations. Leave that comparison open. A zero mean would invent evidence.

Try the same check on errors by hour and region, or measurements by batch and instrument. Compare like groups, show their sizes and check how many independent units contributed. Repeated readings of one sample tell you less about variation across samples than readings of different samples.

## When the table is too large

The [Files panel](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/working_with_data/remote_storage.md) recognises storage objects such as fsspec filesystems. Check which connection and root the copied URL belongs to. For databases, expand the schema in Data Sources if autocomplete is empty. Warehouses can skip costly discovery. An Iceberg catalog lets you find a table. Load it before querying it as a frame.

Use a [SQL cell](sources.md#tables-and-queries) to count records by group and period before moving detail into Python. Query just the columns and keys needed for the selected group. A small preview can establish the shape of the data. Use the full eligible population to measure missingness or rare events. Check [runtime.sql_default_limit](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_config/config_schema.py) before counting returned rows. A result limit changes which rows reach Python. A page size only changes how many you see.

With `marimo[sql]`, give a SQL cell's output a public name so another cell can use it. A database table takes precedence over a local frame of the same name. Check the connection and use distinct names. For DuckDB, choose `native` to chain relations lazily. Choose `pandas` or `polars` explicitly when the next operation depends on that API. With `auto`, installing Polars can change the result type.

For a changing source, show the revision returned. A button or a timer referenced in a SQL comment such as `-- {refresh}` makes refresh part of the graph. The [timer recipe](https://github.com/marimo-team/marimo/blob/0.26.1/docs/recipes.md#run-a-cell-on-a-timer) requires autorun.

If a reader can supply a value, bind it in a Python database call. For instance, DuckDB accepts `duckdb.sql("SELECT * FROM df WHERE batch = ?", params=[batch.value])`. Choose column names from a fixed list. See [rerun controls](execution.md#what-should-rerun) when the query is costly.

Keep the query literal inline as the sole positional argument. Use `params=` with `duckdb.sql` and `parameters=` with `duckdb.execute`. Moving the text into a separate variable can hide the dependency on `df` even though the query still works. [Compiler check](sources.md#tables-and-queries)
