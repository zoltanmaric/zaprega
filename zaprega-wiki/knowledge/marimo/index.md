# marimo

[marimo](sources.md) is a reactive Python notebook for exploring data, writing reusable analyses and sharing interactive applications. A notebook can be a Python file that you edit, execute as a script, import in tests or serve as an app. Its cells form a graph. When an input changes, marimo follows the names that depend on it.

## Explore data

- [What should I investigate?](exploration.md) Follow a prediction from raw events to a feature, a comparison and a monitoring question. Decide which evidence belongs in a repeatable check.
- [Where do I start with an unfamiliar table?](tables.md) Profile columns, inspect outliers and use a slider to see why an average can reverse within groups.
- [How do I query larger inputs?](tables.md#when-the-table-is-too-large) Find remote files, control materialisation and keep a parameterised query reactive.
- [Which records contributed to a mark?](execution.md#from-a-heatmap-to-records) Map selected groups to rows and replay the result without a browser.

## Build and maintain a notebook

- [Where should it run?](authoring.md) Choose dependencies, migrate an existing notebook and work with an editor or agent.
- [Why did a cell run twice or stay stale?](execution.md) Trace dependencies, limit expensive work and recognise when state or caching can mislead.
- [Which control should I use?](widgets.md) Compose inputs, submit related values together and interpret selections.
- [How do I present or reuse a result?](api.md) Replay one cell or a whole notebook, check cache invalidation and recover missing outputs.
- [How do I check a change?](testing.md) Diagnose invalid cells and run tests before handing off an analysis.

## Share a result

- [What will readers be able to change?](sharing.md) Choose between a snapshot, an interactive notebook and browser execution.
- [Where does Python run and who can reach it?](deployment.md) Choose a host, check access and integrate an app.
- [Which claims were tested?](sources.md) Find the 0.26.1 manual, review scope, discrepancies and local checks.
