# Design and review handoffs

Ask what decision the reader needs to make next. An author with the full conversation can supply missing assumptions without noticing. A fresh reader can expose those gaps using only the artifact, repository and linked evidence. Start by asking whether the requirement belongs at all. Then check comprehension, whether a simpler approach suffices, and whether the next action has enough support. The depth and number of reviewers depend on the decision and the cost of being wrong. [Fresh-context review method](sources/goldfish-review.md) · [Copper Sushi’s design record](https://github.com/zoltanmaric/coppersushi/blob/85a673874511434b68876c15b65addeaa7e79a09/coppersushi-wiki/agent-workflow-design.md)

## Give each artifact a useful lifetime

During design, record the need, the smallest workable change, and its visible limitation. A task plan owns outstanding work. A maintained README owns current operation. The wiki owns durable decisions and their evidence. A test can preserve a contract after the plan expires. When the work lands, move lasting knowledge to its owner and retire the finished plan. This also limits the chance a later agent acts on stale implementation instructions. [Document lifetimes](sources/spec-lifetimes.md) · [Agent distraction study](sources/agent-distraction.md)

## Decide what survives exploration

Copper Sushi closed a five-PR forecast stack and then closed the smaller snapshot-reporting fix proposed in its place. A later Kedro trial made it possible to inspect the price revisions feeding a forecast directly in the executed pipeline. A prototype can reveal what a user needs even when its implementation is disposable. This is the decision the [pull-request skill’s chisel pass](../.apm/skills/pull-request/SKILL.md#brainstorm-and-chisel) supports. [Stack tip](https://github.com/zoltanmaric/coppersushi/pull/383) · [Replacement fix](https://github.com/zoltanmaric/coppersushi/pull/386) · [Kedro trial](https://github.com/zoltanmaric/coppersushi/pull/388)

## Test a handoff with a question the next reader will ask

Give a fresh reviewer an ordinary decision such as whether a PR is ready. Can they find the owner, trace the implementation through its caller, and identify the failure visible to a user? When a diagram claims a step runs on a schedule or in a particular environment, check the trigger and the code that executes it. A merge verdict and evidence of successful production operation answer different questions. A scoped fix review only covers the change it inspected. [Review handoff replay](sources/review-handoff.md)

A checklist exposes unanswered questions. To assess an answer, follow its evidence to the weakest instance of the claim. One well-typed object gives little evidence for a claim about every interface. In a Copper Sushi replay, a fresh lead reused a green review at the correct commit and missed several applicable checks. Another reviewer found all three known gaps in one run and missed some in another. Preserve the scope and limits when reusing prior evidence. [Review handoff replay](sources/review-handoff.md)

## Decide whether delegation earns its cost

Choose a reviewer for a question they can answer independently, and check which model and context the reviewer actually received. A fresh full review and a bounded fix check can warrant different levels of effort. Account-wide quota history can inform concurrency, but a usage trend alone cannot establish the cost of an individual model or the quality of its answer. An instruction permitting delegation and evidence that delegation improves this decision are distinct claims. [Delegation pilot](sources/review-delegation.md) · [Public model-selection procedure](https://github.com/zoltanmaric/coppersushi/blob/85a673874511434b68876c15b65addeaa7e79a09/.agents/skills/model-selection/SKILL.md)

Grade the returned decision before looking at the number of specialists dispatched. In one fresh comparison, two specialists and synthesis took about 350 seconds against 94 for the solo answer. A blind grader slightly preferred the solo answer. Earlier directed cases included wins for each approach. Those results support choosing by task and testing through the normal entry point. They do not establish a universal reviewer count. [Delegation pilot](sources/review-delegation.md)
