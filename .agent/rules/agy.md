# AGY Project Instructions

- Keep AGY-specific customizations in this `.agent/` directory (or globally under `~/.gemini/config/`). Never modify, write, or delete files inside `~/.codex`.
- Read `/Users/robertmichalski/Workspace/projects/NurByte/.nurbyte/shared/ESSENTIALS.md` once for shared NurByte rules, and respect this repository's `AGENTS.md` (when present) as well as global AGY rules.
- **NurTask access**: Use the `nurtask` MCP server when configured in AGY. Otherwise, use the NurTask Agent REST API (`https://tasks.nurbyte.dev/api/agent/v1` with `Authorization: Bearer <AGENT_RUN_TOKEN>`, `X-Agent-Id`, and `X-Run-Id`) if `AGENT_RUN_TOKEN` is already available in the environment. Never use human OTP/session cookies or probe `.env` files for credentials; if neither MCP nor `AGENT_RUN_TOKEN` is available, report the exact missing capability.
