---
name: execute-plan
description: Execute the approved NurTasks task named by its exact public T ID.
---

# Execute one NurTasks task

Require the exact public T ID, such as T0042. If missing, ask for it. Never show a task or plan list, search for likely matches, or accept an OpenSpec ID as execution input.

Follow the installed NurTasks MCP schema (`get_task`) and the NurTask agent contract at `~/Workspace/projects/NurByte/NurTask/docs/agent-rest.md`. When running in AGY without NurTasks MCP configured, use the NurTask Agent REST API (`https://tasks.nurbyte.dev/api/agent/v1` with `Authorization: Bearer <AGENT_RUN_TOKEN>`, `X-Agent-Id`, and `X-Run-Id`) if `AGENT_RUN_TOKEN` is already provided in the environment; never use human OTP/session cookies or probe `.env` files. If neither MCP access nor `AGENT_RUN_TOKEN` is available, or the task is inaccessible or its status does not authorize execution, report the specific blocker. Use the task and current revision as the sole assignment. Use linked OpenSpec material for technical details and evidence without expanding the approved task scope.

Verify the repository, current branch and user edits. Follow required review and acceptance gates with one implementation owner. Record evidence and permitted transitions using the current revision. On conflict re-read the same ID. Preserve human approval, resolution and publication gates.
