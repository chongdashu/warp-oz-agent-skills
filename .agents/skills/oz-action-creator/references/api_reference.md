# Oz Agent Action Inputs (Practical Reference)

Commonly used inputs:

- `prompt`:
  - Inline task instructions for the agent.
- `saved_prompt`:
  - Optional saved prompt id.
- `skill`:
  - Optional skill selector (`skill_name`, `repo:skill_name`, `org/repo:skill_name`).
- `profile`:
  - Optional execution profile.
- `output_format`:
  - `text` (default) or `json` for machine-parsed flows.
- `warp_api_key`:
  - API key from repository secret.

Other useful options:
- `cwd`, `model`, `name`, `mcp`, `share`, `oz_channel`, `oz_version`.

## Environment variables

- `GH_TOKEN`:
  - Required when the workflow uses `gh` CLI or GitHub API interactions.

## Implementation note

Prefer explicit prompt contracts when downstream steps depend on generated files or strict JSON schemas.
