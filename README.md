# CI agents — mock repository for the AI registry

This repository is a **mock**. It holds example files. The files show what a CI runtime agent looks like. They also show files that look similar, but are **not** agents.

Use this repository to learn **what to pull** and **when**.

The source spec is: [Spec: CI runtime agents for the Software Factory](https://app.notion.com/p/4359be8ff7e381e89236dfe7bae75f37).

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

## 3. First rule: is this job an agent?

A workflow file is **not** an agent by itself.

Collect the job **only** if you find a **strong** sign or a **medium** sign.

If you cannot read a file, register the agent as **unconfirmed**. Store the path only.

### 3.1 Strong signs — collect

| Sign | Example in this repository |
| --- | --- |
| The job uses an agent GitHub Action | `anthropics/claude-code-action`, `google-github-actions/run-gemini-cli`, `openai/codex-action`, `Factory-AI/droid-action`, `google-labs-code/jules-invoke` |
| A step runs an agent CLI | `claude -p`, `droid exec`, Cursor `agent -p` |
| A step runs a script that imports an Agent SDK | `scripts/claude-agent.mjs` imports `@anthropic-ai/claude-agent-sdk` |
| GitHub Agentic Workflows lock file | `# gh-aw-metadata` and `github/gh-aw-actions/setup` |
| GitLab Duo agent config | `.gitlab/duo/agent-config.yml` |

### 3.2 Medium signs — collect, but mark the class

| Sign | Example in this repository | Class |
| --- | --- | --- |
| An SDK is in the dependency file, **and** the job runs a script from the repository | `package.json` + `node scripts/vercel-agent.mjs` | CI runtime agent |
| The job name is `copilot-setup-steps` | `.github/workflows/copilot-setup-steps.yml` | Environment for a GitHub App agent. This is **not** the agent. |
| The job assigns `copilot-swe-agent[bot]` (or Claude / Codex on GitHub) | `collect-copilot-assign.yml` | Trigger to a GitHub App agent. The agent is not in this file. |

### 3.3 Weak signs — do not collect from this sign alone

| Sign | Why it is not enough |
| --- | --- |
| A secret name like `ANTHROPIC_API_KEY` | It can be one model call. See `ignore-plain-anthropic-call.yml`. |
| A file named `CLAUDE.md`, `GEMINI.md`, or `AGENTS.md` | Many repositories have these files for local use. See `ignore-claude-md-only.yml`. |
| The word `agent` in a name | See `ignore-job-named-agent.yml`. The job name is `agent`. It only runs tests. |

---

## 4. What to collect in the first version

For each file, collect the **path**, the **content hash**, and the **last commit**.

Never store secret **values**. You can store secret **names**.

| Item | Where it lives | What it gives Port | Collect now? |
| --- | --- | --- | --- |
| Workflow file | `.github/workflows/*.yml` | Identity, engine step, triggers, dispatch inputs, runner, permissions, secret names | Yes |
| Agent code | The path in the `run:` step | Model, prompt, tools, step limit, MCP, sub-agents set in code | Yes, when a script exists |
| Skills | `.claude/skills/*/SKILL.md` relative to the working folder | Name, description, hash | Yes |
| MCP servers | Agent code or `.mcp.json` | Server name, URL or command, auth type | Yes |
| Sub-agents | `.claude/agents/*.md` or agent code | Name, description, tools, model | Yes |
| Owner | GitHub team | Who answers for the agent | Yes, from GitHub, not from a file |
| `package.json` / `requirements.txt` | Repository root | Confirms the SDK name | **No** (medium confirm only) |
| `CLAUDE.md`, `.claude/settings.json` | Repository | Rules and limits | **No** (later, for governance) |
| `CODEOWNERS`, slash commands | Repository | Extra ownership | **No** |

Read the `run:` step to find the agent code. Do **not** guess a path. Common paths are the repository root, `scripts/`, and `.github/agents/`. The path can be anywhere.

If the workflow has `working-directory:`, find skills from that folder.

---

## 5. Map of files in this repository

Each collect workflow has a comment block that starts with `# port-registry:`.

A scanner can use those comments as expected answers.

### 5.1 Collect these — CI runtime agents (strong)

| File | Dialect | Engine sign | What starts it | Can Port start it? | Also collect |
| --- | --- | --- | --- | --- | --- |
| `.github/workflows/collect-claude-code-action.yml` | Claude Code Action | `anthropics/claude-code-action@v1` | `@claude` comment, issue, review | No | Skills, sub-agents, `.mcp.json` |
| `.github/workflows/collect-claude-dispatch.yml` | Claude Code Action | same action | `workflow_dispatch`, `repository_dispatch` | **Yes** | Inputs: `prompt`, `pr_number`. Event type: `port-factory-run` |
| `.github/workflows/collect-claude-sdk.yml` | Claude Agent SDK (JS) | `node scripts/claude-agent.mjs` | `@claude` comment | No | `scripts/claude-agent.mjs` |
| `.github/workflows/collect-python-claude-sdk.yml` | Claude Agent SDK (Python) | `python scripts/claude_agent.py` | `workflow_dispatch` | **Yes** | `scripts/claude_agent.py` |
| `.github/workflows/collect-claude-cli.yml` | Headless Claude CLI | `claude -p` | Label `run-claude`, `workflow_dispatch` | **Yes** | Artifact path `claude-result.json` |
| `.github/workflows/collect-gemini-cli.yml` | Gemini CLI action | `google-github-actions/run-gemini-cli@v0` | `@gemini-cli` comment, pull request | No | Do not copy `GEMINI_CLI_TRUST_WORKSPACE=true` on those triggers |
| `.github/workflows/collect-codex-action.yml` | Codex action | `openai/codex-action@v1` | Pull request | No | `.github/codex/prompts/review.md` |
| `.github/workflows/collect-droid-action.yml` | Factory Droid action | `Factory-AI/droid-action` | `@droid` mention | No | — |
| `.github/workflows/collect-droid-exec.yml` | Factory Droid CLI | `droid exec` | Schedule, `workflow_dispatch` | **Yes** | — |
| `.github/workflows/collect-cursor-cli.yml` | Cursor CLI | `agent -p` | Label `run-cursor`, `workflow_dispatch` | **Yes** | — |
| `.github/workflows/collect-openai-agents-sdk.yml` | OpenAI Agents SDK | `python scripts/openai_agent.py` | `workflow_dispatch`, `repository_dispatch` | **Yes** | `scripts/openai_agent.py` |
| `.github/workflows/collect-deep-agents.yml` | LangChain Deep Agents | `python scripts/deep_agent.py` | Pull request, `workflow_dispatch` | **Yes** | `scripts/deep_agent.py`, `skills/review-diff/SKILL.md` |
| `.github/workflows/collect-vercel-ai-sdk.yml` | Vercel AI SDK | `node scripts/vercel-agent.mjs` | `@ai-sdk` comment | No | `scripts/vercel-agent.mjs` |
| `.github/workflows/collect-crewai.yml` | CrewAI | `python scripts/crewai_agent.py` | Schedule | No | `scripts/crewai_agent.py` |
| `.github/workflows/collect-pydantic-ai.yml` | Pydantic AI | `python scripts/pydantic_agent.py` | `workflow_dispatch` | **Yes** | `scripts/pydantic_agent.py` |
| `.github/workflows/collect-self-hosted.yml` | Claude Code Action | same action | `workflow_dispatch` | **Yes** | Runner labels: `self-hosted`, `linux`, `x64`, `factory` |
| `.github/workflows/collect-mixed-jobs.yml` | Mixed file | action on job `claude` only | Pull request, `workflow_dispatch` | **Yes** (agent job) | Collect job `claude`. Ignore job `unit-tests`. |

### 5.2 Collect these — prompt-defined workflows

| File | Dialect | Engine sign | What starts it | Can Port start it? | Also collect |
| --- | --- | --- | --- | --- | --- |
| `.github/workflows/collect-github-aw.md` | GitHub Agentic Workflows (source) | YAML frontmatter + Markdown body, `engine: copilot` | Weekly schedule | See lock file | The lock file |
| `.github/workflows/collect-github-aw.lock.yml` | GitHub Agentic Workflows (compiled) | `# gh-aw-metadata`, `github/gh-aw-actions/setup` | Schedule, `workflow_dispatch` | **Yes** | The `.md` source |

The Markdown file is the agent prompt. The lock file is the workflow that GitHub Actions runs. Collect **both**.

### 5.3 Collect these — special classes (not a normal CI agent loop)

| File | Class | Why you still collect it | Do not treat it as |
| --- | --- | --- | --- |
| `.github/workflows/collect-jules.yml` | Trigger to a remote agent | The job calls `jules-invoke`. Jules then runs in Google cloud and can open a PR. | An agent that runs on this runner for the whole task |
| `.github/workflows/collect-copilot-assign.yml` | Trigger to a GitHub App agent | The job assigns `copilot-swe-agent[bot]`. Copilot then runs on GitHub Actions. | A CI agent whose tools live in this YAML |
| `.github/workflows/copilot-setup-steps.yml` | Environment for Copilot | The job name **must** be `copilot-setup-steps`. Copilot runs these steps, then starts. | The agent definition |
| `.github/agents/pr-fixer.agent.md` | Custom Copilot agent | GitHub App agent instructions | A workflow file |
| `.gitlab/duo/agent-config.yml` | GitLab Duo flow environment | GitLab reads this path on the default branch. Flows run in GitLab CI. | A GitHub Actions workflow |

### 5.4 Ignore these — not agentic workflows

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
| `.gitlab-ci.yml` | Normal GitLab CI | Tests and image build. Duo config is a different file. |

---

## 6. Corresponding files (next to the YAML)

A workflow is not always the whole agent. Collect the files that the workflow points to.

| Corresponding file | Role | Collect in first version? |
| --- | --- | --- |
| `scripts/claude-agent.mjs` | JS Claude Agent SDK entry | **Yes** |
| `scripts/claude_agent.py` | Python Claude Agent SDK entry | **Yes** |
| `scripts/vercel-agent.mjs` | Vercel `ToolLoopAgent` entry | **Yes** |
| `scripts/openai_agent.py` | OpenAI Agents SDK entry | **Yes** |
| `scripts/deep_agent.py` | Deep Agents entry | **Yes** |
| `scripts/crewai_agent.py` | CrewAI entry | **Yes** |
| `scripts/pydantic_agent.py` | Pydantic AI entry | **Yes** |
| `.claude/skills/open-pr/SKILL.md` | Skill | **Yes** |
| `.claude/agents/reviewer.md` | Sub-agent | **Yes** |
| `.mcp.json` | MCP servers | **Yes** (no secret values) |
| `.github/codex/prompts/review.md` | Codex prompt file | **Yes** (the workflow names it) |
| `skills/review-diff/SKILL.md` | Deep Agents skill | **Yes** |
| `package.json` | Confirms `@anthropic-ai/claude-agent-sdk` and `ai` | No |
| `requirements.txt` | Confirms `claude-agent-sdk`, `deepagents`, others | No |
| `CLAUDE.md` | Rules | No |
| `GEMINI.md` | Rules | No |
| `AGENTS.md` | Memory | No |
| `.claude/settings.json` | Permission limits | No |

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
| Schedule (cron) | `on: schedule` | No | `collect-crewai.yml` |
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
| GitLab CI | `.gitlab/duo/agent-config.yml` `image:` | GitLab starts a CI job for a Duo flow. |
| Remote agent (Jules) | `jules-invoke` | The GitHub job only starts Jules. Jules runs elsewhere. |
| GitHub App agent (Copilot / Claude / Codex on GitHub) | Assign the bot, optional `copilot-setup-steps.yml` | Defined in the app. The setup file is only the environment. |

GitHub-hosted runners delete the disk at the end of the job. An agent transcript survives only if the workflow uploads it (see `collect-claude-cli.yml`).

---

## 9. SDKs and package names

Use these names when you read a dependency file. This is a **medium** confirm. It is not enough alone.

| SDK / tool | Package name | Language |
| --- | --- | --- |
| Claude Agent SDK | `@anthropic-ai/claude-agent-sdk` | npm |
| Claude Agent SDK | `claude-agent-sdk` | Python |
| Vercel AI SDK | `ai` | npm |
| LangChain Deep Agents | `deepagents` | Python |
| OpenAI Agents SDK | `openai-agents` | Python |
| CrewAI | `crewai` | Python |
| Pydantic AI | `pydantic-ai` | Python |

A **harness** is an agent loop with built-in tools, files, skills, and sub-agents. The Claude Agent SDK and Deep Agents are harnesses. The Vercel AI SDK and the OpenAI Agents SDK are lighter loops.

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
12. Also look for `.gitlab/duo/agent-config.yml`.
13. Do **not** collect a job only because `CLAUDE.md` exists, or because the job name has the word `agent`, or because a secret name looks like a model key.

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

## 12. What this repository does not cover (next phases)

Do not expect these answers from this mock:

1. Connect to an actual agent (for example Claude) and run it.
2. See the output, the log, and the session of a real run.
3. Invoke an agent from a Port workflow.
4. See which identity opens a PR, and if Port can pull PRs that an agent opened.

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
- [Factory Droid Action](https://github.com/Factory-AI/droid-action)
- [Jules Invoke](https://github.com/google-labs-code/jules-action)
- [Cursor CLI in GitHub Actions](https://cursor.com/docs/cli/github-actions)
- [GitHub Agentic Workflows](https://docs.github.com/en/copilot/how-tos/github-agentic-workflows/creating-github-agentic-workflows)
- [Copilot setup steps](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/customize-the-agent-environment)
- [GitLab Duo agent-config.yml](https://docs.gitlab.com/user/duo_agent_platform/flows/execution/agent-config-yaml/)
