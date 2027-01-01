# Web Design Skills Inventory — 2026-04-20

**Scope**: `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/`

**Total Items Catalogued**: 9 top-level folders (7 Claude Skills, 1 full git repo, 1 mixed archive folder)

**Special Finding**: `dev-browser` located at `~/.claude/plugins/marketplaces/dev-browser-marketplace/skills/dev-browser/` (not in SKILLS-TO-INTEGRATE; already installed as a skill).

---

## INVENTORY BY ITEM

### 1. **designlang-design-extract**

| Field | Value |
|-------|-------|
| **Path** | `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/designlang-design-extract/` |
| **Format** | claude-skill (has SKILL.md) |
| **Purpose** | Extract complete design systems from live URLs — colors, typography, spacing, shadows, CSS custom properties, and generates 8 multi-format outputs. |
| **Inputs/Outputs** | URL → AI-optimized markdown, HTML preview, Tailwind config, React theme, shadcn/ui theme, Figma variables, W3C design tokens, CSS vars |
| **External Dependencies** | `npx designlang` CLI (npm package), Playwright (headless browser), Node.js |
| **File Inventory** | Single SKILL.md with full CLI reference, output specs, common patterns, troubleshooting, design scoring methodology |
| **Activation Keywords** | "extract design tokens", "reverse engineer design system", "get colors and fonts from site", "generate tailwind config", "copy design language", "extract CSS variables", "clone website's visual design" |
| **Relation to claude-design-principles** | **INPUT provider** — captures existing visual design from reference sites. Feeds into design-principles context-gathering phase (Rule 1). Solves "get UI kit / brand tokens" requirement. No overlap with starter-components (which are HTML scaffolds); complementary. |

---

### 2. **hyperframes**

| Field | Value |
|-------|-------|
| **Path** | `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/hyperframes/` |
| **Format** | full-repo (git clone of heygen-com/hyperframes with monorepo structure) |
| **Purpose** | HTML-native video rendering framework — write HTML compositions, render to MP4. AI-first, deterministic, supports GSAP/Lottie/CSS/Three.js animations. |
| **Inputs/Outputs** | HTML file (with data attributes) → MP4 video; supports background video, audio mixing, frame adapters, composition control |
| **External Dependencies** | Node.js ≥22, FFmpeg, Bun (package manager), Playwright (browser rendering), GSAP (animation, optional), Lottie (optional), Canvas/SVG runtime |
| **File Inventory** | Monorepo with `packages/cli/`, `packages/core/`, `packages/engine/` (Puppeteer+FFmpeg render), `packages/studio/` (browser UI), `packages/player/` (web component), `packages/producer/` (pipeline). Skills directory for Claude integration. CLAUDE.md describes dev flow. |
| **Activation Keywords** | "create a video", "website to video", "HTML to MP4", "animated composition", "video with GSAP", "render HTML as video", "convert website to video" |
| **Relation to claude-design-principles** | **RUNTIME/OUTPUT provider** — extends design principles beyond static HTML to motion design (ruled out for Framer Motion/GSAP in principles, but Hyperframes uses GSAP frame-by-frame, not animation library). Renders HTML scaffolds to video. Complements starter-components. `dev-browser` can feed live page state into Hyperframes pipeline. |

---

### 3. **lb-shadcn-ui-skill**

