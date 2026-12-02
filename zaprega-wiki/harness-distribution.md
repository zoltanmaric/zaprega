# Sharing a harness across repositories

A third repository should be able to adopt Zaprega with one project dependency. The aim is recursive self-improvement: an ordinary task exposes a recurring failure, a change to the harness makes the next task go better, and other repositories can adopt the verified change. A standing instruction supplies context the agent needs before choosing a workflow. A skill holds a procedure the agent discovers when the task calls for it. Microsoft’s Agent Package Manager (APM) distributes both. [APM package and update semantics](sources/microsoft-apm.md) · [Zaprega adoption instructions](../README.md)

## Why a project dependency?

| Choice considered | Effect on everyday work |
| --- | --- |
| Shared sibling checkout | An uncommitted edit becomes visible to every linked project. Each worktree needs a usable target, and a project commit alone cannot recover the harness used for a past run. |
| Git submodule | The parent records a precise commit. Each clone needs initialization, and publishing an improvement requires pushing the harness commit and updating each parent pointer. Default updates leave the submodule at a detached HEAD. [Git manual](https://git-scm.com/docs/git-submodule) · [Pro Git](https://git-scm.com/book/en/v2/Git-Tools-Submodules) |
| Agent plugins or a skills installer | Plugins distribute reusable skills through an agent’s marketplace. OpenAI’s desktop client loads the installed copy from a cache. Vercel’s installer can deploy skills into a project. Zaprega also needs versioned standing instructions in the consuming checkout, where agents and CI can inspect them. [OpenAI plugins](https://developers.openai.com/plugins/build/plugins) · [Claude Code plugins](https://code.claude.com/docs/en/plugins/overview) · [Vercel skills](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) |
| APM | The manifest declares the shared source. A lockfile identifies the installed revision. Install deploys skills into the project, and compile assembles standing instructions. Consumers can follow a branch without cutting a release for each change. [APM reference digest](sources/microsoft-apm.md) |

## How an improvement travels

APM can map a change in a verbatim skill deployment to its source and base revision. A compiled instruction may combine several sources, so that mapping can be ambiguous. The [contribution procedure](../.apm/skills/pull-request/SKILL.md#contributing-from-a-consumer-checkout) covers both cases. [Patch export and its limits](sources/microsoft-apm.md)

Copper Sushi exercises this ownership boundary. APM installs the skill into `.agents/skills/`. Claude discovers the same files through an existing symlink. A scratch compile produces the text for the shared section of a handwritten root `AGENTS.md`. Every Copper Sushi PR verifies the locked installation, refreshes Zaprega’s `main`, checks the working tree for drift, and compares the scratch output with the committed shared section. Even an upstream documentation-only commit can require a lockfile refresh. That strict freshness gate is Copper Sushi’s adoption policy. [Adoption evidence](sources/copper-sushi-adoption.md)

## What to extract together

Moving a skill can break dependencies outside its Markdown file. For example, the model-selection skill invokes a quota script at a checkout-relative path. A job supervisor also depends on what the runner can observe after a process detaches. [Model-selection layout](https://github.com/zoltanmaric/coppersushi/tree/85a67387/.agents/skills/model-selection) · [Job supervision](https://github.com/zoltanmaric/coppersushi/blob/85a67387/.agents/skills/job-supervision/SKILL.md)

Copper Sushi permits an agent to mark a stack layer ready once it is complete and verified. Zaprega’s [standing PR instruction](../.apm/instructions/pull-request.instructions.md) permits marking completed work ready after draft-available checks pass. The [PR skill](../.apm/skills/pull-request/SKILL.md) follows repository protections and uses the consumer’s template when available. Zaprega’s shipped question-handling rule covers a different decision: when a user asks whether to merge, answer the question and wait for an instruction to act. [Copper Sushi’s early-stack-prs rule](https://github.com/zoltanmaric/coppersushi/blob/85a67387/AGENTS.md) · [Shared question-handling rule](https://github.com/zoltanmaric/zaprega/blob/921906a/.apm/instructions/user-questions.instructions.md)

Zaprega owns the shared grader. Its runner builds its own disposable checkouts and fixtures. Its CLI accepts an APM executable and a model. The consumer deletion rehearsal is a separate documented procedure. Allowing the same runner to accept a consumer checkout and fixtures is a proposed extension. The shared examples are public. Private evidence belongs to the project that owns it. A package-install check demonstrates deployment. A behavioral replay measures what the agent actually did. [Installed harness replays](../evals/wiki-checkout/README.md) · [Side-by-side CI checkouts](https://github.com/actions/checkout#checkout-multiple-repos-side-by-side)
