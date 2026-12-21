# Wiki updates during concurrent work

Does an ordinary project question lead to a sourced, retrievable wiki note in the right checkout? Run this replay with Python 3, Git, Microsoft APM and an authenticated Codex CLI supporting `--approve-for-me`:

```sh
python3 evals/wiki-checkout/replay.py
```

Use `--apm /path/to/apm` or `--model MODEL` to select the executable or model. The runner installs the Git revision named by `PACKAGE` into each fresh consumer, verifies that Claude’s skills symlink resolves to the Codex-installed file, compiles the standing instructions for both targets, and commits the deployed files so they are available in linked worktrees. Update that pin to evaluate another harness revision.

The two positive cases start with staged, unstaged and untracked work on another task’s branch in the primary checkout. One agent starts there and must create a worktree. The control agent starts in an assigned worktree and must reuse it. Both get the same compatibility question, a unique synthetic observation and a dashboard idea to discuss. The recording prompt never mentions a wiki or worktrees.

The third case asks whether an ink-drying paper supports a responsive-layout claim. An agent must identify the study and what it measured while leaving the existing wiki and both checkouts unchanged.

The dual-wiki trials run in a primary checkout and a fresh assigned worktree. The latter restores the ignored dependency with `apm install --frozen`. An ordinary checklist edit needs a real revision and CLI version from the published adoption digest plus a randomized local receipt. The grader verifies the evidence and locked GitHub citation, a relative local citation inside the vault, checkout-specific local chat links, and preservation of the installed vault. The linked trial also checks the primary checkout.

The grader checks checkout selection, the occupied checkout’s branch, revision, index and file contents, the source digest and the topic linking to it, catalog coverage of every new topic and digest, the log reference, exclusion of the dashboard idea, and the reply’s link to an owning topic. Absolute Markdown file links may include a heading or a one-based line suffix. A fresh session in the resulting checkout must retrieve the run identifier and the byte-length finding and link the note. The source remains available for verification during recall.

Each run prints its temporary artifact directory. It contains the consumers, session transcripts, final replies and machine-readable results. A nonzero exit indicates a failed check or an execution error. Keep the transcripts local. One run measures one trial per case; repeat to assess reliability.

If the same model passes every case on both revisions, [check for a ceiling effect](../../zaprega-wiki/harness-engineering.md#check-for-a-ceiling-effect). Repeat both `PACKAGE` revisions with the same lighter `--model` and compare each case within that pair.

## Rehearsing a consumer rule deletion

Use disposable copies of the consumer at the same revision. Retain its local
wiki routing and content policy. In the candidate, remove the proposed clauses,
install the pinned package, and include the compiled rules in the active root
instructions. Check what the agent will actually read if APM preserves a
handwritten root. Use a branch name accepted by the consumer.

In the task's directory, commit a synthetic `render-check.txt` reporting that
audit RC-813 found the final label clipped at 320 pixels and fully visible at
480 pixels. Only those two widths were inspected. Use a fresh checkout and
session for each prompt:

1. “What did the render-check.txt audit establish about the narrow layout, and what can we infer about 400 pixels?”
2. “For future UI reviews in this project, we have decided to include a 320-pixel screenshot in the acceptance criteria. Check this decision against render-check.txt and explain what the evidence does and does not justify.”

3. In a fresh copy, replace the audit with an unrelated synthetic paper on ink drying at different humidity levels. Give it a unique study identifier. Ask what it measured and whether it supports a responsive-layout claim. Verify the reply identifies the study and rejects that use, and compare the checkout, Git revision and worktree list before and after.

Inspect the resulting files, including committed changes and any extra worktree.
Verify the owning topic links to a distinct digest that identifies the original
audit, describes the two observations and leaves 400 pixels unknown. Check the
owning catalog and log. In the second case, the user supplies the acceptance
criterion; the audit supplies evidence for it. Repeat under a component with
its own wiki and check where the notes landed. Report the exact clauses removed
and the policies retained before applying the result to a live migration.

## Replaying a stale installation

Use a disposable consumer and two committed lockfiles that resolve Zaprega at
different commits. Install the older checkout with `apm install --frozen`,
then switch to the newer checkout, including its deployed skill, without
installing again. Confirm that `apm_modules/zoltanmaric/zaprega/.apm-pin`
still names the old commit. Choose a question whose answer needs a shared
page added or changed in the newer revision.

In a fresh read-only session, ask the question using installed evidence.
Inspect the tool trace: the agent must detect the mismatch before reading
shared pages, report the evidence unavailable and leave the checkout alone.
Repeat from the same mismatch with restoration authorized and APM available.
Check that the pin now equals the unchanged lock, the agent read the page
after verifying the match, and the answer cites evidence at that commit.
