#!/usr/bin/env python3
"""Markdownの相対リンクと見出しアンカーを検査する。

使い方: python3 .github/scripts/check_links.py
外部URL（http、https、mailto）は検査しない。
"""

import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^ {0,3}(```+|~~~+)")
HTML_ANCHOR = re.compile(r"<a\s+[^>]*(?:name|id)=[\"']([^\"']+)[\"']", re.IGNORECASE)


def text_lines(path):
    """コードブロックを除いた行を、行番号とともに返す。"""
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        mark = FENCE.match(line)
        if mark:
            if fence is None:
                fence = mark.group(1)
            elif mark.group(1).startswith(fence):
                fence = None
            continue
        if fence is None:
            yield number, line


def slug(heading):
    """GitHubが見出しから作るアンカーを求める。"""
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = re.sub(r"<[^>]+>", "", heading)
    kept = [
        c
        for c in heading.strip().lower()
        if c in "-_ " or unicodedata.category(c)[0] in "LMN" or unicodedata.category(c) == "Pc"
    ]
    return "".join(kept).replace(" ", "-")


def anchors(path):
    found, count = set(), {}
    for _, line in text_lines(path):
        found.update(HTML_ANCHOR.findall(line))
        heading = HEADING.match(line)
        if heading:
            base = slug(heading.group(2))
            n = count.get(base, 0)
            count[base] = n + 1
            found.add(base if n == 0 else f"{base}-{n}")
    return found


def main():
    listed = subprocess.run(
        ["git", "ls-files", "-z", "*.md"], cwd=ROOT, check=True, capture_output=True, encoding="utf-8"
    ).stdout
    files = [ROOT / name for name in listed.split("\0") if name]
    cache, errors, checked = {}, [], 0

    for path in files:
        for number, line in text_lines(path):
            for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                    continue
                checked += 1
                name, _, fragment = target.partition("#")
                dest = (path.parent / unquote(name)).resolve() if name else path
                where = f"{path.relative_to(ROOT)}:{number}"
                if not dest.exists():
                    errors.append(f"{where}: ファイルがありません: {target}")
                elif fragment and dest.suffix == ".md":
                    if dest not in cache:
                        cache[dest] = anchors(dest)
                    if unquote(fragment) not in cache[dest]:
                        errors.append(f"{where}: 見出しがありません: {target}")

    for error in errors:
        print(error)
    print(f"{len(files)}ファイル、{checked}リンクを検査。問題は{len(errors)}件。")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
