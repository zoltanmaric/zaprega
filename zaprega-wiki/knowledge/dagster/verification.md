# Resolve conflicting advice about checks, processes and retries

Status: local verification of Dagster OSS 1.13.35 · Review: unreviewed · Updated: 2026-12-28

## Which failures stop a downstream report?

The [asset health example](https://dagster.io/docs/examples/best-practices/asset-health-monitoring) describes error severity as blocking. The [check guide](https://dagster.io/docs/guides/test/asset-checks) specifies a separate blocking option. We executed the same invalid input four times with a separate check in the selected graph. All four recorded a failed check. The original asset materialized in every case.

| Blocking | Severity | Report materialized | Run succeeded |
| --- | --- | --- | --- |
| False | WARN | Yes | Yes |
| False | ERROR | Yes | Yes |
| True | WARN | Yes | Yes |
| True | ERROR | No | No |

Use a nonblocking check for an advisory result. To stop the dependent step in the same run, include the check in the selection and use both blocking and error severity. This test covers a failed result returned normally. An exception while evaluating a check is a different failure. A later run targeting only the report needs its own protection. See [test design](build-test.md).

### Reproduce with synthetic values

Run this as a Python file. The last case intentionally logs an error. Inspect the event list even when the run fails.

```python
import dagster as dg

@dg.asset
def sales():
    return [-1]

@dg.asset
def report(sales):
    return sum(sales)

def run_case(*, blocking, severity):
    @dg.asset_check(asset=sales, blocking=blocking)
    def valid_sales(sales):
        return dg.AssetCheckResult(passed=min(sales) >= 0, severity=severity)

    outcome = dg.materialize(
        assets=[sales, report, valid_sales],
        raise_on_error=False,
    )
    checks = outcome.get_asset_check_evaluations()
    assert len(checks) == 1 and not checks[0].passed
    materialized = sorted(
        event.asset_key.to_user_string()
        for event in outcome.get_asset_materialization_events()
    )
    print(blocking, severity.value, outcome.success, materialized)

for blocking in (False, True):
    for severity in (dg.AssetCheckSeverity.WARN, dg.AssetCheckSeverity.ERROR):
        run_case(blocking=blocking, severity=severity)
```

## Which process runs a step?

The [concepts overview](https://dagster.io/docs/getting-started/concepts) describes a single-process default. In the installed package, `DEFAULT_EXECUTOR_DEF` selects `multi_or_in_process_executor`, whose default configuration selects multiprocess. The local job's engine events showed a parent and step workers. Calling `execute_in_process` changes the executor. A fast passing unit test can miss an import, serialization or storage failure across workers. See the [executor definition](https://github.com/dagster-io/dagster/blob/1.13.35/python_modules/dagster/dagster/_core/definitions/executor_definition.py#L481-L535) and [execution APIs](api-execution.md).

## Which recovery defaults apply?

A fresh OSS `DagsterInstance.local_temp()` returned empty monitoring settings, run retries disabled and `retry_on_asset_or_op_failure=True`. The [settings implementation](https://github.com/dagster-io/dagster/blob/1.13.35/python_modules/dagster/dagster/_core/instance/methods/settings_methods.py#L149-L159) defaults the retry count to zero. The boolean controls eligibility when run retries are enabled and available. It cannot grant retries by itself. A job tag can override eligibility.

The [run retry guide](https://dagster.io/docs/deployment/execution/run-retries) says true. The [Dagster+ settings table](https://dagster.io/docs/deployment/dagster-plus/deploying-code/full-deployments/full-deployment-settings-reference) lists zero. Inspect the effective deployment settings. This local test does not settle the hosted default.

The [monitoring guide](https://dagster.io/docs/deployment/execution/run-monitoring) shows a 300-second timeout for releasing leftover concurrency slots. The [OSS daemon](https://github.com/dagster-io/dagster/blob/1.13.35/python_modules/dagster/dagster/_daemon/monitoring/concurrency.py#L15-L26) returns without that cleanup when the setting is missing or zero. Configure a positive delay if this cleanup is needed. See [placement, limits and recovery](deploy-run-workers.md).
