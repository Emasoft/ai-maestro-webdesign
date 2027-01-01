# Diagrams-Skills Inventory Report
**Generated:** 2026-04-20  
**Scope:** `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/diagrams-skills/`  
**Thoroughness:** Very Thorough

---

## Executive Summary

Four top-level items found in diagrams-skills folder:
- **3 proper Claude Code skills** (each with SKILL.md + supporting references)
- **4 categories of assets:** SKILL.md files (3), references/ directories (3), assets/ templates (2), README/LICENSE docs (3)

**Total Mermaid references:** 1 skill (UX Flow Designer)  
**Total ASCII/SVG generation:** 2 skills (Baybee Diagram, Architecture Canvas)  
**Total HTML+SVG editorial:** 1 skill (Diagram Design Editorial)  
**Total Figma integrations:** 1 optional (UX Flow Designer)

---

## Item-by-Item Catalogue

### 1. baybee-diagram

**Path:** `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/diagrams-skills/baybee-diagram/`

**Format Classification:** `claude-skill` (has SKILL.md only, minimal structure)

**Purpose:** SVG diagram rendering engine for flowcharts, architecture diagrams, UI wireframes, system illustrations, and structured visuals using inline SVG primitives.

**Inputs & Outputs:**
- **Input:** Natural language description of diagram via `$ARGUMENTS` (flowchart, architecture, UI wireframe, system illustration, or structured visual with nodes and connections)
- **Output:** Valid SVG markup only (no explanations, no markdown, no scripts), rendered to stdout or `.svg` file

**External Dependencies:**
- **None.** Pure SVG generation via LLM prompt. No binaries, npm packages, MCPs, or external tools required.

**File Inventory:**
```
baybee-diagram/
└── SKILL.md (152 lines)
    - Frontmatter: name, description
    - Canvas specification (0-1000 viewBox)
    - Node types table (Process, Database, User, Decision, External)
    - Node styling rules (stroke, fill, rounded corners)
    - Text label rules (centered, font-size 18-28)
    - Connection patterns (lines, paths, arrowheads via <marker>)
    - Layout rules (horizontal/vertical flow, 120-unit min spacing)
    - Flowchart/Architecture/UI rules
    - Animation rules (animateMotion, repeat)
    - Robustness rules (valid SVG, no scripts, no external resources)
    - Output format (SVG only, no explanations)
```

**Trigger Keywords/Activation:**
- Frontmatter `description` field triggers on: "draw a diagram", "flowchart", "architecture", "wireframe", "system design", "data flow", "structured visual"
- No explicit keyword triggers in SKILL.md; activates via description match

**Relationship to claude-design-principles:**
- **No overlap.** Baybee focuses purely on SVG generation mechanics (node shapes, colors, spacing rules).
- claude-design-principles enforces design judgment (gather context, ≥3 variants, reject AI slop).
- **Complementary:** Baybee could be used downstream of design-principles for mechanical SVG output after design decisions are made.

---

### 2. diagram-design-editorial

**Path:** `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/diagrams-skills/diagram-design-editorial/`

**Format Classification:** `claude-skill` (has SKILL.md only; references and assets directories referenced in documentation but not present in current folder structure)

**Purpose:** Generate editorial-quality HTML+SVG diagrams (13 types: architecture, flowchart, sequence, state machine, ER, timeline, swimlane, quadrant, nested, tree, layer stack, Venn, pyramid/funnel) for blog posts and documentation with brand-matched styling and zero external dependencies.

**Inputs & Outputs:**
- **Input:** Natural language description of diagram type (or type auto-selected by Claude from context)
- **Output:** Self-contained HTML file with inline CSS and SVG (no Mermaid, no build step, no external fonts required, no shadows)
- **Brand matching:** Optional onboarding reads user's homepage, extracts palette + font, generates `references/style-guide.md` with WCAG AA validated color tokens

