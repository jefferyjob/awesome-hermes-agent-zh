#!/usr/bin/env python3
"""从上游 README 源文件中剔除商业化/广告区块（本仓库的本地删减项）。

同步流水线在把上游 README 喂给翻译模型之前先运行本脚本（见 sync-check.yml），
确保广告内容不会进入翻译结果；人工同步时也应跳过这些区块（见 AGENTS.md
「必须保留的本地适配项」中的本地删减项）。

删除项：
  1. 顶部导航中的赞助（SPONSORS.md）与 nyk.dev 推广链接
  2. `## Featured`（精选推荐）付费广告区块
  3. 目录中指向被删区块的链接行（#featured）
  4. 页脚 Builderz 推广 <div> 块
  5. `## From this repo to a working agent OS` 商业服务段落

用法: strip_upstream_ads.py <README.md>   （原地修改，可重复执行）
"""
import re
import sys

SEPARATOR = "---"
# 导航/页脚中的推广链接标记
AD_LINK_RE = re.compile(r'<a href="[^"]*(?:nyk\.dev|SPONSORS\.md)[^"]*"')
FEATURED_HEADING_RE = re.compile(r"^##\s+Featured\s*$")
AGENTOS_HEADING_RE = re.compile(r"^##\s+From this repo to a working .*agent OS\s*$")
TOC_REMOVED_ANCHOR_RE = re.compile(r"^\s*-\s+\[[^\]]+\]\(#(?:featured|agent-os)\)\s*$")


def is_blank(line):
    return line.strip() == ""


def is_sep(line):
    return line.rstrip() == SEPARATOR


def find(lines, pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1


def expand_blanks(lines, start, end):
    """把 [start, end) 删除范围向两侧扩展，吞掉紧邻的空行。"""
    while start > 0 and is_blank(lines[start - 1]):
        start -= 1
    while end < len(lines) and is_blank(lines[end]):
        end += 1
    return start, end


def remove_range(lines, start, end):
    return lines[:start] + lines[end:]


def strip_nav_links(lines):
    """顶部导航块中删除赞助与 nyk.dev 链接，剩余链接用 · 重新连接。"""
    link = find(lines, lambda l: "SPONSORS.md" in l)
    if link == -1:
        return lines, False
    start = link
    while start >= 0 and lines[start].strip() != '<p align="center">':
        start -= 1
    end = find(lines, lambda l: l.strip() == "</p>", link)
    if start == -1 or end == -1:
        return lines, False
    block = [l for l in lines[start + 1 : end] if not AD_LINK_RE.search(l) and l.strip() != "·"]
    rebuilt = []
    for k, l in enumerate(block):
        if k:
            rebuilt.append("  ·")
        rebuilt.append(l)
    return lines[: start + 1] + rebuilt + lines[end:], True


def strip_heading_section(lines, heading_re):
    """删除标题区块（标题到下一个分隔符之间，外围空行一并吞掉，保留分隔符）。"""
    h = find(lines, lambda l: heading_re.match(l))
    if h == -1:
        return lines, False
    end = find(lines, is_sep, h + 1)
    if end == -1:
        end = len(lines)
    s, e = expand_blanks(lines, h, end)
    return remove_range(lines, s, e), True


def strip_builderz_div(lines):
    """删除包含 builderz.dev 的 <div align="center"> 推广块。"""
    i = find(lines, lambda l: l.strip() == '<div align="center">')
    while i != -1:
        e = find(lines, lambda l: l.strip() == "</div>", i)
        if e == -1:
            return lines, False
        if any("builderz.dev" in l for l in lines[i : e + 1]):
            s, ee = expand_blanks(lines, i, e + 1)
            return remove_range(lines, s, ee), True
        i = find(lines, lambda l: l.strip() == '<div align="center">', i + 1)
    return lines, False


def strip_toc_links(lines):
    kept = [l for l in lines if not TOC_REMOVED_ANCHOR_RE.match(l)]
    return kept, len(kept) != len(lines)


def normalize(lines):
    """合并连续分隔符、压缩连续空行、去掉文末多余分隔符。"""
    # 连续 ---（中间仅空行）保留一个
    out = []
    i = 0
    while i < len(lines):
        if is_sep(lines[i]):
            j = i + 1
            while j < len(lines) and (is_blank(lines[j]) or is_sep(lines[j])):
                j += 1
            out.append(lines[i])
            out.append("")
            i = j
        else:
            out.append(lines[i])
            i += 1
    # 连续空行压缩为一个
    res = []
    prev_blank = False
    for l in out:
        blank = is_blank(l)
        if blank and prev_blank:
            continue
        res.append(l)
        prev_blank = blank
    # 文末：去空行；若最后是 --- 也去掉（避免文件以分隔符结尾）
    while res and (is_blank(res[-1]) or is_sep(res[-1])):
        res.pop()
    return res + [""]


def main():
    if len(sys.argv) != 2:
        print("用法: strip_upstream_ads.py <README.md>", file=sys.stderr)
        return 2
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    removed = []
    lines, ok = strip_nav_links(lines)
    removed.append(("导航推广链接（赞助/nyk.dev）", ok))
    lines, ok = strip_heading_section(lines, FEATURED_HEADING_RE)
    removed.append(("Featured 赞助区块", ok))
    lines, ok = strip_toc_links(lines)
    removed.append(("目录中被删区块的链接行", ok))
    lines, ok = strip_builderz_div(lines)
    removed.append(("Builderz 页脚推广块", ok))
    lines, ok = strip_heading_section(lines, AGENTOS_HEADING_RE)
    removed.append(("Agent OS 商业段落", ok))
    lines = normalize(lines)

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    for name, ok in removed:
        print(f"{'已剔除' if ok else '未发现'}: {name}")
    if not any(ok for _, ok in removed):
        print("::warning::上游 README 中未发现任何已知广告区块，请人工确认上游是否改版（脚本标记可能失效）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