| Field | Value |
|-------|-------|
| **Path** | `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/lb-shadcn-ui-skill/` |
| **Format** | claude-skill (has SKILL.md + README.md + 201 MDX docs) |
| **Purpose** | Complete shadcn/ui documentation (50+ components, theming, forms, charts, framework integrations) — enables copy-paste component authoring. |
| **Inputs/Outputs** | Component spec / framework context → shadcn/ui code (TSX + CSS vars); supports Next.js, Vite, Remix, Astro, Laravel, Gatsby |
| **External Dependencies** | Radix UI (unstyled primitives), Tailwind CSS (styling), React Hook Form + Zod (form validation), Recharts (charts), npm packages |
| **File Inventory** | SKILL.md metadata, README.md, `docs/` containing 201 MDX files: installation/, components/ (50+ guides), charts/, forms/, theming/, registry/, accessibility/ |
| **Activation Keywords** | shadcn/ui component questions, theming, dark mode, form setup, data table, chart integration, installation for specific framework |
| **Relation to claude-design-principles** | **COMPONENT LIBRARY reference** — provides copy-paste, customizable component source. Works alongside starter-components (which are framework-neutral HTML scaffolds). Useful for Rule 1 context gathering (if project uses shadcn). Styled with Tailwind → compatible with `tailwind-4-docs` skill. |

---

### 4. **pretext-skills**

| Field | Value |
|-------|-------|
| **Path** | `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/pretext-skills/` |
| **Format** | other (archive/mixed folder containing .zip files + subdirectories) |
| **Purpose** | Mixed collection: `pretext-art/` (kinetic typography with @chenglou/pretext), plus archived .zip files (LantuConnect-Frontend, postext, pretext-agent-skill, pretext-design-claude-code-skill, pretext-frontend-motion, pretext-docs, pretext-integrate, etc.) |
| **Inputs/Outputs** | Text + font spec → Canvas/SVG artistic text effects; Canvas dimension spec → kinetic/wavy/shaped/generative text layout |
| **External Dependencies** | `@chenglou/pretext` npm package (per-line text metrics), Canvas API, SVG rendering, optional: GSAP (animation), Lottie (optional) |
| **File Inventory** | `pretext-art/SKILL.md` (8 effect patterns: kinetic, shaped, wavy, tapering, generative poster, custom); archived .zip files (likely duplicate/variant versions or reference implementations) |
| **Activation Keywords** | "kinetic typography", "text on a path", "generative text", "wavy text", "text art with pretext", "artistic text canvas", "text poster", "shaped text" |
| **Relation to claude-design-principles** | **SPECIALIZED OUTPUT provider** — enables expressive text effects for Rule 3 "avoid AI slop" by providing sophisticated typography alternatives. Does NOT use Framer Motion/GSAP library-driven animation; instead uses frame-by-frame Canvas control (pretext is lower-level). Extends starter-components with advanced text capability. |

---

### 5. **seo-fundamentals**

| Field | Value |
|-------|-------|
| **Path** | `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/seo-fundamentals/` |
| **Format** | claude-skill (has SKILL.md) |
| **Purpose** | Educational reference on SEO principles (E-E-A-T, Core Web Vitals, technical foundations, structured data, content quality). Does NOT provide tactical execution tools; explains *why* SEO works. |
| **Inputs/Outputs** | Design/content context → SEO evaluation framework; no direct code generation. Output: design audit rationale. |
| **External Dependencies** | None (knowledge base only) |
| **File Inventory** | Single SKILL.md: 8 sections covering E-E-A-T quality signals, CWV metrics (LCP/INP/CLS), technical SEO (crawl/index, performance), content SEO, structured data types, AI-assisted content, relative importance, measurement. |
| **Activation Keywords** | "SEO", "search visibility", "Core Web Vitals", "E-E-A-T", "structured data", "schema markup", "technical SEO", "content quality" |
| **Relation to claude-design-principles** | **EVALUATION reference** — informs Rule 1 context gathering by reminding that visual design must support page performance (CWV). Does not conflict with starter-components. Complements rather than integrates. |

---

### 6. **tailwind-4-docs**

