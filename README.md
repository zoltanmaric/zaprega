# Zaprega

Zaprega gives coding agents a shared workflow for recording what a repository
learns and using those findings in later work.

With Microsoft's [Agent Package Manager](https://github.com/microsoft/apm)
installed, run this from the consuming repository:

```sh
apm install zoltanmaric/zaprega --target codex,claude
apm compile --target codex,claude
```

Compilation delivers the standing checkout ownership rule. If APM reports that it retained a handwritten root instruction file, integrate the rule there before relying on automatic updates.

For development, run `apm install --target codex,claude` in this checkout to
deploy its own [wiki skill](.apm/skills/llm-wiki/SKILL.md). Project findings
belong in the [Zaprega wiki](zaprega-wiki/index.md). In Obsidian, choose **Open folder as vault** and select the primary checkout’s `zaprega-wiki` folder once. Chat links to notes in other worktrees open the local Markdown file by default.

Run the [wiki checkout replay](evals/wiki-checkout/README.md) to exercise automatic recording and recall in a consumer with concurrent work.
