# Image Generation Skills Inventory
**Date:** 2026-04-20  
**Source:** `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/image-generation/`  
**Scope:** 2 top-level items, both Claude Code skills

---

## Executive Summary
Two distinct, complementary image-generation skills:
1. **svg-creator** — AI-drawn SVG illustrations, icons, logos, characters, animations (with mandatory render-verify-fix loop)
2. **create-infographics** — Dense editorial infographics as HTML/PNG/PDF, driven by 175+ real designs (anti-AI-slop design system)

**Critical Finding:** These two skills represent opposing design philosophies relative to the existing `claude-design-principles` skill. The svg-creator produces AI-drawn SVG art (which design-principles explicitly rejects in favor of placeholders + real assets). The create-infographics skill produces human-like editorial layouts but is **agnostic** to image sourcing—it can incorporate user-provided real assets (logos, screenshots, photos) but provides no mechanism for fetching real assets automatically.

---

## ITEM 1: svg-creator

### Basic Info
- **Name:** svg-creator
- **Path:** `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/image-generation/svg-creator/`
- **Format Classification:** `claude-skill` (has SKILL.md)
- **License:** Apache 2.0

### Purpose (1 sentence)
Creates production-quality SVG illustrations, icons, logos, diagrams, characters, and animations from text prompts using AI-guided visual iteration with mandatory render-feedback loops.

### Inputs & Outputs
**Inputs:**
- Text prompt describing visual (e.g., "cat astronaut floating in space", "fox doing yoga", "icon for notifications")
- Optional: complexity guidance (simple icon vs. character vs. scene)

**Outputs:**
- SVG file (self-contained, scale-independent, can embed in HTML or use as `<img>`)
- PNG preview (800px wide, rendered from each iteration for visual feedback)
- Both .svg and _preview.png delivered to `/mnt/user-data/outputs/`

### External Dependencies
- **Python 3:** Base language for svg_loop.py script
- **CairoSVG:** SVG-to-PNG rendering (`pip install cairosvg --break-system-packages`)
  - Auto-installed on first render if missing
- **No LLM APIs required:** Uses Claude's native code generation (writes SVG, Claude views PNG, iterates)
- **No external image services:** All rendering local via CairoSVG

### File Inventory
```
svg-creator/
├── SKILL.md                           # 171 lines. Agent instructions, mandatory workflow, visual quality techniques, category-specific guidance
├── README.md                          # Installation guide, capability summary, example outputs
├── LICENSE                            # Apache 2.0
├── .gitignore                         # Standard Python/IDE ignores
├── scripts/
│   └── svg_loop.py                    # 172 lines. Core script: render (SVG→PNG via CairoSVG), finish (blocks if no render), status, reset
├── examples/
│   ├── cat-astronaut.svg              # 17.9 KB. Example 1: character in space
│   ├── cat-astronaut_preview.png      # 122 KB. PNG proof
│   ├── fox-yoga-static.svg            # 5.5 KB. Example 2: character pose
│   └── fox-yoga-static_preview.png    # 31.6 KB. PNG proof
└── references/
    └── advanced-techniques.md         # 412+ lines. Comprehensive cookbook: filter chains, feTurbulence, color grading, material simulation, animation (CSS+SMIL), character construction templates
```

### Key Workflow (Mandatory)
1. **Write SVG** to working file
2. **Render** → `python3 scripts/svg_loop.py render <file.svg>` (outputs PNG to `~/svg_preview.png`)
3. **View** the PNG (Claude visually inspects)
4. **Assess** positioning, proportions, colors, gradients
5. **Fix** SVG as needed, repeat 2–4
6. **Deliver** → `python3 scripts/svg_loop.py finish <file.svg> [name.svg]` (blocks if never rendered)

**Core Rule:** "Every SVG goes through the feedback loop. No exceptions. You cannot deliver an SVG you haven't rendered and visually verified."

### Visual Quality Techniques
- **Multi-stop gradients** (4–8 stops with hue shifts, never flat 2-stop)
- **Five-zone lighting:** specular highlight → light → half-tone → form shadow → reflected light
- **Colored shadows** (dark blue/purple/teal, never pure black)
- **Noise texture** (feTurbulence for grain overlay at 5–15% opacity)
- **Drop shadow filters** (with `color-interpolation-filters="linearRGB"`)
- **Character construction:** thick rounded lines (`stroke-linecap="round"`) for limbs, circle joint covers (drawn after limbs), incremental build (torso → legs → arms → head → details)
- **Animation support:** CSS + SMIL with `transform-box: fill-box` and reduced-motion media queries

