# Harness engineering

A harness gives an agent instructions, tools, a place to work, and a way to see the effects of its actions. A useful improvement starts with a task the user actually performs. In Zaprega’s wiki replay, the agent could give a correct answer about an irrelevant paper while quietly creating two unnecessary notes. Checking the answer alone missed the failure. Inspecting the checkout exposed it. [Wiki adoption trials](sources/wiki-adoption-trials.md)

## From a failure to a change

Copper Sushi’s rule provenance distinguishes a repeated failure from an explicitly chosen default. Two repositories adopting the same rule establish two adoptions. Whether the rule fixes a failure in each repository is a separate empirical question. [Rule provenance in practice](sources/rule-provenance.md)

Different failures arose at different boundaries. A review procedure that had no discoverable caller went unused. Naming the skill in the test prompt would bypass that failure. In SWE-agent, changes to the editor and its feedback altered task success even with the same model. [Review handoff replay](sources/review-handoff.md) · [Tool interface ablations](literature/swe-agent.md)

The final state can also conceal a failure. In τ-bench, an agent could process a return without asking for confirmation and still leave the expected database state. Zaprega’s wiki replay exposed the converse: the answer could be correct while the checkout contained unwanted notes. The [replay and deletion rehearsal](../evals/wiki-checkout/README.md) document how Zaprega tests the installed behavior. [Outcome grading](literature/tau-bench.md) · [Evaluation controls](literature/agent-evals.md) · [Wiki adoption trials](sources/wiki-adoption-trials.md)

A useful browser example starts with a real failure: a page returned HTTP 200 and showed a loading shell, then failed to load the catalog the requested interaction needed. A proposed replay would hold the request, then release a good response or a failure. The grader would check that the requested click caused the visible result and that the agent inspected it before claiming success. Opening a deep link to the same final screen makes a useful negative example. Copper Sushi documented the incident and proposed this trial. It reported no measured outcome for the proposed replay. [Incident and trial design](https://github.com/zoltanmaric/coppersushi/blob/85a673874511434b68876c15b65addeaa7e79a09/coppersushi-wiki/agent-harness-engineering.md#worked-example--hypothetical-browser-verification-replay)

## Check for a ceiling effect

When a strong model already earns full marks on the baseline, the score cannot show whether a change makes the task easier. Try both versions with a less capable model that can still do the task. Use fresh sessions and hold the prompt, inputs, tools, effort and grading criteria fixed. Compare before and after **within each model**.

If the lighter model improves, report which task became easier for it. If both versions still pass, try a harder real case. If both versions fail, inspect the failures. When the test has room to show improvement and repeated trials show no gain, reconsider the change.

In the [Kedro trials](sources/rule-provenance.md#choosing-between-built-in-approaches), explaining overlapping tags was easy even when agents missed the author’s guidance. Checking whether they found and applied that guidance exposed a difference.

## Choosing a domain type at the call site

Copper Sushi pairs each calibrated reference with price models trained on the same history. A date alias would explain which date indexes the reference, but two windows can end on the same date and start on different dates. The existing immutable `TrainingWindow` describes what the reference belongs to. Calibration now returns `dict[TrainingWindow, Reference]`, and publication uses the same key to pair the results. A regression test exercises different training starts with the same end date. [Implementation and lookup test](https://github.com/zoltanmaric/coppersushi/commit/6cdd9493ecaa5012cac8eeb676c8ebd5d765e661)

## Feedback over longer tasks

In Anthropic’s long-running agent demo, later sessions could recover the Git baseline and unfinished feature list. HTTP checks still missed broken user workflows. A handoff can preserve the starting state while leaving the outcome unverified. [Session handoffs](literature/long-running-agents.md)

Anthropic’s Messages migration used local comparisons to reproduce discrepancies and shadow traffic to check deployed behavior. Human review caught a shortcut that copied a value from the wrong owner. In OpenAI’s historical performance replays, later incident reports could reveal the answer, while expired metrics could remove evidence available to the original investigator. [API migration](literature/messages-migration.md) · [Performance investigations](literature/performance-factory.md)

Stale guidance has a measurable cost. Google traced unrequested investigations from code comments to ticket status. Some led agents to already-closed tickets. That gives a maintainer a way to test whether removing a stale pointer reduces wasted work. [Agent distraction study](literature/agent-distraction.md)

For decisions about specs, fresh reviews and delegation, see [Design and review handoffs](design-and-review-handoffs.md).
