---
name: open-pr
description: Open a GitHub pull request after the agent changes files in CI.
---

# Open a pull request

Use this skill when the task needs a pull request.

1. Create a branch from the current work.
2. Commit only the files that you changed.
3. Push the branch.
4. Open a pull request with `gh pr create`.
5. Put the work item id in the pull request body when Port gave one.
