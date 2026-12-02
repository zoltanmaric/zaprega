# Wiki memory across projects

An agent can finish a task successfully and still leave the next session unable to recover what it learned. Zaprega uses an owning topic for the result, a digest for the inspected evidence, an index for discovery and a dated log for changes in understanding. The distinction matters in practice. One trial produced a perfectly usable digest that no concept page linked to. A grader that accepted any citation to the digest missed the failure. [Migration trials](sources/wiki-adoption-trials.md)

## What the admission trials exposed

Two trials exposed different admission errors. A paper about drying ink yielded no finding about responsive layout, but one screening answer still created a digest. In another trial, a digest preserved an unadopted dashboard idea by recording why the team might defer it. The [wiki skill](../.apm/skills/llm-wiki/SKILL.md) owns the admission criteria. [Observed failures and controls](sources/wiki-adoption-trials.md)

## Where to look and write

A consuming repository has two sources of memory. Its local wiki owns project facts and exceptions. The installed Zaprega wiki owns shared knowledge, including harness design and other principles useful across projects. Reading both from disk keeps a consumer session aligned with its installed dependency. Cross-wiki citations open the shared page on GitHub at the resolved commit. This makes the citation useful to someone who has never installed the package. Within a vault, relative links preserve navigation in Obsidian. [Shared skill](../.apm/skills/llm-wiki/SKILL.md) · [Package and lockfile](harness-distribution.md)

A clean Git status cannot establish exclusive use of a checkout. An open Obsidian vault can also point to a different copy of a note from the one a task changed. The checkout instruction identifies the write destination, and the wiki skill defines how the reply links back to it. [Checkout instructions](../.apm/instructions/checkout-ownership.instructions.md) · [Migration trials](sources/wiki-adoption-trials.md)

## How to test recall

The recall replay starts a new session and asks it to recover a finding from a previous task. The dual-wiki case puts a shared fact and a local receipt in separate vaults. Its grader checks where the stored note and the reply actually link. A separate screening case detects unwanted writes even when the answer is correct. [Behavioral eval](../evals/wiki-checkout/README.md)