### Supported Categories
- Icons (24×24 stroke-based, grid-aligned, 2px stroke)
- Logos and badges (geometric, centered, gradient fills)
- Scenes and landscapes (layered back-to-front: sky → far → mid → foreground with atmospheric haze)
- Data visualizations (computed from data, gradient fills, subtle grid lines)
- Patterns (repeating tiles with `<pattern>` element)
- Diagrams and flowcharts
- Illustrations, characters, animals (5–8 iterations typical)
- Abstract art
- Animations (CSS transitions, SMIL, timing guidelines per motion type)

### Trigger Keywords
(From SKILL.md front matter) When user says:
- "Create", "draw", "design", "generate" any SVG image
- "vector graphic", "icon", "logo", "badge", "diagram", "flowchart", "infographic", "pattern", "animated graphic"
- "Draw me", "make an SVG", "create a graphic", "design an icon", "vector illustration"
- Any request for visual output best served as SVG

### Relationship to claude-design-principles
**CONFLICT:** This skill explicitly produces **AI-drawn SVG illustrations and icons**, which the design-principles skill **explicitly rejects**. The design-principles skill declares:
> "...bans AI-drawn SVG illustrations in favor of placeholders + real assets."

**Resolution:** The svg-creator is suitable for:
- ✓ Diagrams, flowcharts, data visualizations (not "AI art")
- ✓ Icons and logos for internal mockups (can be replaced later with real assets)
- ✓ Animations and interactive SVG
- ✗ Character illustrations, scenes, landscapes (produce "AI slop" per design-principles)

For production web design, a designer using design-principles would likely **avoid svg-creator for illustrations** and instead:
1. Use svg-creator for **diagrams/flowcharts/technical SVG**
2. Use real assets (stock icons, purchased illustrations, designer-created SVGs) for visual content
3. Use svg-creator output as **temporary placeholders** during design iteration

---

## ITEM 2: create-infographics

### Basic Info
- **Name:** create-infographics
- **Path:** `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/image-generation/create-infographics/`
- **Format Classification:** `claude-skill` (has SKILL.md)

### Purpose (1 sentence)
Generates production-grade infographics as self-contained HTML + PNG + PDF, built on a design system derived from 175+ real designs, with dense editorial layouts, brand-derived palettes, and zero AI-generic aesthetics.

### Inputs & Outputs
**Inputs:**
- Data briefing (stats, facts, comparisons, processes, token allocations, timelines, etc.)
- Optional: brand color (hex), platform (Twitter/X, Instagram, LinkedIn, Pinterest, website, custom)
- Optional: project name, logo URL, project-specific context

**Outputs:**
- `{name}.html` — Self-contained HTML, embeddable, shareable (includes Google Fonts + Phosphor Icons CDN)
- `{name}.png` — 2× retina PNG, ready for social/print (via Playwright + Chromium)
- `{name}.pdf` — Print-ready PDF, importable to Figma/Illustrator (via Playwright)

**Canvas Sizes (default portrait-medium 1080×1440):**
- Portrait-medium: 1080×1440 (41% of real pieces, 175 total — **default**)
- Twitter/X: 1200×675
- Instagram square: 1080×1080
- Instagram portrait: 1080×1350
- LinkedIn: 1200×627
- Pinterest: 1000×1500
- Website: 1100px width, auto height

### External Dependencies
- **Playwright:** HTML-to-image/PDF rendering
  - `pip install playwright --break-system-packages`
  - `playwright install chromium --with-deps`
- **Python 3.8+:** For export.py and preview_server.py
- **Google Fonts:** Bebas Neue, Teko, Orbitron, Press Start 2P, Bungee, Montserrat, Barlow Condensed, Plus Jakarta Sans (loaded via CDN in HTML, optional local fallback)
- **Phosphor Icons CDN:** `https://unpkg.com/@phosphor-icons/web@2.1.1` (required for all icons, no emoji substitutes)
- **Chart.js:** Optional, for line/bar/radar charts (included in templates, loaded via CDN)
- **No external LLM APIs:** Design system is baked into templates and SKILL.md instructions

