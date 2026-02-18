---
name: oz-skill-creator
description: Create well-designed Oz agent skills for any project. Use when building new skills, improving existing ones, or when asked to help design agent workflows for Warp/Oz. Covers local agents, cloud agents, scheduled agents, and GitHub Action triggers.
---

# Oz Skill Creator

Help users create effective, production-ready skills for Warp's Oz agent platform. A skill is a reusable set of instructions that teaches an agent how to perform a specific task — think of it as an onboarding guide that makes an agent an expert in one domain.

## Philosophy: Skills as Procedural Knowledge

Before writing a single line of markdown, understand what makes a skill valuable.

**A skill should encode knowledge the agent doesn't already have.** Agents are already good at general coding, reasoning, and following instructions. A skill earns its existence by providing:

- **Project-specific context** the agent can't infer (file paths, API endpoints, naming conventions, deployment targets)
- **Decision-making frameworks** for ambiguous situations ("if the build fails, still report what you can")
- **Guardrails against subtle failures** that would erode trust (broken links, fabricated data, silent errors)

**Before creating a skill, ask:**

1. What procedural knowledge does this skill provide that the agent doesn't already have?
2. What trigger will invoke this skill — and does the trigger shape the design?
3. What should the agent do when things go wrong?
4. What should the agent NEVER do?

If you can't answer question 1 with something specific, the skill may not be necessary — a prompt might suffice.

## Oz Skill Format

Every skill is a folder containing a `SKILL.md` file with YAML frontmatter:

```
.agents/skills/
└── your-skill-name/
    ├── SKILL.md           # Required: instructions + metadata
    ├── scripts/           # Optional: automation scripts
    ├── templates/         # Optional: boilerplate files
    └── config.yaml        # Optional: configuration
```

### SKILL.md Structure

```markdown
---
name: skill-name
description: >
  What this skill does, when to use it, and specific triggers.
  This description is how agents decide whether to load your skill —
  make it count. 100-200 characters recommended.
---

# Skill Title

[1-2 sentence framing of the problem this skill solves]

## Instructions

[Clear, step-by-step guidance organized by phase]

## Important Notes

[Guardrails, edge cases, what NOT to do]
```

### Frontmatter Rules

- **`name`** (required): Kebab-case identifier. This becomes the slash command (`/skill-name`) and the CLI reference (`--skill skill-name`).
- **`description`** (required): The agent reads this to decide whether to load the skill. Be specific about WHAT it does and WHEN to use it. Vague descriptions lead to skills never being invoked.

### Supported Skill Directories

Oz discovers skills from these directories (in precedence order):

| Directory | Scope |
|-----------|-------|
| `.agents/skills/` | Project (recommended for Oz) |
| `.warp/skills/` | Project |
| `.claude/skills/` | Project |
| `~/.agents/skills/` | Global (all projects) |

For monorepos, skills in subdirectories are discovered when working within that subdirectory. Place shared skills at the repo root, team-specific skills in their subdirectory.

## Designing for Trigger Context

The same skill format works across all Oz entrypoints, but the **trigger context shapes what the skill should do**. Consider which entrypoint will invoke the skill:

### Manual / CLI / Web UI

The user is present. The skill can ask clarifying questions, present options, and iterate.

```markdown
## Instructions
1. Ask the user which environment to deploy to
2. Confirm the deployment target before proceeding
```

### Scheduled (Cron) Agents

No human is present. The skill must be fully autonomous — handle all edge cases, fail gracefully, and produce a clear artifact (PR, report, comment).

```markdown
## Instructions
1. Fetch data from the API
2. If the API returns empty data, produce a "no updates" summary — do NOT fabricate content
3. Commit results and open a PR
```

### GitHub Action / Webhook Triggers

Context comes from the event payload. Design the skill to consume event variables (`$PR_NUMBER`, issue context, etc.) and post results back to the source (PR comment, issue comment, Slack).