| Field | Value |
|-------|-------|
| **Path** | `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/tailwind-4-docs/` |
| **Format** | claude-skill (has SKILL.md) |
| **Purpose** | Tailwind CSS v4 documentation snapshot + migration/configuration guidance. Synced from tailwindlabs/tailwindcss.com (source-available, not open-source). |
| **Inputs/Outputs** | Tailwind v4 questions → official docs reference; CSS class/config question → utility/variant/migration guidance |
| **External Dependencies** | Local sync required: Python 3, git, network access. Snapshot stored in `references/docs/` (MDX) and `references/docs-index.tsx` (index). |
| **File Inventory** | SKILL.md workflow, `references/gotchas.md` (v3→v4 pitfalls), `references/engineering-playbook.md` (implementation/refactor/review guide), `references/docs/` (locally synced MDX snapshot), `references/docs-source.txt` (metadata). |
| **Activation Keywords** | Tailwind v4 questions, upgrade from v3, configuration, utilities, variants, responsive design, customization |
| **Relation to claude-design-principles** | **STYLING framework reference** — works with `lb-shadcn-ui-skill` (both use Tailwind). Enables design-principles Rule 1 context gathering for projects using Tailwind. Starter-components do NOT hard-pin Tailwind; they use generic CSS, so tailwind-4-docs is optional context. |

---

### 7. **ui-ux-pro-max-skill**

| Field | Value |
|-------|-------|
| **Path** | `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/ui-ux-pro-max-skill/` |
| **Format** | claude-skill (has SKILL.md) |
| **Purpose** | AI design intelligence: 161 reasoning rules, 67 UI styles, 57 font pairings, 161 color palettes, 24 landing page patterns. Generates complete design systems matching industry/product archetype. |
| **Inputs/Outputs** | Product description → design system (pattern, style, colors, typography); multi-domain reasoning rule + palette + font pair suggestion |
| **External Dependencies** | npm package (uipro-cli), Python (optional direct install), or manual SKILL.md integration |
| **File Inventory** | SKILL.md with design system generator description, reasoning rules count (161), UI styles/patterns/palettes/fonts inventory, output specification (pattern + style + colors + typography). |
| **Activation Keywords** | "build a landing page", "design a UI for", "create professional interface", "what UI style should I use", "generate a design system", "help with UI UX design", "mobile UI", "make app look professional" |
| **Relation to claude-design-principles** | **FALLBACK for context gathering** — implements design-principles Rule 1 "last resort" path. When user has no design system, ui-ux-pro-max suggests 50+ styles/21+ palettes as "visual ammo". Referenced in design-principles SKILL.md. Does not overlap starter-components; complements by providing design reasoning rules upstream of component scaffolding. |

---

### 8. **ux-designer**

| Field | Value |
|-------|-------|
| **Path** | `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/ux-designer/` |
| **Format** | claude-skill (has SKILL.md) |
| **Purpose** | UX design process guidance: user research, wireframing, prototyping, design strategy, personas, user flows, usability review, accessibility. |
| **Inputs/Outputs** | Design brief / user context → wireframe/persona/journey map/usability review; Figma/prototype input → accessibility audit |
| **External Dependencies** | None (methodology reference) |
| **File Inventory** | SKILL.md with UX process (Discover → Define → Ideate → Prototype → Handoff), 5 rules categories (Research, Accessibility, Information Architecture, Interaction Design, Visual Design), persona template, deliverable templates. |
| **Activation Keywords** | "create wireframes", "user research", "user persona", "design user flow", "prototype", "usability test", "information architecture", "design system components", "accessibility review" |
| **Relation to claude-design-principles** | **UPSTREAM process guidance** — informs Rule 1 context gathering and Rule 2 multi-variant approach by structuring UX discovery first. Complements design-principles (which assume visual design); ux-designer covers research → strategy → wire → visual. Starter-components assume wireframe exists; ux-designer helps create it. |

---

### 9. **ux-evaluator**

