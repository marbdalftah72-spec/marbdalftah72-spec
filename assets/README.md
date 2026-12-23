# Profile Assets

Visual assets for the [marbdalftah72-spec profile](https://github.com/marbdalftah72-spec).
All artwork is hand-written SVG (no external fonts, no raster dependencies), so every
file renders identically on GitHub, in the portfolio, and offline.

## Brand tokens

| Token | Value | Used for |
|---|---|---|
| Deep background | `#0F2027` → `#203A43` → `#2C5364` | Hero and social-preview gradient |
| Accent | `#06B6D4` | Highlights, waves, monogram ring |
| Primary text | `#FFFFFF` | Headlines on dark |
| Secondary text | `#E6F6FA` | Subtitles on dark |

## Inventory

| File | Size | Purpose | Preview |
|---|---|---|---|
| [`hero.svg`](hero.svg) | 854×220 | Profile README banner | ![Hero banner](hero.svg) |
| [`social-preview.svg`](social-preview.svg) | 1280×640 | Repository social preview (GitHub's recommended size) | ![Social preview](social-preview.svg) |
| [`logo.svg`](logo.svg) | — | Standalone logo mark | ![Logo](logo.svg) |
| [`profile-logo.svg`](profile-logo.svg) | — | Profile logo variant | ![Profile logo](profile-logo.svg) |
| [`featured-icons/`](featured-icons/) | 12 icons | One icon per featured project in the profile README | See folder |

## Featured-project icons

One SVG per featured project, referenced from the profile README table at 28×28:

`advanced-machine-learning-suite` · `ai-search-algorithms-pathfinding` ·
`algorithms-encyclopedia-benchmark-lab` · `arabic-ai-research-platform` ·
`data-analysis-platform` · `ele261-workbench` · `inventory-optimization-rl` ·
`ml-research-engineering-lab` · `neural-network` · `pharmacy-management-system-cpp` ·
`statistical-data-analysis-python` · `supermarket-management-system-cpp`

## Usage

Reference any asset by its raw URL, for example:

```markdown
<img src="https://raw.githubusercontent.com/marbdalftah72-spec/marbdalftah72-spec/main/assets/hero.svg" alt="Ammar Abdelfattah — AI Engineer" width="100%" />
```

To use the social preview on GitHub: export `social-preview.svg` to a 1280×640 PNG
(under 1 MB), then upload it under **Settings → General → Social preview** of the
repository. GitHub does not accept SVG for that slot, which is why the source is kept
here as editable SVG.

## Accessibility

Every SVG carries `role="img"` and an `aria-label`, and every embed in the profile
README carries descriptive `alt` text, so the assets stay meaningful to screen
readers and when images fail to load.
