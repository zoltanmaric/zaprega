# Design and review handoffs

An author with the full conversation can supply missing assumptions without noticing. A fresh reader can expose those gaps using only the artifact, repository and linked evidence. The [goldfish skill](../.apm/skills/goldfish/SKILL.md) owns the review procedure. The original account leaves reviewer count and cost-effectiveness open. [Fresh-context review method](literature/goldfish-review.md) · [Copper Sushi’s design record](https://github.com/zoltanmaric/coppersushi/blob/85a673874511434b68876c15b65addeaa7e79a09/coppersushi-wiki/agent-workflow-design.md)

## Give each artifact a useful lifetime

A task plan owns outstanding work. A maintained README owns current operation. The wiki owns durable decisions and their evidence. A test can preserve a contract after the plan expires. A completed plan left beside a current decision can send a later agent back to finished work. The [spec skill](../.apm/skills/spec/SKILL.md) owns the handoff. [Document lifetimes](literature/spec-lifetimes.md) · [Agent distraction study](literature/agent-distraction.md)

## Decide what survives exploration

Copper Sushi closed a five-PR forecast stack and then closed the smaller snapshot-reporting fix proposed in its place. A later Kedro trial made it possible to inspect the price revisions feeding a forecast directly in the executed pipeline. A prototype can reveal what a user needs even when its implementation is disposable. This is the decision the [pull-request skill’s chisel pass](../.apm/skills/pull-request/SKILL.md#brainstorm-and-chisel) supports. [Stack tip](https://github.com/zoltanmaric/coppersushi/pull/383) · [Replacement fix](https://github.com/zoltanmaric/coppersushi/pull/386) · [Kedro trial](https://github.com/zoltanmaric/coppersushi/pull/388)

A shared principle can belong in Zaprega even when all the code stays in one project. [PR ownership examples](sources/rule-provenance.md#pr-ownership)

## Test a handoff with a question the next reader will ask

In the forecast review replay, the first fresh reviewer missed a diagram that placed local evaluation in AWS. Later trials traced the diagram to the code that ran the evaluation and exposed the discrepancy. A merge verdict and evidence of successful production operation answer different questions. A scoped fix review only covers the change it inspected. [Review handoff replay](sources/review-handoff.md)

In the Copper Sushi MLflow stack, a full review and a later fix check reported code verdicts without establishing diagram coverage. A separate review found that the forecast README still described one fit per month, the trial drew its reference forecast as an output, and Kedro-Viz omitted the new issued-score workflow. The pull-request brief now asks for separate Mermaid and executable-graph verdicts when each applies and records what the reviewer inspected. [MLflow stack](https://github.com/zoltanmaric/coppersushi/pull/414) · [Diagram and graph fixes](https://github.com/zoltanmaric/coppersushi/commit/0f90e215d93c478c26b6b329ab168761202f00ff)

A checklist exposes unanswered questions. One well-typed object gives little evidence for a claim about every interface. In a Copper Sushi replay, a fresh lead reused a green review at the correct commit and missed several applicable checks. Another reviewer found all three known gaps in one run and missed some in another. [Review handoff replay](sources/review-handoff.md)

## Decide whether delegation earns its cost

In one delegation trial, the runner’s record showed that the reported dispatch was inaccurate. A fresh full review and a bounded fix check can warrant different levels of effort. Account-wide quota history can inform concurrency, but a usage trend alone cannot establish the cost of an individual model or the quality of its answer. An instruction permitting delegation and evidence that delegation improves this decision are distinct claims. [Delegation pilot](sources/review-delegation.md) · [Public model-selection procedure](https://github.com/zoltanmaric/coppersushi/blob/85a673874511434b68876c15b65addeaa7e79a09/.agents/skills/model-selection/SKILL.md)

In one fresh comparison, two specialists and synthesis took about 350 seconds against 94 for the solo answer. A blind grader slightly preferred the solo answer. Earlier directed cases included wins for each approach. The comparisons leave the best reviewer count for other tasks open. [Delegation pilot](sources/review-delegation.md)
