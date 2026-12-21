# Designing a reactive notebook

## What should rerun?

Sketch the dependencies before arranging the page. Put the question and chart first if that helps the reader. marimo infers execution order from Python names. Give each global one defining cell. Use `_temporary` names for cell-local work. Derive a new table instead of changing an upstream one in place. A mutation in a different cell can leave a plot stale. [Running cells](sources.md#execution)

| Change | Work that should run | How to arrange the cells |
| --- | --- | --- |
| New input revision | Read, validate and summarise again | Make the revision an explicit input to the reader. Replacing a file at the same path can go unnoticed. |
| New period | Filter the loaded rows and rebuild the chart | Read the period control downstream of its definition. For an expensive query, submit the parameters together with a [form](sources.md#execution). |
| New chart selection | Retrieve detail from the same filtered rows | Keep the chart reference out of the reader and summary. Read the selection in a separate cell. |

If a change is expensive, choose what to delay. [Execution controls](sources.md#execution) solve different problems.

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

Which channels missed a scheduled reading? Start with the expected slots and join the observations onto them. Counting nulls in the observations alone misses absent rows. Check for duplicate keys before joining. In this example the join has already left one gap.

Run `marimo edit gaps.py` in an environment with marimo and Plotly. Paste each block into a separate cell. The first cell holds the data. The second counts gaps and displays the chart. The last two translate the [selected points](sources.md#plotly-selections) back to records.

```python
import marimo as mo
import plotly.graph_objects as go

# Channel, shift, slot, reading
rows = [("A", "day", 1, 0), ("A", "day", 2, None),
        ("B", "day", 1, 3), ("B", "day", 2, 4)]
```

```python
_channels = ["A", "B"]
_gaps = [sum(c == _c and v is None for c, s, t, v in rows if s == "day")
         for _c in _channels]
chart = mo.ui.plotly(go.Figure(go.Heatmap(
    x=_channels, y=["day"], z=[_gaps], colorscale="Reds", zmin=0, zmax=2
)))
chart
```

```python
keys = {(p["x"], p["y"]) for p in chart.points}
```

```python
mo.stop(not keys, mo.md("Select one or more cells to inspect their slots."))
detail = [{"channel": c, "shift": s, "slot": t, "reading": v}
          for c, s, t, v in rows if (c, s) in keys]
mo.ui.table(detail)
```

Select A. Both slots matter. Slot 1 contains zero and slot 2 is missing, so the count is one out of two. Select both channels and expect four rows. Clear the selection and expect the prompt. Taking the last point would silently drop a channel. If the question only makes sense for one group, require exactly one key.

Here the axes carry unique group labels. For a time series, keep the full date and UTC interval key behind a local hour label. For a batch report, keep the batch and sample IDs behind each category. Two records can share a displayed label. Use a lookup from the plotted group to its members when labels lose information.

## What should travel with a finding?

Record the input revision, filters, selected keys, numerator and denominator. For example, if one method returned 98 predictions and another returned 100, compare errors on matched IDs and report the two omissions separately. Inspect the omitted IDs before interpreting a lower error.

- **Repeat the calculation.** Import the saved notebook's `app` and call `_, values = app.run(defs={"keys": {("A", "day")}})`. Inspect `values["detail"]`. Keeping `keys` alone in its cell lets the test replace just that step. This bypasses the gesture. [Replay checks](sources.md#replay-and-sharing)
- **Let someone explore.** Use `marimo run gaps.py` with access to the same inputs. Test selection, clearing and changing the upstream filter in the live app.
- **Preserve a view.** Export the current view from the editor with the selection and counts visible. A [static HTML snapshot](sources.md#replay-and-sharing) cannot rerun Python for a different group.
