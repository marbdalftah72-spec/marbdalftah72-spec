# Profile Stats Cards — Design and Maintenance

Live cards for [@marbdalftah72-spec](https://github.com/marbdalftah72-spec), kept deliberately small:
two cards in the profile README, everything else documented here. Cards are generated
from public GitHub data by third-party services; they are decoration and navigation,
never evidence. Every measured result on this profile is quoted from its own repository.

## Verified numbers (quoted from their repositories, not from a card)

| Result | Where it is verified |
|---|---|
| Rijal al-Isnad: 8,484 narrators, 16,968 pages | Mind-map book, built and merged programmatically |
| Arabic AI platform: 16 modules, 718 tests | Arabic AI research platform repository |
| ELE 261 casting: 7,348 images; Custom CNN 76.36%; MobileNetV2 715/715 on that test split | Casting-inspection evaluation in its repository |
| CogitoLearn: multimodal avatar with evidence-grounded RAG for lectures | CogitoLearn project |

## The two README cards (dark / light aware)

GitHub serves card images through its CDN, so a card cannot detect the viewer's theme
by itself. The `#gh-dark-mode-only` / `#gh-light-mode-only` fragments are the supported
way to ship one variant per theme.

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=marbdalftah72-spec&show_icons=true&theme=tokyonight&hide_border=true#gh-dark-mode-only" alt="GitHub stats (dark)" />
<img height="165" src="https://github-readme-stats.vercel.app/api?username=marbdalftah72-spec&show_icons=true&theme=default&hide_border=true#gh-light-mode-only" alt="GitHub stats (light)" />
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=marbdalftah72-spec&layout=compact&theme=tokyonight&hide_border=true&langs_count=7#gh-dark-mode-only" alt="Most-used languages by bytes (dark)" />
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=marbdalftah72-spec&layout=compact&theme=default&hide_border=true&langs_count=7#gh-light-mode-only" alt="Most-used languages by bytes (light)" />

</div>

Reading the language card honestly: it ranks languages by bytes of code across public
repositories. It is a footprint metric, not a skill ranking — notebook JSON and markup
inflate byte counts, which is why the skills table in the profile README, not this card,
is the statement of what is actually used (Python, C++17, SQL, Bash, HTML, CSS, JavaScript).

## Streak card (corrected endpoint)

The profile previously embedded `github-readme-streak-stats.herokuapp.com`. The maintained
public endpoint is `streak-stats.demolab.com`; the Heroku hostname is legacy.

<div align="center">

<img src="https://streak-stats.demolab.com?user=marbdalftah72-spec&theme=tokyonight&hide_border=true#gh-dark-mode-only" alt="Contribution streak (dark)" />
<img src="https://streak-stats.demolab.com?user=marbdalftah72-spec&theme=default&hide_border=true#gh-light-mode-only" alt="Contribution streak (light)" />

</div>

A streak measures calendar regularity, not quality. It belongs below featured projects,
never above them.

## Deliberately not embedded

- **Trophy cards** (`github-profile-trophy`): rank milestones such as stars and followers.
  On a young profile they mostly display empty ranks, and the public instance has had
  outages that leave broken images. Revisit only when the milestones are real.
- **Activity graph** as a second full-width widget: it duplicates the contribution graph
  GitHub already renders on the profile. One graph is enough.
- **`count_private=true` on the public stats instance**: private contributions can only be
  counted by a deployment holding a token for the account. On the shared public instance
  the parameter cannot do what it promises, so it is omitted rather than implied.
- **Profile summary cards**: five more widgets repeating the same underlying numbers.
  Curation beats widget count.

## Reliability plan

Public card instances are best-effort and have gone down before, leaving broken images
on thousands of profiles at once. In order of preference:

1. Keep the two-card set above; if a card breaks, the profile still reads complete
   because no information lives only inside a card image (alt text carries the meaning).
2. Self-host `github-readme-stats` (fork, deploy, own token) and swap only the domain —
   every query parameter stays identical.
3. Or generate a static SVG in this repository with a scheduled GitHub Action
   (`lowlighter/metrics`): the image is committed here, so it cannot break when a
   third-party host does, and it can include the isometric calendar and language
   breakdown in one file.

### Optional metrics workflow (not yet enabled)

```yaml
name: Metrics
on:
  schedule: [{ cron: "0 0 * * *" }]
  workflow_dispatch:
jobs:
  metrics:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: lowlighter/metrics@latest
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          user: marbdalftah72-spec
          template: classic
          base: header, activity, community, repositories, metadata
          plugin_isocalendar: yes
          plugin_isocalendar_duration: full-year
          plugin_languages: yes
          plugin_languages_details: bytes-size, percentage
          plugin_languages_limit: 7
```

Enabling it needs a workflow file under `.github/workflows/` in this repository; the
generated `github-metrics.svg` is then embedded with a relative path. It is documented
here first so the profile never depends on an unreviewed automation.

## Maintenance checklist

- After adding a major repository, re-check the language card: byte share shifts, and
  `langs_count=7` should keep matching the seven languages actually claimed.
- If a card shows a broken image for more than a day, apply step 2 or 3 above instead
  of adding a replacement widget from another host.
- Never paste a number from a card into prose. Numbers in prose come from repositories.
