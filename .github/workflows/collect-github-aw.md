---
# port-registry:
#   collect: true
#   sign_strength: strong
#   dialect: github-agentic-workflows
#   why: Markdown prompt in .github/workflows/ with YAML frontmatter. Compiles to *.lock.yml.
#   collect_from_this_file:
#     - engine: copilot (default)
#     - triggers: schedule (weekly), workflow_dispatch via lock file
#     - tools: github issues
#     - safe-outputs: create-issue
#   collect_with:
#     - .github/workflows/collect-github-aw.lock.yml
# Source shape: https://docs.github.com/en/copilot/how-tos/github-agentic-workflows/creating-github-agentic-workflows

on:
  schedule:
    - cron: "0 9 * * 1"
  workflow_dispatch:

permissions:
  issues: read
  contents: read
  copilot-requests: write

network: defaults

engine: copilot

tools:
  github:
    toolsets: [issues]

safe-outputs:
  create-issue:

---

# Weekly issue activity report

Review issue activity from the last 7 days in this repository.

Create a GitHub issue that includes:

- Total issues opened and closed this week.
- The top recurring themes from issue titles and descriptions.
- A short list of notable issues that still need attention.
- Two or three actions for maintainers.

Keep the report short.
