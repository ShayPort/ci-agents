# AGENTS.md (shared standard)

This repository follows the [AGENTS.md](https://agents.md/) format. Codex, Cursor, Copilot, and other tools can read it for repo memory.

**Registry rule:** collect this path as an **instruction file kind** (`catalog/instruction-file-kinds.yaml`). Do **not** treat `AGENTS.md` alone as proof that a CI workflow runs an agent. See `ignore-claude-md-only.yml` for the trap pattern.

Related in this mock: `AGENTS.override.md` (Codex), dialect-specific files under `.claude/`, `.cursor/`, `.codex/`, `.gemini/`, and Copilot paths under `.github/`.