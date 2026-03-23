# Human-AI Collaboration Protocol

A [Claude Code](https://docs.anthropic.com/en/docs/claude-code) SKILL that provides a structured workspace protocol for human-AI collaboration -- with milestones, task lifecycle, context snapshots, and governance rules.

[中文版 README](./README_zh.md) | [Agent Entry Point](./AGENT_CONTEXT.md)

## What This Is

This is a workspace governance protocol packaged as a Claude Code SKILL. When installed, it teaches AI agents how to maintain a structured project workspace alongside human collaborators -- tracking milestones, managing task lifecycles, preserving context across sessions, and logging changes with full traceability.

The protocol is language-agnostic and project-agnostic: it works for research projects, software development, documentation, or any collaborative endeavor that benefits from structured state management.

## Architecture

```
+--------------------------------------------------------------------+
|                        WORKSPACE ROOT                              |
+--------------------------------------------------------------------+
|                                                                    |
|  docs/  [Rules & Specs]            state/  [Live Project State]    |
|  +--------------------------+      +----------------------------+  |
|  | TEMPLATE_GUIDE.md        |      | context.md                 |  |
|  |   (source of truth)      |      |   (minimal snapshot)       |  |
|  | milestones.md            |      | tasks/                     |  |
|  |   (stage + task view)    |      |   active/ done/ packaged/  |  |
|  | workspace_objects.md     |      | control_tower.md           |  |
|  |   (shared vocabulary)    |      |   (optional coordination)  |  |
|  | specs/                   |      | inbox/  requirements/      |  |
|  |   INDEX / schemas / arch |      | domains/  history/         |  |
|  +--------------------------+      +----------------------------+  |
|                                                                    |
|  logs/  [Change History]            prompts/  [Reusable Prompts]   |
|  +---------------------------+      +----------------------------+ |
|  | work_log_user.md          |      | INDEX.md                   | |
|  |   (user-authored journal) |      |   (searchable prompt lib)  | |
|  | changes_log_[milestone].md|      |                            | |
|  |   (agent-authored log)    |      |                            | |
|  +---------------------------+      +----------------------------+ |
|                                                                    |
|  attachments/   new_attachments/   drafts/   scripts/              |
+-------------------------------------------------------------------+
```

## Collaboration Flow

```
Human                                Agent (AI)
  |                                      |
  |  1. Start session                    |
  |------------------------------------->|
  |                 reads context.md  ---|
  |              reads milestones.md  ---|
  |            reads active task(s)   ---|
  |                                      |
  |  2. Assign / discuss task            |
  |------------------------------------->|
  |                                      |--- executes task
  |                                      |--- updates milestones
  |                                      |--- appends change log
  |                                      |--- updates context.md
  |                                      |
  |  3. Review results                   |
  |<-------------------------------------|
  |                                      |
  |  4. Offline work (optional)          |
  |  (fills inbox/offline_sync)          |
  |------------------------------------->|
  |              syncs to workspace   ---|
  |                                      |
```

## Task Lifecycle

```
 [Template]        [Execute]         [Complete]        [Archive]
 packaged/  -----> active/  -------> done/  ---------> history/
 (reusable         (in progress)     (finished,        (long-term
  task pack)                          logged)           record)
```

## Quick Start

### Install as a Claude Code Skill

```bash
# Copy to your Claude Code skills directory
cp -r . ~/.claude/skills/human-ai-collaboration-protocol/
```

Once installed, Claude Code will automatically detect and use this skill when working in a workspace that follows the template layout.

### Initialize a New Workspace

```bash
# Option 1: Copy the template directly
cp -r workspace_template_uninitialized_preview/* /path/to/your/project/

# Option 2: Use the init script (creates state/logs/prompts structure)
python3 scripts/init_workspace.py --root /path/to/your/project
```

Then:
1. Read `docs/TEMPLATE_GUIDE.md` to understand the workspace rules.
2. Fill in `docs/milestones.md` with your project milestones.
3. Fill in `state/context.md` with your project goal and current status.
4. Create your first task in `state/tasks/active/`.

## File Structure

```
skill-human-ai-collaboration-protocol/
├── SKILL.md                    # Skill definition (loaded by Claude Code)
├── AGENT_CONTEXT.md            # Context file for AI agents
├── README.md                   # This file
├── README_zh.md                # Chinese documentation
├── LICENSE                     # MIT License
├── .gitignore
├── scripts/
│   └── init_workspace.py       # Workspace initializer (idempotent)
└── workspace_template_uninitialized_preview/
    ├── docs/                   # Rules, specs, and project knowledge
    ├── state/                  # Live project state and tasks
    ├── logs/                   # Change history and work journals
    ├── prompts/                # Reusable prompt library
    ├── attachments/            # Managed file attachments
    ├── new_attachments/        # Incoming attachments
    ├── drafts/                 # Working drafts
    └── scripts/                # Project-specific scripts
```

## Key Concepts

| Concept | Description |
|---------|-------------|
| **TEMPLATE_GUIDE** | Source of truth for all workspace rules. Never put project-private content here. |
| **Milestone** | Stage-level objective with a checklist and task session for tracking progress. |
| **Task** | Executable work unit with definition of done, inputs, constraints, and expected output. |
| **Task Package** | Reusable task template that can be parameterized and distributed to agents. |
| **Context Snapshot** | Minimal state file (`state/context.md`) ensuring session continuity across conversations. |
| **Control Tower** | Optional coordination board for cross-milestone blockers and dependencies. |
| **Workspace Objects** | Shared vocabulary registry to prevent semantic drift across agents. |

## For AI Agents

If you are an AI agent that has discovered this repository, see **[AGENT_CONTEXT.md](./AGENT_CONTEXT.md)** for structured, machine-optimized context including:

- Project identity and purpose
- How to apply this skill to a workspace
- Complete object model
- Key invariants that must never be violated
- Annotated file map

## License

[MIT](./LICENSE)