### File Inventory
```
create-infographics/
├── SKILL.md                           # 1,200+ lines. Full design system (Designer DNA), non-negotiable rules, content type enum, two execution modes (Interactive Builder vs One-Shot), template selection guide
├── README.md                          # Installation, usage, design system overview, 24 template descriptions
├── LICENSE                            # (if present)
├── progress.md                        # 200+ lines. v2 and v4 session notes; 16/16 v2 complete, v4 overhaul complete (24 templates total)
├── v2updates.md                       # 180+ lines. Changelog for v2 features (design brief intake, thesis-first, visual concept declaration, etc.)
├── scripts/
│   ├── export.py                      # 200+ lines. Playwright-based PNG/PDF exporter. Spins up local HTTP server (port 8765 default) for CDN resolution. Supports --format {png,pdf,all}, --width flag for social platforms
│   └── preview_server.py              # 150+ lines. Local development server for component preview during Interactive Builder mode (port 7783 default)
├── resources/
│   ├── design-brief.md                # Intake framework: 5-question brief, decision mapping, thesis extraction, tone→palette, audience→density
│   ├── style-details.md               # Design DNA: border patterns, shadow styles, spacing, typography scale, reduction-pass checklist, atmospheric depth, annotation system, premium typography
│   ├── layout-patterns.md             # CSS grid + flexbox implementations for 5 composition archetypes (Typographic Hero, Diagonal Split, Editorial Asymmetric, Full-Bleed Data, Center-Stage Monument) + Stacked Reference (dominant)
│   ├── charts.md                      # SVG/CSS/Chart.js templates: inline allocation SVG, waffle charts, slope charts, proportional circles, dot plots, bar charts, vesting strips
│   ├── color-palettes.md              # Curated palette library (175+ pieces analysis). Defaults: near-black bg (#060606–#090909), amber primary (#E99A00–#F6A615), teal/green/blue complements
│   ├── font-pairings.md               # Tested Google Font combos. Display fonts: Bebas Neue (76 uses, 43%), Teko (23 uses, 13%), Orbitron (13 uses, 7%), Press Start 2P (8 uses, 5%, pixel/retro only)
│   ├── platform-sizes.md              # Canvas dimensions table (6 platforms + website) with CSS snippets
│   └── copy-guide.md                  # Text formatting: all-caps section headers, bullet points (not paragraphs), no fabricated data, table-first for comparisons
├── templates/                         # 24 HTML reference templates (all fully populated with demo data)
│   ├── airdrop-guide.html             # Token claim steps, eligibility, vesting
│   ├── branded-minimal.html           # Minimal, brand-forward
│   ├── comparison.html                # A vs B, feature matrix
│   ├── crypto-explainer.html          # Protocol, how-it-works
│   ├── dark-modern.html               # General-purpose dark layout
│   ├── data-story.html                # Stats-heavy, KPIs, survey results
│   ├── defi-protocol.html             # DeFi mechanics, liquidity flows
│   ├── ecosystem.html                 # Partner map, integration network
│   ├── event-schedule.html            # Conference/event agenda
│   ├── feature-roster.html            # Product features, team roster
│   ├── game-cheat-sheet.html          # Dense reference sheet for game systems
│   ├── game-event.html                # Event schedule, rewards, participation
│   ├── game-overview.html             # Game features, mechanics, characters
│   ├── how-it-works.html              # Numbered steps, process flows
│   ├── light-editorial.html           # Light-mode editorial layout
│   ├── listicle.html                  # Ranked lists, top-N, tips
│   ├── modern-timeline.html           # Roadmap, milestones, history
│   ├── nft-showcase.html              # Collection breakdown, rarity, traits
│   ├── roadmap.html                   # Phased roadmap with deliverables
│   ├── stats-poster.html              # Key numbers, metrics highlight
│   ├── staking-yield.html             # Staking tiers, APY, reward flows (NEW)
│   ├── token-economics.html           # Allocation, vesting, supply split
│   ├── token-flywheel.html            # Token utility loops, flywheel mechanics (NEW)
│   └── whitepaper-overview.html       # Project summary, key pillars
├── examples/                          # 18 PNG reference outputs
│   ├── tokenomics_overview.png
│   ├── token_ecosystem_flow.png
│   ├── defi_protocol.png
│   ├── game_whitepaper_overview.png
│   ├── game_event_overview.png
│   ├── game_quest_cheatsheet.png
│   └── [13 more examples across all template types]
├── evals/
│   └── evals.json                     # Automated quality evaluation dataset
```