| Field | Value |
|-------|-------|
| **Path** | `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/web-design/ux-evaluator/` |
| **Format** | claude-skill (has SKILL.md) |
| **Purpose** | Systematic UX evaluation framework: 3-dimension analysis (Position, Visual Weight, Spacing) against industry conventions (Balsamiq, Nielsen heuristics). Grounds design feedback in evidence. |
| **Inputs/Outputs** | UI component + context → evaluation report (Position/Visual Weight/Spacing verdicts + priority recommendations); component screenshot → accessibility audit |
| **External Dependencies** | None (evaluation framework) |
| **File Inventory** | SKILL.md: 3-dimension analysis framework, evaluation workflow (gather context → analyze → produce verdict), component-specific guidelines (buttons, etc.), references to Balsamiq/Nielsen/Material Design conventions. |
| **Activation Keywords** | "review UX", "evaluate button design", "check navigation", "review layout", "UX feedback on component", "evaluate UI element", "spacing review" |
| **Relation to claude-design-principles** | **VALIDATION tool** — helps implement Rule 3 (avoid AI slop) by evaluating visual hierarchy/spacing/prominence systematically. Pairs with design-principles Rule 6 "self-check" phase. Useful for reviewing starter-components against best practices. Does not generate code; evaluates existing designs. |

---

## SPECIAL FINDING: dev-browser

