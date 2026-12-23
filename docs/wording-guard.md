# Wording Guard

<div align="center">

<img src="../assets/logo.svg" alt="Profile logo" width="160" />

![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

</div>

This profile keeps its public wording evidence-led: every number is quoted
from its repository, and labels the owner has ruled out never appear in the
profile text. That rule is enforced mechanically, not by memory.

## How it runs

- ![GitHub Actions](https://img.shields.io/badge/-Actions-2088FF?style=flat&logo=githubactions&logoColor=white)
  The `wording-guard` workflow (`.github/workflows/wording-guard.yml`) runs on
  every push or pull request that touches `README.md`, `START_HERE.md`, the
  guard script, or the workflow itself.
- ![Python](https://img.shields.io/badge/-Python-3776AB?style=flat&logo=python&logoColor=white)
  It executes `python3 tools/wording_guard.py README.md START_HERE.md`.
  Exit code `0` means clean; exit code `1` prints one finding per line as
  `file:line: rule: excerpt`.
- ![GitHub](https://img.shields.io/badge/-GitHub-181717?style=flat&logo=github&logoColor=white)
  The same command runs locally before committing, so a wording problem is
  caught before it is published, not after.

## What the guard checks

- Ruled-out titles, brands, roles, and labels in public-facing text.
- Identity labels about the owner that the owner has ruled out.
- Claims of having created a programming language; the compiler/interpreter
  lab in this account is described as a lab, with its exercises named.
- Public exposure of an Egyptian mobile number.

Legitimate domain uses are allowlisted inside the script with a reason — for
example a repository name about academic-risk prediction for learners, or
`FileNotFoundError` in code samples — so the guard stays strict without
flagging honest technical text.

## Logo

`assets/logo.svg` is the profile mark: an "A" drawn as connected nodes on the
same deep-teal gradient as the profile banner. It carries no text, so it
stays readable at small sizes and in both light and dark themes.