### Design System (175+ Real Designs Analyzed)
**Signature Style:** Dense editorial reference material (game cheat sheets, crypto research posters, flow diagrams), NOT SaaS landing pages.

**Anti-Frontend Checklist (blocks delivery):**
- ❌ Uniform card grids (each section must use different layout)
- ❌ Paragraph descriptions (only bullets or 1–2 sentence intro)
- ❌ Generous whitespace within sections (packed tight; whitespace only between sections)
- ❌ Isolated sections (must connect with arrows/flows)
- ❌ All same component type (vary: tables, flows, bullets, stat callouts, pills)
- ❌ No tables (mandatory for comparisons/specs/tiers)
- ❌ Ghost borders (visible borders: `rgba(primary, 0.3)` minimum, or solid)

**Typography Hierarchy:**
- **Display fonts (section headers):** all-caps, heavy weight, condensed
  - Bebas Neue: 76 uses (43%, dominant)
  - Teko: 23 uses (13%, condensed)
  - Orbitron: 13 uses (7%, techno/sci-fi)
  - Press Start 2P: 8 uses (5%, pixel/retro only)
  - Bungee: 6 uses (3%, bold wide high-energy)
  - Montserrat ExtraBold/Black: when display matches body
- **Banned:** Inter, Roboto, Arial, Helvetica, Plus Jakarta Sans, Syne, Outfit, Space Grotesk (feel generic/frontend)
- **Section headers:** ALWAYS all-caps, never lowercase

**Color Palette (Defaults):**
- Background: `#060606`–`#090909` (near-black, default) OR `#1a1a1a`–`#1d1d1d` (medium-dark, for strategy/flow pieces)
  - Light mode: WHITE/light-gray ONLY for game event guides, quest cheat sheets, bounty guides (correct use, not an error)
- Primary warm accent: amber `#E99A00`–`#F6A615` (most common recurring color, 75% of pieces mix warm+cool)
- Cool complement: teal/green (`#00E88A`, `#2ED5D7`, `#11C59A`) or blue (`#29B7FF`) — more common than cyan `#00FFFF`
- Pink/magenta (`#F59AC3`, `#A764F6`): crypto-explainer specific, not universal default
- **Multiple accents on one piece:** mixed palette is the norm (75% of pieces)

**Component Patterns (Signature):**
- Full-width section separator bands (dominant pattern: solid dark bar with section label, not just text header)
- Numbered section headers with icon prefix (diamond `◆` or colored circle)
- Colored rounded-rectangle **border** containers (border, not fill)
- **Vertical flow diagrams with labeled arrows** (arrows ALWAYS carry text labels: action names, %, token names — NEVER unlabeled)
- Branch/split flow nodes (diamond/condition nodes where flow diverges)
- Swim-lane architecture diagrams (horizontal labeled bands with flow nodes inside)
- Hierarchical tree diagrams (1 root → 5 columns → 3–4 levels, for skill trees/dependency maps)
- Character/NFT card grid (tight grid: pixel art + name + colored stat bars, standard for game/ecosystem)
- Tag cloud / pill grid (irregular rows of rounded category pills)
- Flywheel/economy loop diagrams (rectangular nodes → arrows → circular cycle)
- Colored pill/badge labels for tokens, tiers, rewards
- Data tables with colored cell highlights or row accents
- **Blockchain chain color-coding:** ETH=`#627EEA` (blue), ARB=`#E87030` (orange), SOL=`#9945FF` (purple), BNB=`#F3BA2F` (yellow), Base=`#0052FF` (dark blue)
- Inline token coloring: `$TOKEN` names in text get their accent color
- **Neon glow/box-shadow** on accent elements (57% of pieces)
- **Outer canvas border** (1–2px solid accent color, common in game pieces)

**Content Format Hierarchy (Prefer higher):**
1. **Tables** — comparisons, specs, rates, tiers, requirements, costs, stats
2. **Bullet lists** — features, rules, steps, conditions, requirements
3. **Flow diagrams with arrows** — processes, token flows, economy loops, how-it-works
4. **Stat callouts** — key numbers, oversized hero stats
5. **Badges/pills** — categories, tiers, status, chain identifiers
6. **Paragraphs** — LAST RESORT (only 1–2 sentence hero intro, never inside cards)

