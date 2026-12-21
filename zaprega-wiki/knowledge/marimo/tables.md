# Exploring an unfamiliar table

Start with one question about a row. Does it describe an interval, an individual sample or a repeat measurement? Check the units, candidate key, missing values and number of records per key before comparing groups. A repeated ID may be a valid replicate. Dropping it can change the question.

## Which rows reach the next cell?

Display a DataFrame as the last expression in a cell. In the [column explorer](sources.md#tables-and-queries), look for gaps, unexpected categories and long tails. Open the row viewer to inspect a suspicious value alongside its ID and units. Use the chart builder to try a distribution split by group. The column explorer's chart shortcut adds Python code to the notebook. It needs Altair and, for large inputs, VegaFusion. The row viewer also works in app mode. Save the charts readers need as cells because the editor's chart builder and column explorer are absent there. Display formatting can round a number without changing its value or its download.

| Question | Create and display in one cell | Read in a later cell |
| --- | --- | --- |
| What if I filter, group or sort? | `trial = mo.ui.dataframe(df)` then `trial` | `trial.value` holds the transformed frame. Use [`lazy=True`](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/dataframes/dataframe.py#L147) to wait for Apply. Preserve the generated code for repeatable transformations. |
| Which individual records look odd? | `picked = mo.ui.table(df)` then `picked` | `picked.value` holds selected rows. With no selection the tested pandas table returned zero rows. |
| Which observations lie in this region? | Wrap an Altair scatter plot in `mo.ui.altair_chart(plot)` | Inspect `chart.value` after assigning the widget to `chart`. For an aggregate mark, [recover the source keys](execution.md#from-a-heatmap-to-records). |

For a single measurement in a wide table, use `selection="single-cell"` or `"multi-cell"`. These return [cell records](sources.md#tables-and-queries) with row, column and value. Row modes return selected rows. Keep a domain ID visible with `freeze_columns_left`. Inspect the visible columns and `max_columns` before assuming a field is missing. Use `show_column_summaries`, `style_cell`, `hover_template` and the built-in search, pagination and download controls before building a custom grid. [Table options](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/table.py#L566-L608)

A table sorted to put extremes first can still have an empty selection. Keep the population and the selected records in different variables. Label both counts. If the question concerns every filtered record, feed the transformed frame into the calculation.

## Did the readings change or did the mix change?

Show counts and outcomes overall and by group together with `mo.vstack`. Reweight groups to a common mix before attributing an overall difference to a change within groups. In the [sample mix check](sources.md#replay-and-sharing), the overall ranking reversed even though every within-group difference stayed fixed. When a group disappears, leave its comparison open.

Try the same check on errors by hour and region, or measurements by batch and instrument. Compare like groups, show their sizes and check how many independent units contributed. Repeated readings of one sample tell you less about variation across samples than readings of different samples.

## When the table is too large

The [Files panel](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/working_with_data/remote_storage.md) recognises storage objects such as fsspec filesystems. Check which connection and root the copied URL belongs to. For databases, expand the schema in Data Sources if autocomplete is empty. Warehouses can skip costly discovery. An Iceberg catalog lets you find a table. Load it before querying it as a frame.

Use a [SQL cell](sources.md#tables-and-queries) to count records by group and period before moving detail into Python. Query just the columns and keys needed for the selected group. A small preview can establish the shape of the data. Use the full eligible population to measure missingness or rare events. Check [runtime.sql_default_limit](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_config/config_schema.py) before counting returned rows. A result limit changes which rows reach Python. A page size only changes how many you see.

With `marimo[sql]`, give a SQL cell's output a public name so another cell can use it. A database table takes precedence over a local frame of the same name. Check the connection and use distinct names. For DuckDB, choose `native` to chain relations lazily. Choose `pandas` or `polars` explicitly when the next operation depends on that API. With `auto`, installing Polars can change the result type.

For a changing source, show the revision returned. A button or a timer referenced in a SQL comment such as `-- {refresh}` makes refresh part of the graph. The [timer recipe](https://github.com/marimo-team/marimo/blob/0.26.1/docs/recipes.md#run-a-cell-on-a-timer) requires autorun.

If a reader can supply a value, bind it in a Python database call. For instance, DuckDB accepts `duckdb.sql("SELECT * FROM df WHERE batch = ?", params=[batch.value])`. Choose column names from a fixed list. See [rerun controls](execution.md#what-should-rerun) when the query is costly.

Keep the query literal inline as the sole positional argument. Use `params=` with `duckdb.sql` and `parameters=` with `duckdb.execute`. Moving the text into a separate variable can hide the dependency on `df` even though the query still works. [Compiler check](sources.md#tables-and-queries)
