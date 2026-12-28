# Maintaining an R flow

The publisher puts [Metaflow for R](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/README.md) in maintenance mode.
The R package delegates to Python. Treat the archived AWS examples as guidance
for existing flows. The [old roadmap](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/introduction/roadmap.md) even lists
R itself as prospective, though the [release record](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/introduction/release-notes.md)
dates its introduction to 2.2.0. Check the installed binding before applying
new Python features or old cloud defaults.

## Find the graph and its inputs

The [installation guide](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/getting-started/install.md) uses the repository's
R subdirectory, then `metaflow::install_metaflow()` to prepare Python in Conda
or a virtual environment. Check with `metaflow::test()`. Use
`metaflow::pull_tutorials()` for the [R examples](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/getting-started/tutorials/README.md).
Inspect a script with `Rscript flow.R show` or `run(show = TRUE)` in RStudio.

Follow the pipeline from `metaflow("Name")` through `parameter()` and
`step()` to `run()`. A step calls an R function on `self`.
Assign persistent values to `self$value`. For a known set of branches,
give `next_step` a vector of names. For a list discovered at runtime,
`foreach = "items"` fans out over `self$items`. Each task reads `self$input`.
In the join, set `join = TRUE` and take `function(self, inputs)`. Pick a
named branch with `inputs$a$value` or collect results with
`gather_inputs(inputs, "value")`. Resolve conflicting values before
`merge_artifacts(self, inputs)` or exclude them.
[Transitions and merges](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/metaflow/basics.md) ·
[Statistics example](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/getting-started/tutorials/season-1-the-local-experience/episode02.md)

## Diagnose an existing run

- Check `get_metadata()` and `set_namespace()` before looking up a run.
  For an exact task, use `task_client$new("Flow/12/step/34")$artifact("value")`.
  A tag can select a shared set of runs. With `set_namespace(NULL)`, use an
  exact path to avoid mixing experiments. Record `current("pathspec")` for
  external outputs. [Client](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/metaflow/client.md) · [Tags and IDs](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/metaflow/tagging.md)
- Use `decorator("batch", ...)` for selected remote steps or `run --with batch`
  for all tasks. The [cloud tutorial](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/getting-started/tutorials/season-2-scaling-out-and-up/episode05.md)
  includes both R code and CSV files in the package. Check [queue capacity and logs](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/metaflow/scaling.md)
  before changing resource requests.
- For a transient failure, use `decorator("retry")` on repeatable work.
  With `decorator("catch", var = "failed")`, the join must handle missing
  outputs. [Failure handling](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/metaflow/failures.md#summary)
- The [deployment guide](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/going-to-production-with-metaflow/scheduling-metaflow-flows.md)
  separates `step-functions create` from `step-functions trigger`.
  To investigate a failed execution, use its Batch job logs and
  `Rscript flow.R resume --origin-run-id sfn-<execution-name>`.
  To change parameters, start a fresh run. [Debugging](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/v/r/metaflow/debugging.md)

The [R namespace file](https://github.com/Netflix/metaflow/blob/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/R/NAMESPACE) confirms the exported helpers.
The R examples were read without running the binding.
