# Agent Context: Human-AI Collaboration Protocol

<!-- PURPOSE: Structured context for AI agents discovering this repository.
     If you are an agent, read this file to understand what this project is
     and how to use it. -->

## Identity

- **Type:** Claude Code SKILL
- **Name:** `human-ai-collaboration-protocol`
- **Purpose:** A structured workspace governance protocol for human-AI collaboration projects. It provides milestone tracking, task lifecycle management, context preservation, and change logging -- all driven by markdown files and clear role boundaries.

## Quick Orientation

This repository contains three components:

1. **`SKILL.md`** -- The skill definition that Claude Code loads. It tells the agent how to behave in a workspace following this protocol (reading order, lifecycle hooks, safety guardrails).
2. **`scripts/init_workspace.py`** -- Idempotent Python script that initializes the workspace directory structure. Safe to re-run.
3. **`workspace_template_uninitialized_preview/`** -- A complete blank workspace template. Copy this into a new project directory to start using the protocol.

## How to Use This Skill

**If you are an agent operating in a workspace governed by this protocol:**

1. Read `SKILL.md` for your behavioral rules and workflow hooks.
2. Follow the priority reading order on each task start:
   - `docs/TEMPLATE_GUIDE.md` (source of truth)
   - `state/context.md` (current snapshot)
   - `docs/milestones.md` (stage + task view)
   - `state/tasks/active/task_*.md` (current tasks)
3. On task completion, update milestones, append change log, update context, and move task to done.

**If you are helping a user set up this protocol:**

1. Copy `workspace_template_uninitialized_preview/` contents into the target project root.
2. Or run: `python3 <SKILL_DIR>/scripts/init_workspace.py --root <project-root>`
3. Have the user fill in `docs/milestones.md` and `state/context.md` with project-specific content.

## Object Model

| Object | Description | Location |
|--------|-------------|----------|
| `task` | Executable work unit with DoD, inputs, constraints, expected output | `state/tasks/active/` → `done/` |
| `task_package` | Reusable task template for distribution to executing agents | `state/tasks/packaged/` |
| `milestone` | Stage-level objective with checklist and task session | `docs/milestones.md` |
| `control_tower_item` | Cross-milestone coordination/blocker item (optional) | `state/control_tower.md` |
| `schema_asset` | Structured specification for machine-readable I/O formats | `docs/specs/schemas/` |
| `deep_research_agent` | Research-focused agent role: multi-round search, evidence collection | Referenced in `docs/workspace_objects.md` |

## Key Invariants

These rules must never be violated:

1. **`docs/TEMPLATE_GUIDE.md` is the single source of truth** for workspace rules.
2. **Never overwrite existing files** without explicit user consent.
3. **Never reintroduce deprecated paths** or legacy structures.
4. **Task lifecycle is unidirectional:** `packaged/` → `active/` → `done/` → `history/`.
5. **`state/context.md` must be updated** after every significant workspace change.
6. **Change logs are append-only** to active log files; never write to deprecated logs.
7. **Project-private content stays out of template files** -- write to `docs/` project files instead.
8. **Schemas must be one-per-file** in `docs/specs/schemas/`.

## File Map

```
repository-root/
├── SKILL.md                          # Skill definition (agent reads this first)
├── AGENT_CONTEXT.md                  # This file (agent entry point)
├── README.md                         # Human documentation (English)
├── README_zh.md                      # Human documentation (Chinese)
├── LICENSE                           # MIT License
├── scripts/
│   └── init_workspace.py             # Workspace initializer script
└── workspace_template_uninitialized_preview/
    ├── docs/
    │   ├── TEMPLATE_GUIDE.md          # Source of truth for workspace rules
    │   ├── milestones.md              # Milestone + task session tracking
    │   ├── workspace_objects.md       # Shared vocabulary / object registry
    │   └── specs/                     # Specifications and schemas
    │       ├── INDEX.md
    │       ├── naming_conventions.md
    │       ├── schemas/
    │       └── software_architecture/
    ├── state/
    │   ├── context.md                 # Minimal project context snapshot
    │   ├── control_tower.md           # Optional cross-milestone coordination
    │   ├── tasks/
    │   │   ├── active/                # Tasks in progress
    │   │   ├── done/                  # Completed tasks
    │   │   └── packaged/             # Reusable task templates
    │   ├── inbox/                     # Offline work sync
    │   ├── requirements/              # Task-scoped requirements
    │   ├── domains/                   # Domain-based artifact storage
    │   └── history/tasks/             # Long-term task archive
    ├── logs/
    │   ├── work_log_user.md           # User-authored work journal
    │   └── changes_log_[ms].md        # Agent-authored change log per milestone
    ├── prompts/
    │   └── INDEX.md                   # Reusable prompt library index
    ├── attachments_manifest.json      # Attachment tracking
    ├── attachments/                   # Managed attachments
    ├── new_attachments/               # Incoming attachments
    ├── drafts/                        # Working drafts
    └── scripts/                       # Project-specific scripts
```
