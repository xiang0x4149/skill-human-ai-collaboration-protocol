# 控制塔（可选协调板）

> 可选文件。用于记录“跨里程碑协同事项/阻塞项”，不用于写细节执行步骤。

## 何时使用
- 多个里程碑并行，需要一个跨域协调视图。
- 存在不属于单个 task 的阻塞项或外部依赖。

## 何时不使用
- 若 `docs/milestones.md` 的 `task session` 已足够，可保持本文件为空。

## 协同队列（可选）

| id | type | status | owner | related_milestone | note |
|---|---|---|---|---|---|
| ct_example_01 | blocker | todo | user/agent | m00 | <示例：等待外部输入> |

状态：`todo` / `doing` / `blocked` / `done`
