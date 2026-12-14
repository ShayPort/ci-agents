# CI agents mock repo — Slack announcement

Copy the blocks below into **#proj-ai-registry-taskforce** (or edit first).

---

## Goal

The AI registry must know what a **CI runtime agent** looks like in a customer repo.

This mock shows real file shapes: workflows, agent code, side files, and traps.

Port starts agents through **GitHub** (dispatch). Port does not connect to the CI runner.

---

## What we built

Repository: [port-labs/ci-agents](https://github.com/port-labs/ci-agents) on `main`.

- **Collect workflows** — one pattern per major CI agent (`collect-*.yml`, plus `copilot-setup-steps.yml`)
- **Agent scripts** — entry code when the workflow runs a repo script (`scripts/…`)
- **Instruction fixtures** — AGENTS.md, Claude, Copilot, Cursor, Codex, Gemini paths (for GitHub file-kind ingestion)
- **Ignore workflows** — jobs that must not register as agents (`ignore-*.yml`)
- **README** — rules and a per-file map; `catalog/instruction-file-kinds.yaml` — Ocean globs

---

## How to read the README

### Section 3 — Is this job an agent?

Open a workflow file. Look at each **job**.

A job is a CI runtime agent only if it has:

- a **strong** sign (agent Action, `claude -p`, SDK script in `run:`, …), or
- a **medium** sign (for example Copilot `copilot-setup-steps` or assign to `copilot-swe-agent[bot]`).

If the job has no sign, **ignore** it.

### Section 5 — File map

This is a table of **every example file** in the repo.

For each file you see:

| Column | Meaning |
| --- | --- |
| File | Path in the repository |
| Relates to | Parent workflow or sibling file it depends on |
| Collect? | Yes or no for the registry |
| Why | One line reason |

Use this table when you design GitHub file-kind ingestion and links in Port.

### Section 6 — Worked example

One full story: workflow → agent script → related markdown and MCP.

Use it when you explain a real customer repo to the team.

**Also**

- `# port-registry:` comments on collect workflows = expected scanner answers
- `ignore-*.yml` = do **not** register as agents
- `AGENTS.md` / `CLAUDE.md` **alone** are not a CI agent; the workflow must run an engine (`ignore-claude-md-only.yml`)

---

## CI agents coverage in the mock repo

1. **Claude Code Action** — comment trigger + Port `workflow_dispatch`
2. **Claude Agent SDK** — `scripts/claude-agent.mjs` in CI
3. **Claude CLI (headless)** — `claude -p` and artifact upload
4. **Gemini CLI** — `google-github-actions/run-gemini-cli`
5. **OpenAI Codex** — `openai/codex-action`
6. **Cursor CLI** — `agent -p`
7. **GitHub Copilot** — issue assign to app agent + `copilot-setup-steps`
8. **GitHub Agentic Workflows** — `.md` source + `.lock.yml`
9. **Vercel AI SDK** — `scripts/vercel-agent.mjs` (`ToolLoopAgent`)
10. **Pydantic AI** — `scripts/pydantic_agent.py`

---

## Example — Claude Agent SDK use case

**Customer intent:** On an `@claude` comment, run **our** agent loop in CI with repo tools, skills, and MCP.

| Piece | File | Role |
| --- | --- | --- |
| Orchestration | `collect-claude-sdk.yml` | When the job runs, runner, permissions, secrets, and `run: node scripts/claude-agent.mjs` |
| Agent + harness | `scripts/claude-agent.mjs` | Imports `@anthropic-ai/claude-agent-sdk`, sets model, tools, turn limits, runs the loop — **agent code** |
| Environment / assets | `CLAUDE.md`, `.claude/skills/`, `.claude/agents/`, `.mcp.json` | Rules, skills, sub-agents, MCP — collect as **linked config**, not as proof CI runs without the workflow |

**Collect:** workflow + `claude-agent.mjs` as one CI agent; link instruction and MCP files to that entity.

**Do not collect:** `ignore-claude-md-only.yml` — it only prints `CLAUDE.md`; there is no engine step.

Same pattern: Pydantic (`collect-pydantic-ai.yml` → `pydantic_agent.py`), Vercel (`collect-vercel-ai-sdk.yml` → `vercel-agent.mjs`).

---

## Agent run testing findings

### What I did

1. Set repository secret `ANTHROPIC_API_KEY` and variable `ENABLE_MOCK_AGENTS=true`.
2. Ran workflow **Claude Code from Port** (`.github/workflows/collect-claude-dispatch.yml`) manually with prompt `testing 123`.
3. Opened the Actions run: [run 49149941393](https://github.com/port-labs/ci-agents/actions/runs/49149941393).

### Results

- The job **succeeded** (about one turn; cost metadata appeared in logs).
- The **answer text** was hard to see: `anthropics/claude-code-action` hides full output by default (`show_full_output: false`).
- Session files on the runner are **deleted** when the job ends unless the workflow saves them.

### More run details — for us and for customers

| Need | What to do |
| --- | --- |
| See the reply in the Actions log | Set `show_full_output: true` on the Claude Code action (done on dispatch workflow in the repo). |
| Keep a structured transcript | Use the `collect-claude-cli.yml` pattern: `claude -p` → JSON file → `upload-artifact`. |
| See output on issue or PR | Trigger in comment or PR context so the action can **post a comment**. |
| Factory metrics (tokens, cost, duration) | Add a workflow step to **report to Port** after the agent step. |

---