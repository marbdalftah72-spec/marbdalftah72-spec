#!/usr/bin/env python3
"""Duplicate guard for profile / README markdown.

Scans a markdown file and reports repeated headings, URLs, badge alt
texts, and GitHub repository links, so intentional repeats (for example
a featured-projects table plus a quick-links row) can be told apart from
accidental copy-paste duplication before publishing.

Standard library only. Usage:
    python3 tools/duplicate_guard.py README.md
    python3 tools/duplicate_guard.py --self-test

Exit code is 0 when no duplicate headings exist (headings are the one
category that is never intentional in a profile README); repeated links
and badges are reported as warnings because navigation sections repeat
them on purpose.
"""

import argparse
import collections
import re
import sys

URL_RE = re.compile(r"https?://[^\s)\"\]<>]+")
BADGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$", re.MULTILINE)
REPO_LINK_RE = re.compile(r"github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")


def duplicates(values):
    """Return {value: count} for values occurring more than once."""
    return {v: c for v, c in collections.Counter(values).items() if c > 1}


def audit(markdown):
    """Return a dict of duplicate categories found in *markdown*."""
    headings = [f"{len(m.group(1)) * '#'} {m.group(2)}"
                for m in HEADING_RE.finditer(markdown)]
    urls = [u.rstrip(".,;") for u in URL_RE.findall(markdown)]
    badge_alts = [alt for alt, _ in BADGE_RE.findall(markdown) if alt]
    repos = [f"{owner}/{repo}" for owner, repo in REPO_LINK_RE.findall(markdown)]
    return {
        "headings": duplicates(headings),
        "urls": duplicates(urls),
        "badge_alts": duplicates(badge_alts),
        "repo_links": duplicates(repos),
        "totals": {
            "headings": len(headings),
            "urls": len(urls),
            "badges": len(badge_alts),
            "repo_links": len(repos),
        },
    }


def render(report):
    lines = []
    totals = report["totals"]
    lines.append(
        "Totals: {headings} headings, {urls} URLs, {badges} badges, "
        "{repo_links} repository links".format(**totals))
    for category in ("headings", "urls", "badge_alts", "repo_links"):
        found = report[category]
        lines.append(f"\nDuplicate {category}: {len(found)}")
        for value, count in sorted(found.items(), key=lambda kv: -kv[1]):
            lines.append(f"  {count}x  {value}")
    return "\n".join(lines)


def self_test():
    sample = (
        "# Title\n\n## Skills\n\n![Python](https://img.shields.io/badge/Python-blue)\n\n"
        "## Skills\n\n![Python](https://img.shields.io/badge/Python-blue)\n\n"
        "[repo](https://github.com/example/demo) "
        "[again](https://github.com/example/demo)\n"
    )
    report = audit(sample)
    assert report["headings"] == {"## Skills": 2}, report
    assert report["badge_alts"] == {"Python": 2}, report
    assert report["repo_links"] == {"example/demo": 2}, report
    clean = audit("# Title\n\n## Skills\n\nNo repeats here.\n")
    assert not any(clean[c] for c in
                   ("headings", "urls", "badge_alts", "repo_links")), clean
    print("self-test: PASS (duplicate headings/badges/repo links detected; "
          "clean file reports none)")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", nargs="?", help="markdown file to audit")
    parser.add_argument("--self-test", action="store_true",
                        help="run built-in checks and exit")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if not args.path:
        parser.error("give a markdown path or --self-test")
    with open(args.path, encoding="utf-8") as handle:
        report = audit(handle.read())
    print(render(report))
    return 1 if report["headings"] else 0


if __name__ == "__main__":
    sys.exit(main())
