#!/usr/bin/env python3
"""Create a Xiaohongshu fitness-note material package."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


def write_if_missing(path: Path, content: str) -> None:
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("slug", help="exercise slug, e.g. push-up")
    parser.add_argument("--variant", default="bodyweight", help="variant slug")
    parser.add_argument("--date", default=date.today().strftime("%Y%m%d"))
    parser.add_argument("--root", default=".", help="workspace root")
    args = parser.parse_args()

    package = Path(args.root) / f"{args.slug}-{args.variant}-{args.date}"
    for sub in ["research", "notes", "exports", "prompts", "images"]:
        (package / sub).mkdir(parents=True, exist_ok=True)

    title = args.slug.replace("-", " ")
    write_if_missing(
        package / "README.md",
        f"""# {title} 小红书健身动作素材包

日期：{args.date}

## 目录

- `research/sources.md`：资料来源和内容取舍。
- `notes/`：完整草稿。
- `exports/`：小红书纯文本发布稿、图片标注和发布记录。
- `prompts/`：中文 Markdown 生图 prompt。
- `images/`：生成图、发布图和封面。

## 当前状态

- 文本草稿：待整理。
- 资料来源：待归档。
- 配图 prompt：待整理。
- 发布图：待生成。
""",
    )

    write_if_missing(
        package / "research" / "sources.md",
        """# 资料来源与内容取舍

## 主要来源

1. 待补充

## 内容取舍

- 待补充动作定义、肌群口径、错误动作后果和安全提示。
""",
    )

    write_if_missing(
        package / "exports" / "xhs-copy-plain.md",
        """# 小红书纯文本发布稿

标题：

正文待补充。

#健身姿势 #新手健身
""",
    )

    write_if_missing(
        package / "exports" / "image-annotations.md",
        """# 图片标注与发布排版

## 发布配图顺序

1. 封面
2. 标准动作
3. 常见错误
""",
    )

    print(package)


if __name__ == "__main__":
    main()
