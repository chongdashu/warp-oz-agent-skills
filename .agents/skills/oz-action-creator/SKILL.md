---
name: oz-action-creator
description: "Design and refine Oz-powered GitHub workflow actions for project automation. Use when creating or updating `.github/workflows/*.yml` files that run `warpdotdev/oz-agent-action` for reviews, fixes, summaries, or response flows."
metadata:
  short-description: "General Oz GitHub workflow authoring guide."
---

# Oz Action Creator

Create reliable GitHub workflow automations that run Oz agent tasks safely and predictably.

## Philosophy: Event-Driven Automation With Guardrails

An Oz workflow should be explicit about when it runs, what it can change, and how it reports outcomes.

**Before writing workflow YAML, decide:**
- Which event should trigger the workflow, and what filter avoids noisy runs?
- What is the minimum permission set the job needs?
- Should the workflow read context only, write code, post comments, or create pull requests?
- What failure behavior is acceptable (silent skip, comment, or hard fail)?

**Core principles:**
1. Trigger precision: narrow event conditions to avoid accidental executions.
2. Least privilege: grant only required repository permissions.
3. Deterministic handoffs: make prompt construction and output consumption explicit.
4. Observable outcomes: always leave clear signals (comment, artifact, PR, or logs).

## Workflow Blueprint

### 1. Choose trigger and filters
- Select events that match the task lifecycle (`pull_request`, `issues`, `issue_comment`, `workflow_run`, `schedule`).
- Add `types` and job-level `if` guards to avoid unwanted runs.
- Prevent loops when workflows can self-trigger.

### 2. Set permissions intentionally
- Start minimal, then add only needed scopes.
- Typical scopes: `contents`, `pull-requests`, `issues`, `actions`, `checks`.
- Use read access for analysis-only flows; write access only for mutation flows.

### 3. Build context for the agent
- Gather repository/event context in a dedicated prep step.
- For complex context, write files in workspace and reference those files in the prompt.
- Keep prompt instructions explicit about expected outputs and constraints.

### 4. Run Oz Agent action
- Use `warpdotdev/oz-agent-action@v1`.
- Pass `warp_api_key` from secrets.
- Pass `GH_TOKEN` in env when GitHub CLI/API operations are expected.
- Use `output_format: json` when downstream parsing is required.

### 5. Handle outcomes
- If workflow expects code changes, detect clean/no-change state before commit/PR creation.
- If workflow expects text output, post it to the destination (PR, issue, Slack, or summary).
- Add explicit error-report step for failed agent runs when user visibility matters.

### 6. Validate behavior
- Verify trigger conditions with representative events.
- Validate JSON payload files before posting.
- Confirm branch and PR targeting logic for write paths.

## Workflow Patterns

### Pattern A: Analysis and comment
Use when the workflow should analyze content and post feedback, without changing code.

### Pattern B: Fix and PR creation
Use when the workflow may modify files and open/update a branch and PR.

### Pattern C: Reply automation
Use when workflow should respond to comments or reviews and optionally commit targeted fixes.

### Pattern D: Scheduled digest
Use when workflow runs on cron and publishes a summary to external systems.

## Prompt Design Rules

- Include concrete event context (numbers, titles, branch names, changed files).
- State exactly what files the agent can read or modify.
- Specify expected output artifact (`review.json`, `responses.json`, or plain summary).
- Include explicit prohibitions when needed (for example, no git operations inside agent step).

## Anti-Patterns to Avoid

- **Overbroad triggers**: running on every event without filters.
- **Permission inflation**: defaulting to write access across all scopes.
- **Implicit output contracts**: expecting files or formats not specified in prompt.
- **Missing no-op path**: failing workflow when the agent makes no change.
- **Loop-prone branches**: auto-fix workflows re-triggering themselves.
- **Unvalidated JSON handoffs**: posting invalid generated payloads.

## Variation Guidance

Adapt workflow shape to task risk and ownership model.

- For high-risk write flows, add stronger guardrails and explicit verification steps.
- For communication flows, prioritize robust formatting and fallback messages.
- For PR-review flows, constrain agent to diff and enforce strict output schema.
- For scheduled/reporting flows, include empty-result handling.

## Quick Build Checklist

- Trigger + `if` guards are narrow and intentional.
- Permissions are minimal and justified.
- Prompt includes context, constraints, and output contract.
- Oz action inputs are wired via secrets/vars correctly.
- Post-processing handles both success and no-op cases.
- Failure path produces useful visibility.

See `references/workflow-patterns.md`, `references/permissions-and-events.md`, and `references/validation-checklist.md` for reusable details.

## Remember

A strong Oz workflow is predictable, auditable, and safe to run repeatedly in real repositories.
