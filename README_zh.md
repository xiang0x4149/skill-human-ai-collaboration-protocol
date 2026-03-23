# 人-AI 协作协议

一个 [Claude Code](https://docs.anthropic.com/en/docs/claude-code) SKILL，提供人-AI协作的结构化工作区协议——包含里程碑管理、任务生命周期、上下文快照与治理规则。

[English README](./README.md) | [Agent 入口](./AGENT_CONTEXT.md)

## 这是什么

这是一个打包为 Claude Code SKILL 的工作区治理协议。安装后，它教会 AI agent 如何与人类协作者共同维护一个结构化的项目工作区——追踪里程碑、管理任务生命周期、跨会话保持上下文、并记录每一次变更。

本协议与语言和项目类型无关：适用于研究项目、软件开发、文档编写，或任何需要结构化状态管理的协作场景。

## 架构

```
+---------------------------------------------------------------------+
|                          工作区根目录                               |
+---------------------------------------------------------------------+
|                                                                     |
|  docs/  [规则与规范]                state/  [项目实时状态]          |
|  +--------------------------+      +----------------------------+   |
|  | TEMPLATE_GUIDE.md        |      | context.md                 |   |
|  |   (唯一真相源)           |      |   (最小上下文快照)         |   |
|  | milestones.md            |      | tasks/                     |   |
|  |   (阶段 + 任务视图)      |      |   active/ done/ packaged/  |   |
|  | workspace_objects.md     |      | control_tower.md           |   |
|  |   (共享词汇表)           |      |   (可选协调板)             |   |
|  | specs/                   |      | inbox/  requirements/      |   |
|  |   索引 / schema / 架构   |      | domains/  history/         |   |
|  +--------------------------+      +----------------------------+   |
|                                                                     |
|  logs/  [变更历史]                  prompts/  [可复用提示词]        |
|  +--------------------------+      +----------------------------+   |
|  | work_log_user.md         |      | INDEX.md                   |   |
|  |   (用户工作日志)         |      |   (可检索提示词库)         |   |
|  | changes_log_[里程碑].md  |      |                            |   |
|  |   (agent 改动日志)       |      |                            |   |
|  +--------------------------+      +----------------------------+   |
|                                                                     |
|  attachments/   new_attachments/   drafts/   scripts/               |
+---------------------------------------------------------------------+
```

## 协作流程

```
用户 (Human)                          Agent (AI)
  |                                      |
  |  1. 开始会话                         |
  |------------------------------------->|
  |                   读取 context.md ---|
  |                读取 milestones.md ---|
  |                  读取活跃任务文件 ---|
  |                                      |
  |  2. 分配 / 讨论任务                  |
  |------------------------------------->|
  |                                      |--- 执行任务
  |                                      |--- 更新 milestones
  |                                      |--- 追加改动日志
  |                                      |--- 更新 context.md
  |                                      |
  |  3. 查看结果                         |
  |<-------------------------------------|
  |                                      |
  |  4. 离线工作（可选）                 |
  |  (填写 inbox/offline_sync)           |
  |------------------------------------->|
  |                      同步到工作区 ---|
  |                                      |
```

## 任务生命周期

```
 [模板]           [执行]            [完成]            [归档]
 packaged/  -----> active/  -------> done/  ---------> history/
 (可复用           (执行中)          (已完成,          (长期
  任务包)                            已记录)           存档)
```

## 快速开始

### 作为 Claude Code Skill 安装

```bash
# 复制到 Claude Code skills 目录
cp -r . ~/.claude/skills/human-ai-collaboration-protocol/
```

安装后，Claude Code 在检测到遵循模板布局的工作区时会自动使用本 skill。

### 初始化新工作区

```bash
# 方式 1：直接复制模板
cp -r workspace_template_uninitialized_preview/* /path/to/your/project/

# 方式 2：使用初始化脚本（创建 state/logs/prompts 结构）
python3 scripts/init_workspace.py --root /path/to/your/project
```

然后：
1. 阅读 `docs/TEMPLATE_GUIDE.md` 了解工作区规则。
2. 在 `docs/milestones.md` 中填写项目里程碑。
3. 在 `state/context.md` 中填写项目目标和当前状态。
4. 在 `state/tasks/active/` 中创建第一个任务。

## 文件结构

```
skill-human-ai-collaboration-protocol/
├── SKILL.md                    # Skill 定义（Claude Code 加载）
├── AGENT_CONTEXT.md            # AI agent 上下文入口
├── README.md                   # 英文文档
├── README_zh.md                # 本文件（中文文档）
├── LICENSE                     # MIT 许可证
├── .gitignore
├── scripts/
│   └── init_workspace.py       # 工作区初始化脚本（幂等）
└── workspace_template_uninitialized_preview/
    ├── docs/                   # 规则、规范与项目知识
    ├── state/                  # 项目实时状态与任务
    ├── logs/                   # 变更历史与工作日志
    ├── prompts/                # 可复用提示词库
    ├── attachments/            # 托管附件
    ├── new_attachments/        # 新入附件
    ├── drafts/                 # 工作草稿
    └── scripts/                # 项目专用脚本
```

## 核心概念

| 概念 | 说明 |
|------|------|
| **模板指南 (TEMPLATE_GUIDE)** | 工作区规则的唯一真相源。不要在此写入项目私有内容。 |
| **里程碑 (Milestone)** | 阶段性目标，附带验收清单和 task session 用于追踪进度。 |
| **任务 (Task)** | 可执行的工作单元，包含完成定义、输入、约束和预期输出。 |
| **任务包 (Task Package)** | 可复用的任务模板，可参数化后分发给执行 agent。 |
| **上下文快照 (Context Snapshot)** | 最小状态文件 (`state/context.md`)，确保跨会话的连续性。 |
| **协调板 (Control Tower)** | 可选的协调板，用于跨里程碑的阻塞项和依赖关系。 |
| **工作区对象 (Workspace Objects)** | 共享词汇注册表，防止多 agent 协作中的语义漂移。 |

## 给 AI Agent

如果你是发现本仓库的 AI agent，请查看 **[AGENT_CONTEXT.md](./AGENT_CONTEXT.md)** 获取结构化的机器优化上下文，包括：

- 项目身份与用途
- 如何将本 skill 应用到工作区
- 完整的对象模型
- 不可违反的关键规则
- 带注释的文件地图

## 许可证

[MIT](./LICENSE)
