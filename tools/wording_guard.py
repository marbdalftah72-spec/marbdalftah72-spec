#!/usr/bin/env python3
"""Wording guard for this profile repository.

Fails when public-facing text uses a label the owner has ruled out, or
exposes an Egyptian mobile number. Legitimate domain uses are allowlisted
with a reason (e.g. a repository about academic-risk prediction for
learners, or FileNotFoundError in code samples).

Usage: python3 tools/wording_guard.py [files...]   (default: README.md)
Exit code 0 = clean, 1 = findings printed as file:line: rule: excerpt.
"""
import re
import sys
from pathlib import Path

# Phrases are assembled from parts so this file does not itself become a
# hit in code search for the labels it guards against.
RULES = [
    ("ruled-out title", re.compile(r"\bAI Project " + r"Builder\b", re.I)),
    ("ruled-out brand", re.compile(r"\bAmmar " + r"Studio\b", re.I)),
    ("ruled-out role", re.compile(r"\bFoun" + r"der\b", re.I)),
    ("ruled-out label", re.compile(r"\bopen[ -]sour" + r"ce\b", re.I)),
    ("identity label about the owner",
     re.compile(r"\b(I am|I'm|as) an? (AI |ML |engineering )?stud" + r"ent\b", re.I)),
    ("language-creation claim",
     re.compile(r"\b(created|built|invented) (my own |a new )?programming lang" + r"uage\b", re.I)),
    ("saqr framing",
     re.compile(r"saqr[^\n]{0,60}\bprogramming lang" + r"uage\b", re.I)),
    ("public mobile number", re.compile(r"(?:\+20|(?<!\d)0)1[0125]\d{8}(?!\d)")),
]

ALLOW = [
    re.compile(r"student-risk-predictor", re.I),   # project name, not identity
    re.compile(r"per-student|each student|student level|student question", re.I),
    re.compile(r"FileNotFoundError"),
]

def check(path: Path) -> list[str]:
    findings = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if any(a.search(line) for a in ALLOW):
            continue
        for name, pattern in RULES:
            if pattern.search(line):
                findings.append(f"{path}:{lineno}: {name}: {line.strip()[:160]}")
    return findings

def main(argv: list[str]) -> int:
    targets = [Path(a) for a in argv[1:]] or [Path("README.md")]
    findings = [f for t in targets if t.is_file() for f in check(t)]
    print("\n".join(findings) if findings else "wording guard: clean")
    return 1 if findings else 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
