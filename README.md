# Oz Agent Skills

> **As Seen In:** [Warp Just Changed Cloud Agents Forever (Oz)](https://www.youtube.com/watch?v=BM5rDHLuKY4) by [@AI Oriented Dev](https://www.youtube.com/@aiorienteddev)

A collection of reusable [Agent Skills](https://docs.warp.dev/agent-platform/capabilities/skills) for [Warp](https://www.warp.dev/) and [Oz](https://oz.warp.dev/) cloud agents.

## What Are Agent Skills?

Agent Skills are markdown files that teach AI agents how to perform specific tasks. Each skill lives in a folder with a `SKILL.md` file containing metadata and step-by-step instructions. When you work with agents in Warp, they automatically discover and use these skills to provide context-aware help.

Think of skills as onboarding guides — they give agents the procedural knowledge they need to be reliable experts in a specific domain.

## Skills in This Repo

| Skill | Description |
|-------|-------------|
| [`oz-skill-creator`](.agents/skills/oz-skill-creator/) | Create well-designed Oz agent skills for any project. Covers skill format, trigger-context design, guardrails, anti-patterns, and deployment across local, cloud, scheduled, and GitHub Action entrypoints. |
| [`oz-action-creator`](.agents/skills/oz-action-creator/) | Design and refine Oz-powered GitHub workflow actions. Covers event triggers, permissions, prompt construction, output handling, and validation for `warpdotdev/oz-agent-action` workflows. Includes reference docs, a workflow linter script, and a starter template. |

## Quick Start

### Use a skill in your project

Copy a skill folder into your project's `.agents/skills/` directory:

```bash
# Copy a skill to your project
cp -r .agents/skills/oz-skill-creator /path/to/your-project/.agents/skills/

# Or make it available globally (all projects)
cp -r .agents/skills/oz-skill-creator ~/.agents/skills/
```

Warp automatically discovers and loads the skill on your next agent interaction.

### Use a skill with the Oz CLI

```bash
# Run locally with a skill from this repo
oz agent run --skill "oz-skill-creator" --prompt "Create a PR validation skill for my project"

# Run in the cloud
oz agent run-cloud \
  --environment <ENV_ID> \
  --skill "oz-skill-creator" \
  --prompt "Create a scheduled digest skill that summarizes open issues weekly"
```

### Use a skill in GitHub Actions

```yaml
- name: Run Oz with a skill
  uses: warpdotdev/oz-agent-action@v1
  with:
    skill: 'oz-skill-creator'
    prompt: 'Create a code review skill tailored to this repository'
    warp_api_key: ${{ secrets.WARP_API_KEY }}
```

## How Skills Work

- Skills live in `.agents/skills/` directories (project-level or `~/.agents/skills/` globally)
- Each skill is a folder containing a `SKILL.md` file with YAML frontmatter and markdown instructions
- Warp agents automatically discover and load relevant skills based on their descriptions
- Skills can be invoked via natural language, slash commands (`/skill-name`), the Oz CLI, web app, API, or GitHub Actions

## Learn More

- [Skills Documentation](https://docs.warp.dev/agent-platform/capabilities/skills) — Creating and using skills
- [Skills as Agents](https://docs.warp.dev/agent-platform/cloud-agents/skills-as-agents) — Running agents from skills (CLI, web app, schedules, API)
- [Oz Platform](https://docs.warp.dev/agent-platform/cloud-agents/platform) — Cloud agent orchestration
- [warpdotdev/oz-skills](https://github.com/warpdotdev/oz-skills) — Warp's official curated skill collection
- [warpdotdev/oz-agent-action](https://github.com/warpdotdev/oz-agent-action) — GitHub Action for running Oz agents in CI

## License

MIT
