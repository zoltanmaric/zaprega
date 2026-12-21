# marimo

[marimo](sources.md) is a reactive Python notebook for exploring data, writing reusable analyses and sharing interactive applications. A notebook can be a Python file that you edit, execute as a script, import in tests or serve as an app. Its cells form a graph. When an input changes, marimo follows the names that depend on it.

## Explore data

- [What should I investigate?](exploration.md) Follow a prediction from raw events to a feature, a comparison and a monitoring question. Decide which evidence belongs in a repeatable check.
- [Where do I start with an unfamiliar table?](tables.md) Profile columns, select individual cells or rows, transform a frame and check for a change in group mix.
- [How do I query larger inputs?](tables.md#when-the-table-is-too-large) Find remote files, control materialisation and keep a parameterised query reactive.
- [How do I link a plot to another view?](widgets.md#how-do-i-link-plots-and-tables) Choose between an Altair brush, a Matplotlib mask and Plotly points. Handle layers, transforms and empty selections.
- [Which records contributed to a mark?](execution.md#from-a-heatmap-to-records) Map selected groups to rows and replay the result without a browser.

## Build and maintain a notebook

- [Where should it run?](authoring.md) Choose dependencies, migrate notebooks, diagnose edits and recover unsaved cells.
- [Why did a cell run twice or stay stale?](execution.md) Trace dependencies, limit expensive work and recognise when state or caching can mislead.
- [Which control should I use?](widgets.md) Derive filters from columns, edit a matrix, delay updates during a drag or validate several inputs together.
- [How do I present or reuse a result?](api.md) Replay one cell or a whole notebook, check cache invalidation and recover missing outputs.
- [Can an agent inspect a live notebook?](authoring.md#when-does-an-agent-need-a-live-session) Use pairing, the scratchpad and built-in guidance.
- [How do I check a change?](testing.md) Diagnose invalid cells and run tests before handing off an analysis.

## Share a result

- [Does a dashboard need a separate app?](api.md#how-do-i-organise-several-views) Choose layouts, navigation, URL routes, status displays and comparisons.
- [What will readers be able to change?](sharing.md) Choose between a snapshot, an interactive notebook and browser execution. Refresh stale session previews when only data or arguments change.
- [Where does Python run and who can reach it?](deployment.md) Choose a host, check access and integrate an app.
- [Which claims were tested?](sources.md) Find the 0.26.1 manual, review scope, discrepancies and local checks.
