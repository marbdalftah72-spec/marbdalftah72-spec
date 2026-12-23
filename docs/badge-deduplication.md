# Badge deduplication audit — profile README

Audit date: 2026-12-23. Scope: shields.io badges in the profile
`README.md` only. Rule applied: a badge is a true duplicate only when the
exact same badge image is embedded again with the exact same link target.
Same label in a different style or section, or the same icon linking to a
different repository, is contextual and kept. Nothing was deleted.

## Result

- 35 shields.io badges, 34 unique badge URLs, **0 true duplicates**.
- 6 contextual repeats, all kept on purpose:
  - Python, NumPy, pandas, Jupyter, HTML5: a `for-the-badge` chip in the
    Skills wall and a `flat-square` icon in the Featured Projects
    quick-links table, linking to that project.
  - C++: the same `flat-square` icon on two project rows
    (Supermarket Management System and Pharmacy Management System),
    each linking to its own repository.
- No badge label contains wording this profile does not use, and every
  badge has non-empty alt text.

## Broken-logo fix (the one in-place change)

Every unique badge URL was fetched and checked for an embedded logo
image. 32 of 34 render their official Simple Icons logo. Two did not:

- **CSS3** used `logo=css3`, a slug Simple Icons no longer serves: the
  badge rendered as text only (433-byte SVG, no logo image). Fixed to
  `logo=css`, which renders the official CSS logo (verified visually:
  text-only chip before, CSS logo chip after). This is the only README
  line changed, and only the broken logo slug inside it.
- **LinkedIn** uses `logo=linkedin`, which Simple Icons also no longer
  serves, and there is no official replacement slug. The badge still
  renders as a labelled chip linking to the profile, so it was left
  exactly as is rather than substituting an unofficial logo.

Data-card embeds (stats / streak / activity graph) are a different
slice and are documented in `docs/profile-stats-cards.md`; they were
not touched here.

## Keep it deduplicated

`tools/check_badges.py` re-runs this audit offline (stdlib only):

```bash
python3 tools/check_badges.py README.md          # report
python3 tools/check_badges.py README.md --strict # exit 1 on a true finding
python3 -m unittest discover -s tests            # checker tests
```

Before adding a badge, run the checker: if the label already appears,
add the new one only when its style, section, or link target differs —
otherwise it is a true duplicate.
