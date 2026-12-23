#!/usr/bin/env python3
"""Audit shields.io badges in a profile README for true duplication (offline).

A badge is only a *true duplicate* when the exact same badge image is
embedded again with the exact same link target (or no link both times):
the reader sees the identical chip pointing at the identical place twice.

These look-alikes are intentional and are reported as contextual, not
duplicates:

- same label, different style (e.g. a for-the-badge chip in a Skills wall
  and a flat-square chip in a project quick-links table);
- same badge image linking to different repositories (one icon per
  project row, e.g. two C++ projects).

The checker also flags badge labels containing wording this profile does
not use, and badge images with empty alt text.

Usage: python3 tools/check_badges.py [README.md] [--strict]
Exit code 0 when clean (or findings only reported), 1 with --strict if a
true duplicate / banned label / empty alt exists, 2 on usage/IO errors.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote

# [![alt](badge-url)](link)  or  ![alt](badge-url)
BADGE_RE = re.compile(
    r"(?:\[!\[([^\]]*)\]\((https://img\.shields\.io/badge/[^)\s]+)\)\]"
    r"\(([^)\s]+)\))"
    r"|(?:!\[([^\]]*)\]\((https://img\.shields\.io/badge/[^)\s]+)\))"
)
BANNED_LABEL_WORDS = ("student", "founder", "ammar studio",
                      "ai project builder", "open source")


def parse_badges(text: str) -> list[dict]:
    badges = []
    for match in BADGE_RE.finditer(text):
        alt = match.group(1) if match.group(1) is not None else match.group(4)
        url = match.group(2) or match.group(5)
        link = match.group(3) or ""
        label = unquote(url.split("/badge/", 1)[1].split("?", 1)[0])
        label = label.replace("_", " ").replace("--", "-")
        line = text.count("\n", 0, match.start()) + 1
        badges.append({"alt": alt, "url": url, "link": link,
                       "label": label, "line": line})
    return badges


def audit(text: str) -> dict:
    badges = parse_badges(text)
    findings, contextual = [], []

    by_image_link = defaultdict(list)
    for badge in badges:
        by_image_link[(badge["url"], badge["link"])].append(badge)
    for (url, link), group in by_image_link.items():
        if len(group) > 1:
            lines = ", ".join(str(b["line"]) for b in group)
            findings.append(
                f"true duplicate badge on lines {lines}: {url}"
                + (f" -> {link}" if link else " (no link)"))

    by_label = defaultdict(list)
    for badge in badges:
        # Label identity ignores the trailing colour segment.
        key = badge["label"].rsplit("-", 1)[0].strip().lower()
        by_label[key].append(badge)
    for key, group in sorted(by_label.items()):
        if len(group) > 1 and len({(b["url"], b["link"]) for b in group}) > 1:
            lines = ", ".join(str(b["line"]) for b in group)
            contextual.append(
                f"'{key}' badge appears {len(group)} times (lines {lines}) "
                "with different style and/or link target: contextual, kept")

    for badge in badges:
        lowered = badge["label"].lower()
        for word in BANNED_LABEL_WORDS:
            if word in lowered:
                findings.append(
                    f"banned wording '{word}' in badge label on line "
                    f"{badge['line']}: {badge['label']}")
        if not badge["alt"].strip():
            findings.append(
                f"badge with empty alt text on line {badge['line']}: "
                f"{badge['url']}")

    return {"badges": badges, "findings": findings,
            "contextual": contextual,
            "unique_urls": len({b["url"] for b in badges})}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("readme", nargs="?", default="README.md")
    parser.add_argument("--strict", action="store_true",
                        help="exit 1 when a true finding exists")
    args = parser.parse_args(argv)
    try:
        text = Path(args.readme).read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot read {args.readme}: {exc}", file=sys.stderr)
        return 2
    result = audit(text)
    print(f"{len(result['badges'])} shields.io badges, "
          f"{result['unique_urls']} unique badge URLs")
    for note in result["contextual"]:
        print(f"~ {note}")
    for finding in result["findings"]:
        print(f"- {finding}")
    print(f"{len(result['findings'])} true finding(s), "
          f"{len(result['contextual'])} contextual repeat(s) kept")
    return 1 if (args.strict and result["findings"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
