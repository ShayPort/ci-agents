# Slack post — copy into #proj-ai-registry-taskforce

> In Slack, use `*bold*` for emphasis. Paste everything below the line.

---

*CI agents mock repo* → https://github.com/port-labs/ci-agents

*Goal*
We need one mock repo that shows what a *CI runtime agent* looks like on GitHub: which workflows to collect, which files go with them, and what to ignore. Port starts agents via GitHub dispatch — not by connecting to the runner.

────────────

*What we built (on `main`)*
• `collect-*.yml` — one pattern per CI agent (jobs off unless `ENABLE_MOCK_AGENTS=true`)
• `scripts/*` — agent entry when the workflow runs repo code
• Instruction fixtures — AGENTS.md, Claude, Copilot, Cursor, Codex, Gemini (file-kind ingestion)
• `ignore-*.yml` — traps (not agents)
• `README.md` + `catalog/instruction-file-kinds.yaml`

────────────

*How to read the README*

*§3 — Is this job an agent?*
Open the workflow → look at each *job*. Collect only if you see a *strong* sign (agent Action, `claude -p`, SDK in `run:`) or *medium* sign (Copilot setup / assign). No sign → ignore.

*§5 — File map*
Every example file: path → *relates to* → *collect?* → *why*. Use this for Ocean file-kind + Port links.

*§6 — Worked example*
One chain: workflow → script → skills/MCP. Start here if you are new.

Extra: `# port-registry:` = golden answers. `AGENTS.md` alone ≠ CI agent (`ignore-claude-md-only.yml`).

────────────

*CI agents coverage in the mock*
Claude Code Action · Claude Agent SDK · Claude CLI · Gemini CLI · Codex action · Cursor CLI · Copilot assign + setup steps · GitHub Agentic Workflows (md + lock) · Vercel AI SDK · Pydantic AI

────────────

*Example — Claude Agent SDK*
*Use case:* `@claude` comment runs *our* loop in CI (not only hosted Action defaults).

• `collect-claude-sdk.yml` → *when/how* (trigger, runner, secrets, `run: …/claude-agent.mjs`)
• `scripts/claude-agent.mjs` → *agent + harness* (SDK import, tools, turns) = *agent code*
• `CLAUDE.md`, `.claude/skills/`, `.mcp.json` → *environment* — collect as *linked* files, not proof CI runs alone

Collect workflow + script together. Skip `ignore-claude-md-only.yml` (prints rules only).

────────────

*Agent run testing findings*

*What I did:* `ANTHROPIC_API_KEY` + `ENABLE_MOCK_AGENTS=true` → manual *Claude Code from Port* with prompt `testing 123` → https://github.com/port-labs/ci-agents/actions/runs/49149941393

*Results:* job OK; reply text *hidden* by default (`show_full_output: false`); runner disk wiped after job.

*More detail for us / customers:*
• Reply in log → `show_full_output: true` (on dispatch workflow in repo)
• Saved transcript → `claude -p` + upload artifact (`collect-claude-cli.yml`)
• Comment on GitHub → run on issue/PR context
• Factory stats → add step to report tokens/cost/time to Port