#!/usr/bin/env python3
"""确定性修复候选 README：删除「既不在上游也不在白名单」的条目行。

背景：翻译模型偶发编造上游不存在的条目（幻觉）。校验器能精确报出这些仓库，
但模型重试往往修不掉——2026-12-29 issue #42 连续 3 次输出同样的错误条目。
删除一个条目行是确定性操作，不需要再调用模型：本脚本在每次校验失败后运行，
删掉幻觉条目行，随后由工作流立即复检。

只删除整行，不做任何改写；判定逻辑与 validate_sync.py 的「多出未知条目」
完全一致（同一套 URL 提取、同一份白名单），保证修复的正是校验器拒绝的内容。

用法:
  repair_candidate.py --candidate <候选README> --upstream <剔除广告后的上游README> \
      [--whitelist .github/local-entries.txt]

退出码: 0 = 已执行（无论是否删除了内容，工作流随后总会复检）; 2 = 用法错误
stdout: 删除明细
"""
import argparse
import os
import re
import sys

GITHUB_URL_RE = re.compile(r"https?://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)")
HARDCODED = {"Xquik-dev/hermes-tweet"}


def line_repos(line):
    return set(GITHUB_URL_RE.findall(line))


def entry_repos(text):
    repos = set()
    for line in text.splitlines():
        if line.startswith("- **["):
            repos |= line_repos(line)
    return repos


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--candidate", required=True)
    p.add_argument("--upstream", required=True)
    p.add_argument("--whitelist", default=".github/local-entries.txt")
    args = p.parse_args()

    def read(path):
        with open(path, encoding="utf-8") as f:
            return f.read()

    up_repos = entry_repos(read(args.upstream))
    allowed = set(HARDCODED)
    try:
        allowed |= {l.strip() for l in open(args.whitelist, encoding="utf-8") if l.strip()}
    except FileNotFoundError:
        pass

    lines = read(args.candidate).splitlines(keepends=True)
    extras = entry_repos("".join(lines)) - up_repos - allowed
    if not extras:
        print("无「多出未知条目」，无需删除")
        return 0

    kept, removed = [], []
    for line in lines:
        if line.startswith("- **[") and line_repos(line) & extras:
            removed.append(line.rstrip("\n"))
        else:
            kept.append(line)

    with open(args.candidate, "w", encoding="utf-8") as f:
        f.write("".join(kept))

    for entry in removed:
        print(f"::warning::已确定性删除幻觉条目行: {entry[:120]}")
    print(f"共删除 {len(removed)} 行（仓库: {', '.join(sorted(extras))}），请复检")
    return 0


if __name__ == "__main__":
    sys.exit(main())
