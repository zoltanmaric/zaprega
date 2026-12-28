# Metaflow manual coverage and evidence

The [published manual](https://docs.metaflow.org/) has no single release
number. This collection uses the [documentation tree at 1d02321](https://github.com/Netflix/metaflow-docs/tree/1d023210f7a4281612715eea4983d80d2b739fd7/docs)
and checks selected behavior against [Metaflow 2.19.41](https://github.com/Netflix/metaflow/blob/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/metaflow/version.py)
at e00d81e. The two repositories advance independently. Links beside each
decision distinguish manual guidance from implementation details.

## Coverage on 28 December 2026

Compared the [two sidebars](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/sidebars.js)
with the source tree and [published sitemap](https://docs.metaflow.org/sitemap.xml).
All 146 Markdown pages have corresponding routes after mapping directory
README files, the home page and the R AWS overview to their published paths.
The sidebars link 134 distinct pages. All 12 additional pages are in the R tree.

| Material read | Pages | Where to apply it |
| --- | ---: | --- |
| Home, introduction and getting started, including both tutorial seasons | 19 | [Setup and stack choices](infrastructure.md) |
| Developing flows | 25 | [Graph and execution](development.md), [configuration and composition](configuration.md), [results and cards](results.md) |
| Scaling flows | 26 | [Compute](scaling.md), [dependencies and secrets](environments.md), [data](data.md), [recovery](reliability.md) |
| Production | 12 | [Deployment](production.md) and [events](events.md) |
| API reference including decorator directories | 28 | [Public contracts](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/api/README.md) linked at the decisions above |
| Internals and contributor material | 6 | [Architecture, tests and proposals](internals.md) |
| R, including the additional contents page, roadmap, duplicate contribution guide, AWS, development and scheduling pages | 30 | [Maintenance guidance](r.md) |

The review covered the written pages and their embedded examples. The 25
API notebooks each have a corresponding Markdown page. The notebooks were
counted separately and were not executed. The count excludes standalone media,
external books, videos, linked repositories and the separate Outerbounds
infrastructure manual. A route match checks the inventory only. It does
not establish that every rendered page or illustration matches this revision.

## Local execution check

A synthetic two-item flow ran with local metadata and storage on 2.19.41.
Its `IncludeFile` supplied integers. A foreach task multiplied each by a
`Parameter` whose default was 2. The join sorted the products. The Client
API read each run by its saved ID and found two worker tasks per run.

| Invocation | File on disk | Values read by the run | Factor | Products |
| --- | --- | --- | ---: | --- |
| First run with an override | 2, 5 | 2, 5 | 3 | 6, 15 |
| Resume from start with the first run ID | 3, 7 | 2, 5 | 3 | 6, 15 |
| New run using defaults | 3, 7 | 3, 7 | 2 | 6, 14 |

Even recomputing from `start` retained the earlier file and parameter.
The resumed run reported the first run as its origin and had a new ID.
Use a [fresh run for changed inputs](development.md#select-a-full-run-resume-or-spin).
Separately, `check` validated the graph with optional Pylint checks unavailable.
With explicit suffixes, [package inspection](infrastructure.md#exercise-the-integration-before-deploying)
listed both the Python script and the text file.

## Limits of the checks

Cloud deployment, cluster scheduling, R execution and optional extensions
were outside the runtime test. Source checks cover selected paths, including
[Batch resource defaults](scaling.md#aws-batch), [S3 overwrite handling](data.md),
[Step Functions input precedence](production.md#separate-deployment-from-execution-on-aws)
and [event mapping](events.md). Check the installed version and provider
before depending on these details.

A second local test launched a two-item foreach with `Runner`. One task
failed before the terminal step. The handle reported failure while
`Run.finished` was false and `Run.data` was absent. After a code fix,
resuming the exact run cloned the successful task and recomputed the failed
one. The join saw the original file, configuration and parameter despite
edits to the files. See [attempt and result selection](results.md).

Local checks with a simulated AWS submission verified the nested execution
payload and runtime overrides of deployment defaults. Separate checks covered
schedule precedence, project branch naming and the skip outside Argo for
`safe_publish`. These checks did not contact a production scheduler.

The generated [card reference](https://github.com/Netflix/metaflow-docs/blob/1d023210f7a4281612715eea4983d80d2b739fd7/docs/api/cards.md#L288-L343) contains a
generator exception in place of the static render entry. The [base class](https://github.com/Netflix/metaflow/blob/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/metaflow/plugins/cards/card_modules/card.py#L81-L96)
confirms that `render` takes a task and returns HTML. See [card choices](results.md#choose-a-report-that-fits-the-audience).

A local retry test recorded attempts 0 and 1. The default task log showed
attempt 1, and requesting attempt 0 returned the earlier output. A downstream
step received the caught exception artifact. A separate package check included
a selected SQL file and Python under a symlink and omitted an unselected text
file. With a simulated AWS client, the Batch plugin accepted an 80 GiB disk
request for Fargate and Fargate Spot and rejected it for EC2 and EC2 Spot.
A colon inside a log option value survived parsing.

## Kedro integration trial

A local Python 3.13 project paired Metaflow 2.19.41 with Kedro 1.8.0.
A Kedro node used [Runner](https://docs.metaflow.org/metaflow/managing-flows/runner)
to launch a static flow. Each foreach worker opened a new session and ran
a registered three-node pipeline computing twice the input plus three times
the input. The join collected the results. A separate failure test logged
each worker input. The Client API showed two tasks with origin paths on
resume. Only the failed input appeared again in the log. An empty input
list failed in the caller. A nonempty list with no positive values took
an explicit empty branch and produced an empty result.

A [flow mutator](https://docs.metaflow.org/metaflow/composing-flows/mutators)
read the placement configuration and added Batch only to the worker.
The local configuration attached no Batch decorators. The AWS test stopped
at `check` with an unused S3 root. It did not contact a queue or start
a container. The [Batch decorator](https://github.com/Netflix/metaflow/blob/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/metaflow/plugins/aws/batch/batch_decorator.py#L210-L240)
requires an S3 datastore.

A separate structural test generated Python source with one empty step per
Kedro namespace group, plus start and end. Five graphs had 2, 5, 4, 4 and 1
groups respectively. The second and fourth raised `IndexError` in the
[join check](https://github.com/Netflix/metaflow/blob/e00d81e3bbdab78da7b289f37f680d1ea8a960b8/metaflow/lint.py#L321-L364).
A minimal shape to consider is A feeding B and C, with B also feeding C.
Removing the direct A to C transition preserves ordering through B.
Both revised graphs passed. No task bodies, data transfers or general
translation algorithm were validated by these checks.

The [archive test](environments.md#starting-a-kedro-worker) used
`package save`, a fresh directory per extraction and the same installed
dependencies in a new interpreter. It verified the value 35 for input 7
with both packaged environments. See the [decision and limits](../../investigations/kedro-metaflow-integration.md).
