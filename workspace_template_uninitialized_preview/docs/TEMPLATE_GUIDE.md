# 工作区模板使用指南（TEMPLATE_GUIDE）

> 这是“可复用模板版”。请在新项目中只保留通用规则，把项目私有内容写入 `docs/` 下按需创建的项目全局文件。

## 1. 给用户看（For User）

### 1.1 每次开工先看什么

按以下顺序阅读：
1. `state/context.md`（最小可继续上下文）
2. `docs/milestones.md`（里程碑与 task session）
3. 当前任务文件（`state/tasks/active/task_*.md`）
4. 相关约束文件（`state/requirements/*.md`）

### 1.2 日常协作流程

- 有离线进展：写入 `state/inbox/offline_sync_YYYY-MM.md`。
- 派活给 agent：要求其遵守本文件中的 `workspace_instruction`。
- 收工：
  - agent 更新 `state/context.md`
  - agent 更新 `docs/milestones.md` 对应 `task session`
  - agent 追加 `logs/changes_log_[milestone_name].md`

### 1.3 任务与进度管理

- 主入口：`docs/milestones.md` 的 `task session`。
- 任务文件分层：
  - 进行中：`state/tasks/active/`
  - 已完成：`state/tasks/done/`
  - 可复用任务包：`state/tasks/packaged/`
  - 历史归档：`state/history/tasks/`
- `state/control_tower.md` 是可选协调板：用于记录跨里程碑协同事项，不用于写“怎么做”的细节步骤。

### 1.4 docs 管理规则

`docs/` 下按用途拆分：
- `docs/TEMPLATE_GUIDE.md`：模板运行规则
- `docs/milestones.md`：里程碑与 task session
- `docs/workspace_objects.md`：协作对象词典（可复用）
- `docs/specs/`：schema 与架构规范
- 其他“项目全局重要文件”：按需创建在 `docs/` 下（由用户/agent根据任务自行决定文件名与结构）

规则：
- 项目私有信息（术语、数据来源、业务背景、全局约束）不要写进模板指南，应写到 `docs/` 下按需创建的项目文件中。
- schema 必须按文件拆分，放 `docs/specs/schemas/`。

### 1.5 `state/domains/` 的用途

- 用于存放“项目域产物”，按领域建目录：`state/domains/<domain_name>/`。
- 它不要求与 milestone 一一对应；一个域目录可以跨多个 milestone 持续复用。
- 示例：若项目存在“综述域”“报告域”，可各自维护在不同 domain 目录中。

### 1.6 文件地图（模板）

```text
workspace_root/
├── attachments_manifest.json
├── attachments/
├── new_attachments/
├── drafts/
├── docs/
│   ├── TEMPLATE_GUIDE.md
│   ├── milestones.md
│   ├── workspace_objects.md
│   ├── <project_global_*.md>        # 按需创建的项目全局文件
│   └── specs/
│       ├── INDEX.md
│       ├── naming_conventions.md
│       ├── schemas/
│       └── software_architecture/
├── state/
│   ├── context.md
│   ├── control_tower.md              # 可选协调板
│   ├── requirements/
│   ├── inbox/
│   ├── domains/                      # 项目域产物
│   ├── tasks/
│   │   ├── active/
│   │   ├── done/
│   │   └── packaged/
│   └── history/
│       └── tasks/
├── logs/
│   ├── work_log_user.md
│   └── changes_log_[milestone_name].md
├── prompts/
└── scripts/
```

---
## 2. 给 Agent 看（For Agent）

```json
{
  "workspace_instruction": {
    "role": "项目协作维护者",
    "core_objective": "执行任务的同时，维护工作区一致性与可追溯性。",
    "task_system": {
      "task_session_primary": "docs/milestones.md",
      "active_tasks_dir": "state/tasks/active/",
      "done_tasks_dir": "state/tasks/done/",
      "packaged_tasks_dir": "state/tasks/packaged/"
    },
    "optional_board": {
      "control_tower": "state/control_tower.md",
      "usage": "仅用于跨里程碑协同项与阻塞项，不写细节执行步骤"
    },
    "workflow_hooks": {
      "on_task_start": [
        "1. 读取 state/context.md",
        "2. 读取 docs/milestones.md",
        "3. 读取当前 task 文件",
        "4. 若任务涉及项目全局信息，读取 docs/ 下相关全局文件（按需）",
        "5. 若任务涉及 schema，读取 docs/specs/INDEX.md 及对应 schema 文件",
        "6. 若任务相关，读取 state/requirements/*.md"
      ],
      "on_task_completion": [
        "1. 更新 docs/milestones.md 对应 task session",
        "2. 追加 logs/changes_log_[milestone_name].md",
        "3. 更新 state/context.md",
        "4. 任务完成时迁移到 state/tasks/done/"
      ]
    },
    "hard_guards": [
      "不要把项目私有信息写回模板规则文件。",
      "不要在兼容旧路径上新建文件。",
      "不要把 schema 堆在单文件内。"
    ]
  }
}
```
