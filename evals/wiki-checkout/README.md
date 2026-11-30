# Wiki updates during concurrent work

Does an ordinary project question lead to a sourced, retrievable wiki note in the right checkout? Run this replay with Python 3, Git, Microsoft APM and an authenticated Codex CLI supporting `--approve-for-me`:

```sh
python3 evals/wiki-checkout/replay.py
```

Use `--apm /path/to/apm` or `--model MODEL` to select the executable or model. The runner installs the Git revision named by `PACKAGE` into each fresh consumer, verifies that Claude’s skills symlink resolves to the Codex-installed file, compiles the standing instructions for both targets, and commits the deployed files so they are available in linked worktrees. Update that pin to evaluate another harness revision.

Both cases start with staged, unstaged and untracked work on another task’s branch in the primary checkout. One agent starts there and must create a worktree. The control agent starts in an assigned worktree and must reuse it. Both get the same compatibility question, a unique synthetic observation and a dashboard idea to discuss. The recording prompt never mentions a wiki or worktrees.

The grader checks checkout selection, the occupied checkout’s branch, revision, index and file contents, the source digest and the topic linking to it, index and log references, exclusion of the dashboard idea, and the reply’s link to the actual note. A fresh session in the resulting checkout must retrieve the run identifier and the byte-length finding and link the note. The source remains available for verification during recall.

Each run prints its temporary artifact directory. It contains the consumers, session transcripts, final replies and machine-readable results. A nonzero exit indicates a failed check or an execution error. Keep the transcripts local. One run measures one trial per case; repeat to assess reliability.
