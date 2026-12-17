---
description: Choose a checkout before writing to a Git repository.
applyTo: "**"
---

Use the worktree assigned to this task for all edits, including automatic wiki
updates. Resolve paths from that worktree. A vault open in Obsidian does not
determine where to write.

When starting in the primary checkout without an explicit assignment to
its current work, check it immediately before the first write. Compare
`git worktree list --porcelain` with `git status --short --branch --untracked-files=all`.
Exclude only entries for other registered worktrees. Staged edits, unstaged
edits, untracked files or another task using this checkout make it occupied.

Reuse an unoccupied primary checkout when the branch passes its commit check.

- On the default branch, `HEAD` is at or behind the verified upstream tip.
- On a topic branch, verify the latest PR for that source repository and
  branch. If closed without merging, require `HEAD` to equal the final PR head.
  For a merged PR, accept either the final PR head or the merge commit,
  including a squash merge.

Otherwise, including for extra commits, detached HEAD or unverified PR
state, use a separate worktree. Leave the occupied checkout untouched.
In either case start a new topic branch from the current upstream default
branch or the task's specified base. Preserve the previous branch.
If a separate checkout cannot be created, report the blocked write. When
you create one, tell the user its path and branch and link the changed file
in that checkout.
