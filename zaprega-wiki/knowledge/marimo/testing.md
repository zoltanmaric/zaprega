# Testing marimo notebooks

## Why did pytest miss a test?

With pytest installed, a cell named `test_…` is a CLI test. An ordinary cell can also supply tests when it contains only `test_…` functions, `Test…` classes and pytest fixtures. Put imports, constants and helpers in another cell. With reactive testing enabled, the editor runs test-only cells as their inputs change. Set `runtime.reactive_tests = false` to disable this editor behavior. See the [setting check](sources.md#test-discovery) for the documentation discrepancy. Use `pytest --collect-only -q test_notebook.py` to inspect CLI collection and `pytest test_notebook.py` to run it. Files named `test_*.py` can join ordinary pytest discovery. [Pytest guide](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/testing/pytest.md) · [Runtime setting in use](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_runtime/kernel_lifecycle.py#L190) · [Collection implementation](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_ast/pytest.py#L592)

For example, define `spread(readings)` in one cell and put `def test_constant_readings(): assert spread([12, 12]) == 0` in a test-only cell. Defining `sample = [12, 12]` alongside the test turns it into a mixed cell and pytest omits it. A named test cell and a test-only cell both ran in the same notebook.

## Where should a fixture live?

Keep single-cell fixtures beside their tests. Put shared fixtures in `conftest.py` or define or import them in `app.setup`. A fixture in an ordinary sibling cell is outside pytest's collection scope. [Fixture examples and limitations](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/testing/pytest.md#using-pytest-fixtures)

## Which check exercises the user-facing result?

Use Python tests for calculations. Use `doctest` for examples in docstrings. The upstream example defines a top-level `@app.function`, references it in the check cell to establish the dependency, then runs `doctest.testmod`. Use `marimo check` for static notebook checks and use the rendered editor or app for interactions. Change a representative control and verify the resulting table, chart or error message. Passing pytest collection and assertions verifies the cases exercised by those tests. [Doctest example](https://github.com/marimo-team/marimo/blob/0.26.1/examples/testing/running_doctests.py) · [Lint rule categories](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/lint_rules/index.md) · [Editor dataflow](https://github.com/marimo-team/marimo/blob/0.26.1/docs/guides/editor_features/dataflow.md)
