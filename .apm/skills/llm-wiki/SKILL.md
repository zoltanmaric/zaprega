---
name: llm-wiki
description: Recall project knowledge before an investigation and record durable findings from research, technical work and decisions. Use for wiki questions, ingestion and maintenance.
---

# LLM wiki

## Obsidian vault

Keep the project wiki in a top-level folder named `<repo-name>-wiki`. Use
the repository name across clones and worktrees. Open that folder as an
Obsidian vault so the vault switcher identifies the project. When adopting
an existing wiki, move its notes together and update references to the old
folder so the project retains one index and history.

Whenever you mention a wiki note in chat, link its title with an
[Obsidian open URI](https://help.obsidian.md/uri). Include the vault name
and the exact vault-relative note path. Percent-encode each query value
(spaces as `%20`, slashes as `%2F`). For example, a chat link to this
project’s index is `[Zaprega wiki](obsidian://open?vault=zaprega-wiki&file=index.md)`.
Within the repository, use relative Markdown links between files.

## Recall

Read the repository's wiki instructions when present. Start at the vault’s `index.md`,
then read the owning pages, including their evidence and limits. Verify claims
against the original sources when the answer depends on their accuracy or date.

## Record

When an investigation establishes a durable finding or decision, update its
owning page. If the wiki is new, create a topic page, link it from
the vault’s `index.md`, and start `log.md` with the dated change in understanding.
Leave the wiki alone when the work adds no knowledge.

Cite the source near the claim with its revision, date or relevant section.
State what you inspected and any access limits. Distinguish the source's
observations from project decisions and inferences. Explain unresolved
disagreements. Keep original evidence intact.

Follow the consumer's rules for disclosure, transfers between projects and
the scope of its wiki. Keep each finding in one place. Update the index when
the catalog changes. Append a dated log entry linking the finding, using the
existing log format. Check links and report where the result was saved or
what prevented recording it.

## Maintain

When asked to maintain the wiki, check the index against the pages, trace
claims to evidence, and reconcile stale or conflicting material. Preserve
uncertainty when the available evidence cannot settle a question.
