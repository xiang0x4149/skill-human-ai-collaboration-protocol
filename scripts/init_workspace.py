#!/usr/bin/env python3
"""Initialize a template-based workspace (docs/state/logs/prompts).

Idempotent by default: create missing folders/files; never overwrite unless --force.
Optionally maintains an auto-generated section in prompts/INDEX.md.

This script intentionally does NOT create or maintain a `plans_and_logs/` folder.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


AUTO_BEGIN = "<!-- BEGIN AUTO-INDEX -->"
AUTO_END = "<!-- END AUTO-INDEX -->"


STATE_CONTEXT_TEMPLATE = """# 项目上下文快照 (Context)

- 编辑与查看权限：
    - 生成：agent
    - 可编辑：用户, agent
    - 可查看：用户, agent
- 内容：
    - 整个项目目前的状态
    - 了解项目需要的\"最小上下文\"
        - 项目的最终目标
        - 项目的实现原理/完成方法
        - 项目当前的开发状态/完成进展
- 不写什么：
    - 详细的改动日志与理由 (那些放在 `logs/` 下)
- 什么时候需要改：
    - 每一次工作区发生重大改动后

---
## 项目目标 (一句话)
- TODO

### 当前阶段
- TODO

### 最新状态
- TODO

### 关键决策 (影响后续理解)
- TODO

---
Last updated: {date}
"""


WORK_LOG_USER_TEMPLATE = """- 编辑与查看权限：
    - 生成：用户
    - 可编辑：用户
    - 可查看：用户, agent
- 内容：
    - 用户记录其在整个项目中的工作
    - 反思与用户的代办列表
- 不写什么
    - 项目进度
    - 完成项目需要的代办列表
- 什么时候需要改：
    - 用户完成或者开始一天的工作

---
# {date}

- 完成了：
- 代办列表：
"""


CHANGES_LOG_TEMPLATE = """- 编辑与查看权限：
    - 生成：agent
    - 可编辑：agent
    - 可查看：用户, agent
- 内容：
    - 在某个 milestone 阶段，对整个项目进行了什么改动
    - 详细说明每一个改动的内容(改动位置, 改动内容)
    - 每一个改动的可能的影响
    - 使用小白能够理解的语言描述改动
- 不写什么
    - 项目进度
    - 代办列表
- 什么时候需要改：
    - 工作区 agent 对 milestone 阶段中的所有改动发生

---
[Example]
# [date] [编写者] [(可选)小标题]

- [改动1]
    - [改动1的详细内容]
    - [改动1的影响]
    - [小白理解友好的改动说明]
"""


PROMPTS_INDEX_TEMPLATE = """# 提示词索引 (Prompts Index)

## 用途
本目录用于存放“可复用提示词”，并维护一个可检索的索引，便于你与 agent 在不同阶段快速复用工作流。

## 文件清单
{auto_block}

## 约定
- 一个文件只放一个主题的提示词。
- 新增/修改提示词后，记得同步更新本索引的“文件清单”。

## 维护类提示词（复制即用）

### 更新状态与变更记录
你是我的工作区维护者。根据我描述的工作内容：
1) 将本次变更摘要追加到 `logs/changes_log_[milestone].md`（milestone 不明确时先询问）。
2) 更新 `state/context.md`：只保留“最小可继续工作上下文”（当前阶段、最新状态、卡点、下一步、关键决策、关键资料入口）。
3) 如本次工作完成了某个验收点，在 `docs/milestones.md` 勾选对应项；不要重排/改写工作流，除非用户明确同意。

