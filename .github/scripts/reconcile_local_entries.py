#!/usr/bin/env python3
"""同步预检：把 README 中「上游没有、白名单又漏记」的本地条目自动补进白名单。

背景：.github/local-entries.txt 是校验器判定「候选多出未知条目」的唯一依据。
若 README 中存在本地独有条目但白名单漏记（人工同步精简白名单时可能误删），
翻译器按 AGENTS.md 规则 5 保留这些条目、校验器按白名单判其多余，双方规则冲突，
模型重试多少次都必然失败并转人工（2026-12-29 issue #42 即此故）。

本脚本以已提交的 README 状态为准自动补齐白名单，消除这类自相矛盾：
- README 中已提交的条目都通过了收录门槛，视为有意保留；
- 白名单的职责是约束翻译候选，而不是反攻已提交的 README。

注意：必须在 strip_upstream_ads.py 之后运行（上游广告区块可能含条目样式的行，
会污染对比）。URL 迁移（上游改仓库地址）可能留下白名单陈旧项，无害，不处理。

用法:
  reconcile_local_entries.py --readme README.md --upstream <剔除广告后的上游README> \
      [--whitelist .github/local-entries.txt]

退出码: 0 = 一致或已补齐; 2 = 用法错误
stdout: 人读的变更说明
"""
import argparse
import os
import re
import sys

GITHUB_URL_RE = re.compile(r"https?://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)")
# 与 validate_sync.py 保持一致：Hermes Tweet 是固定的本地适配项，不依赖白名单文件
HARDCODED = {"Xquik-dev/hermes-tweet"}


def entry_repos(text):
    repos = set()
    for line in text.splitlines():
        if line.startswith("- **["):
            repos |= set(GITHUB_URL_RE.findall(line))
    return repos


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--readme", required=True)
    p.add_argument("--upstream", required=True)
    p.add_argument("--whitelist", default=".github/local-entries.txt")
    args = p.parse_args()

    local_only = entry_repos(read(args.readme)) - entry_repos(read(args.upstream))
    allowed = set(HARDCODED)
    try:
        allowed |= {l.strip() for l in open(args.whitelist, encoding="utf-8") if l.strip()}
    except FileNotFoundError:
        pass

    missing = sorted(local_only - allowed)
    if not missing:
        print(f"预检通过：白名单已覆盖全部本地独有条目（共 {len(local_only - HARDCODED)} 条）")
        return 0

    with open(args.whitelist, "a", encoding="utf-8") as f:
        for repo in missing:
            f.write(repo + "\n")
            print(f"::warning::白名单漏记本地独有条目 {repo}，已自动补入 {args.whitelist}")
    print(f"预检补齐 {len(missing)} 条白名单漏记项: {', '.join(missing)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
