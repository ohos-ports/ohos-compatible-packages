#!/usr/bin/env python3
"""
从 xlsx 读取已验证的 npm 包列表，生成：
- data/*.md     Markdown 表格（GitCode 在线查看）
- data/*.jsonl  JSONL 格式（命令行 grep/jq 查询）
- data/index.json  索引文件
- data/stats.md    统计摘要

用法：python gen_packages.py <xlsx文件路径>
"""

import json
import os
import sys
from collections import defaultdict
from datetime import date
from openpyxl import load_workbook

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, "data")
EXCLUDE_FILE = os.path.join(SCRIPT_DIR, "exclude.txt")


def get_sort_key(name):
    if name.startswith("@"):
        parts = name.split("/", 1)
        if len(parts) == 2:
            return (parts[0][1:].lower() + "/" + parts[1].lower(),)
        return (name.lower(),)
    return (name.lower(),)


def get_first_letter(name):
    if name.startswith("@"):
        after_at = name[1:]
        if after_at:
            c = after_at[0].lower()
            return c if c.isalpha() else "0-9"
    c = name[0].lower() if name else "_"
    return c if c.isalpha() else "0-9"


def main():
    if len(sys.argv) < 2:
        print("用法：python gen_packages.py <xlsx文件路径>")
        sys.exit(1)
    xlsx_path = sys.argv[1]
    if not os.path.isfile(xlsx_path):
        print(f"文件不存在：{xlsx_path}")
        sys.exit(1)

    print(f"Reading {xlsx_path}...")
    wb = load_workbook(xlsx_path, read_only=True, data_only=True)
    ws = wb.active

    # Load exclude list
    exclude_set = set()
    if os.path.isfile(EXCLUDE_FILE):
        with open(EXCLUDE_FILE, "r", encoding="utf-8") as f:
            for line in f:
                name = line.strip()
                if name and not name.startswith("#"):
                    exclude_set.add(name)
        print(f"Loaded {len(exclude_set)} packages to exclude")

    packages = []
    excluded = 0
    for row in ws.iter_rows(min_row=2, values_only=True):
        if not row or not row[0]:
            continue
        name = str(row[0]).strip()
        version = str(row[1]).strip() if row[1] else ""
        if not name or name == "None":
            continue
        if name in exclude_set:
            excluded += 1
            continue
        if not version:
            version = "latest"
        packages.append({"name": name, "version": version})
    wb.close()
    if excluded:
        print(f"Excluded {excluded} packages")
    print(f"Read {len(packages)} packages")

    packages.sort(key=lambda p: get_sort_key(p["name"]))

    # Group by first letter
    groups = defaultdict(list)
    for p in packages:
        letter = get_first_letter(p["name"])
        groups[letter].append(p)

    os.makedirs(DATA_DIR, exist_ok=True)
    file_counts = {}

    for letter, entries in sorted(groups.items()):
        # Generate .md (Markdown table for GitCode viewing)
        md_path = os.path.join(DATA_DIR, f"{letter}.md")
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(f"# 字母 {letter.upper()} 开头的兼容包（{len(entries)} 个）\n\n")
            f.write(f"> [← 返回首页](../README.md)\n\n")
            f.write("| 包名 | 版本 |\n")
            f.write("|------|------|\n")
            for p in entries:
                f.write(f"| `{p['name']}` | {p['version']} |\n")

        # Generate .jsonl (for command-line queries)
        jsonl_path = os.path.join(DATA_DIR, f"{letter}.jsonl")
        with open(jsonl_path, "w", encoding="utf-8") as f:
            for p in entries:
                f.write(json.dumps(p, ensure_ascii=False) + "\n")

        file_counts[f"{letter}.md"] = len(entries)
        print(f"  {letter}: {len(entries)} packages")

    # Generate index.json
    index_data = {
        "total": len(packages),
        "last_updated": str(date.today()),
        "files": dict(sorted(file_counts.items()))
    }
    with open(os.path.join(DATA_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index_data, f, ensure_ascii=False, indent=2)

    # Generate stats.md
    scoped = sum(1 for p in packages if p["name"].startswith("@"))
    with_ver = sum(1 for p in packages if p["version"] and p["version"] != "latest")
    latest = sum(1 for p in packages if p["version"] == "latest")
    stats = f"""> 📊 **统计摘要**（自动生成，更新日期：{index_data['last_updated']}）
>
> | 指标 | 数值 |
> |------|------|
> | 兼容包总数 | {len(packages):,} |
> | 普通包 | {len(packages) - scoped:,} |
> | Scoped 包 | {scoped:,} |
> | 有具体版本号 | {with_ver:,} |
> | 版本为 latest | {latest:,} |
> | 数据文件数 | {len(file_counts)} |
"""
    with open(os.path.join(DATA_DIR, "stats.md"), "w", encoding="utf-8") as f:
        f.write(stats)

    print(f"\nDone! {len(packages)} packages, {len(file_counts)} files")


if __name__ == "__main__":
    main()