### 更新提示词索引
扫描 `prompts/` 目录并更新 `prompts/INDEX.md` 的“文件清单”，确保每个提示词文件都有一行用途说明；不要删除条目，除非用户明确确认。
"""


def default_auto_block() -> str:
    return "\n".join(
        [
            AUTO_BEGIN,
            "- (no prompt files found yet)",
            AUTO_END,
        ]
    )


@dataclass(frozen=True)
class WorkspaceLayout:
    root: Path

    @property
    def state_dir(self) -> Path:
        return self.root / "state"

    @property
    def logs_dir(self) -> Path:
        return self.root / "logs"

    @property
    def prompts_dir(self) -> Path:
        return self.root / "prompts"

    @property
    def state_context_file(self) -> Path:
        return self.state_dir / "context.md"

    @property
    def work_log_user_file(self) -> Path:
        return self.logs_dir / "work_log_user.md"

    @property
    def changes_log_template_file(self) -> Path:
        return self.logs_dir / "changes_log_[milestone_name].md"

    @property
    def prompts_index_file(self) -> Path:
        return self.prompts_dir / "INDEX.md"


def write_if_missing(path: Path, content: str, force: bool) -> bool:
    if path.exists() and not force:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def find_dir_variants(root: Path, desired_name: str) -> list[Path]:
    desired_folded = desired_name.casefold()
    if not root.exists():
        return []

    matches: list[Path] = []
    for entry in root.iterdir():
        if entry.is_dir() and entry.name.casefold() == desired_folded:
            matches.append(entry)
    return matches


def parse_existing_auto_index_descriptions(index_text: str) -> dict[str, str]:
    if AUTO_BEGIN not in index_text or AUTO_END not in index_text:
        return {}

    block = index_text.split(AUTO_BEGIN, 1)[1].split(AUTO_END, 1)[0]
    mapping: dict[str, str] = {}

    for raw_line in block.splitlines():
        line = raw_line.strip()
        if not line.startswith("- `"):
            continue

        remainder = line[len("- `") :]
        if "`" not in remainder:
            continue

        filename, rest = remainder.split("`", 1)
        desc = rest.strip()
        if desc.startswith("—"):
            desc = desc.lstrip("—").strip()

        if filename:
            mapping[filename] = desc

    return mapping


def generate_auto_index(prompts_dir: Path, existing_desc: dict[str, str]) -> str:
    files = sorted(
        [
            p
            for p in prompts_dir.iterdir()
            if p.is_file() and p.name != "INDEX.md" and not p.name.startswith(".")
        ],
        key=lambda p: p.name.lower(),
    )

    lines: list[str] = [AUTO_BEGIN]
    if not files:
        lines.append("- (no prompt files found yet)")
    else:
        for p in files:
            desc = existing_desc.get(p.name)
            if not desc:
                desc = "TODO: purpose"
            lines.append(f"- `{p.name}` — {desc}")
    lines.append(AUTO_END)
    return "\n".join(lines)


def upsert_auto_block(index_text: str, new_block: str) -> str:
    if AUTO_BEGIN in index_text and AUTO_END in index_text:
        before, rest = index_text.split(AUTO_BEGIN, 1)
        _, after = rest.split(AUTO_END, 1)
        return before.rstrip() + "\n\n" + new_block + after

    return index_text.rstrip() + "\n\n## 文件清单\n" + new_block + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        default=".",
        help="Workspace root path (default: current directory)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite template files if they already exist",
    )
    parser.add_argument(
        "--update-index",
        action="store_true",
        help="Update the auto-index block inside prompts/INDEX.md",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(args.root).expanduser().resolve()

    # Guard against ambiguous prompt folder variants.
    prompt_variants = find_dir_variants(root, "prompts")
    if len(prompt_variants) > 1:
        names = ", ".join(sorted(p.name for p in prompt_variants))
        raise SystemExit(
            f"Multiple prompt directories found ({names}). Please keep one to avoid duplicates."
        )

    layout = WorkspaceLayout(root=root)
    today = datetime.now().strftime("%Y-%m-%d")

    created_any = False

    created_any |= write_if_missing(
        layout.state_context_file,
        STATE_CONTEXT_TEMPLATE.format(date=today),
        force=args.force,
    )

    created_any |= write_if_missing(
        layout.work_log_user_file,
        WORK_LOG_USER_TEMPLATE.format(date=today),
        force=args.force,
    )

    created_any |= write_if_missing(
        layout.changes_log_template_file,
        CHANGES_LOG_TEMPLATE,
        force=args.force,
    )

    if not layout.prompts_dir.exists():
        layout.prompts_dir.mkdir(parents=True, exist_ok=True)

    if not layout.prompts_index_file.exists() or args.force:
        index_text = PROMPTS_INDEX_TEMPLATE.format(auto_block=default_auto_block())
        created_any |= write_if_missing(layout.prompts_index_file, index_text, force=True)

    if args.update_index:
        current = layout.prompts_index_file.read_text(encoding="utf-8")
        existing_desc = parse_existing_auto_index_descriptions(current)
        new_block = generate_auto_index(layout.prompts_dir, existing_desc)
        updated = upsert_auto_block(current, new_block)
        if updated != current:
            layout.prompts_index_file.write_text(updated, encoding="utf-8")
            created_any = True

    if created_any:
        print(f"[OK] Initialized/updated workspace at: {root}")
    else:
        print(f"[OK] No changes needed (already initialized): {root}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
