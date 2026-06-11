# Design DNA — non-negotiables derived from 175 real pieces

## Table of Contents

- [Density and section variety](#density-and-section-variety)
- [Color system — backgrounds, palette, borders](#color-system--backgrounds-palette-borders)
- [Typography and content formatting](#typography-and-content-formatting)
- [Composition and flow](#composition-and-flow)
- [Cross-references](#cross-references)

The #1 failure mode is producing something that looks like a dark-mode SaaS landing page. Hold these rules:

## Density and section variety

### Density is the defining trait

Target 8–15 content blocks on portrait-medium (1080×1440). A "content block" is a table, chart, stat callout, bullet list, flow diagram, or callout box. Under 6 content blocks = too sparse.

### Section variety is mandatory

4+ sections must use at least 3 different component types. If 3 sections in a row are card grids, redesign one of them.

## Color system — backgrounds, palette, borders

### Backgrounds are near-black

Default range `#060606`–`#090909`. Lighter `#1a1a1a`–`#1d1d1d` is valid for strategy guides. Light mode is reserved for game-event / quest / bounty guides — never just because the piece is called "whitepaper".

### Palette is warm + cool together

75% of pieces use a warm + cool pairing. Defaults: amber `#E99A00` warm accent + teal `#00E88A` / blue `#29B7FF` cool complement.

### Visible borders, not ghost borders

Minimum `rgba(primary, 0.25)`. `rgba(255,255,255,0.08)` is invisible and looks like a frontend component.

## Typography and content formatting

### Display fonts are all-caps condensed

| Font | % of pieces | Notes |
|---|---|---|
| Bebas Neue | 43% | default |
| Teko | 13% | tokenomics, esports |
| Orbitron | 7% | tech / game |
| Press Start 2P | 5% | pixel only |
| Bungee | 3% | arcade / bold |

Body font: Montserrat. Inter as fallback.

### Tight spacing inside sections

- Card padding 12–16px (NOT 24–32px).
- Body font 11–13px for dense content (intentional poster/print-scale exception to design-principles' 16px desktop floor — see [typography-system](../../amw-design-principles/typography-system.md) for the floor rule this skill carves out from).
- Gap 8–12px between items.
- Whitespace separates *sections* from each other, not content within a section.

### Content format hierarchy

Tables → bullet lists → flow diagrams → stat callouts → badges. Paragraphs are a last resort, reserved for 1–2 sentence hero intros.

## Composition and flow

### Stacked Reference is the default composition

70%+ of real pieces stack named sections top-to-bottom. Four other archetypes (Flow Poster, Hub & Spoke, Stat Poster, Cheat Sheet) are secondary.

### Arrows are load-bearing

If content describes a process, economy, or flow — arrows are mandatory, always labeled (action, percentage, token name).

## Cross-references

- [SKILL](../SKILL.md) — parent skill (amw-infographics)
- [style-details](../resources/style-details.md) — full design system with component CSS patterns, type playbooks, reduction-pass rules
- [layout-patterns](../resources/layout-patterns.md) — full layout and archetype scaffold library