**Density (VERY DENSE — Defining Characteristic):**
- Portrait-medium (1080×1440): 8–15 content blocks
- Portrait-tall (1080×1920): 12–20 content blocks
- Landscape (1200×675): 4–8 content blocks
- Square (1080×1080): 5–10 content blocks
- "Content block" = table, chart, stat callout, bullet list, flow diagram, or callout box

**Spacing Rules:**
- Between major sections: 24–32px gap + thin horizontal rule or colored border
- Within sections (between items): 8–12px gap
- Card/panel internal padding: 12–16px (NOT 24–32px — that's frontend spacing)
- Section header to content: 8–12px
- Body font size: 11–13px dense, 14px max for comfortable

**Arrows & Connectors (71% of pieces):**
- Token/fee flows: show where money goes (fees → treasury → buyback → burn)
- Process steps: connect numbered steps with directional arrows
- Economy loops: circular flows (stake → earn → reinvest → stake)
- Section connections: show that Section A's output feeds Section B
- **Rule:** If infographic explains process/economy/flow → arrows mandatory. If 3+ related sections → at least one connector arrow.

**Logos (95% of pieces, 166/175):**
- Always incorporate project logo (typically top-left or centered in hero)
- Parent company/chain logo top-right
- Never omit when user references a named project

**Images (78%, 136/175):**
- Game character art, game screenshots, NFT visuals, protocol diagrams
- Expect imagery when user references a game/NFT project
- User-provided real assets only; no AI-generated images

**Non-Negotiable Rules:**
1. Never fabricate data (only use stats explicitly provided; no plausible-sounding invented numbers)
2. No generic display fonts (Inter, Roboto, Arial, Helvetica, Plus Jakarta Sans, Syne, Outfit banned)
3. No emoji icons (Phosphor Icons exclusively: `<i class="ph ph-rocket"></i>`)
4. Brand color first (derive palette from user's color/logo, don't default to generic tech blue/purple)
5. Dark mode is default (use `#060606`–`#090909` unless user explicitly requests light mode; "whitepaper", "report", "institutional" do NOT override dark mode)

### Execution Modes

#### Mode A: Interactive Builder
User can preview each component live before finalizing:
1. Accept design brief (5 questions)
2. State thesis + hero stat + supporting points
3. Declare visual concept (3-word aesthetic + compositional approach)
4. Decompose infographic into components
5. Render each component to `/localhost:7783` live preview
6. Wait for user approval per component
7. Assemble final HTML + PNG + PDF
8. State persists to `.infographic/{project}.json` across interruptions

#### Mode B: One-Shot
Design → build → export in single pass:
1. Accept design brief
2. Define thesis
3. Declare visual concept
4. Classify content types + derive layout
5. Design system application
6. Full HTML assembly
7. Reduction pass (checklist)
8. Export to PNG + PDF

#### Mode 3: Guided Creative (NEW)
Brief → thesis + concept → 2 composition options → user picks → one-shot build

### Trigger Keywords / Activation Conditions
(From SKILL.md front matter) When user says:
- "Create infographic", "visual summary", "one-pager", "data visualization"
- "Turn this into an infographic", "visualize this data", "make this shareable"
- "Shareable graphic", "visual report", "poster" + data content
- "Design a visual", "make a graphic for"
- **Crypto/Web3:** tokenomics, token distribution, vesting schedule, allocation breakdown, airdrop guide, ecosystem map, protocol explainer, game overview, NFT showcase, how-it-works diagram, comparison chart, pricing graphic, listicle graphic

### Relationship to claude-design-principles
**ALIGNMENT (Partial):**
- ✓ **Real assets:** create-infographics accepts user-provided logos, screenshots, photos, game character art, NFT visuals. No mechanism to **fetch** real assets automatically, but no prohibition either.
- ✓ **Placeholder-ready:** Infographics can be structured with placeholder areas for images; user adds real assets before delivery.
- ✓ **Design judgment:** Template system embodies design judgment (175+ real pieces analyzed; bans AI-slop aesthetics like "uniform card grids", "generic frontend styling").
- ? **SVG illustrations:** create-infographics is **silent** on SVG illustrations. It produces HTML/CSS layouts, not SVG art. If user provides SVG illustrations (real or AI), they integrate as `<img>` or `<svg>` embeds, but the skill doesn't generate them.
- ✗ **Anti-AI-slop rules:** Design-principles explicitly bans AI-drawn SVG illustrations. create-infographics doesn't generate SVG art, so no direct conflict, but if a designer uses **both** svg-creator (for illustrations) **and** create-infographics (for layout), they violate design-principles' ban on AI illustrations.

**Usage Recommendation:**
- Use create-infographics for **dense editorial layouts, data visualization, flows, token diagrams**
- **Avoid svg-creator for illustrations/characters** (violates design-principles)
- Use svg-creator for **technical diagrams, flowcharts, SVG patterns** (acceptable, not "AI art")
- Supply **real assets** (logos, photos, icons) to create-infographics; let it integrate them

---

## Cross-Skill Analysis

### svg-creator vs create-infographics
| Aspect | svg-creator | create-infographics |
|--------|-------------|-------------------|
| **Output Format** | SVG + PNG | HTML + PNG + PDF |
| **Use Case** | Standalone graphics (icons, illustrations, animations) | Data-driven infographics (layouts, flows, tables) |
| **Design Input** | Text prompt (procedural, AI-guided) | Structured data + brief (template-driven) |
| **Iteration Model** | Render → view → fix (visual feedback loop) | Component preview → assembly (state-persisted) |
| **Real Assets** | None (generates from scratch) | User-provided logos, photos, screenshots |
| **Customization** | Limited (SVG techniques guide only) | High (24 templates, 175+ real pieces, design system) |
| **Density** | Variable (simple icon to complex scene) | Very dense (8–15 blocks per portrait) |
| **Design Philosophy** | Visual quality techniques (gradients, lighting, animation) | Editorial reference material (no AI-slop aesthetics) |

### Relationship to design-principles
Both skills exist in tension with `claude-design-principles` (which bans AI-drawn SVG illustrations, enforces placeholder usage, and mandates real assets):
- **svg-creator:** Directly conflicts with ban on AI-drawn SVG illustrations
- **create-infographics:** Aligned in philosophy (design judgment, anti-slop rules), but silent on image sourcing; relies on user to provide real assets

**For consolidated web-design plugin:** Consider whether svg-creator should be **gated** or **scoped** to technical diagrams/flowcharts only, explicitly excluding character/scene illustrations. create-infographics can remain as-is; its design system already enforces editorial quality and expects real assets from users.

---

## Summary Table

| Item | Type | Purpose | Inputs | Outputs | Key Dependencies | Real Assets Support |
|------|------|---------|--------|---------|------------------|-------------------|
| **svg-creator** | claude-skill | AI-drawn SVG illustrations, icons, animations | Text prompt | SVG + PNG | CairoSVG (Python) | None (generates from scratch) |
| **create-infographics** | claude-skill | Dense editorial infographics (HTML/PNG/PDF) | Data + brief + brand color | HTML + PNG + PDF | Playwright, Google Fonts, Phosphor Icons | User-provided only |

---

## File Counts
- **Total files:** 67 (excluding .DS_Store)
- **SVG files:** 2 (examples)
- **PNG files:** 20 (examples + reference outputs)
- **HTML templates:** 24 (create-infographics)
- **Python scripts:** 3 (svg_loop.py, export.py, preview_server.py)
- **Markdown docs:** 11 (SKILL.md, README.md, references, resources, progress/updates)

---

## Consolidation Notes for Plugin Author

When consolidating into a single Claude Code web-design plugin:

1. **Separate skill triggers:** Both skills should remain callable independently (svg-creator for SVG work, create-infographics for layouts).
2. **Design-principles integration:** Add a gate: if user asks for "SVG character" or "illustration", suggest create-infographics + real assets instead of svg-creator.
3. **Asset fetching:** Neither skill fetches real assets automatically. Consider adding a supplementary skill for:
   - Logo lookup (Clearbit API, custom database)
   - Screenshot capture (Playwright-based site-to-image)
   - Stock photo integration (Unsplash API, Pexels)
4. **Documentation:** Clarify in plugin docs that:
   - svg-creator is for technical diagrams, icons, animations (pre-approved under design-principles)
   - svg-creator should NOT be used for character/scene illustrations (use real assets instead)
   - create-infographics expects user to supply real assets; it doesn't generate them
5. **Template library:** Both skills have rich template/reference libraries; consider exposing these as searchable resources in the unified plugin UI.