| Field | Value |
|-------|-------|
| **Path** | `~/.claude/plugins/marketplaces/dev-browser-marketplace/skills/dev-browser/` |
| **Format** | claude-skill (has SKILL.md; full repo at heygen-com/dev-browser on GitHub) |
| **Current Status** | **Already installed** (not in SKILLS-TO-INTEGRATE; in ~/.claude/plugins/marketplaces) |
| **Purpose** | Browser automation with persistent page state — navigate URLs, fill forms, take screenshots, extract data, test web apps, automate workflows. CLI wrapping headless browser (Chromium) with sandboxed JavaScript. |
| **Inputs/Outputs** | URL + script commands → page navigation/interaction/screenshot; form interaction → DOM state capture; website URL → visual/data extraction |
| **External Dependencies** | `dev-browser` npm CLI (global install), Chromium (installed via `dev-browser install`), Node.js |
| **File Inventory** | SKILL.md (minimal, points to `dev-browser --help`). Full implementation in GitHub repo (https://github.com/SawyerHood/dev-browser). |
| **Activation Keywords** | "go to [url]", "click on", "fill form", "take screenshot", "scrape", "automate", "test website", "log into" |
| **Relation to claude-design-principles** | **RUNTIME input provider** — enables live website inspection for Rule 1 context gathering. Can screenshot reference sites (paired with designlang for design token extraction). Can test interaction flows (pairs with ux-evaluator for live feedback). Feeds browser state into Hyperframes for video capture. Core tool for "dev-loop": propose design → screenshot with dev-browser → iterate. |

---

## RELATIONSHIP MAP TO claude-design-principles

The existing `claude-design-principles` skill enforces:

1. **Rule 1**: Gather design context before designing (don't guess)
2. **Rule 2**: Always produce 3+ variants (safe → advanced → experimental)
3. **Rule 3**: Avoid AI slop patterns (lists prohibited styles/antipatterns)

**Web-design skills by role**:

| Role | Skills | Purpose |
|------|--------|---------|
| **Context Gathering (Rule 1)** | designlang, dev-browser, seo-fundamentals | Extract real design systems, capture live pages, evaluate feasibility |
| **Variant Generation (Rule 2)** | ui-ux-pro-max, ux-designer, pretext-art | Suggest multiple styles/patterns, guide UX process, provide effect toolkit |
| **Validation (Rule 3)** | ux-evaluator | Check for slop, evaluate systematically |
| **Reference** | tailwind-4-docs, lb-shadcn-ui-skill | Styling framework docs, copy-paste components |
| **Output/Runtime** | hyperframes, pretext-art | Render HTML→video, advanced text effects |

**starter-components relationship** (HTML scaffolds in claude-design-principles):

- **No overlap**: starter-components are framework-agnostic HTML frames (browser-window, ios-frame, android-frame, deck-stage, design-canvas, tweaks-block, macos-window, animations).
- **Complementary**: web-design skills provide context (designlang), rules (ui-ux-pro-max, ux-evaluator), components (lb-shadcn-ui-skill), and runtime (hyperframes, dev-browser, pretext-art).
- **Starter-components pinned versions**: React 18.3.1, Babel 7.29.0 (with integrity hashes); bans Framer Motion / GSAP (library-driven); uses Tweaks postMessage protocol for live editing.
- **Hyperframes + pretext-art**: Use frame-by-frame Canvas/SVG animation (not library-driven), so they don't violate starter-components restrictions.

---

## CONSOLIDATION STRATEGY FOR NEW PLUGIN

When merging into a single `web-design` plugin alongside `claude-design-principles`:

### **Tier 1: Core (Required)**
- **designlang-design-extract** — captures real design systems (Rule 1)
- **dev-browser** — lives screenshot/interaction inspection
- **ux-designer** + **ux-evaluator** — UX process + validation
- **ui-ux-pro-max-skill** — fallback design system reasoning

### **Tier 2: Reference (Documentation)**
- **tailwind-4-docs** — styling framework reference
- **lb-shadcn-ui-skill** — component library reference
- **seo-fundamentals** — performance evaluation context

### **Tier 3: Specialized (Optional)**
- **pretext-art** — artistic typography effects
- **hyperframes** — HTML→video rendering (for motion design)

### **Consolidation Touch Points**:
1. Merge `pretext-skills/` archive into a single pretext-art reference (unzip and flatten).
2. Link dev-browser (already installed) via symlink or explicit skill registration.
3. Organize into `/web-design/design-extract/`, `/web-design/browser-automation/`, `/web-design/ux-process/`, `/web-design/reference/`, `/web-design/runtime/` subdirectories.
4. Create master SKILL.md at `/web-design/SKILL.md` that chains: design-principles → designlang → dev-browser → ux-designer → ux-evaluator → output (hyperframes/pretext-art/component libs).
5. Update each sub-SKILL.md to link to master plugin entry point.

---

## FILE COUNTS & SIZES (Reference)

| Item | Files | Format | Notes |
|------|-------|--------|-------|
| designlang-design-extract | ~20 | SKILL.md + examples | CLI reference doc |
| hyperframes | 500+ | Full monorepo | Bun workspaces; CLI, core, engine, studio, producer packages |
| lb-shadcn-ui-skill | 205 | SKILL.md + 201 MDX docs (1.4MB) | Component library snapshot |
| pretext-skills | ~10 (core) + 6 .zip archives | Mixed | pretext-art SKILL.md + 6 archived variants |
| seo-fundamentals | 1 | SKILL.md | Knowledge base |
| tailwind-4-docs | 1 (SKILL.md) + generated refs/ | SKILL.md + generated | Snapshot synced from upstream (requires init) |
| ui-ux-pro-max-skill | 1 | SKILL.md | Inventory of 161 rules + 67 styles + 57 fonts + 161 palettes |
| ux-designer | 1 + subdirs | SKILL.md + rules/ | Process documentation |
| ux-evaluator | 1 | SKILL.md | Evaluation framework |
| dev-browser | 1 | SKILL.md | CLI wrapper; full repo on GitHub |

---

## ACTIVATION SIGNATURE

When a user says any of these, load the corresponding skill(s):

- **"extract design from [url]"** → designlang + dev-browser
- **"take a screenshot / navigate to"** → dev-browser
- **"build a landing page / design UI"** → claude-design-principles + ui-ux-pro-max + ux-designer
- **"evaluate this design / check UX"** → ux-evaluator + seo-fundamentals
- **"create a video from website"** → hyperframes + dev-browser + designlang
- **"kinetic text / text art"** → pretext-art
- **"shadcn components / Tailwind config"** → lb-shadcn-ui-skill + tailwind-4-docs

---

**Report Generated**: 2026-04-20  
**Inventory Date**: 2026-04-20  
**Status**: Ready for consolidation into single web-design plugin
