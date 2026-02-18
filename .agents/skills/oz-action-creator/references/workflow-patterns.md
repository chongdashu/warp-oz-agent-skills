# Oz Workflow Patterns

Use these patterns when authoring `.github/workflows/*.yml` for Oz automation.

## 1. Core skeleton

```yaml
name: Workflow Name

on:
  workflow_dispatch:

jobs:
  task:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v4
      - name: Run Oz Agent
        uses: warpdotdev/oz-agent-action@v1
        env:
          GH_TOKEN: ${{ github.token }}
        with:
          warp_api_key: ${{ secrets.WARP_API_KEY }}
          prompt: |
            Task instructions here.
```

## 2. Event families

- PR events: review, validation, code comments.
- Issue events: triage, fix attempts, labeling workflows.
- Comment events: request-driven follow-up.
- Workflow-run events: remediation after failures.
- Schedule events: recurring summaries and reporting.

## 3. Context staging

When prompts need large context:
- Fetch context with `gh` or GitHub API.
- Save structured context to files.
- Reference those files in prompt instructions.

## 4. Output handling modes

- Text mode:
  - Read `steps.agent.outputs.agent_output`.
  - Post directly to issue/PR/chat destination.
- JSON mode:
  - Set `output_format: json`.
  - Parse and validate generated content before posting.

## 5. Safe write flow

For workflows that modify code:
- Check for no-op (`git status --porcelain`).
- Configure bot git identity.
- Create predictable branch names.
- Push branch and create PR with clear summary.
