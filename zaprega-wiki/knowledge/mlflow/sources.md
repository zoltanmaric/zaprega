# MLflow manual and review limits

The [MLflow guide](index.md) draws on the open-source [manual](https://mlflow.org/docs/latest/) retrieved on 2026-12-17. Its [API reference](https://mlflow.org/docs/latest/api_reference/index.html) identified itself as 3.18.2. The publisher updates `latest` in place.

## Scope

The full-text review covered all 357 Markdown pages in the [publisher’s index](https://mlflow.org/docs/latest/llms.txt). The combined export returned HTTP 403. We read the individual pages in consecutive sections, recovering truncated passages and checking linked Markdown paths against the index.

| Section | Pages |
| --- | ---: |
| Machine learning | 83 |
| GenAI excluding tracing | 137 |
| Tracing | 107 |
| Self-hosting | 27 |
| Community and search | 3 |

This includes inline examples and notebook text. The [feature request board](https://mlflow.org/docs/latest/genai/references/request-features/) supplied a loading placeholder and the search page supplied a form. The review did not cover every linked image, video or external notebook. The separately generated API reference was consulted selectively, including [registry selection](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.html#mlflow.get_registry_uri) and [prompt caching](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.genai.html#mlflow.genai.load_prompt).

## What was checked beyond the guides?

- [Data identity](ml-tracking.md). Changing one value beyond the first 10,000 rows left the isolated 3.18.0 pandas digest unchanged. The [3.18.2 implementation](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/data/digest_utils.py#L7-L30) still takes the first 10,000 rows.
- [Serving](ml-serving.md). The [tutorial’s prediction method](https://mlflow.org/docs/latest/ml/deep-learning/sentence-transformers/tutorials/semantic-search/semantic-search-sentence-transformers/#detailed-breakdown-of-predict-method) ran in isolation on a two-row pandas 3.1.2 DataFrame. A recording encoder and fixed similarity scores of 0.25 and 0.10 exposed first-row selection and the below-threshold fallback. This tests the example’s control flow only.
- [Evaluation](ai-evaluation.md). In the isolated [MLflow Skinny 3.18.2](https://pypi.org/project/mlflow-skinny/3.18.2/) pairing function, duplicate request IDs left two cases for a second pass. Distinct input hashes recovered both.
- [Storage](hosting.md). The [3.18.2 selector](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/tracking/_tracking_service/utils.py#L31-L59) ran in isolation with a temporary root and the [metadata filename](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/store/tracking/file_store.py#L231) supplied directly. Only the numeric experiment directory with that filename selected file storage. A missing root, an artifact alone and `abc/meta.yaml` all selected SQLite.
- [Access](hosting.md). The [3.18.2 authorization store](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/server/auth/sqlalchemy_store.py#L2287-L2326) applies workspace `MANAGE` across resources and limits workspace `USE` to workspace checks. This agrees with the role-based access guide.
- [Search](ml-tracking.md). The [3.18.2 parser](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/utils/search_logged_model_utils.py#L15-L31) accepts `tags`. The [SQL query](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/store/tracking/sqlalchemy_store.py#L3831-L3840) matches the logged model’s tag key and value.
- [Trace loss](trace-coverage.md). Source inspection of the [3.18.2 export queue](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/tracing/export/async_export_queue.py#L54-L80) confirmed that a full queue can drop work faster than warnings appear.

These checks did not run a tracking server, train a model or call a live provider.