**External Dependencies:**
- **None required.** Pure HTML/SVG/CSS with system font fallbacks (Geist Sans, Instrument Serif, Geist Mono).
- **Optional enhancement:** Google Fonts or Bunny Fonts can be added to `<head>` for exact rendering.
- **Optional onboarding dependency:** WebFetch MCP (to read user's homepage for brand extraction).

**File Inventory:**
```
diagram-design-editorial/
└── SKILL.md (588 lines)
    - Frontmatter: name, description, 8 trigger keywords
    - Installation instructions (git clone, symlink)
    - 13 diagram types table + selection rules
    - Quickstart examples (natural language → HTML output)
    - Brand onboarding workflow (fetch homepage → extract palette → validate contrast → write tokens)
    - Design system rules (grid on 4px, no shadows, 10px max border-radius, 1px hairlines)
    - Typography rules (3 families: Instrument Serif, Geist Sans, Geist Mono for semantic roles)
    - Color discipline (1 accent per diagram, 1-2 focal nodes, rest in paper/ink/muted)
    - Code examples (architecture, quadrant, sequence diagrams in full HTML)
    - Primitives (annotation callout with Bézier leader, sketchy filter for informal posts)
    - File structure reference (mentions assets/index.html, assets/template.html, assets/template-full.html, assets/example-<type>.html, references/style-guide.md + type-*.md + primitives/*.md)
    - Common patterns (type selection decision tree, focal emphasis, density calibration)
    - Troubleshooting (misaligned grids, color mismatch, font loading, contrast failure, density, wrong type)
    - When NOT to use (quick ASCII/unicode → wiretext, before/after → table, simple lists → bullets, single-shape → write sentence)
```

**Trigger Keywords/Activation:**
- `triggers` in frontmatter (8 keywords):
  - "make me a diagram"
  - "create an architecture diagram"
  - "generate a flowchart"
  - "I need a sequence diagram"
  - "draw a state machine"
  - "make an ER diagram"
  - "create a timeline diagram"
  - "onboard diagram-design to my site"

**Relationship to claude-design-principles:**
- **Minor overlap.** Both enforce brand coherence and visual judgment.
- diagram-design-editorial is **agnostic to design principles**; it only cares about visual density, grid alignment, and WCAG contrast.
- **Complementary:** Could work alongside design-principles for projects requiring both editorial rigor (spacing, contrast, typography) AND design judgment (context gathering, variant exploration, avoiding slop).

---

### 3. ux-flow-designer-main

**Path:** `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/diagrams-skills/ux-flow-designer-main/`

**Format Classification:** `claude-skill` (has SKILL.md + README.md + LICENSE + references/ directory with 3 files + assets/ directory with 1 template)

**Purpose:** Bridge between Product (PRD/features) and Visual Design. Generate user flow documentation, Mermaid diagrams (flowchart, state, sequence), HTML wireframes (mobile-first, clickable prototype), and handoff documents linking all artifacts. Feeds downstream to `ui-ux-pro-max` for visual design.

**Inputs & Outputs:**
- **Input:** PRD (`docs/product/prd.md`) or user-provided feature/use case descriptions
- **Output:**
  - `docs/ux-flows/use-cases.md` — structured use cases (ID, name, actors, main flow, alternatives, pre/postconditions)
  - `docs/ux-flows/diagrams/screen-map.md` — Mermaid flowchart of all screens and navigation
  - `docs/ux-flows/diagrams/{uc-id}/flow.md` — Mermaid flowchart (screen-to-screen, decision nodes)
  - `docs/ux-flows/diagrams/{uc-id}/states.md` — Mermaid state diagram (app states: loading, error, success, idle)
  - `docs/ux-flows/diagrams/{uc-id}/sequence.md` — Mermaid sequence diagram (frontend-backend interaction with HTTP methods)
  - `docs/ux-flows/wireframes/*.html` — Mobile-first wireframes (self-contained, 375px viewport, dashed borders, clickable links between screens)
  - `docs/ux-flows/wireframes/INDEX.md` — Screen inventory with links and related use cases
  - `docs/ux-flows/UX-FLOWS.md` — Master handoff document consolidating all artifacts
  - **Optional:** Figma export (if user requests, via Code to Canvas integration)

**External Dependencies:**
- **Required for workflow:** Mermaid (LLM generates Mermaid syntax; no execution required — Claude renders it as text)
- **Required for wireframe preview:** Chrome DevTools MCP (to open HTML in browser)
- **Optional (Figma export only):**
  - Figma desktop app with Dev Mode MCP Server enabled
  - Figma Dev Mode MCP Server MCP: `claude mcp add --transport sse figma-dev-mode-mcp-server http://127.0.0.1:3845/sse`
  - Chrome DevTools MCP (for browser capture to Figma)
- **Optional upstream:** `product-manager-toolkit` skill (generates PRD if not provided)

**File Inventory:**
```
ux-flow-designer-main/
├── SKILL.md (229 lines)
│   - Frontmatter: name, description, no explicit keyword triggers (activates via "flows", "wireframes", "user journey", "screen map", etc.)
│   - Role and context (bridges PRD and visual design)
│   - Prerequisites (check for ui-ux-pro-max, product-manager-toolkit, or accept user input)
│   - Workflow: 4 mandatory phases in order
│   - Phase 1: Use Case Extraction (actors, flows, pre/postconditions)
│   - Phase 2: Mermaid Diagrams (screen map + 3 diagrams per use case: flow, states, sequence)
│   - Phase 3: HTML Wireframes (MANDATORY, never skip) with inter-screen navigation
│   - Phase 4: Consolidation (master handoff document)
│   - Output structure (docs/ux-flows/ directory tree)
│   - Figma export protocol (only when user explicitly requests; must inform requirements first)
├── README.md (83 lines)
│   - What it does (use case extraction, Mermaid diagrams, clickable prototype, handoff)
│   - Output structure
│   - Installation (`cp -r ux-flow-designer ~/.claude/skills/`)
│   - Usage examples
│   - Workflow overview (4 phases)
│   - Skill contents (SKILL.md, references/, assets/)
│   - Optional integrations table (product-manager-toolkit, ui-ux-pro-max, Figma MCP)
├── LICENSE (MIT)
├── references/
│   ├── mermaid-patterns.md (336 lines)
│   │   - Mermaid syntax patterns and best practices for Diagram generation
│   │   - Covers flowchart (graph TD), state diagram, sequence diagram syntax
│   ├── figma-integration.md (73 lines)
│   │   - Code to Canvas workflow (Figma desktop + Dev Mode MCP Server + Chrome DevTools MCP)
│   │   - Requirements and 2-step setup
│   │   - Bidirectional code↔Figma sync, semantic reading of components/variables/styles
│   │   - Export workflow when user requests
│   └── install-commands.md (23 lines)
│       - Auxiliary skills (ui-ux-pro-max, product-manager-toolkit, brainstorming)
│       - Figma MCP and Chrome DevTools MCP install commands
└── assets/
    └── wireframe-template.html (8.3 KB)
        - Base HTML template for wireframe generation
        - CSS classes: .wf-header, .wf-input, .wf-button, .wf-card, .wf-nav, .wf-list-item, .wf-tab-bar, .wf-icon-placeholder, .wf-link, .wf-back
        - Mobile-first (375px), wireframe aesthetic (grays, dashed borders, placeholder text)
        - Pure HTML <a> navigation (no JavaScript)
```

**Trigger Keywords/Activation:**
- No explicit frontmatter keywords, but triggers on text mentioning:
  - "flows", "wireframes", "user journey", "screen map", "navigation flow", "use cases", "app flow", "screen layout"
  - "flujos", "pantallas", "casos de uso" (Spanish)

**Relationship to claude-design-principles:**
- **No overlap.** ux-flow-designer is purely functional (use cases → wireframes → handoff).
- claude-design-principles enforces design judgment (context, variants, avoiding slop) but is not UX-flow-specific.
- **Complementary downstream:** Design-principles could review the final handoff document and wireframes for design quality before forwarding to ui-ux-pro-max.

---

### 4. architecture-canvas

**Path:** `~/Code/AI-MAESTRO-WEBDESIGN-AGENT/SKILLS-TO-INTEGRATE/diagrams-skills/architecture-canvas/`

**Format Classification:** `claude-skill` (has SKILL.md + README.md + LICENSE + references/ directory with 4 files)

**Purpose:** Transform free-text system descriptions into clean, visually-balanced architecture diagrams in user's chosen output format: structured graph JSON (for canvas renderers like React Flow, Excalidraw), Mermaid (for docs, GitHub), SVG (for browser rendering or PNG export), or PNG with export instructions.

**Inputs & Outputs:**
- **Input:** Natural language system description (free-text) + optional `output_format` parameter ("graph" | "mermaid" | "svg" | "png", default "graph")
- **Output:**
  - `"graph"` → JSON object: `{title, subtitle, layers[], nodes[], edges[]}`
  - `"mermaid"` → Mermaid string (flowchart TD with subgraphs for layers)
  - `"svg"` → Self-contained SVG (browser-renderable, ~820px wide)
  - `"png"` → SVG + PNG export instructions

**External Dependencies:**
- **Required:** Anthropic Claude API (calls `claude-sonnet-4-20250514` internally per README; may need updating for newer models)
- **None else.** SVG and Mermaid are purely text outputs; no external rendering tools required.

**File Inventory:**
```
architecture-canvas/
├── SKILL.md (112 lines)
│   - Frontmatter: name, description (triggers on "draw architecture", "generate diagram", "map system", "create architecture", "Mermaid diagram", "export SVG")
│   - Purpose (transform free-text → clean architecture in chosen format)
│   - Interface (input: description string + output_format enum, outputs: 4 formats)
│   - Core principles (visual quality over completeness, layers are spine, balance, edges for important flows only)
│   - Workflow: 5 steps
│   - Step 1: Generate graph JSON via LLM + references/prompts.md
│   - Step 2: Validate graph (Stage 1) via references/validation.md
│   - Step 3: Transform to output format via references/formats.md
│   - Step 4: Validate rendered output (Stage 2) via references/validation.md
│   - Step 5: Return output (no prose wrapper unless asked)
│   - Files in skill table (SKILL.md, prompts.md, validation.md, formats.md, examples.md)
├── README.md (128 lines)
│   - What it does (natural language → architecture diagram)
│   - Output formats table (graph → JSON, mermaid → string, svg → SVG, png → SVG + instructions)
│   - Example input/output (SaaS analytics platform description → Mermaid diagram)
│   - Installation (Claude.ai via zip upload, Claude Code via cp or project .claude/skills/, plugin marketplace)
│   - Usage examples (3 commands with variations)
│   - How it works (2-stage pipeline: graph generation + format transform, visual quality as first-class constraint)
│   - Files structure summary
│   - Notes (references `claude-sonnet-4-20250514` internally; may need update for newer models)
│   - License (MIT)
├── LICENSE (MIT)
└── references/
    ├── prompts.md (119 lines)
    │   - LLM system prompt for graph generation
    │   - Structured prompt enforcing visual quality rules (3-5 layers, 6-12 nodes, balanced layout, limited edges)
    │   - API call pattern
    │   - JSON repair instructions (for malformed LLM output)
    ├── validation.md (201 lines)
    │   - Stage 1 (graph JSON) validation checks and fixes
    │   - Checks: layer count (min 2, max 6, prefer 3-5), node count (min 4, max 14, prefer 6-12)
    │   - Layer balance (empty layer removal, overloaded layer redistribution)
    │   - Node label quality (truncation, title-case, acronym preservation)
    │   - Edge integrity (valid source/target references, min 2, max floor(n*0.8))
    │   - Stage 2 (format-specific) validation for Mermaid, SVG, PNG
    │   - Mermaid checks: syntax validity, subgraph coverage, node/edge consistency
    │   - SVG checks: valid XML, viewBox, all nodes/edges rendered, text readability
    │   - PNG checks: file size, export format
    ├── formats.md (258 lines)
    │   - Transform specs for all 4 output formats
    │   - Format 1: "graph" (return JSON as-is, schema + constraints)
    │   - Format 2: "mermaid" (graph → Mermaid flowchart with subgraphs)
    │   - Format 3: "svg" (graph → SVG with layers, nodes, edges, labels, arrowheads)
    │   - Format 4: "png" (SVG + PNG export instructions for user)
    └── examples.md (289 lines)
        - Full worked example: SaaS analytics platform system description
        - Shows all 4 output formats derived from same system description
        - Graph JSON schema example with real data
        - Mermaid output (flowchart TD with 4 subgraphs)
        - SVG output (self-contained, browser-renderable)
        - PNG export instructions
```

**Trigger Keywords/Activation:**
- Frontmatter `description` triggers on:
  - "draw my architecture"
  - "generate a diagram of"
  - "map out my system"
  - "create an architecture for"
  - "give me a Mermaid diagram of"
  - "export this as SVG"
  - "whenever someone pastes a free-text description of a technical system and wants a structured or visual output"

**Relationship to claude-design-principles:**
- **No overlap.** Architecture-canvas is purely mechanical (text → JSON/Mermaid/SVG).
- claude-design-principles enforces design judgment and decision quality (context, variants, avoiding slop).
- **Complementary in parallel:** Design-principles could validate architecture choices (is this the right layer structure? are node labels clear?), then architecture-canvas executes the rendering.

---

## Cross-Skill Analysis

### Diagram Generation Ecosystem

| Skill | Input Format | Output Format(s) | Best For | External Tools |
|-------|--------------|------------------|----------|-----------------|
| **baybee-diagram** | Natural language | SVG only | Quick flowcharts, wireframes, system illustrations | None |
| **diagram-design-editorial** | Natural language (13 types) | HTML+SVG (self-contained) | Blog posts, documentation, editorial quality | Optional: WebFetch (for brand onboarding) |
| **ux-flow-designer** | PRD + feature descriptions | Mermaid + HTML wireframes + handoff doc | UX workflows, use case documentation, clickable prototypes | Mermaid syntax (no runtime), Chrome DevTools MCP (preview), Figma MCP (export) |
| **architecture-canvas** | Free-text system description | JSON graph, Mermaid, SVG, PNG | System architecture, technical docs, canvas renderers | Anthropic API (Claude model calls) |

### Potential Consolidation Overlaps

**Conflict Points:**
1. **Mermaid vs SVG generation:**
   - ux-flow-designer generates Mermaid (text), not SVG
   - architecture-canvas generates JSON/Mermaid/SVG (user choice)
   - baybee-diagram generates SVG only
   - diagram-design-editorial generates HTML+SVG, not Mermaid
   - **Recommendation:** architecture-canvas covers Mermaid + SVG + JSON; ux-flow-designer must keep Mermaid for PRD use cases; baybee can be deprecated if architecture-canvas SVG quality is sufficient

2. **HTML wireframe generation:**
   - ux-flow-designer generates clickable mobile-first HTML wireframes with inter-screen navigation
   - baybee-diagram generates SVG diagrams (not interactive)
   - diagram-design-editorial generates HTML+SVG editorial diagrams (not wireframes)
   - **No conflict.** ux-flow-designer is unique for clickable prototypes.

3. **Brand onboarding:**
   - diagram-design-editorial includes brand onboarding (read homepage → extract palette → generate tokens)
   - **Unique to diagram-design-editorial.** Could be extracted into shared utility if consolidated.

4. **LLM model pinning:**
   - architecture-canvas hardcodes `claude-sonnet-4-20250514` (per README)
   - **Risk:** Outdated model reference; needs versioning strategy for consolidation

### Relationship to claude-design-principles

**claude-design-principles** is a **decision-quality enforcement tool**, not a diagram generator:
- Loads design rules (ai-slop-avoid.md, color-system.md, typography, spacing-rhythm, design-heuristics)
- Enforces 3 hard rules: gather context, ≥3 variants, reject AI slop
- Provides starter HTML components
- Bilingual (Chinese-English)

**None of the 4 diagram skills enforce design judgment.** They are purely execution engines:
- baybee: SVG primitives only
- diagram-design-editorial: editorial density + contrast rules (no design judgment)
- ux-flow-designer: use case structure + wireframe layout (no design judgment)
- architecture-canvas: layer balance + visual quality (no design judgment)

**Consolidation strategy:** Keep diagram skills separate from design-principles. Design-principles could be loaded *before* diagram generation to validate high-level decisions (color palette, spacing model, variant exploration), then the chosen diagram skill executes the rendering.

---

## Special Attention Items

### 1. ASCII → Diagram Conversion
**None of these skills convert ASCII art to diagrams.**
- baybee-diagram generates SVG from natural language, not from ASCII input
- diagram-design-editorial generates from natural language, not ASCII
- ux-flow-designer uses Mermaid syntax (not ASCII art)
- architecture-canvas uses natural language description, not ASCII

**Missing capability:** No skill converts ASCII art (e.g., `┌─┐ │ └─┘`) or typewritten boxes to SVG/Mermaid. Could be a future consolidation target.

### 2. Website-Style Copying
**diagram-design-editorial has optional brand onboarding:**
- Reads user's homepage via WebFetch
- Extracts dominant colors, font stack
- Maps to semantic tokens (paper, ink, muted, accent)
- Generates `references/style-guide.md` with WCAG AA validated colors

**Other skills:** No website-style copying. Each generates from scratch or uses user-provided descriptions.

### 3. External Tool Shelling
**None shell out to external tools:**
- baybee: pure SVG/LLM, no binaries
- diagram-design-editorial: pure HTML/CSS/SVG, no binaries
- ux-flow-designer: Mermaid is text only, Chrome DevTools MCP is browser automation (not shelling), Figma MCP is bidirectional
- architecture-canvas: Anthropic API calls (no external tools)

### 4. MCP Dependencies
| Skill | MCP | Required? | Purpose |
|-------|-----|-----------|---------|
| diagram-design-editorial | WebFetch | No (optional) | Brand onboarding: read homepage |
| ux-flow-designer | Chrome DevTools | No (optional) | Wireframe preview in browser |
| ux-flow-designer | Figma Dev Mode MCP Server | No (only if user requests export) | Figma export (Code to Canvas) |
| architecture-canvas | None | — | Direct API calls, no MCPs |

---

## Files Summary

**Total files across all 4 items:** ~2,591 lines of Markdown

| Item | SKILL.md | README | LICENSE | References | Assets | Total Lines |
|------|----------|--------|---------|------------|--------|------------|
| baybee-diagram | 152 | — | — | — | — | 152 |
| diagram-design-editorial | 588 | — | — | (referenced, not present) | (referenced, not present) | 588 |
| ux-flow-designer | 229 | 83 | 1 | 336 + 73 + 23 = 432 | (template HTML) | ~745 |
| architecture-canvas | 112 | 128 | 1 | 119 + 201 + 258 + 289 = 867 | — | ~1,108 |
| **TOTAL** | **1,081** | **211** | **2** | **1,299** | — | **~2,593** |

---

## Consolidation Recommendations

### For Single Plugin Merge

**Suggested structure if consolidated into one web-design plugin:**

```
claude-web-design-plugin/
├── diagrams/
│   ├── svg-generator/ (baybee-diagram)
│   │   └── SKILL.md
│   ├── editorial/ (diagram-design-editorial)
│   │   └── SKILL.md
│   ├── ux-flows/ (ux-flow-designer)
│   │   ├── SKILL.md
│   │   └── assets/wireframe-template.html
│   └── architecture/ (architecture-canvas)
│       ├── SKILL.md
│       └── references/
├── design/
│   └── principles/ (claude-design-principles)
│       ├── SKILL.md
│       └── starter-components/
└── docs/
    └── 2026-04-20-inventory-diagrams-skills.md (this report)
```

### Consolidation Cautions

1. **Model pinning:** architecture-canvas hardcodes Claude model version; needs strategy for shared plugin versioning
2. **Brand tokens:** diagram-design-editorial's `references/style-guide.md` could conflict if multiple diagrams reference different brand tokens; needs namespace isolation
3. **Mermaid constraints:** ux-flow-designer generates Mermaid for PRD tracking; other skills avoid Mermaid; keep Mermaid as ux-flow-designer's unique output
4. **Wireframe template:** ux-flow-designer's `assets/wireframe-template.html` is unique; other skills don't generate clickable prototypes

---

## Validation Checklist

- [x] All 4 items examined
- [x] SKILL.md files fully read
- [x] README files read (where present)
- [x] External dependencies identified
- [x] File inventories enumerated
- [x] Trigger keywords catalogued
- [x] Relationship to claude-design-principles analyzed
- [x] Cross-skill overlap assessment completed
- [x] ASCII/diagram, website-copying, tool-shelling special attention items addressed
- [x] MCP dependencies mapped

---

**Report prepared by:** Inventory system (read-only exploration)  
**Status:** Complete. Ready for consolidation planning.
