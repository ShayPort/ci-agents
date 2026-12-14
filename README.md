# CI agents — mock repository for the AI registry

This repository is a **mock**. It holds example files. The files show what a CI runtime agent looks like. They also show files that look similar, but are **not** agents.

Use this repository to learn **what to pull** and **when**.

The catalog follows **#proj-ai-registry-taskforce** feedback. It shows **AGENTS.md**, **Claude**, **Claude Agent SDK**, **Copilot**, **VS Code prompts**, **Cursor**, **Codex**, **Gemini**, **GitHub Agentic Workflows**, plus **Vercel AI SDK** and **Pydantic AI** CI examples.

The source spec is: [Spec: CI runtime agents for the Software Factory](https://app.notion.com/p/4359be8ff7e381e89236dfe7bae75f37).

Scanner globs for instruction files live in `catalog/instruction-file-kinds.yaml`. CI job rules and the full file map are in this README (sections 3 and 5–6).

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

## 3. When is a workflow job a CI runtime agent?

A workflow file is **not** an agent by itself. Collect the job only when you see a **strong** or **medium** sign below.

**Instruction files** (`AGENTS.md`, `CLAUDE.md`, Copilot markdown, and so on) are collected separately through GitHub file-kind ingestion (`catalog/instruction-file-kinds.yaml`). They explain how tools behave in the repo. They do **not** register a CI agent unless a workflow job also has a sign. See `ignore-claude-md-only.yml`.

### 3.1 Strong signs

| Sign | Example in this repository |
| --- | --- |
| Agent GitHub Action | `anthropics/claude-code-action`, `google-github-actions/run-gemini-cli`, `openai/codex-action` |
| Agent CLI in a step | `claude -p`, Cursor `agent -p` |
| Script imports an agent SDK | `scripts/claude-agent.mjs`, `scripts/vercel-agent.mjs`, `scripts/pydantic_agent.py` |
| GitHub Agentic Workflows (compiled) | `# gh-aw-metadata`, `github/gh-aw-actions/setup` |

### 3.2 Medium signs — collect, mark the class

| Sign | Example | Class |
| --- | --- | --- |
| Dependency file lists SDK **and** job runs the linked script | `package.json` + `collect-vercel-ai-sdk.yml` | CI runtime agent |
| Job name `copilot-setup-steps` | `copilot-setup-steps.yml` | Copilot **environment**, not the agent |
| Job assigns `copilot-swe-agent[bot]` | `collect-copilot-assign.yml` | **Trigger** to GitHub App agent |

If a job has **no** strong or medium sign, ignore it (including all `ignore-*.yml` examples).

---

## 4. What to collect (metadata)

For every collected path: **path**, **content hash**, **last commit**. Never store secret **values**; secret **names** in workflows are OK.

---

## 5. File map — what exists, how files relate, collect or not

Each row is a real file in this mock. **Relates to** names the parent workflow or sibling file. **Collect** is the registry decision and **why** is one line.

Collect workflows also have `# port-registry:` comments scanners can use as golden answers.

### 5.1 Shared memory

| File | Relates to | Collect? | Why |
| --- | --- | --- | --- |
| `AGENTS.md` | Codex, Cursor, Copilot (local) | **Yes** (file kind) | Shared [agents.md](https://agents.md/) memory; not a CI job |
| `AGENTS.override.md` | Codex | **Yes** (file kind) | Codex-specific override |

### 5.2 Claude

| File | Relates to | Collect? | Why |
| --- | --- | --- | --- |
| `collect-claude-code-action.yml` | `@claude` triggers | **Yes** (CI agent) | `anthropics/claude-code-action` |
| `collect-claude-dispatch.yml` | Port / `workflow_dispatch` | **Yes** (CI agent) | Same action; Port can dispatch |
| `collect-claude-sdk.yml` | `scripts/claude-agent.mjs` | **Yes** (CI agent) | Strong sign: SDK script in `run:` |
| `scripts/claude-agent.mjs` | `collect-claude-sdk.yml` | **Yes** (agent code) | Entry script named by workflow |
| `collect-claude-cli.yml` | artifact `claude-result.json` | **Yes** (CI agent) | `claude -p` headless CLI |
| `CLAUDE.md` | Claude Code (any runner) | **Yes** (file kind) | Memory; does not start CI alone |
| `.claude/settings.json` | Claude Code | **Yes** (file kind) | Permissions |
| `.claude/rules/no-secrets.md` | Claude Code | **Yes** (file kind) | Project rules |
| `.claude/skills/open-pr/SKILL.md` | Claude in CI checkout | **Yes** (skill) | Loaded when Claude runs here |
| `.claude/agents/reviewer.md` | Claude in CI checkout | **Yes** (sub-agent) | Same |
| `.mcp.json` | Claude SDK / Claude Code | **Yes** (MCP) | Server names and commands; no secret values |

### 5.3 Copilot and VS Code

| File | Relates to | Collect? | Why |
| --- | --- | --- | --- |
| `.github/copilot-instructions.md` | Copilot in GitHub/IDE | **Yes** (file kind) | Default repo instructions |
| `.github/instructions/testing.instructions.md` | Copilot | **Yes** (file kind) | Path-scoped instructions |
| `.github/agents/pr-fixer.agent.md` | Copilot custom agent | **Yes** (file kind) | Agent definition markdown |
| `.agents/skills/pr-summary/SKILL.md` | Copilot / Codex skills | **Yes** (file kind) | Shared skills folder pattern |
| `.github/prompts/fix-tests.prompt.md` | VS Code Copilot | **Yes** (file kind) | Prompt file |
| `copilot-setup-steps.yml` | Copilot coding agent | **Yes** (medium) | Environment job name is fixed |
| `collect-copilot-assign.yml` | `copilot-swe-agent[bot]` | **Yes** (medium) | Assign trigger only |

### 5.4 Cursor, Codex, Gemini

| File | Relates to | Collect? | Why |
| --- | --- | --- | --- |
| `.cursor/rules/registry-example.mdc` | Cursor IDE | **Yes** (file kind) | Rules |
| `.cursor/mcp.json` | Cursor | **Yes** (file kind) | MCP config |
| `collect-cursor-cli.yml` | `CURSOR_API_KEY` | **Yes** (CI agent) | `agent -p` on runner |
| `.codex/config.toml` | Codex | **Yes** (file kind) | Project config |
| `.github/codex/prompts/review.md` | `collect-codex-action.yml` | **Yes** (file kind + prompt) | Named by workflow |
| `collect-codex-action.yml` | PR events | **Yes** (CI agent) | `openai/codex-action` |
| `GEMINI.md` | Gemini CLI | **Yes** (file kind) | Context file |
| `.gemini/settings.json` | Gemini CLI | **Yes** (file kind) | CLI settings |
| `collect-gemini-cli.yml` | comments / PR | **Yes** (CI agent) | `run-gemini-cli` action |

### 5.5 SDK scripts (CI)

| File | Relates to | Collect? | Why |
| --- | --- | --- | --- |
| `collect-vercel-ai-sdk.yml` | `scripts/vercel-agent.mjs` | **Yes** (CI agent) | Runs Vercel `ai` ToolLoopAgent |
| `scripts/vercel-agent.mjs` | `collect-vercel-ai-sdk.yml` | **Yes** (agent code) | Strong SDK import |
| `package.json` | SDK workflows | **No** alone | Medium confirm for `ai`, `@anthropic-ai/claude-agent-sdk` |
| `collect-pydantic-ai.yml` | `scripts/pydantic_agent.py` | **Yes** (CI agent) | `workflow_dispatch` + SDK script |
| `scripts/pydantic_agent.py` | `collect-pydantic-ai.yml` | **Yes** (agent code) | `pydantic_ai.Agent` |
| `requirements.txt` | `collect-pydantic-ai.yml` | **No** alone | Medium confirm for `pydantic-ai` |

### 5.6 GitHub Agentic Workflows

| File | Relates to | Collect? | Why |
| --- | --- | --- | --- |
| `collect-github-aw.md` | `collect-github-aw.lock.yml` | **Yes** | Source prompt and metadata |
| `collect-github-aw.lock.yml` | `.md` source | **Yes** (CI agent) | Compiled workflow GitHub runs |

### 5.7 Do not collect as CI agents (`ignore-*.yml`)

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
| `.github/workflows/ignore-plain-anthropic-call.yml` | One-shot API call | `ANTHROPIC_API_KEY` but no agent loop |
| `.github/workflows/ignore-claude-md-only.yml` | Rules only | Prints `CLAUDE.md`; no engine step |
| `.github/workflows/ignore-openai-key-in-tests.yml` | Test secret | `OPENAI_API_KEY: fake-for-tests` for unit tests |
| `.gitlab-ci.yml` | Normal GitLab CI | Tests and image build only |

---

## 6. Example — how files chain together (Claude Agent SDK)

Use this when you explain relations to the team.

1. **Scanner opens** `.github/workflows/collect-claude-sdk.yml` and finds a **strong sign**: `run: node scripts/claude-agent.mjs`.
2. **It collects the workflow** (triggers, permissions, secret names) as one **CI runtime agent** entity.
3. **It opens** `scripts/claude-agent.mjs` because the workflow names that path. That file is **agent code** (model, tools, limits in code).
4. **In the same repo checkout**, Claude loads **instruction files**: `CLAUDE.md`, `.claude/skills/open-pr/SKILL.md`, `.claude/agents/reviewer.md`, `.mcp.json`. Collect these as **linked assets** (file kind / skill / MCP), not as proof that CI runs.
5. **It does not** register `ignore-claude-md-only.yml` as an agent: that job only prints `CLAUDE.md` and has no SDK, Action, or CLI step.

Same pattern for Pydantic: `collect-pydantic-ai.yml` → `scripts/pydantic_agent.py`. For Vercel: `collect-vercel-ai-sdk.yml` → `scripts/vercel-agent.mjs`.

---

## 7. Live run findings (Claude Code from Port)

A real `workflow_dispatch` on `collect-claude-dispatch.yml` with prompt `testing 123` **succeeds** but the reply is easy to miss:

1. **`anthropics/claude-code-action` hides the model transcript by default** (`show_full_output: false`). The log shows metadata JSON (cost, turns), not the answer text.
2. **Transcripts on the runner are ephemeral** unless you upload an artifact (`collect-claude-cli.yml` pattern) or post to an issue/PR comment.
3. **Fix in this repo:** `collect-claude-dispatch.yml` sets `show_full_output: true` so the Actions log shows the reply. For Factory stats (tokens, cost, duration), add a step that reports to Port — the thread suggested this.

---

## 8. What can start an agent (triggers)

A Git event starts the workflow. The `on:` block shows the event.

| Trigger | YAML | Port can start this? | Example file |
| --- | --- | --- | --- |
| New comment | `on: issue_comment` | No (unless you post a comment with a GitHub App) | `collect-claude-code-action.yml` |
| Mention in the comment | `if: contains(..., '@claude')` | No | same |
| Pull request opened or updated | `on: pull_request` | No | `collect-codex-action.yml` |
| Comment mention | `if: contains(..., '@ai-sdk')` | No | `collect-vercel-ai-sdk.yml` |
| Issue labeled | `on: issues` + `types: [labeled]` | Indirect (add a label) | `collect-cursor-cli.yml` |
| Issue assigned to an app agent | Assign `copilot-swe-agent[bot]` | Indirect | `collect-copilot-assign.yml` |
| Manual button / API | `on: workflow_dispatch` | **Yes** | `collect-claude-dispatch.yml` |
| API event | `on: repository_dispatch` | **Yes** | `collect-claude-dispatch.yml` |

Collect the input names for `workflow_dispatch`. Collect the event types for `repository_dispatch`.

If the agent starts **only** on an `@claude` comment, Port cannot start it in a direct way.

---

## 9. Runtimes (where the job runs)

| Runtime | How you see it | Notes |
| --- | --- | --- |
| GitHub-hosted | `runs-on: ubuntu-latest` | GitHub starts a new machine. GitHub deletes it after the job. |
| Self-hosted | `runs-on: self-hosted` or custom labels | The runner app opens HTTPS **out** to GitHub. No inbound port. |
| GitHub App agent (Copilot on GitHub) | Assign the bot, optional `copilot-setup-steps.yml` | Agent definition lives in GitHub; YAML is trigger/setup only. |

GitHub-hosted runners delete the disk at the end of the job. An agent transcript survives only if the workflow uploads it (see `collect-claude-cli.yml`).

---

## 10. Package names (medium confirm)

| Package | Language | Linked workflow |
| --- | --- | --- |
| `@anthropic-ai/claude-agent-sdk` | npm | `collect-claude-sdk.yml` |
| `ai` (Vercel AI SDK) | npm | `collect-vercel-ai-sdk.yml` |
| `pydantic-ai` | Python | `collect-pydantic-ai.yml` |

---

## 11. How a scanner should walk this repository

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
12. Ingest instruction paths from `catalog/instruction-file-kinds.yaml` through GitHub file kind.
13. Do **not** register a CI agent only because `AGENTS.md` or `CLAUDE.md` exists.

---

## 12. How Port starts an agent (later work)

This repository only shows files. It does not start agents.

When Port is ready to start an agent:

1. Use `workflow_dispatch` or `repository_dispatch`.
2. Pass the inputs that the workflow names.
3. Wait for the GitHub run.
4. Read the run result. Read any uploaded artifact.
5. Link the PR or comment that the agent created.

The job must report back by itself today (`report_work_item`). That glue is not in this mock.

---

## 13. What this repository does not cover

1. Port `report_work_item` glue after a CI run (recommended in Slack thread).
2. Other SDKs (LangChain, CrewAI, Jules, Droid, …) — not exemplified here.
3. GitLab Duo flows.

---

## 14. How to check the mock labels

From the repository root:

```bash
node --test tests/retrieval-comments.test.mjs
```

The test checks that:

- Files that start with `collect-` (and `copilot-setup-steps.yml`) say `collect: true`.
- Files that start with `ignore-` say `collect: false`.
- Ignore files do not use known agent actions.

---

## 15. Slack announcement draft

Copy-ready text for **#proj-ai-registry-taskforce**: [docs/slack-registry-announcement.md](docs/slack-registry-announcement.md).

---

## 16. Sources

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
