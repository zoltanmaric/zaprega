# Wiki memory across projects

An agent can finish a task successfully and still leave the next session unable to recover what it learned. Zaprega uses an owning topic for the result, a digest for the inspected evidence, an index for discovery and a dated log for changes in understanding. The distinction matters in practice. One trial produced a perfectly usable digest that no concept page linked to. A grader that accepted any citation to the digest missed the failure. [Migration trials](sources/wiki-adoption-trials.md)

## What earns a note

Save a supported project finding, a substantive correction or a settled decision when it supplies knowledge the project can reuse. Record what the source actually established and which cases remain unknown. A partial reading can earn a digest. Screening an irrelevant paper can require careful reading and still yield only a chat answer. An unadopted dashboard idea also belongs in chat, including any explanation of why the team might defer it. In a recorded trial, even putting that explanation in a digest made the suggestion part of project memory. [Observed failures and controls](sources/wiki-adoption-trials.md)

## Where to look and write

A consuming repository has two sources of memory. Its local wiki owns project facts and exceptions. The installed Zaprega wiki owns shared knowledge, including harness design and other principles useful across projects. Reading both from disk keeps a consumer session aligned with its installed dependency. Cross-wiki citations open the shared page on GitHub at the resolved commit. This makes the citation useful to someone who has never installed the package. Within a vault, relative links preserve navigation in Obsidian. [Shared skill](../.apm/skills/llm-wiki/SKILL.md) · [Package and lockfile](harness-distribution.md)

Checkout ownership applies to automatic wiki writes. An assigned worktree owns the task. When starting from a primary checkout, staged changes, unstaged changes, untracked files, branch and known concurrent use all matter. A clean status alone cannot identify who is using a checkout. Obsidian may have a different vault open. The local chat citation should open the actual note that was read or written. [Checkout instructions](../.apm/instructions/checkout-ownership.instructions.md) · [Migration trials](sources/wiki-adoption-trials.md)

## How to test recall

Ask an ordinary task question and inspect the resulting files as well as the answer. Start a fresh session for recall. Verify that the note links to the right digest, that both appear in the catalog, and that the answer cites the exact owning note. Include a case where the correct outcome is no edit. For shared recall, separate the shared fact and local exception across vaults and ask one question that needs both. Check the committed note’s links as well as the reply’s links. [Behavioral eval](../evals/wiki-checkout/README.md)
