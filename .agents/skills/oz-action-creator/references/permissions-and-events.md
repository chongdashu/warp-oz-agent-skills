# Permissions and Event Mapping

Use this as a design aid while drafting workflow YAML.

## Event selection

- `pull_request`:
  - Best for review/validation on opened, synchronized, or ready-for-review transitions.
- `issues`:
  - Best for label-driven or lifecycle issue automation.
- `issue_comment` and `pull_request_review_comment`:
  - Best for interactive agent requests.
- `workflow_run`:
  - Best for reacting to failed CI workflows.
- `schedule`:
  - Best for periodic summaries and reports.

## Permission planning

Start with least privilege and expand only when needed.

- `contents: read`
  - Repository reads and standard checkout.
- `contents: write`
  - Commit/push changes.
- `pull-requests: write`
  - Create PRs, comments, and reviews.
- `issues: write`
  - Post/modify issue comments.
- `actions: read` / `checks: read`
  - Inspect workflow/check failures.

## Guard examples

- Prevent bot loops with branch name checks.
- Restrict label-triggered workflows with explicit label condition.
- Gate optional steps with output flags from previous steps.
