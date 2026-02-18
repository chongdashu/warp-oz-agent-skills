# Workflow Validation Checklist

Run this checklist before merging workflow changes.

## Trigger and guard checks
- Event type matches intent.
- `types` filters are set where applicable.
- Job `if` guard prevents noisy or recursive execution.

## Security checks
- Permissions are minimum required.
- Secrets are consumed only where needed.
- External endpoints (if any) have basic failure handling.

## Prompt checks
- Prompt includes explicit context from event payload.
- Prompt defines expected output format.
- Prompt includes boundaries and constraints.

## Execution checks
- Oz action input wiring is valid.
- Output handling supports empty/no-op outcomes.
- JSON outputs are validated before API posting.

## Release checks
- Test with `workflow_dispatch` where possible.
- Verify comments/PRs land in expected destination.
- Confirm failure mode produces a useful signal.
