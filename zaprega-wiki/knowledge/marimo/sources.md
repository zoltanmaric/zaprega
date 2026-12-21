# marimo 0.26.1 manual and checks

Reviewed 2026-12-21 against the [release source](https://github.com/marimo-team/marimo/tree/9fcf34d611ce4dcd3bac728fdef514499f0e1fe0/docs). The [manual navigation](https://github.com/marimo-team/marimo/blob/0.26.1/mkdocs.yml#L79-L310) names 200 distinct local Markdown files. The [published manual](https://docs.marimo.io/) can move ahead of this edition.

## Coverage

Compared the navigation with all 232 Markdown files under `docs/`. The reading included the 200 linked files and the 32 others. Of those 32, 25 are examples reached through the [examples index](https://github.com/marimo-team/marimo/blob/0.26.1/docs/examples/index.md). Four cover islands, MkDocs, the playground and Community Cloud. The other three are a 404 page, an assistant prompt and a documentation app README. The prompt and legacy sharing pages are weak evidence for current API signatures or hosted service availability.

| Material | Markdown files | Additional evidence |
| --- | ---: | --- |
| Getting started, configuration, migration, editing, agents, package management, debugging, linting, tests and CLI | 66 | [CLI entry point](https://github.com/marimo-team/marimo/blob/0.26.1/docs/cli.md) expanded through the installed Click command tree, including 34 visible help entries |
| API and examples | 97 | [API reference](https://github.com/marimo-team/marimo/tree/0.26.1/docs/api), generated settings and embedded Python examples |
| Deployment, publishing, exports, extensions, integrations, apps, WASM and security | 47 | [Publishing guides](https://github.com/marimo-team/marimo/tree/0.26.1/docs/guides/publishing) and [security model](https://github.com/marimo-team/marimo/blob/0.26.1/docs/security.md) |
| Overview, FAQ, recipes, data, execution, reuse, outputs, state and supporting pages | 22 | [Six documentation apps](https://github.com/marimo-team/marimo/tree/0.26.1/docs/apps) and the [script examples](https://github.com/marimo-team/marimo/tree/0.26.1/examples/running_as_a_script) |

Resolved 109 API directives to 108 distinct objects in the tagged Python source. Inspected their documentation and the 35 distinct Python files named by the manual's embed directives. The [configuration generator](https://github.com/marimo-team/marimo/blob/0.26.1/docs/config_reference.py) produced 21 categories with 224 option headings. Counts refer to source files and generated entries, not rendered URLs or inherited members.

The review covers the text, code and generated reference material. It excludes a review of every screenshot, video, external article, cloud service and third-party dependency. The checks below use synthetic data. They exercise selected Python paths. Browser gestures, remote deployments and live agent pairing remain unverified.

## Execution

[Running cells](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/reactivity.md#how-marimo-runs-cells) defines dependencies by names. The [FAQ](https://github.com/marimo-team/marimo/blob/0.26.1/docs/faq.md#how-does-marimo-treat-type-annotations) covers annotations. The manual's consistency claim assumes the graph can see the change. Cross-cell mutation is an explicit exception. [Interactions](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/interactivity.md#how-interactions-run-cells) rerun readers of a global control. [Expensive notebooks](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/expensive_notebooks.md) separates delaying execution, submitting inputs and delaying rendering.

The [expensive notebooks guide](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/expensive_notebooks.md#disable-autorun-on-startup) describes automatic startup. In this release the [schema](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_config/config_schema.py#L139-L160) and `marimo config show --show-sources` gave `auto_instantiate = false` for editing and `on_cell_change = "autorun"`. Opening a notebook and changing a cell have separate defaults.

## Tables and queries

The [DataFrame guide](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/working_with_data/dataframes.md) distinguishes transformations from selections. With pandas 3.1.2, a new transformer returned all three input rows. A new table returned an empty frame with the same columns. Setting `initial_selection=[1]` returned just the second row. For the [cell selection modes](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/table.py#L1076), a pandas frame with values 1 and 9 returned a list of `TableCell` records. Selecting row 1 in column v gave the value 9. Selecting both gave 1 and 9.

[Slider inference](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/input.py#L363) on that column gave bounds 1 and 9. A dropdown inferred both ID labels. The range slider accepted deferred updates. The installed signatures included `debounce` for both numeric sliders and omitted it for date, datetime and date range. The setting's effect on gestures was checked only in documentation.

The [data explorer](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/data_explorer.py#L93) accepted a two-row Polars 1.39.3 frame. Its Python value mapped x and y to the two column names. A reader expecting a full chart specification would lose the mark and other properties.

The [SQL guide](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/working_with_data/sql.md#bind-values-with-parameters) specifies when marimo can discover a frame reference. With DuckDB 2.0.1 and SQLGlot 30.41.0, a bound value containing an apostrophe matched one row. In separate checks of the [cell compiler](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_ast/compiler.py), an inline literal query with keyword parameters registered `df` for both `duckdb.sql` and `duckdb.execute`. Moving the query to a variable or passing the second argument positionally to `execute` lost that reference.

## Linked charts

With marimo 0.26.1, Altair 6.4.0 and pandas 3.1.2, a scatter plot and a layered scatter and line plot both started with [an empty widget value](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/altair_chart.py#L706). [Applying the selection](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/altair_chart.py#L749) to the input retained all three rows. Sending an interval of 1.5 to 2.5 to the Python converter selected x = 2 from 1, 2 and 3. Clearing restored the initial difference. This check bypassed the browser.

## Plotly selections

The DataFrame overview describes chart selections as subsets. For Plotly, inspect the [wrapper](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/plotly.py#L435-L493) before assuming a row format. With Plotly 7.2.0, an empty heatmap selection gave an empty list. Injecting a point into the Python converter returned one point dictionary. A range spanning both columns produced two points, each with coordinates, a count and a trace number. Clearing returned an empty list. The [plotting guide](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/working_with_data/plotting.md) describes separate selection mechanisms for Matplotlib and Altair.

## Replay and sharing

Converted the [three original probes](https://github.com/zoltanmaric/zaprega/tree/488fcd9a95cc1352a1d62625a7699df3501a3a44/zaprega-wiki/knowledge/marimo) with `marimo convert` after marking the fences as `{python}`. Plain Python fences in the cutoff page passed strict lint but exposed only `mo`. The [documented executable fence](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/editor_features/watching.md#L155-L172) also worked. Ran `marimo check` and [App.run](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_ast/app.py#L666) with defaults and replacements.

- [Cutoff](exploration.md#replay-a-cutoff) gave no wait at minute 36 and waits of 25, 34 and 15 at minutes 60, 69 and 70.
- [Sample mix](tables.md#did-the-readings-change-or-did-the-mix-change) gave means of 3 and 10 at nine high readings in B, then 3 and 2 at one. At zero the high B group disappeared. Replacing just the slider when it shared a cell with imports raised `IncompleteRefsError`. Moving it into its own cell allowed the override.
- [Heatmap](execution.md#from-a-heatmap-to-records) produced no detail definition on startup, two rows for either key and four for both. The check supplied keys directly. [Static HTML](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/exporting/static_html.md) preserves a view without a running kernel.

### Is an export current?

The [session cache](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_export/_session_cache.py) checks code and script metadata. Changing external inputs or arguments alone can leave a preview unchanged. The [export command](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_cli/export/commands.py) can write a file before reporting failure. Check both the exit status and the data revision in the result. The [sharing guide](sharing.md) distinguishes directory, single-file and offline exports.

## Agent commands

The installed `marimo pair docs` exposed three [guidance topics](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_cli/pair/commands.py#L615), including advice to keep setup import-only where possible. The [execute command](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_cli/pair/commands.py#L304-L306) requires one of `-c` and `-f`. A notebook ID alone failed before contacting a kernel.

## Test discovery

The [pytest guide](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/testing/pytest.md#L45) gives the singular `runtime.reactive_test`. The [schema](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_config/config_schema.py#L151) and [kernel](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_runtime/kernel_lifecycle.py) use **runtime.reactive_tests**. The installed CLI reported true by default and false with `MARIMO_RUNTIME_REACTIVE_TESTS=false`. A notebook passed strict lint while pytest 9.2.0 collected only [two of three intended tests](testing.md#why-did-pytest-miss-a-test).
