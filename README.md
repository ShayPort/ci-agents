# CI agents — mock repository for the AI registry

This repository is a **mock**. It holds example files. The files show what a CI runtime agent looks like. They also show files that look similar, but are **not** agents.

Use this repository to learn **what to pull** and **when**.

The catalog follows **#proj-ai-registry-taskforce** feedback: focus on **AGENTS.md**, **Claude**, **Claude Agent SDK**, **GitHub Copilot**, **VS Code prompts**, **Cursor**, **Codex**, **Gemini**, and **GitHub Agentic Workflows**. Other SDKs and engines were removed so examples do not duplicate.

The source spec is: [Spec: CI runtime agents for the Software Factory](https://app.notion.com/p/4359be8ff7e381e89236dfe7bae75f37).

Machine maps: `catalog/retrieval-index.yaml` (CI signs) and `catalog/instruction-file-kinds.yaml` (instruction files for GitHub file-kind ingestion).

This text uses simple English (about CEFR B1). Sentences are short. One sentence has one idea.

---

## 1. What this repository is for

The AI registry team must find coding agents that run in CI.

CI means **Continuous Integration**. A common CI system is **GitHub Actions**. Another system is **GitLab CI**.

A **CI runtime agent** is a coding agent that runs inside a CI job. A Git event starts the job. The job can open a pull request (PR).

Important facts from the spec:

1. Port finds a CI agent by reading files in the repository. There is no agent server to find.
2. Port starts the agent through GitHub. Port cannot connect to the runner. The runner connects to GitHub.
3. Two items are enough to start: the workflow file and the agent code.

This repository does **not** run real agents. The YAML files are examples of shape. The scripts are examples of shape. They do not call live models.

Jobs in `.github/workflows/` keep real `on:` triggers so a scanner can read them. The jobs do **not** run unless the GitHub Actions variable `ENABLE_MOCK_AGENTS` is `true`. Leave this variable unset in this mock repository.

---

## 2. Words we use

| Word | Meaning |
| --- | --- |
| Workflow file | A YAML file in `.github/workflows/`. GitHub Actions reads this file. |
| Job | One unit of work in a workflow file. |
| Step | One command or action inside a job. |
| Runner | The machine that runs the job. GitHub can host it. The customer can host it. |
| Sign | A pattern in a file. A sign tells you that a job is an agent. |
| Dialect | One way to build the same kind of agent with different tools. |
| Agent code | The script that starts the agent loop. Example: `scripts/claude-agent.mjs`. |
| Collect | Store the file (path, content hash, last commit) in the registry. |
| Ignore | Do not store the file as an agent. |
| Dispatch | Start a workflow with an API call or a button. |

---

## 3. Two tracks (do not mix them)

### Track A — CI runtime agent

A **CI runtime agent** is a job that runs an agent loop on a runner.

- The **workflow YAML** says **how** it starts (triggers, dispatch inputs, runner, permissions).
- The **engine step** says **which** agent runs (Action, CLI, or `scripts/…` with Agent SDK).

Collect this track when you see a **strong** or **medium** sign (section 3.2).

### Track B — Instruction and context files

Tools also read **instruction files** in the repo (`AGENTS.md`, `CLAUDE.md`, Copilot paths, and so on).

- Ingest these with the **GitHub file kind** (Ocean), using globs in `catalog/instruction-file-kinds.yaml`.
- These files are a **weak sign** for Track A. They do **not** prove a CI job runs an agent. See `ignore-claude-md-only.yml`.

When both tracks exist in one repo, **link** them in the registry. The runtime can read skills and rules from the same checkout.

---

## 3.1 Strong signs — collect Track A (CI job)

| Sign | Example in this repository |
| --- | --- |
| Agent GitHub Action | `anthropics/claude-code-action`, `google-github-actions/run-gemini-cli`, `openai/codex-action` |
| Agent CLI in a step | `claude -p`, Cursor `agent -p` |
| Repository script imports Claude Agent SDK | `scripts/claude-agent.mjs` → `@anthropic-ai/claude-agent-sdk` |
| GitHub Agentic Workflows (compiled) | `# gh-aw-metadata`, `github/gh-aw-actions/setup` |

## 3.2 Medium signs — collect Track A, mark the class

| Sign | Example | Class |
| --- | --- | --- |
| `package.json` lists SDK **and** job runs `scripts/claude-agent.mjs` | `collect-claude-sdk.yml` | CI runtime agent |
| Job name `copilot-setup-steps` | `copilot-setup-steps.yml` | Copilot **environment**, not the agent definition |
| Job assigns `copilot-swe-agent[bot]` | `collect-copilot-assign.yml` | **Trigger** to GitHub App agent |

## 3.3 Weak signs — never collect a CI job from this alone

| Sign | Why |
| --- | --- |
| `ANTHROPIC_API_KEY` secret only | One API call, not a loop (`ignore-plain-anthropic-call.yml`) |
| Instruction files (`AGENTS.md`, `GEMINI.md`, `.cursor/rules/`, …) | Local or app config — use Track B |
| Job name contains `agent` | `ignore-job-named-agent.yml` runs tests only |

---

## 4. What to collect

For every path: **path**, **content hash**, **last commit**. Never store secret **values**; secret **names** in workflows are OK.

| Track | What | Collect? |
| --- | --- | --- |
| A | Workflow `.github/workflows/*.yml` with a sign | Yes |
| A | Agent code path from `run:` (e.g. `scripts/claude-agent.mjs`) | Yes when present |
| A | Claude skills/sub-agents loaded in CI | `.claude/skills/*/SKILL.md`, `.claude/agents/*.md`, `.mcp.json` when Claude runs |
| B | Instruction kinds per ecosystem | Yes — see section 5 and `catalog/instruction-file-kinds.yaml` |
| — | `package.json` | Medium confirm only |
| — | Owner team | From GitHub, not a file |

Read the `run:` step for agent code. Do **not** guess paths like `agent.mjs` unless the workflow names them.

---

## 5. Ecosystem map (one place per tool, no duplicate workflows)

Each collect workflow has a `# port-registry:` comment block. Scanners can treat those comments as golden answers.

### 5.1 AGENTS.md (shared)

| Path | Role |
| --- | --- |
| `AGENTS.md` | Shared repo memory ([agents.md standard](https://agents.md/)) |
| `AGENTS.override.md` | Codex override at repo root |

No workflow is required for Track B. Copilot/Codex/Cursor read these paths in the IDE.

### 5.2 Claude Code + Claude Agent SDK

| Track | Paths / workflows |
| --- | --- |
| B | `CLAUDE.md`, `.claude/settings.json`, `.claude/rules/`, `.claude/agents/`, `.claude/skills/`, `.mcp.json` |
| A | `collect-claude-code-action.yml` — `@claude` on issues/PRs |
| A | `collect-claude-dispatch.yml` — `workflow_dispatch` / `repository_dispatch` (Port) |
| A | `collect-claude-sdk.yml` + `scripts/claude-agent.mjs` |
| A | `collect-claude-cli.yml` — `claude -p`, uploads `claude-result.json` artifact |

### 5.3 GitHub Copilot + VS Code prompts

| Track | Paths / workflows |
| --- | --- |
| B | `.github/copilot-instructions.md`, `.github/instructions/`, `.github/agents/*.agent.md`, `.agents/skills/` |
| B | `.github/prompts/*.prompt.md` (VS Code prompt files) |
| A (medium) | `copilot-setup-steps.yml` — environment only |
| A (medium) | `collect-copilot-assign.yml` — assigns `copilot-swe-agent[bot]` |

### 5.4 Cursor

| Track | Paths / workflows |
| --- | --- |
| B | `.cursor/rules/*.mdc`, `.cursor/mcp.json` |
| A | `collect-cursor-cli.yml` — `agent -p` with `CURSOR_API_KEY` |

### 5.5 Codex

| Track | Paths / workflows |
| --- | --- |
| B | `.codex/config.toml`, `.github/codex/prompts/` |
| A | `collect-codex-action.yml` — `openai/codex-action` |

### 5.6 Gemini CLI

| Track | Paths / workflows |
| --- | --- |
| B | `GEMINI.md`, `.gemini/settings.json` |
| A | `collect-gemini-cli.yml` — do not enable `GEMINI_CLI_TRUST_WORKSPACE` on untrusted PR/comment triggers |

### 5.7 GitHub Agentic Workflows

| Path | Role |
| --- | --- |
| `collect-github-aw.md` | Source prompt + frontmatter |
| `collect-github-aw.lock.yml` | Compiled workflow GitHub runs |

Collect **both** files. Port can use `workflow_dispatch` on the lock file.

### 5.8 Ignore these — not agentic workflows

The registry must **not** collect these jobs as agents.

| File | Trap | Why you ignore it |
| --- | --- | --- |
| `.github/workflows/ignore-ci-tests.yml` | Normal CI | Tests only |
| `.github/workflows/ignore-lint.yml` | Normal CI | Lint only |
| `.github/workflows/ignore-deploy.yml` | Deploy | Deploy only |
| `.github/workflows/ignore-docker-build.yml` | Container build | Docker build only |
| `.github/workflows/ignore-release.yml` | Release | Publish only |
| `.github/workflows/ignore-codeql.yml` | Security scan | CodeQL is not a coding agent |
| `.github/workflows/ignore-stale.yml` | Bot | `actions/stale` is a bot, not an LLM agent |
| `.github/workflows/ignore-slack-notify.yml` | Notify | Sends a message |
| `.github/workflows/ignore-labeler.yml` | Automation | Label rules |
| `.github/workflows/ignore-terraform.yml` | Infra | Terraform plan |
| `.github/workflows/ignore-pages.yml` | Static site | GitHub Pages |
| `.github/workflows/ignore-pr-title.yml` | Policy gate | Checks the PR title |
| `.github/workflows/ignore-job-named-agent.yml` | Name only | Job name is `agent`. It runs tests. |
| `.github/workflows/ignore-plain-anthropic-call.yml` | Weak secret sign | One `curl` to the Anthropic API. No agent loop. |
| `.github/workflows/ignore-claude-md-only.yml` | Rules file only | Prints `CLAUDE.md`. No agent step. |
| `.github/workflows/ignore-openai-key-in-tests.yml` | Test secret | `OPENAI_API_KEY: fake-for-tests` for unit tests |
| `.gitlab-ci.yml` | Normal GitLab CI | Tests and image build only |

---

## 6. Live run findings (Claude Code from Port)

A real `workflow_dispatch` on `collect-claude-dispatch.yml` with prompt `testing 123` **succeeds** but the reply is easy to miss:

1. **`anthropics/claude-code-action` hides the model transcript by default** (`show_full_output: false`). The log shows metadata JSON (cost, turns), not the answer text.
2. **Transcripts on the runner are ephemeral** unless you upload an artifact (`collect-claude-cli.yml` pattern) or post to an issue/PR comment.
3. **Fix in this repo:** `collect-claude-dispatch.yml` sets `show_full_output: true` so the Actions log shows the reply. For Factory stats (tokens, cost, duration), add a step that reports to Port — the thread suggested this.

---

## 7. What can start an agent (triggers)

A Git event starts the workflow. The `on:` block shows the event.

| Trigger | YAML | Port can start this? | Example file |
| --- | --- | --- | --- |
| New comment | `on: issue_comment` | No (unless you post a comment with a GitHub App) | `collect-claude-code-action.yml` |
| Mention in the comment | `if: contains(..., '@claude')` | No | same |
| Pull request opened or updated | `on: pull_request` | No | `collect-codex-action.yml` |
| Issue labeled | `on: issues` + `types: [labeled]` | Indirect (add a label) | `collect-cursor-cli.yml` |
| Issue assigned to an app agent | Assign `copilot-swe-agent[bot]` | Indirect | `collect-copilot-assign.yml` |
| Manual button / API | `on: workflow_dispatch` | **Yes** | `collect-claude-dispatch.yml` |
| API event | `on: repository_dispatch` | **Yes** | `collect-claude-dispatch.yml` |

Collect the input names for `workflow_dispatch`. Collect the event types for `repository_dispatch`.

If the agent starts **only** on an `@claude` comment, Port cannot start it in a direct way.

---

## 8. Runtimes (where the job runs)

| Runtime | How you see it | Notes |
| --- | --- | --- |
| GitHub-hosted | `runs-on: ubuntu-latest` | GitHub starts a new machine. GitHub deletes it after the job. |
| Self-hosted | `runs-on: self-hosted` or custom labels | The runner app opens HTTPS **out** to GitHub. No inbound port. |
| GitHub App agent (Copilot on GitHub) | Assign the bot, optional `copilot-setup-steps.yml` | Agent definition lives in GitHub; YAML is trigger/setup only. |

GitHub-hosted runners delete the disk at the end of the job. An agent transcript survives only if the workflow uploads it (see `collect-claude-cli.yml`).

---

## 9. Claude Agent SDK package names (medium confirm)

| Package | Language | Example |
| --- | --- | --- |
| `@anthropic-ai/claude-agent-sdk` | npm | `package.json` + `collect-claude-sdk.yml` |
| `claude-agent-sdk` | Python | Not exemplified in this trimmed catalog |

---

## 10. How a scanner should walk this repository

Do this in order.

1. List files in `.github/workflows/`.
2. Parse each YAML file.
3. Ignore the mock guard `vars.ENABLE_MOCK_AGENTS == 'true'`. It only stops jobs in this catalog. It is not a sign.
4. For each **job**, look for a strong sign or a medium sign.
5. If there is no sign, **ignore** the job. This includes files whose names start with `ignore-`.
6. If there is a sign, collect the workflow path, the job name, the triggers, the runner, the permissions, and the secret **names**.
7. If a step has `run:` with a script path, open that script. Collect it as agent code.
8. If the script imports an SDK, that is a strong sign even if you did not know the action name.
9. From the working folder, collect `.claude/skills/*/SKILL.md` and `.claude/agents/*.md`.
10. Collect `.mcp.json` if it exists. Do not collect secret values.
11. Also look for `.github/workflows/*.md` plus `*.lock.yml` (GitHub Agentic Workflows).
12. Ingest instruction paths from `catalog/instruction-file-kinds.yaml` via file kind (Track B).
13. Do **not** register a CI agent only because `AGENTS.md` or `CLAUDE.md` exists.

A compact copy of these rules is in `catalog/retrieval-index.yaml`.

---

## 11. How Port starts an agent (later work)

This repository only shows files. It does not start agents.

When Port is ready to start an agent:

1. Use `workflow_dispatch` or `repository_dispatch`.
2. Pass the inputs that the workflow names.
3. Wait for the GitHub run.
4. Read the run result. Read any uploaded artifact.
5. Link the PR or comment that the agent created.

The job must report back by itself today (`report_work_item`). That glue is not in this mock.

---

## 12. What this repository does not cover

1. Port `report_work_item` glue after a CI run (recommended in Slack thread).
2. Full list of third-party SDKs (LangChain, CrewAI, Jules, Droid, …) — out of scope for this catalog.
3. GitLab Duo flows.

---

## 13. How to check the mock labels

From the repository root:

```bash
node --test tests/retrieval-comments.test.mjs
```

The test checks that:

- Files that start with `collect-` (and `copilot-setup-steps.yml`) say `collect: true`.
- Files that start with `ignore-` say `collect: false`.
- Ignore files do not use known agent actions.

---

## 14. Sources

- [Spec: CI runtime agents for the Software Factory](https://app.notion.com/p/4359be8ff7e381e89236dfe7bae75f37)
- [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions)
- [Gemini CLI GitHub Action](https://github.com/google-github-actions/run-gemini-cli)
- [Codex GitHub Action](https://github.com/openai/codex-action)
- [AGENTS.md standard](https://agents.md/)
- [Claude Code docs](https://code.claude.com/docs/en/overview)
- [Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview)
- [Cursor rules & MCP](https://cursor.com/docs/context/rules)
- [Codex configuration](https://developers.openai.com/codex/)
- [Gemini CLI configuration](https://geminicli.com/docs/get-started/configuration/)
- [Cursor CLI in GitHub Actions](https://cursor.com/docs/cli/github-actions)
- [GitHub Agentic Workflows](https://github.github.io/gh-aw/introduction/overview/)
- [Copilot repository instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
- [Copilot setup steps](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/customize-the-agent-environment)
- [VS Code prompt files](https://code.visualstudio.com/docs/copilot/customization/prompt-files)
