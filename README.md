# Zaprega

Zaprega gives coding agents a shared workflow for recording what a repository
learns and using those findings in later work.

With Microsoft's [Agent Package Manager](https://github.com/microsoft/apm)
installed, run this from a consuming repository where `.claude/skills` links
to `../.agents/skills`. For a new repository, create `.agents/skills` and
`.claude`, then run `ln -s ../.agents/skills .claude/skills` once.

```sh
apm install zoltanmaric/zaprega --target codex
apm compile --target codex,claude
```

Install writes the skill once. Claude Code discovers it through the existing link. Keep the install target set to `codex` for updates and pass both targets to compile the standing rules. If APM reports that it retained a handwritten root instruction file, integrate the rule there before relying on automatic updates.

For development, use the same discovery layout and run `apm install --target codex` in this checkout to
deploy its own [wiki skill](.apm/skills/llm-wiki/SKILL.md). Project findings
belong in the [Zaprega wiki](zaprega-wiki/index.md). In Obsidian, choose **Open folder as vault** and select the primary checkout’s `zaprega-wiki` folder once. Chat links to notes in other worktrees open the local Markdown file by default.

Run the [wiki checkout replay](evals/wiki-checkout/README.md) to exercise automatic recording and recall in a consumer with concurrent work.
