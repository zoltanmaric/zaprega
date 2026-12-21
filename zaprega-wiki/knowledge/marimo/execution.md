# Designing a reactive notebook

## What should rerun?

Design each cell to give the same result and effects on repeat execution with the same inputs. Prefer a downstream expression over callbacks or shared state. Extract repeated calculations into functions. [User guide recommendations](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/best_practices.md)

Sketch the dependencies before arranging the page. Put the question and chart first if that helps the reader. marimo infers execution order from Python names. Give each global one defining cell. Use `_temporary` names for cell-local work. Derive a new table instead of changing an upstream one in place. A mutation in a different cell can leave a plot stale. [Running cells](sources.md#execution)

| Change | Work that should run | How to arrange the cells |
| --- | --- | --- |
| New input revision | Read, validate and summarise again | Make the revision an explicit input to the reader. Replacing a file at the same path can go unnoticed. |
| New period | Filter the loaded rows and rebuild the chart | Read the period control downstream of its definition. For an expensive query, submit the parameters together with a [form](sources.md#execution). |
| New chart selection | Retrieve detail from the same filtered rows | Keep the chart reference out of the reader and summary. Read the selection in a separate cell. |

For expensive work, choose [which event should trigger it](widgets.md#which-change-should-start-the-work) and [what to defer](sources.md#execution).

- To explore several parameter changes before submitting, use a form. For a separate explicit run, display `go_button = mo.ui.run_button()` and guard the costly cell with `mo.stop(not go_button.value)`.
- To postpone rendering a hidden tab, use `mo.lazy(component)`. To postpone the query too, pass a function that builds the component, such as `mo.lazy(build_report)`. Calling `build_report()` first pays the cost immediately.
- During editing, lazy execution marks dependent cells stale. Rerun them before quoting a result.

### What if an input disappears?

Deleting a defining cell removes its globals. Disabling it blocks dependent cells too. An interrupt cancels queued descendants. Check the dependency graph before chasing an empty output. A reference can be as small as a type annotation or an import. A quoted annotation can change that dependency. [Execution rules](sources.md#execution)

If a control updates another control in one direction, create the second downstream. For example, derive available instruments from the chosen site. Rebuilding the instrument selector can reset the choice. Show the current choice next to the result. For a history of past selections or two sliders that must update each other, [reactive state](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/state.md) provides a getter and setter. Keep the getter global. By default a setter schedules other cells reading the getter and skips the calling cell. Put linked controls in separate cells and check that updates settle.

### When is a cached result still valid?

Pass the data revision into the calculation. Check that revisiting a revision reuses the result and replacing it changes the result. See [cache keys and file watchers](api.md#what-invalidates-a-saved-result) for inputs marimo cannot infer.

For a [Kedro project](../kedro/development.md#debugging-from-a-real-input), load the saved datasets for one run in the project environment. Show the dataset versions and coverage above the chart. Keep fitting and publishing out of the interactive path. If an exploratory calculation becomes a feature or acceptance check, [share it with the pipeline](../../guides/mlops/data.md#what-can-a-scan-tell-us-at-prediction-time).

## From a heatmap to records

Which channels missed a scheduled reading? Start with the expected slots and join the observations onto them. Counting nulls in the observations alone misses absent rows. Check for duplicate keys before joining.

Use [Plotly points](sources.md#plotly-selections) to identify groups. Map all selected coordinate pairs to the filtered input rows. A single square for channel A on the day shift can represent two slots, one zero and one missing. Its count is one gap. Returning only the missing row loses the denominator. Selecting a second square should include both groups. If the analysis needs just one, require exactly one key. On clearing, use `mo.stop` to suppress the detail until another selection.

This assumes the axes identify groups uniquely. For a time series, keep the full date and UTC interval key behind a local hour label. For a batch report, keep the batch and sample IDs behind each category. Two records can share a displayed label. Use a lookup from the plotted group to its members when labels lose information.

## What should travel with a finding?

Record the input revision, filters, selected keys, numerator and denominator. For example, if one method returned 98 predictions and another returned 100, compare errors on matched IDs and report the two omissions separately. Inspect the omitted IDs before interpreting a lower error.

- **Repeat the calculation.** Use [app or cell replay](api.md#how-can-i-replay-just-the-calculation) to inject the selected keys and check the returned record IDs. This bypasses the gesture. [Replay checks](sources.md#replay-and-sharing)
- **Let someone explore.** Use `marimo run notebook.py` with access to the same inputs. Test selection, clearing and changing the upstream filter in the live app.
- **Preserve a view.** Export the current view from the editor with the selection and counts visible. A [static HTML snapshot](sources.md#replay-and-sharing) cannot rerun Python for a different group.
