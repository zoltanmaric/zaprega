# MLflow manual and review limits

The [MLflow guide](index.md) draws on the open-source [manual](https://mlflow.org/docs/latest/) retrieved on 2026-12-17. Its [API reference](https://mlflow.org/docs/latest/api_reference/index.html) identified itself as 3.18.2. The publisher updates `latest` in place.

## Scope

All 357 distinct Markdown paths in the [publisher’s index](https://mlflow.org/docs/latest/llms.txt) were retrieved. They cover 83 machine learning pages, 244 GenAI pages including 107 on tracing, 27 self-hosting pages, two community pages and the search screen. A scan for linked `/docs/latest/…md` paths found no additional pages. The combined text export returned HTTP 403, so the review used the individual pages.

The review used headings, filtered excerpts, examples and closer reading of cited sections. It did not examine every line, figure or embedded notebook. The separate API review surveyed Python modules and the CLI, REST, authentication, R, Java and TypeScript entry points, with selected lookups such as [garbage collection](https://mlflow.org/docs/latest/api_reference/cli.html#mlflow-gc). It did not cover every generated member, external provider manual or managed service.

## What was checked beyond the guides?

- [Data identity](ml-tracking.md). Changing one value beyond the first 10,000 rows left the isolated 3.18.0 pandas digest unchanged. The [3.18.2 implementation](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/data/digest_utils.py#L7-L30) still takes the first 10,000 rows.
- [Evaluation](ai-evaluation.md). In the isolated [MLflow Skinny 3.18.2](https://pypi.org/project/mlflow-skinny/3.18.2/) pairing function, duplicate request IDs left two cases for a second pass. Distinct input hashes recovered both.
- [Storage](hosting.md). The [3.18.2 selector](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/tracking/_tracking_service/utils.py#L31-L59) ran in isolation with a temporary root and the [metadata filename](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/store/tracking/file_store.py#L231) supplied directly. Only the numeric experiment directory with that filename selected file storage. A missing root, an artifact alone and `abc/meta.yaml` all selected SQLite.
- [Trace loss](trace-coverage.md). Source inspection of the [3.18.2 export queue](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/tracing/export/async_export_queue.py#L54-L80) confirmed that a full queue can drop work faster than warnings appear.

These checks did not run a tracking server, train a model or call a live provider.
