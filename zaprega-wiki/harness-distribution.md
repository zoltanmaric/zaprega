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

For a skill copied verbatim into a consumer, edit the deployed skill in the assigned checkout and replay the task that exposed the problem. APM documents exporting the edit with `apm export-patch` before reinstalling. The patch identifies its base revision for upstream review. For a compiled rule, edit its source under Zaprega’s `.apm/instructions/`. Once the upstream change lands, refresh the consumer dependency and rerun the affected replay. [Patch export and its limits](sources/microsoft-apm.md)

Copper Sushi exercises this ownership boundary. APM installs the skill into `.agents/skills/`. Claude discovers the same files through an existing symlink. A scratch compile produces the text for the shared section of a handwritten root `AGENTS.md`. Every Copper Sushi PR verifies the locked installation, refreshes Zaprega’s `main`, checks the working tree for drift, and compares the scratch output with the committed shared section. Even an upstream documentation-only commit can require a lockfile refresh. That strict freshness gate is Copper Sushi’s adoption policy. [Adoption evidence](sources/copper-sushi-adoption.md)

## What to extract together

Trace the skill from its normal caller to the scripts, tests, templates and other skills it invokes. A model-selection procedure can depend on a quota script at a checkout-relative path. A job supervisor needs an observable result and a way to distinguish quiet progress from a stall. The runner determines whether detaching is necessary. The package must preserve those outcomes when the files move. [Model-selection layout](https://github.com/zoltanmaric/coppersushi/tree/85a67387/.agents/skills/model-selection) · [Job supervision](https://github.com/zoltanmaric/coppersushi/blob/85a67387/.agents/skills/job-supervision/SKILL.md)

Bring differences in policy to the owner before preserving them as consumer overrides. For example, the agreed shared policy permits the agent to mark a PR ready after completing the work and passing draft-available checks. Merging requires an instruction to act. The shipped question-handling rule applies that distinction to actions generally. [Shared question-handling rule](https://github.com/zoltanmaric/zaprega/blob/921906a/.apm/instructions/user-questions.instructions.md)

Keep the shared grader in Zaprega. Exercise it in a fresh consumer through an ordinary user task that can reveal a discovery failure. Consumers can reuse the grader from the locked Zaprega revision while supplying their own checkout and fixtures. Preserve private evidence in its original scope and use public examples for transferable findings. A package-install check demonstrates deployment. A behavioral replay measures what the agent actually did. [Installed harness replays](../evals/wiki-checkout/README.md) · [Side-by-side CI checkouts](https://github.com/actions/checkout#checkout-multiple-repos-side-by-side)
