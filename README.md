# Zaprega

Zaprega gives coding agents a shared workflow for recording what a repository
learns and using those findings in later work.

With Microsoft's [Agent Package Manager](https://github.com/microsoft/apm)
installed, run this from a consuming repository where `.claude/skills` links
to `../.agents/skills`. For a new repository, create `.agents/skills` and
`.claude`, then run `ln -s ../.agents/skills .claude/skills` once.

```sh
apm install zoltanmaric/zaprega --target codex
```

For a consuming repository with handwritten instructions, compile into an
empty scratch directory. From the consumer's project root, run the following
commands to list the generated instruction files by relative path.

```sh
compiled_rules=$(mktemp -d)
apm compile --target codex,claude --root "$compiled_rules"
(cd "$compiled_rules" && find . -type f -name AGENTS.md -print)
```

For each listed `AGENTS.md`, integrate the generated rules at the same relative
path in the checkout. Create that file if needed. For example, put the CI
workflow rules in `.github/workflows/AGENTS.md`. Keep the generated scope
headings, local clauses, and one copy of each shared rule. Review the diff
and repeat these steps when updating the package.

[Codex loads instructions](https://developers.openai.com/codex/guides/agents-md/)
from the project root down to its starting directory. More specific instructions
take precedence when rules conflict. A session started at the root can miss
nested rules. For a root session that edits workflows, ask Codex to read
`.github/workflows/AGENTS.md` explicitly.

If Claude uses `CLAUDE.md` to import the rules, keep the `@AGENTS.md` import at
each corresponding path and preserve any local Claude instructions. If both
agents read `AGENTS.md` directly, leave the generated imports in scratch. For a
new repository that wants APM to own the instructions, run
`apm compile --target codex,claude` in place.

For Zaprega development, run `apm install` in a clean checkout. This
repository declares both targets. APM 0.39.2 installs into separate
`.agents/skills` and `.claude/skills` directories and rejects a pre-existing
`.claude/skills` symlink with this manifest. The symlink setup above is
for Codex-only consumers.

Use [llm-wiki](.apm/skills/llm-wiki/SKILL.md) for recall, recording and
maintenance. It loads the [ingestion guide](.apm/skills/llm-wiki/references/ingestion.md)
when asked to ingest a source, revisit it or review an ingestion.

Project findings belong in the [Zaprega wiki](zaprega-wiki/index.md). In Obsidian, choose **Open folder as vault** and select the primary checkout’s `zaprega-wiki` folder once. Chat links to notes in other worktrees open the local Markdown file by default.

In consumers, llm-wiki reads the local vault and the copy of the Zaprega wiki in the installed APM dependency. It searches both locally and cites a shared page on GitHub at the locked revision. In a new worktree or after switching branches, check the installed Zaprega `.apm-pin` against that checkout’s lockfile. Restore a missing or stale dependency with `apm install --frozen` from its Git root, then verify the revisions match before using shared evidence. Consumer indexes need no additional entries to enable this lookup.

The [pull-request skill](.apm/skills/pull-request/SKILL.md) covers single PRs and native GitHub stacks. APM deploys its review, design and cleanup skills alongside it. The coverage helper reads the committed default Markdown PR template from the root, `docs/` or `.github/`. If none exists, it uses the bundled template. When reviewing a PR created from a selected named template, check its additional requirements against the PR body separately.

To use Zaprega’s template in GitHub, create `.github/` if needed and run:

```sh
cp .agents/skills/pull-request/references/pull_request_template.md .github/pull_request_template.md
```

Commit the copy, refresh it after package updates, and compare the two files with `diff -u` in CI. When adopting the package in a repository with same-named local skills, compare the local policies and scripts before transferring ownership of those paths; verify installation in a disposable copy first.

Run the [wiki checkout replay](evals/wiki-checkout/README.md) to exercise automatic recording and recall in a consumer with concurrent work.

## Copper Sushi updates

A push to Zaprega main [dispatches Copper Sushi’s pin updater](.github/workflows/dispatch-copper-sushi.yml).
The `copper-sushi-dispatch` environment allows main and stores
`COPPER_SUSHI_DISPATCH_TOKEN`, a fine-grained token limited to Copper Sushi with
Actions write. Rerun a failed dispatch from Actions or run the workflow on main.
See [Copper Sushi CI](https://github.com/zoltanmaric/coppersushi/blob/main/.github/workflows/README.md#automatic-zaprega-updates)
for the update and merge checks.

## Browser packages

The [Kedro-Viz embed](packages/kedro-viz-embed/README.md) provides a lazy React
viewer for static and offline pages. Its npm version and build are independent of APM.

## Browser tests

Run from the Zaprega checkout with uv. Use full headless Chromium and Firefox
so tests can exercise browser features such as the built-in PDF viewers.

```sh
uv sync --locked
uv run --locked playwright install --no-shell chromium firefox
uv run --locked python -m unittest discover -v -s evals/browser
```

On Linux, add `--with-deps` to the install command to install system libraries.

## Python style

[CI](.github/workflows/python-style.yml) runs the [Python style action](.github/actions/python-style/action.yml)
on tracked Python files. It uses Ruff 0.17.7 with [88 columns, E501, E9 and Pyflakes](ruff.toml).
For a quick local check, pass changed paths to `ruff format --check` and `ruff check`.
Leave full scans to CI during normal iteration.

After checkout and Python setup on Linux, consumers can run the style action
with a pinned Zaprega revision. To narrow the file set, pass the path of a
NUL-separated file list as `files`. Copy the Ruff configuration for local use.

### Mypy for Pydantic and Pandera

Run the [mypy policy action](.github/actions/mypy-policy/action.yml) with
Python 3.11 or later. Set `config` to the same `pyproject.toml` or `mypy.ini`
that the project's mypy command reads. The action checks these explicit
global settings. Each project chooses its files and module overrides.

```toml
[tool.mypy]
plugins = ["pydantic.mypy", "pandera.mypy"]
disallow_untyped_defs = true
check_untyped_defs = true
warn_unused_ignores = true

[tool.pydantic-mypy]
init_typed = true
warn_required_dynamic_aliases = true
```

For INI, omit the `tool.` prefix and use a comma-separated plugin list.
Run mypy separately with both packages installed in the project environment.
The policy check reads configuration only.

### Project checks

The [project action](.github/actions/python-checks/action.yml) also needs uv.
Set `project` to a locked project directory with mypy in its development
dependencies and targets in its mypy configuration. Set `metaflow: 'true'`
for projects with Metaflow installed. CI then adds Pylint 4.2.1 for one
command and checks tracked flow files using Metaflow's own errors-only filters.
The check fails if it finds no flows or the analyzer cannot run.

Discovery reads Python syntax without importing flow modules. Define flows as
module-level subclasses with explicit imports. The check follows import aliases
and unambiguous inheritance across tracked files. Dynamic class creation,
re-exports and conditional imports can escape discovery.

## Terraform modules

The [AWS Batch budget guard](packages/aws-batch-budget-guard/README.md)
blocks new jobs and stops outstanding work at two monthly spending thresholds.
