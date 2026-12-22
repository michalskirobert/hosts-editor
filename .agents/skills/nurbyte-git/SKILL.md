---
name: nurbyte-git
description: Prepare a scoped commit or approval-gated direct NurByte publication.
---

Select the assigned repository and follow .nurbyte/policies/GIT-CHECKLIST.md. Check exact candidate, approvals, publication target and cleanup. Use shared push.py and its check-only mode. Direct release uses --release, --approved-sha, --merge-target master and --expected-target-sha. Report server rejections and preserve protection. No PR fallback or subagents for routine Git.