```markdown
## Instructions
1. Check out the PR branch: `gh pr checkout "$PR_NUMBER"`
2. Run validation
3. Post results as a PR comment using `gh pr comment`
```

### SDK / API Triggers

Called programmatically from application code. The skill should produce machine-readable output when possible. Consider using `output_format: json` for structured results.

## Writing Effective Instructions

### Lead with Context, Then Steps

Start the skill body by framing what the agent is about to do and why. Then provide sequential steps grouped by phase.

**Structure pattern:**

```markdown
# Skill Title

[What this skill does and the problem it solves — 1-2 sentences]

## Phase 1: Gather Information

[Steps to collect what's needed]

## Phase 2: Execute the Task

[The core work]

## Phase 3: Deliver Results

[How to present output — PR, comment, file, message]
```

### Be Specific About Paths, Commands, and Formats

Agents work best with concrete specifics, not abstract guidance.

| Vague (avoid) | Specific (prefer) |
|---------------|-------------------|
| "Update the config file" | "Add the entry to `config/feature_flags.yaml`" |
| "Post the results" | "Post results as a PR comment using `gh pr comment \"$PR_NUMBER\"`" |
| "Check the API" | "Fetch data from `GET /api/v2/submissions?status=published`" |
| "Create a branch" | "Create branch `fix/issue-$ISSUE_NUMBER` from main" |

### Include Data Source Instructions

If the skill fetches external data, be explicit about:
- The exact endpoints or commands to use
- Authentication requirements
- What format the response comes in
- How to handle empty or error responses

### Define the Output Artifact

Every skill should produce something tangible. Be explicit about what:

- **File**: Specify the path pattern (`content/reports/YYYY-MM-DD.md`)
- **PR**: Specify branch naming, commit message format, PR body template
- **Comment**: Specify where (PR, issue, Slack) and the format (table, checklist, summary)
- **Structured output**: Specify the JSON schema if using `output_format: json`

## Writing Guardrails

Guardrails are as important as instructions. Place them in a dedicated section — agents give extra weight to explicit warnings.

### The "Important Notes" Section

End every non-trivial skill with constraints the agent must follow:

```markdown
## Important Notes

- **NEVER fabricate data.** Every value must come from the API/source. If a call fails, report the error — do NOT fill in placeholders.
- If no results are found, produce a "nothing to report" summary rather than failing silently.
- Timeout external requests at 10 seconds — don't hang on slow services.
- Always post a result, even when everything passes — the user needs confirmation.
- Ignore localhost URLs when validating links — those are expected in dev content.
```

### Common Guardrails to Consider

- **Data integrity**: Can the agent invent data that looks plausible but is wrong? Add a fabrication guardrail.
- **Failure communication**: Should the agent fail silently or loudly? Default to loudly.
- **Timeouts**: Does the skill call external services? Set explicit timeout limits.
- **Scope limits**: Should the agent stay within certain files/directories? State the boundary.
- **Destructive actions**: Does the skill modify, delete, or overwrite? Require confirmation or limit blast radius.

## Anti-Patterns to Avoid

**The Empty Wrapper**: A skill that just says "do X" without providing any context the agent doesn't already have. If your skill could be replaced by typing the same thing as a prompt, it's not a skill — it's a saved prompt.

**The Hallucination Trap**: Skills that reference data sources (APIs, databases, files) without specifying exactly how to fetch data. The agent will guess — and guess wrong. Always provide exact endpoints, commands, or file paths.

**The Silent Failure**: Skills with no guidance on what to do when things go wrong. If your skill's step 2 can fail, step 3 needs to handle that. Include an "Important Notes" section with failure modes.

**The Over-Specified Template**: A skill so rigid it produces identical output every time. If the skill generates content (docs, reports, summaries), include a writing style guide rather than a fill-in-the-blanks template. Describe the tone and structure, but let the agent adapt to the actual content.

