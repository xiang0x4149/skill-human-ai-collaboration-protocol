# Specs 索引（Schema 与软件架构）

## 用途
- 管理本项目的结构化规范资产（schema、命名规则、架构说明）。
- 作为 agent 的稳定入口，避免把大量 schema 堆在单文件。

## 读取顺序
1. `docs/specs/INDEX.md`
2. `docs/specs/naming_conventions.md`
3. `docs/specs/schemas/*.schema.json`（按需读取）
4. `docs/specs/software_architecture/`（仅在代码项目需要时）

## 目录说明
- `naming_conventions.md`：命名规则
- `schemas/`：每个 schema 独立文件（按需创建，无固定默认 schema）
- `software_architecture/`：软件架构说明

## 维护机制
- 新增 schema：新建独立 `.schema.json` 文件并在此登记。
- 修改 schema：记录版本变化与兼容策略，并同步依赖提示词。
