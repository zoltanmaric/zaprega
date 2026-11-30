---
description: Choose a checkout before writing to a Git repository.
applyTo: "**"
---

Use the worktree assigned to this task for all edits, including automatic wiki
updates. Resolve paths from that worktree. A vault open in Obsidian does not
determine where to write.

When starting from the primary checkout, check the branch and working tree
immediately before the first write. Use `git worktree list --porcelain` to
identify checkouts and `git status --short --branch --untracked-files=all`
to see the branch, staged edits, unstaged edits and untracked files.

Unless the user has assigned this task the primary checkout and its current
work, treat any of these as a reason to use a separate worktree: changes are
present, HEAD is detached, the branch differs from the repository's default
branch, or another task is known to be using the checkout. A clean default
branch alone cannot establish exclusive use. For concurrent or uncertain
ownership, create a task worktree even if the status is clean.

Create the worktree on a new topic branch from the default branch, or the
task's specified base. Leave the occupied checkout and its changes in place.
If a separate checkout cannot be created, report the blocked write. When
you create one, tell the user its path and branch and link the changed file
in that checkout.