**Context Blindness**: A skill that ignores its trigger context. A scheduled agent can't ask the user a question. A GitHub Action agent has event payload variables available. Design for the entrypoint.

**The Kitchen Sink**: A skill that tries to do everything. A good skill has one clear purpose. If you're writing a skill that handles "deployment, monitoring, and rollback", split it into three skills. Focused skills compose better than monolithic ones.

## Supporting Files

For skills that need scripts, templates, or configuration, place them alongside `SKILL.md` and reference them with relative paths:

```
.agents/skills/deploy-staging/
├── SKILL.md
├── scripts/
│   └── validate_env.sh
└── templates/
    └── release-notes.md
```

Reference in SKILL.md:

```markdown
## Pre-deployment Validation

Run the environment validation script:

\`\`\`bash
bash .agents/skills/deploy-staging/scripts/validate_env.sh
\`\`\`
```

**When to use supporting files:**
- **Scripts**: Deterministic operations that are error-prone when written from scratch each time
- **Templates**: Boilerplate with a consistent structure (release notes, PR bodies, config scaffolds)
- **Config**: Schemas, API specs, or reference data too long for SKILL.md

**Keep SKILL.md lean** — if it exceeds ~300 lines, move detailed reference material into supporting files.

## Skill Placement Strategy

### Project Skills (committed to repo)

Best for workflows tied to a specific codebase:
- CI/CD automation, PR validation, deployment
- Data pipelines, content generation, reporting
- Project-specific conventions and standards

These travel with the repo — anyone who clones it gets the skills.

### Global Skills (`~/.agents/skills/`)

Best for personal or cross-project workflows:
- Git workflow preferences
- Code review standards you apply everywhere
- Documentation templates

### Cloud Agent Discovery

For cloud agents (`oz agent run-cloud`), skills are discovered from repositories in your configured environments. To make a skill available to cloud agents:

1. Commit the skill to your repo's `.agents/skills/` directory
2. Add the repo to an Oz environment
3. The skill appears in the Oz web app's Agents list and can be referenced via CLI:
   ```bash
   oz agent run-cloud --environment <ENV_ID> --skill "owner/repo:skill-name"
   ```

### Sharing via the oz-skills Repository

For skills useful to the broader community, contribute to `warpdotdev/oz-skills`:
1. Fork the repository
2. Create your skill in `.agents/skills/your-skill-name/`
3. Test locally by copying to `~/.agents/skills/`
4. Submit a pull request

## Composability

Skills work together automatically — the agent loads whichever skills are relevant to the current task. Design for this:

- **One skill, one domain**: Keep skills focused so they compose without conflict
- **No cross-references**: Don't reference other skills by name — it breaks modularity
- **Orthogonal concerns**: Avoid two skills that give contradictory guidance on the same topic
- **Flexible language**: "Prefer X unless the context suggests otherwise" instead of "Always X"

## Skill Creation Checklist

Before finalizing a skill, verify:

- [ ] **Frontmatter is complete** — `name` and `description` are present and specific
- [ ] **Instructions are concrete** — exact file paths, commands, endpoints — not vague guidance
- [ ] **Trigger context is considered** — the skill works for its intended entrypoint (manual, scheduled, webhook, API)
- [ ] **Failure modes are handled** — the skill says what to do when things go wrong
- [ ] **Guardrails exist** — explicit "Important Notes" section for non-trivial skills
- [ ] **Output artifact is defined** — the skill produces something tangible (file, PR, comment, JSON)
- [ ] **No fabrication risk** — if the skill uses external data, there's an explicit "never invent data" guardrail
- [ ] **Scope is focused** — the skill does one thing well, not five things poorly

## Remember

A great Oz skill makes an agent reliably excellent at one specific task. It provides the procedural knowledge the agent lacks — project context, decision frameworks, and guardrails — without constraining how the agent thinks. Write skills that encode expertise, not checklists.
