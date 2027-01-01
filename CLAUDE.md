# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

`ai-maestro-webdesign` — a **Claude Code plugin** that consolidates the Claude Design system prompt (translated to English and rewritten as the orchestrator skill `amw-design-principles`), three new ASCII-centric skills, and fifteen adapted executor skills across diagrams, image generation, browser automation, style extraction, UX process, and reference documentation. It ships its own `bin/` folder of shared scripts, its own slash commands, and a single hook.

The plugin is built in small, verified phases. The inventory of source skills (kept read-only for reference) lives at `SKILLS-TO-INTEGRATE/`. The build target lives at `.claude-plugin/`, `skills/`, `commands/`, `hooks/`, `bin/`, `external/`.

## Plugin layout

```
ai-maestro-webdesign/
├── .claude-plugin/plugin.json   Manifest (name, version, skills/commands/hooks paths)
├── README.md                    User-facing plugin overview
├── CLAUDE.md                    THIS FILE — guidance for future Claude sessions
├── LICENSE                      MIT (plugin); sub-skill originals preserved per-skill
├── .gitignore
├── agents/                      Agent layer — 1 main-agent + 23 amw-* specialized sub-agents (4 tiers)
│   ├── ai-maestro-webdesign-main-agent.md  Tier 1 — PRIMARY ORCHESTRATOR (main-agent mode, user-facing)
│   │                                         -- Tier 2 — Discovery / Research (Phase A primarily) --
│   ├── amw-legal-expert-agent.md             Legal/compliance specialist (VETO on mandatory elements)
│   ├── amw-multilanguage-copywriter-agent.md Multilingual copy + RTL + microcopy
│   ├── amw-brand-researcher-agent.md         Competitor analysis + token extraction
│   ├── amw-accessibility-auditor-agent.md    WCAG 2.1 AA audit (A spot-check, B full audit; VETO on hard blockers)
│   ├── amw-seo-strategist-agent.md           Keyword research + IA (A), on-page + schema.org (B)
│   ├── amw-user-research-analyst-agent.md    Persona + journey + onboarding flow + empty-state guidance
│   ├── amw-design-md-auditor-agent.md        DESIGN.md 5-pass audit (structural / drift / a11y / completeness / consistency); no veto
│   │                                         -- Tier 3 — Production / Execution (Phase B only) --
│   ├── amw-wireframe-builder-agent.md        ASCII → HTML with shadcn/Tailwind integration; empty/error/loading states
│   ├── amw-diagram-producer-agent.md         All diagram formats (editorial/architecture/Mermaid/SVG/box/text-visual)
│   ├── amw-infographic-builder-agent.md      Dense HTML/PNG/PDF infographics via 24 templates
│   ├── amw-asset-generator-agent.md          SVG icons/logos + pretext typography + gated Excalidraw
│   ├── amw-video-producer-agent.md           HTML → MP4 via amw-hyperframes-bridge
│   ├── amw-browser-tester-agent.md           amw-dev-browser scenario tests + amw-ux-evaluator
│   ├── amw-design-md-author-agent.md         Author DESIGN.md from a brief / codebase / URL / 5-Q interview
│   ├── amw-design-md-extractor-agent.md      Extract DESIGN.md from URL / Tailwind config / codebase scan
│   │                                         -- Tier 4 — Specialists (Phase B, on-demand) --
│   ├── amw-form-designer-agent.md            Booking/contact/checkout/multi-step forms; validation UX; form a11y
│   ├── amw-email-designer-agent.md           Transactional + marketing emails (MJML, table-layout, dark-mode)
│   ├── amw-motion-designer-agent.md          Page transitions + scroll animations + microinteractions; reduced-motion
│   ├── amw-component-library-architect-agent.md  Design tokens + variant matrix + Style Dictionary / Figma-tokens export
│   ├── amw-slop-verifier-agent.md            Vision-based AI-slop verdict on rendered screenshots (Tier 2, no veto)
│   ├── amw-design-resume-agent.md            Resume interrupted workflow from the Design Contract JSON (Tier 3)
│   ├── amw-design-contract-validator-agent.md  Design Contract BLOCK/FLAG/PASS validation at checkpoints (Tier 4)
│   └── amw-sound-designer-agent.md           UI sound design via amw-ui-sound-design (Tier 4, no veto)
├── bin/                         Shared scripts invoked by multiple skills
├── commands/                    Slash commands (/amw-*)
├── hooks/hooks.json             One UserPromptSubmit nudge
├── skills/
│   ├── amw-design-principles/         ORCHESTRATOR — owns the broad design vocabulary
│   ├── amw-ascii-sketch/              Plan-phase ASCII 3-variant loop (input workflow)
│   ├── amw-ascii-to-svg/              DEPRECATED — superseded by `amw-diagram-convert` (IR pivot). Kept as low-level primitive + backward-compat for `/amw-ascii-to-svg` command.
│   ├── amw-ascii-to-html/             ASCII wireframe → responsive HTML
│   ├── amw-ascii-creator/             Single-artifact perfect-ASCII author + validator driver
│   ├── amw-ascii-validator/           Render (JSON→ASCII) + validate (Perl alignment); mandatory gate for all ASCII output
│   ├── amw-ascii-diagrams-reference/  Classic `+-|` ASCII idioms reference library for docs/ADRs
│   ├── amw-box-diagram/               Unicode rounded-corner box-diagram author (pipelines, topologies)
│   ├── amw-text-visual-workflows/     ASCII flowcharts / timelines for PR / launch / triage / incident flows
│   ├── amw-text-visual-arch/          Layered ASCII architecture diagrams for terminals / PRs / ADRs
│   ├── amw-text-visual-state/         ASCII state machines + journey storyboards
│   ├── amw-text-visual-cheatsheets/   ASCII CLI cheat-sheet panels (macOS/Linux vs Windows side-by-side)
│   ├── amw-text-visual-retro/         ASCII retro grids / milestone timelines / heatmaps
│   ├── amw-dev-browser/               The ONLY browser-automation primitive (input)
│   ├── amw-design-extract/            URL → design tokens via designlang (multi-format dump: Tailwind, shadcn, React, Figma, CSS-vars, W3C tokens)
│   ├── amw-design-md/                 ROUTER (backward-compat) — DESIGN.md capability split into the 5 children below; frontmatter name/description preserved so `/amw-design-md-*` commands + cross-refs still resolve. Keeps 39 orphan token/brand-fingerprint refs in references/.
│   ├── amw-design-md-spec/            DESIGN.md format/spec/templates/frontmatter/13-authoring-rules (Variant 1 official @google/design.md + Variant 2 community 9-section)
│   ├── amw-design-md-author/          Author a DESIGN.md from brief/interview/archetype/5-Q flow; lint + WCAG-AA contrast gate; extended sections, {token.ref} interpolation, STYLE-REFERENCES.md, CJK
│   ├── amw-design-md-extract/         Extract a DESIGN.md from URL / Tailwind / codebase / Figma (component+state detection, asset export, SHA-256 fingerprint); faithful transcription
│   ├── amw-design-md-audit/           Lint / validate / 5-pass audit / quality-score / ai-slop check / diff a DESIGN.md; diagnoses, never repairs
│   ├── amw-design-md-convert/         Convert V2→V1, emit companions (tokens.css/json, inventory, usage-prompt), showcase HTML, DTCG export, token-enforcement apply, cross-project library, as-input to wireframe-builder
│   ├── amw-ui-ux-reasoning/           Fallback reasoning library
│   ├── amw-ux-designer/               UX process methodology
│   ├── amw-ux-flows/                  PRD → wireframes + Mermaid
│   ├── amw-ux-evaluator/              Systematic UX evaluation
│   ├── amw-diagram-svg/               Natural language → SVG
│   ├── amw-diagram-editorial/         Editorial-quality HTML+SVG diagrams (13 types)
│   ├── amw-diagram-architecture/      Free text → JSON/Mermaid/SVG/PNG (+ optional on-disk versioning)
│   ├── amw-mermaid-render/            Mermaid text → themed SVG / terminal ASCII via vendored beautiful-mermaid
│   ├── amw-excalidraw-illustrations/  GATED — hand-drawn concept illustrations via Gemini API (needs GEMINI_API_KEY)
│   ├── amw-svg-creator/               GATED to icons/logos/technical SVG only
│   ├── amw-infographics/              Dense editorial HTML/PNG/PDF
│   ├── amw-pretext/                   Unified pretext skill — 78 TECH-NN-*.md reference files (API, measure, layout, typography, art, motion, tables, 3d, integrate, workflow, consult). Supersedes pretext-art.
│   ├── amw-pretext-art/               DEPRECATED — redirects to ../amw-pretext/ (kept for backward-compatible trigger routing)
│   ├── amw-hyperframes-bridge/        HTML → MP4 via external/hyperframes
│   ├── amw-shadcn-ui/                 50+ component reference docs
│   ├── amw-tailwind-4/                Tailwind v4 reference
│   ├── amw-seo/                       SEO evaluation framework
│   │
│   │   ── Cross-format diagram toolchain (2026-04-22) ──
│   ├── amw-diagram-formats/           META-SKILL: authoritative format/IR/matrix/diff specs — references only, never emits diagrams
│   ├── amw-html-diagram/              Author or edit HTML-rendered editorial/infographic-style diagrams
│   ├── amw-svg-diagram/               Author or edit standalone SVG diagrams (freeform or layered architecture)
│   ├── amw-mermaid-diagram/           Author or edit Mermaid source text (all 9 grammar types); delegates rendering to amw-mermaid-render
│   ├── amw-diagram-convert/           Cross-format conversion across full 5-format matrix (ASCII/HTML/SVG/Mermaid/PNG)
│   ├── amw-diagram-compare/           IR-level structural diff between two diagrams (formats may differ)
│   ├── amw-webpage-to-diagram/        URL or local HTML → diagram. TWO modes: STRUCTURAL (landmark/link IR graph → ASCII/SVG/Mermaid) + SPATIAL (rendered-DOM geometry → box-drawing ASCII wireframe, agent-facing plan-phase tool, via bin/amw-page-to-ascii-layout.py)
│   ├── amw-diagram-webpage-sync/      Edited diagram (ASCII/SVG/Mermaid) → regenerate target webpage (round-trip reverse leg)
│   │
│   │   ── React-component reference skills (from SKILLS-TO-INTEGRATE/react-components/, 2026-05-24) ──
│   ├── amw-react-colorful/            react-colorful (MIT) — tiny dependency-free color-picker component (Hex/Rgba/Hsl pickers + HexColorInput)
│   ├── amw-progressive-blur/          progressive-blur (MIT) — gradient backdrop blur for React (RadialBlur/LinearBlur)
│   ├── amw-hypercomp/                 hypercomp (MIT) — TS image-processing API compiling to SVG filters (references/operators.md + render-and-react.md)
│   ├── amw-vecui/                     vecui (MIT) — immutable vec2/rect math for JS-driven animated layouts
│   └── amw-react-promptify/           react-promptify (MIT) — async createPrompter/prompt() value-returning modals
├── external/
│   ├── hyperframes/               On-demand external runtime dependency (gitignored; the bridge clones it / shells out to `npx hyperframes`, NOT a vendored submodule) — not in skills/
│   └── mermaid-render/            Vendored wrapper for beautiful-mermaid npm package
└── SKILLS-TO-INTEGRATE/           READ-ONLY source material; see docs_dev/ for inventories
```

## Agent layer

The plugin ships an `agents/` folder containing the primary orchestrator plus 19 specialized sub-agents across four tiers. These agents implement the **main-agent mode** of the two-mode workflow (see `skills/amw-design-principles/references/two-mode-workflow.md`).

### Agent-authoring philosophy (read before editing any agent file)

Skills are recipes. Agents are professionals. A skill can be deterministic — "if A then B, if X then Y". An agent operates on variable, incomplete, often contradictory input and cannot anticipate every situation. Writing an agent like a skill produces a brittle wrapper that fails the moment reality deviates from the recipe. Every agent spec in this plugin follows a canonical 14-section template with mandatory **recipe layer** (input contract, operations, skill-decision matrix, return contract) AND mandatory **judgment layer** (mental model, knowledge boundaries, universal decision criteria, uncertainty handling, conflict patterns, delegation rules). Main-agent adds a 15th Orchestration Doctrine section.

The philosophy and template are canonical at `skills/amw-design-principles/references/agent-authoring-philosophy.md`. Every new agent added to `agents/` must follow it; every edit to an existing agent must preserve both layers.

### Tier 1 — Primary orchestrator

`agents/ai-maestro-webdesign-main-agent.md` (opus) — The main orchestrator. Activated on broad design intent ("create a landing page for X", "design a dashboard for Y"). Runs Phase A (interactive discovery + low-fi iteration) and delegates Phase B (implementation) to sub-agents. This is the ONLY agent that talks to the user.

### Tier 2 — Discovery / Research sub-agents (Phase A primarily)

| Agent | Role | Veto |
|---|---|---|
| `amw-legal-expert-agent` | GDPR / ADA / CCPA compliance, disclaimers, jurisdictional restrictions | YES |
| `amw-multilanguage-copywriter-agent` | Web copy for any locale, pluralization, RTL, cultural adaptation | no |
| `amw-brand-researcher-agent` | Competitor analysis, design-token extraction from reference URLs | no |
| `amw-accessibility-auditor-agent` | WCAG 2.1 AA audit (A spot-check, B full audit) | YES |
| `amw-seo-strategist-agent` | Keyword research + IA (A); on-page audit + structured data (B) | no |
| `amw-user-research-analyst-agent` | Persona synthesis, user-journey maps from research artifacts | no |
| `amw-design-md-auditor-agent` | DESIGN.md 5-pass audit (structural / drift / a11y / completeness / consistency); diagnoses, never repairs | no |
| `amw-slop-verifier-agent` | Vision-based AI-slop verdict (screenshot + brief → pass / slop-detected, all 7 ai-slop-avoid categories) | no |

### Tier 3 — Production / Execution sub-agents (Phase B only)

| Agent | Role |
|---|---|
| `amw-wireframe-builder-agent` | ASCII → HTML via ascii-to-html + shadcn + Tailwind |
| `amw-diagram-producer-agent` | All diagram formats (editorial/architecture/Mermaid/SVG/box/text-visual); owns format-selection decision |
| `amw-infographic-builder-agent` | Dense HTML/PNG/PDF infographics via 24 templates |
| `amw-asset-generator-agent` | SVG icons/logos/patterns + pretext typography + gated Excalidraw |
| `amw-video-producer-agent` | HTML → MP4 via amw-hyperframes-bridge |
| `amw-browser-tester-agent` | amw-dev-browser scenario tests + amw-ux-evaluator for Phase B verification |
| `amw-design-md-author-agent` | Author Variant 1 DESIGN.md from a brief / codebase / URL / 5-Q interview; lint gate + WCAG contrast pre-flight |
| `amw-design-md-extractor-agent` | Extract Variant 1 DESIGN.md from a live URL / Tailwind config / codebase scan; faithful transcription only |
| `amw-design-resume-agent` | Resume an interrupted workflow from the persistent Design Contract JSON without re-asking recorded decisions |

### Tier 4 — Specialists (Phase B, on-demand)

| Agent | Role | Veto |
|---|---|---|
| `amw-form-designer-agent` | Booking / contact / checkout / multi-step forms with validation UX, error states, form a11y | no |
| `amw-email-designer-agent` | Transactional + marketing emails (MJML, table-layout responsive, dark-mode, plain-text fallback) | no |
| `amw-motion-designer-agent` | Page transitions + scroll-driven animations + microinteractions; prefers-reduced-motion compliance | no |
| `amw-component-library-architect-agent` | Design tokens authoring + variant matrix + design-system handoff exports (JSON / Style Dictionary / Figma tokens) | no |
| `amw-design-contract-validator-agent` | Design Contract JSON validation at checkpoints (BLOCK / FLAG / PASS; pairs with bin/amw-design-contract-validate.py) | no |
| `amw-sound-designer-agent` | UI sound for click / hover / toggle / success / error interactions via amw-ui-sound-design | no |

Tier 4 specialists have NO veto power. They produce specs / exports that Tier 3 producers (typically `amw-wireframe-builder-agent`) consume for final rendering. `amw-email-designer-agent` is the exception — it owns its own render path because email is not a webpage. Tier 4 agents are spawned on-demand only when domain-specific intent is detected (no forms ⇒ no form-designer; no motion ⇒ no motion-designer).

### Shared reference docs (mandatory reading before editing any agent)

All under `skills/amw-design-principles/references/`:

- `agent-authoring-philosophy.md` — judgment layer vs recipe layer; the canonical 14-section template
- `sub-agent-return-contract.md` — YAML header schema every amw-* sub-agent returns
- `agent-interaction-patterns.md` — data hand-offs Phase A + B; one-way tree topology
- `skill-invocation-protocol.md` — DO/DON'T block that blocks orchestrator re-routing
- `authority-hierarchy.md` — conflict resolution; veto power for legal-expert + accessibility-auditor

### Naming convention

New sub-agents follow the pattern `amw-<role>-agent.md` and are placed in `agents/`.

### Delegation rule (hard invariants)

1. Sub-agents NEVER interact with the user directly. All user communication flows through `ai-maestro-webdesign-main-agent`.
2. Delegation is one-way: main-agent → sub-agent → main-agent. Sub-agents do NOT call peer `amw-*` sub-agents directly (prevents loops and keeps context isolated). **One-way is not the same as single-level** — a sub-agent MAY fan out to `general-purpose` workers for bounded sub-work, per `skills/amw-design-principles/references/skill-invocation-protocol.md`. What is forbidden is a peer or upward call, not depth.
3. Sub-agents return structured YAML headers per the canonical schema; main-agent parses the header mechanically and only reads the full markdown body when the summary is insufficient.
4. Veto-holding sub-agents (legal-expert, accessibility-auditor) block Phase B forward progress on their veto domain until user override or resolution.
5. **No agent file carries a `model:` key** — every agent, main-agent included, inherits the session model. For the 23 sub-agents this is required by role-plugins spec **RP-VAL-06**. For the main-agent it is our own call: **RP-MODEL-01** was CORRECTED 2026-08-08 (spec-version 1.0.1), which makes the main-agent pin an OPEN question owned by `TRDD-TYB3Q1NJ` and states in as many words that the clause **MUST NOT** be cited as requiring an `opus` pin. A pin here would override whatever model the dispatch site chose — the same harm that motivated stripping the sub-agent pins — and the bare `opus` token is movable (2.1.219 re-pointed it to Opus 5 at a different price). A caller that wants Opus passes it at `Agent()` dispatch time. Do not re-add pins; revisit when `TRDD-TYB3Q1NJ` closes.

---

## Core architectural rule — orchestrator priority

`amw-design-principles/SKILL.md` owns the broad design vocabulary: *design, UI, mockup, landing page, wireframe, prototype, slide, deck, poster, website*. It is the first skill Claude Code activates when any of those appear in a user prompt.

Every other skill in `skills/` has its `description` deliberately narrowed to **specific technical triggers** — "extract design tokens from URL", "build a tokenomics infographic", "render HTML as video", "architecture diagram", etc. This guarantees:

- Generic intent ("design a landing page") → `amw-design-principles` activates first, applies its three hard rules, and routes to an executor.
- Specific intent ("build a flowchart of this architecture") → the relevant executor activates without `amw-design-principles` hijacking.

**When editing any SKILL.md, keep this invariant.** A description that re-claims general design vocabulary breaks orchestration.

### Two operating modes (see `skills/amw-design-principles/references/two-mode-workflow.md`)

The orchestrator distinguishes two modes on every incoming request:

- **Command mode** — the user invokes a `/amw-*` command with explicit parameters. Dispatch directly to the target skill; no approval loop.
- **Main-agent mode** — the user states requirements without a concrete format. Phase A (conversational, low-fi, low-token ASCII iteration) runs first via `agents/ai-maestro-webdesign-main-agent.md`; Phase B (sub-agent spawning, real artifacts) starts ONLY after explicit satisfaction tokens are received.

The Phase A → Phase B approval gate is a hard invariant: `amw-design-principles` MUST NOT spawn sub-agents or produce real artifacts (HTML, SVG, PNG, MP4) until the user has confirmed the low-fi direction with `yes`, `ship it`, `approved`, `that's the one`, `perfect`, `done`, `go ahead`, or `let's do it`. Commands are a subset of what each sub-skill enables; an agent in Main-agent mode may invoke any technique any skill exposes, not just those surfaced by commands.

## The three hard rules `amw-design-principles` enforces

1. **Gather context before designing.** Require design system, brand tokens, or reference examples. The `last resort` fallback is `amw-ui-ux-reasoning` — do not fall back to "let me guess."
2. **Always produce at least three variants** (baseline → advanced → experimental). Single-answer output is a failure mode. Use `amw-ascii-sketch` when the user hasn't committed to HTML yet — it is cheap to iterate.
3. **Reject AI-slop patterns.** The full list is in `skills/amw-design-principles/ai-slop-avoid.md`. Any HTML output runs a final check against that file before delivery.

These rules apply to every skill in the plugin. Sub-skills inherit them via the orchestrator; they do not override them.

## ASCII-first plan phase (default workflow)

**The plan phase of every webpage design runs in ASCII, not HTML.** When the user asks for a webpage, landing page, dashboard, or any design artifact, the orchestrator enters `/amw-sketch` and stays there. Iteration on position, size, alignment, and component choice happens in ASCII because:

- ASCII costs ~1% of the tokens that HTML iteration does — the user can push 10+ revisions without hitting context decay.
- ASCII is synchronous in chat, no file writes, no `dev-browser` round trips, no `amw-preview` screenshots until the skeleton is right.
- Each ASCII variant is instant to read and easy to describe edits against ("move the CTA to the right of the hero", "make the feature row 2×2 instead of 3×1").

The loop ends **only** on the canonical satisfaction tokens: `yes`, `ship it`, `convert it`, `that's the one`, `perfect`, `done`. Ambiguous acknowledgement (`looks good`, `sure`, `ok`, `fine`) is not approval — `/amw-sketch` and `/amw-ascii-to-html` both have non-skippable satisfaction gates. After approval, `/amw-ascii-to-html` runs once to produce the real HTML using design-principles tokens and the selected starter-component chrome.

Skills that bypass the ASCII loop (e.g. a user who pastes a design brief and says "build the HTML now") are fine — but the default when the intent is a new webpage is ASCII-first. Do not shortcut to HTML unless the user explicitly opts out.

## amw-dev-browser is the only input-automation primitive

Any skill that needs to inspect a live page — screenshot, DOM extraction, style capture, interactive fill — goes through `skills/amw-dev-browser/` (which wraps the `dev-browser` CLI from https://github.com/SawyerHood/dev-browser, installed by `/amw-init`).

Skills that use Playwright, Puppeteer, or Chromium **only for output rendering** (`amw-infographics/scripts/export.py`, `amw-hyperframes-bridge`, any HTML→PNG pipeline in `bin/amw-html-export.py`) keep their internal render backends because those are output emitters, not interactive automation.

If you are adding a capability that reads live-page state, wire it through `skills/amw-dev-browser/` or `bin/amw-dev-browser-wrapper.sh`. Do not add Chrome DevTools MCP, Playwright MCP, or a new puppeteer wrapper.

## Shared `bin/` scripts

Cross-skill utilities live in `bin/`, not duplicated inside each skill:

| Script | Used by |
|---|---|
| `amw-svg-render.py` | amw-svg-creator, amw-ascii-to-svg, amw-diagram-editorial |
| `amw-html-export.py` | amw-infographics, amw-hyperframes-bridge, amw-ascii-to-html (optional PDF export) |
| `amw-preview-server.py` | amw-infographics interactive-builder, amw-ascii-sketch multi-variant preview |
| `amw-ascii-parse.py` | amw-ascii-to-svg, amw-ascii-to-html |
| `amw-ascii-render.py` | amw-ascii-validator, amw-ascii-sketch (perfect-ascii pure-Python renderer, 4 modes: diagram/table/layers/sequence, 78-col max) |
| `amw-validate-ascii.py` | amw-ascii-validator, amw-ascii-sketch, amw-ascii-to-html (alignment + width + wide-char + forbidden-char validator, with FIX hints) |
| `amw-designlang-wrapper.sh` | amw-design-extract |
| `amw-dev-browser-wrapper.sh` | amw-dev-browser, amw-preview, amw-extract-style, any interactive-inspection workflow |
| `amw-diagram-ir.py` | amw-diagram-convert, amw-diagram-compare, amw-html-diagram, amw-svg-diagram, amw-mermaid-diagram, amw-webpage-to-diagram, amw-diagram-webpage-sync (IR parse/validate/emit/diff) |
| `amw-diagram-detect-format.sh` | amw-validate-diagram.sh, amw-diagram-convert, amw-diagram-compare (sniff ASCII/HTML/SVG/Mermaid/PNG) |
| `amw-parse-html-diagram.py` | amw-diagram-ir.py (HTML → IR parser) |
| `amw-parse-svg-diagram.py` | amw-diagram-ir.py (SVG → IR parser) |
| `amw-parse-mermaid-diagram.py` | amw-diagram-ir.py (Mermaid → IR parser) |
| `amw-validate-html-diagram.sh` | amw-validate-diagram.sh (HTML diagram structure validation) |
| `amw-validate-svg-diagram.sh` | amw-validate-diagram.sh (SVG diagram structure validation) |
| `amw-mermaid-lint.sh` | amw-validate-diagram.sh (Mermaid syntax lint via mmdc) |
| `amw-validate-diagram.sh` | amw-validate-any-diagram-format, amw-diagram-convert, amw-diagram-compare (unified format-dispatch validator) |
| `amw-dom-to-ir.py` | amw-webpage-to-diagram (HTML DOM landmarks → IR graph; STRUCTURAL mode) |
| `amw-page-to-ascii-layout.py` | amw-webpage-to-diagram (rendered-DOM `getBoundingClientRect` geometry → box-drawing ASCII spatial wireframe; SPATIAL mode; self-validates via amw-validate-ascii.py; clean-room) |
| `amw-html-diff.py` | amw-diagram-webpage-sync (HTML structural diff for showing what changed after re-emission) |
| `amw-design-md-lint.sh` | amw-design-md, amw-design-md-author-agent, amw-design-md-extractor-agent, amw-wireframe-builder-agent (wraps `npx @google/design.md lint` — official linter) |
| `amw-design-md-validate.py` | amw-design-md (offline pure-Python frontmatter + section + token-reference validator) |
| `amw-design-md-contrast.py` | amw-design-md, amw-accessibility-auditor-agent (WCAG-AA pair-level contrast on every color pair in DESIGN.md) |
| `amw-design-md-from-url.sh` | amw-design-md-extractor-agent (URL → DESIGN.md; delegates to amw-dev-browser for DOM + computed styles) |
| `amw-design-md-from-tailwind.{ts,mjs}` | amw-design-md-extractor-agent (Tailwind v3/v4 config + globals.css → DESIGN.md; pure-local, no remote calls) |
| `amw-design-md-from-codebase.py` | amw-design-md-extractor-agent (codebase scan → DESIGN.md; auto-detects Tailwind / shadcn / Chakra / vanilla-CSS / styled-components) |
| `amw-design-md-emit-companions.py` | amw-design-md, amw-component-library-architect-agent (DESIGN.md → tokens.css / tokens.json / component-inventory.md / usage-prompt.md) |
| `amw-design-md-convert-v2-to-v1.py` | amw-design-md (Variant 2 community 9-section → Variant 1 canonical YAML + 8-section) |
| `amw-design-md-diff.sh` | amw-design-md (wraps `npx @google/design.md diff` with Python YAML-aware fallback) |
| `amw-mermaid-render.sh` | amw-mermaid-render, any skill that emits Mermaid source (wrapper over `external/mermaid-render/`; Mermaid text → SVG or ASCII) |
| `amw-mjml-render.sh` | amw-email-designer-agent (MJML source → HTML email; requires mjml npm package) |
| `amw-html-validate.sh` | amw-validate-diagram.sh and any HTML validation flow (xmllint + tidy wrapper) |
| `amw-validate-ascii.py` | amw-ascii-validator, amw-ascii-sketch, amw-ascii-to-html (Python ASCII validator — sole validator; replaces former Perl version) |
| `amw-ai-slop-check.py` | amw-wireframe-builder-agent, amw-diagram-producer-agent, amw-infographic-builder-agent, amw-asset-generator-agent, amw-email-designer-agent (mechanical enforcement of `amw-design-principles/ai-slop-avoid.md`) |
| `amw-validate-cross-refs.sh` | CI-time gate; called by maintainers / `/amw-doctor` |
| `amw-skill-trigger-collision.py` | pytest ratchet gate (`tests/test_skill_trigger_collisions.py`, HIGH baseline frozen) + informational report in `/amw-doctor` §3b |
| `amw-html-section-count.py` | amw-wireframe-builder-agent, amw-infographic-builder-agent, amw-design-md-author-agent (replaces LLM-based section/heading audits) |
| `amw-panel-preview.sh` | /amw-preview step 3b, any Phase-A/B flow that shows the human a live HTML preview (wraps the frozen `aimaestro-panel.sh` server CLI — the spec-mandated surface, `~/ai-maestro/design/specs/aimaestro-scripts-spec.md`; exits 3 outside an AI Maestro environment, callers then fall back to dev-browser) |

When extracting a utility from a source skill, prefer upgrading it to `bin/` if at least two skills benefit. Skill-specific one-offs stay in the skill's own folder.

## Runtime dependencies

Three classes, all surfaced by `/amw-doctor`:

- **System-required (user responsibility):** `node ≥22`, `git`, `python ≥3.8`.
- **Installed at runtime via `/amw-init`:** `bun`, `ffmpeg`, `playwright` (+ Chromium), `cairosvg`, `dev-browser` CLI (+ `dev-browser install`).
- **Bundled:** only the Python / shell scripts in `bin/`. No compiled binaries — keeps the plugin repo reviewable.

## Non-obvious conventions

### GitHub writes: self-ID byline, and no `@` in anything templated (R22 / R23)

Every AI Maestro agent writes to GitHub through the **shared repo-owner `gh` auth**, so a comment
signed by nobody is indistinguishable from one written by the owner personally. **R22** — every
issue, comment, PR, review, and release note this repo posts opens with a one-line
self-identification, e.g. *"This is the Claude responsible for the ai-maestro-webdesign project."*

**R23** — an `@name` outside a code span **pages a real account**. It fires at a word boundary,
so `@foo-bar` and `@janitor.` page just as `@janitor` does; it does not fire before a `/`, which
is why `@types/node` and `@chenglou/pretext` are inert. Backticks make a mention safe **where it
sits** — and that is exactly why they are not enough for a **template**: template text gets copied
*out* of its backticks into a GitHub comment box, where the sigil goes live. So anything this
plugin emits as a pattern for someone else to fill in carries **no `@` at all**; use an
angle-bracket placeholder (`<owner>`), which cannot form a mention because `@<` is not a word
boundary.

This bites hardest in the ASCII skills (`amw-text-visual-*`), whose stated output destination is
"PR descriptions, GitHub Discussions, Slack" — their action-item lines are designed to be lifted
out of the fenced block, which is the moment a handle stops being inert. Canon lives in
`Emasoft/ai-maestro` (`design/specs/governance-spec.md` normative,
`docs/GOVERNANCE-RULES.md` provenance) and in `~/.claude/rules/github-mentions.md`.

### GitHub rulesets: the ratified pair PLUS baseline-tag-protect

This repo carries THREE active rulesets, not two. Beyond the ratified baseline pair
(`baseline-history-protect` id 18894431, `baseline-pr-and-checks` id 18863945) there is
**`baseline-tag-protect`** (id 18894433, target: tag, rules: `deletion` + `update` on
`refs/tags/v*.*.*`, enforcement: active). It protects published release tags from deletion or
rewrite — additive-only (it tightens, never loosens). Approval record: `TRDD-676DDBYL`
(design/archived/), Tier-2 authorized by the hub during the 2026-08 Phase-2 remediation. Do not
remove it, and do not treat its presence as unexplained drift when re-applying the baseline pair.

### Tweaks postMessage protocol (hard rules, preserved from original)
See the `<!-- HARD INVARIANTS -->` comment at the top of `skills/amw-design-principles/starter-components/tweaks-block.html` for the three invariants any editor must preserve (listener-before-post ordering, partial-update-only payloads, valid-JSON editmode block).

### React/Babel pinning
`skills/amw-design-principles/starter-components/react-babel-pins.md` pins exact React 18.3.1 + Babel 7.29.0 UMD CDN URLs with integrity hashes. Do not drop the `integrity` attributes, do not use `react@18` without the patch version, do not switch to `type="module"`.

### Dimensional hard limits
- 1920×1080 slides: min font 24px
- Mobile mockups: min font 14px, min hit target 44×44px
- Desktop body copy: min 16px
- Slides carry `data-screen-label="01 Title"` (1-indexed); player/position state persists to localStorage.

### Animation stack order
Use `starter-components/animations.html` (≈50-LOC timeline core) first. Fall back to Popmotion only for physics/spring/drag. **No Framer Motion, no GSAP.**

### Scroll behavior
`scrollIntoView` is banned — it corrupts the parent window's scroll position when output is embedded in an iframe host. Use manual offset + `window.scrollTo({top, behavior: 'smooth'})`.

### File-management rules `amw-design-principles` imposes on users
- Descriptive English filenames for generated artifacts (`Landing Page.html`, not `design.html`).
- No `v2`/`v3` proliferation — variants become Tweaks inside the main file. Duplicate files only when the user explicitly wants to compare old vs new.
- Split when a file exceeds ~1000 lines.

### The original skill was bilingual Chinese-English; this plugin is English-only
The source `claude-design-principles/` on disk is Chinese-first. The plugin target `skills/amw-design-principles/` is a full English rewrite that preserves every rule, threshold, table, and example. When adding content to `amw-design-principles/`, write in English.

## Build state (phase-by-phase)

The plan lives at `~/.claude/plans/jazzy-skipping-engelbart.md`. Completed 2026-04-21 in one session via a parallel opus-agent swarm:

- **Group A (A1/A2/A3)** — Plugin skeleton: manifest, README, root CLAUDE.md, LICENSE, .gitignore, 8 slash commands, 1 hooks.json. DONE.
- **Group B (B1/B2)** — Shared `bin/` scripts: amw-svg-render.py, amw-html-export.py, amw-preview-server.py, amw-ascii-parse.py, amw-dev-browser-wrapper.sh, amw-designlang-wrapper.sh. DONE.
- **Group C (C1/C2/C3/C3b/C3c)** — amw-design-principles English rewrite: SKILL.md, ai-slop-avoid, color-system, typography-system, spacing-rhythm, design-heuristics, question-templates, and all 9 starter-components (translated in-place from bilingual source). DONE.
- **Group D (D1/D2/D3/D4/D5/D6)** — 15 adapted executor skills in plugin house style (narrow triggers, orchestrator header, dependency schema, cross-references): amw-dev-browser, amw-design-extract, amw-ui-ux-reasoning, amw-ux-designer, amw-ux-evaluator, amw-ux-flows, amw-diagram-svg, amw-diagram-editorial, amw-diagram-architecture, amw-svg-creator (gated), amw-infographics, amw-pretext-art, amw-hyperframes-bridge, amw-shadcn-ui, amw-tailwind-4, amw-seo. DONE.
- **Group E (E1)** — 3 NEW ASCII skills: amw-ascii-sketch (plan-phase loop), amw-ascii-to-svg, amw-ascii-to-html. DONE.
- **Group F** — Structural verification (CJK residue, frontmatter validity, banned-ref scan, model-pin scan, file counts). DONE.

**Inventory addendum (react-components integration, 2026-05-24):** +5 React-component reference skills (`amw-react-colorful`, `amw-progressive-blur`, `amw-hypercomp`, `amw-vecui`, `amw-react-promptify`, all MIT, sourced from `SKILLS-TO-INTEGRATE/react-components/`) and +1 bin script (`amw-page-to-ascii-layout.py`). `amw-webpage-to-diagram` gained a second SPATIAL mode (rendered-DOM geometry → ASCII wireframe). `framer-motion-theatre` was evaluated and SKIPPED (proprietary Theatre.js/Framer-Motion deps + no-Framer-Motion rule); `figma-copy-as-markdown` was NOT ported (unlicensed) — its capability was reimplemented clean-room as the SPATIAL mode. Current totals (re-counted 2026-08-18): 68 skill dirs, 52 bin scripts, 29 slash commands, 24 agents (1 main + 23 sub).

**Final inventory (after diagrams-skills synthesis round + cross-format build + pretext unification, 2026-04-24):** 40 SKILL.md files (amw-pretext-art now redirects to the new unified `amw-pretext/` skill; +1 new `amw-pretext/` with 78 `references/TECH-NN-*.md` files across 11 categories: api, measure, layout, typography, art, motion, tables, 3d, integrate, workflow, consult), 201 shadcn MDX docs preserved, 24 infographic templates, 15 infographic examples, 8 infographic resources, 9 translated starter-components, 7 CHI'24 ASCII-archetype reference files, 20 slash commands, 33 bin scripts, 1 hook, 1 plugin.json, 1 external vendored backend (amw-mermaid-render). Zero CJK in text files. No outdated model pins. All sub-skills reference the orchestrator explicitly.

**Pretext unification (2026-04-24):** The 21 zipped pretext variants + 10 loose `SKILL-NN.md` in `SKILLS-TO-INTEGRATE/web-design/pretext-skills/` were consolidated into ONE plugin skill: `skills/amw-pretext/`. Each distinct technique (13 API functions, 5 measurement prerequisites, 6 layout / obstacle patterns, 9 typography techniques, 14 art effects, 9 motion demo families, 3 tables variants, 2 3D techniques, 9 integration patterns, 5 workflow assemblies, 3 consult routings) lives in its own `references/TECH-NN-<slug>.md` file. Orchestrator routes the narrow trigger set ("pretext", "text-on-path", "shrink-wrap text", "virtualized list", "balanced headline", "kinetic typography", etc.) to `skills/amw-pretext/SKILL.md`. The existing `skills/amw-pretext-art/` was redirected (not deleted — repo is not git-tracked). Full backup at `docs_dev/backups/20260424_035817+0200-pretext-unify/`.

**Diagrams + ASCII toolchain** (integrated from `SKILLS-TO-INTEGRATE/diagrams-skills/`):

- `bin/amw-ascii-render.py` — perfect-ascii's pure-Python renderer (JSON → ASCII). 4 modes (diagram / table / layers / sequence), 78-col max. Alignment guaranteed by construction.
- `bin/amw-validate-ascii.py` — Python ASCII validator (ASCII → PASS/FAIL with `FIX:` hints). Catches width mismatches, nested-box corner drift, vertical `│` misalignment, wide-char leak (emoji/CJK), forbidden chars (`▼▲⟶⇒`).
- `bin/amw-mermaid-render.sh` + `external/mermaid-render/` — Mermaid text → SVG or themed ASCII, vendored beautiful-mermaid backend.
- `skills/amw-ascii-creator/` — SINGLE-artifact authoring (ASCII twin of svg-creator) with 2 modes: Mode A structured via ascii-render.py, Mode B freeform via validator loop.
- `skills/amw-ascii-validator/` — documents the toolchain + the MANDATORY validation gate every ASCII emitter must pass before delivery.
- `skills/amw-ascii-diagrams-reference/` — CHI'24-based archetype library (flowcharts, state-machines, trees, data-structures, network-topology, sequences-tables, graphs-annotations).
- `skills/amw-box-diagram/` — Clean Unicode rounded-corner box diagrams (`╭╮╰╯│─`) for pipeline/workflow charts.
- `skills/amw-mermaid-render/` — Mermaid SVG+ASCII renderer with 15+ themes.
- `skills/amw-excalidraw-illustrations/` — Gemini-API hand-drawn concept illustrations (GATED — explicit cost, `$GEMINI_API_KEY` required).
- `skills/amw-text-visual-{workflows,arch,state,cheatsheets,retro}/` — 5 paste-into-PR ASCII visualization skills.

All skills reference `amw-design-principles/SKILL.md` as orchestrator and require `bin/amw-validate-ascii.py` pass before ASCII emission.

**Cross-format diagram toolchain (2026-04-22, Phases 0–4 of the 12-commands build):**

The plugin now ships a full cross-format diagram authoring, conversion, comparison, and webpage round-trip capability. Key architectural elements:

- `skills/amw-diagram-formats/` — shared reference library: format specs (ASCII, HTML, SVG, Mermaid), the IR schema, the N×N conversion matrix, format-detection contract, validate-dispatcher, modify-flow, diff-algorithm. Referenced by all 7 new executor skills. Never emits diagrams itself.
- **IR (`diagram-ir/1.0`)** — the pivot format for every cross-format conversion. Every parser emits IR; every emitter consumes IR. This decouples N parsers from N emitters without N² special cases.
- New bin scripts (11 total): `amw-diagram-ir.py` (IR parse/validate/emit/diff), `amw-diagram-detect-format.sh` (sniff ASCII/HTML/SVG/Mermaid/PNG), `amw-parse-html-diagram.py`, `amw-parse-svg-diagram.py`, `amw-parse-mermaid-diagram.py` (format parsers → IR), `amw-validate-html-diagram.sh`, `amw-validate-svg-diagram.sh`, `amw-mermaid-lint.sh`, `amw-validate-diagram.sh` (unified dispatcher), `amw-dom-to-ir.py` (webpage DOM → IR), `amw-html-diff.py` (HTML structural diff).
- PNG is **output-only** across the entire plugin — no parser exists for PNG input. Any skill that would need to read a PNG refuses the request and explains why.
- New 12 slash commands (Phases 2–4): `amw-create-or-modify-ascii-diagram`, `amw-create-or-modify-html-diagram`, `amw-create-or-modify-svg-diagram`, `amw-create-or-modify-mermaid-diagram`, `amw-create-excalidraw-like-diagram-png`, `amw-convert-any-diagram-format`, `amw-validate-any-diagram-format`, `amw-compare-diagrams`, `amw-create-diagram-from-webpage`, `amw-create-webpage-from-diagram`, `amw-modify-webpage-from-diagram`, `amw-modify-diagram-of-webpage`.

**Not yet done:**
1. **Runtime acceptance tests** — behavioral scenarios `/amw-extract-style https://stripe.com`, `/amw-sketch "dashboard"`, `/amw-ascii-to-html`. Requires the plugin to be installed and dependencies via `/amw-init`. Out of build scope — user runs these.
2. **`external/hyperframes/` on-demand external dependency** — NO longer a git submodule (the submodule was dropped 2026-06-21, commit 0a207db). `external/hyperframes/` is now a gitignored path that hyperframes-bridge clones on demand from `https://github.com/heygen-com/hyperframes` (canonical fork) at v0.4.30 (244MB) and shells out to via `npx hyperframes`; nothing under `external/hyperframes/` is committed or shipped. Bridge skill + agent are aligned to v0.4.30. The bridge previously documented an invalid `bun run render --input <html>` invocation — that was a pre-existing bug (the script never existed; `--input` was never a real flag). Render path is now `cd <project_dir> && npx hyperframes render --output <mp4>` with two contracts (default `html_scene_path` → bridge scaffolds a temp project; advanced `project_dir` → bridge uses directly). Pre-render gate sequence is `lint → validate → inspect → render` (added `inspect` — new in v0.4.30 — for visual layout audit). New attribute `data-variable-values` documented for per-instance variable injection into sub-compositions.
3. **Publishing** — eventual push to `Emasoft/ai-maestro-plugins` after runtime acceptance.

## Claude Code compatibility (reviewed against v2.1.287, 2026-10-02)

The plugin's shipped content was assessed against the Claude Code changelog through **v2.1.287** — delta audits over 2.1.249–2.1.284 (2026-09-29, no changes required) and 2.1.285–2.1.287 (2026-10-02, 0 AFFECTS, 6 WATCH). **Verdict: compatible — two shipped-content changes were warranted and applied** (the spawn-tool row, 92 sites across 21 files; and the harness-partial guard in `sub-agent-return-contract.md`). Every exposure claim here was re-measured against the repo this pass, not recalled:

- **Zero `context:` frontmatter keys** anywhere in `agents/`, `skills/`, or `commands/` — 2.1.218's `context: fork` → run-in-background default cannot reach this plugin. (Probe the key anchored at column 0, `grep -rn '^context:'`; an unanchored search matches every CSS `background:` declaration in the infographic palettes.)
- **Zero agent names containing `:`** — 2.1.222 now rejects those at load; nothing here is affected.
- **Zero references to the todo/task tools** (`TodoWrite`, `TaskCreate`, `TaskUpdate`, `TaskList`, `TaskGet`) — 2.1.233 removed them on Opus 4.8, Sonnet 5, Fable 5, Mythos 5 and newer, so an agent that instructed one would silently fail on this plugin's own default models. Nothing here calls them.
- **Zero UTF-8 BOMs** across all **916** shipped `.md` files in `agents/`, `skills/`, and `commands/`, **and none on `.claude-plugin/plugin.json`** (first three bytes `7b 0a 20`). A BOM made an `.md` silently ignored until 2.1.239 fixed it, and made plugin *installation* fail until 2.1.246 — a stray one would have voided a whole skill, or the whole install, without an error. Probe: enumerate with `find` first (a glob that matches nothing looks identical to a clean result), then `head -c3 <file> | od -An -tx1` looking for `ef bb bf`.
- **Zero skill `name:` values containing a colon** — 2.1.246 fixed a plugin skill whose frontmatter `name` already carries the `<plugin>:` prefix rendering doubled in the slash menu (`/plugin:plugin:skill`). None of the shipped skills prefix their own name, so the menu entries are correct.
- **Plugin name is plain ASCII** (`ai-maestro-webdesign`, v0.1.17) — 2.1.246 rejects marketplace names containing control or invisible characters.
- The single shipped hook (`hooks/hooks.json`, one `UserPromptSubmit` nudge) declares **no `if:` conditions** — 2.1.214's hook-matcher glob narrowing does not apply.
- The plugin ships **no permission allow/deny list** — the 2.1.210 / 2.1.214 permission-rule changes are the user's `settings.json` concern.
- No reference to the removed `CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE` env var, no use of the renamed `/simplify` or `/review` commands (both are now `/code-review`, 2.1.222), no `ultraplan` reference (removed 2.1.222), and `plugin.json` carries no stray `defaultEnabled`. The 22 `/review` matches in the tree are all the substring inside `references/review-rubric.md` paths, not the command.
- `claude plugin validate .` **passes** (2.1.233 taught it to parse bare `.claude/skills` frontmatter). Its three warnings are known and deliberate: the `marketplace` and `cpv` keys in `plugin.json` are CPV-pipeline metadata that Claude Code ignores at load, and the root `CLAUDE.md` is maintainer guidance, not shipped context.

| CC feature (version) | Decision | Why |
|---|---|---|
| **Spawn tool is `Agent`; the specs said `Task`** | **adopted — content changed** | The subagent-spawn tool exposed to a session is `Agent`, and no `Task` tool is exposed alongside it (the surviving `TaskOutput` / `TaskStop` are unrelated); 2.1.235's fix is written against "the **Agent** tool". Every agent spec here instructed a tool that is not exposed. **Note the exact claim: this is not a documented rename.** No changelog entry records `Task` → `Agent`, so the defensible statement is that `Agent` is the tool and these specs named something else — not that the tool was renamed under us. (The `ef84dd5` commit *subject* does say "rename"; that overstatement is corrected in `e0cc91b`, not rewritten out of history. Trust this row over that subject line.) Rewritten across **21 files, 92 sites, a strict 1:1 line swap** (`git diff --numstat` shows added == deleted for every file, and every introduced call site is the single spelling `Agent(subagent_type`): 46 call sites `Task(subagent_type=…)` → `Agent(subagent_type=…)`, plus 46 prose nouns ("one Task per icon", "a general-purpose Task") → `Agent`, with `a`→`an` fixed where the article broke. Deliberately **not** rewritten: build-plan ids (`Task 0c`, `Task 1a`), headings (`Task-specific additions`), UX-research prose (`Task success rate`), and diagram labels (`Task DAGs`) — those never meant the tool. |
| Subagent forking + background-by-default spawns (2.1.232) | **not adopted (fork); no change needed (background)** | `subagent_type: "fork"` inherits the parent's *full* conversation. This plugin's whole delegation design is the opposite — a one-way tree with isolated sub-agent contexts, which is what keeps a 24-agent roster affordable. No `amw-*` agent should fork. The background default is a *main-session* behaviour and changes nothing in the docs: `agent-interaction-patterns.md` step 3 says "parse the YAML header", not *when* to parse it, so it reads correctly whether the header arrives on a synchronous return or in a later task notification. |
| Opus 5 default + family-alias resolution (2.1.219, alias step-down fixed 2.1.222) | **adopted — content changed** | `sonnet` / `opus` are family aliases resolving to the *current* tier: today `opus` → Opus 5, `sonnet` → Sonnet 5. **No agent file pins a model any more.** The 23 `amw-*` sub-agents dropped `model: sonnet` per role-plugins spec **RP-VAL-06**; the main-agent then dropped `model: opus` too, and the advisory `model` key came out of `ai-maestro-webdesign.agent.toml` with it (only `name` / `compatible-titles` / `compatible-clients` are hard per **RP-TOML-MANDATORY**). Rationale in hard invariant 5 above — a pin overrides the operator's own model choice, and the bare `opus` token is movable. |
| Subagent nesting + concurrency (2.1.217 disabled nesting by default, capped concurrency at 20; 2.1.219 restored a depth-3 default; 2.1.224 removed the 200-per-session spawn cap) | no change needed | The plugin's delegation rule is **one-way, not single-level**. A sub-agent must never call a peer `amw-*` agent (loop prevention, context isolation) but **may** fan out to `general-purpose` workers for bounded sub-work — see `skills/amw-design-principles/references/skill-invocation-protocol.md`. That is main-agent → sub-agent → worker, which the depth-3 default covers with room to spare. One caveat worth knowing rather than encoding: 2.1.235 made an *omitted* `subagent_type` a hard error listing the available agents, and `general-purpose` is not guaranteed present in every host session — every fan-out site here names it explicitly, so the failure is loud rather than silent. |
| `@`-mention another session / `SendMessage` / `ListAgents` cross-session messaging (2.1.232, 2.1.238–2.1.240) | not adopted | Peer-to-peer messaging is exactly what hard invariant 2 forbids: sub-agents return to main-agent and never address each other. Adopting it would give the roster a back channel that bypasses the one-way tree and the veto hierarchy. |
| Marketplace `headersHelper` (2.1.238), `metadata.pluginRoot` (2.1.239), `archive` source with SHA-256 pinning (2.1.224) | not adopted | All three are properties of the *marketplace* repo (`Emasoft/ai-maestro-plugins`), not of a plugin's own tree. Distribution stays a git source; an archive source would be a second, divergent install path. |
| `ANTHROPIC_DEFAULT_MODEL` (2.1.236), `keybindingFlavor` (2.1.238), `spellcheck` (2.1.235), the "Concise" output style (2.1.237), GitLab MR badge (2.1.234) | not applicable | User-level `settings.json` / `/config` surfaces. A plugin that shipped opinions about them would be overriding operator choice — the same objection as a `model:` pin. |
| **Harness-marked partial subagent results (2.1.247)** | **adopted — content changed** | 2.1.247 made a subagent that hits its `maxTurns` limit "return its output marked as partial … instead of appearing finished". That is a *fourth* case this plugin's return contract did not model: its parse pseudo-code (`sub-agent-return-contract.md` §*How main-agent consumes the contract*) has three `if` branches keyed to its own `status` enum (`ok`/`partial`/`failed`) and **no `else`, and no guard between `parse_yaml_frontmatter(result)` and the checks** — so a truncated header falls through all three untreated and reads as success. Note the distinction that makes this subtle: the contract's own `status: partial` is a sub-agent's *deliberate self-report*, whereas a `maxTurns` stop is harness metadata on the tool result. The changelog says only that such a result is *marked* partial, not that its text is cut mid-header — so the guard is deliberately a disjunction (parse failed **or** flagged partial) and holds under either reading. Fixed by one paragraph after the pseudo-code requiring main-agent to treat a failed parse or a harness-partial result as `status: failed`. The companion 2.1.247 fix (sub-agents dying on a first-call model 404 now fall back down the session's model chain) needs no change and is a direct benefit of shipping **no** `model:` pins. |
| `experimental.cacheTtl` agent frontmatter (2.1.248), `promptCacheTtl` / `subagentPromptCacheTtl` settings (2.1.243) | not adopted | **No measurement exists either way, and the knob is not this plugin's to pre-decide.** Nobody has measured this roster's cache hit rate, so the honest position is an absent measurement, not a demonstrated absence of benefit. Note the precedence before reasoning about it: the key applies only "when no subagent TTL setting is configured", so it cannot override a configured preference — it fills a vacuum. That makes it a *weaker* objection than the one keeping `model:` pins out, not the same one (a `model:` pin overrides the caller; this defers to it). Adopt only on a measurement showing a real hit rate — and note the frequency that would drive one cuts *against* the original "one-shot" intuition: on a Phase A re-iteration the main-agent cancels in-flight Phase B work, re-emits a frozen spec, and **re-fans-out Phase B** (`ai-maestro-webdesign-main-agent.md` §15 *Orchestration Doctrine*, "when the user re-iterates Phase A"; ~:637 at time of writing), so the same sub-agents are re-spawned on an ordinary user revision, not merely on the `retry_with` error path. The two settings are user-scope by definition. |
| `--restricted` / `CLAUDE_CODE_RESTRICTED=1` (2.1.248) | **not supported — documented limitation** | `--restricted` removes the tools that run commands or code, plus `WebFetch`. This plugin is a Bash-orchestrated toolchain: **52** executable scripts in `bin/`, invoked by skills via Bash, plus the external `dev-browser` CLI. Under `--restricted` every execution class breaks — ASCII validation/render, the whole diagram IR parse/convert/compare chain, HTML/SVG/PDF export, `amw-dev-browser`, designlang extraction, Mermaid render, MJML email, the hyperframes video bridge — and `amw-diagram-editorial`'s URL onboarding needs `WebFetch` back via `--tools`. What survives is the reference-lookup half (`amw-shadcn-ui`, `amw-tailwind-4`, `amw-pretext`, `amw-ascii-diagrams-reference`, `amw-design-md-spec`). Authoring by hand still works but loses the validator gates several skills declare non-optional, so restricted mode is not a degraded plugin — it is a different, unguarded one. |
| Plugin dependency with a `marketplace` field (2.1.243 fix) | no change needed | `plugin.json` declares `dev-browser` from `dev-browser-marketplace`, which is exactly the shape the fix repaired. The bug was in Claude Code's resolver, not in the declaration: on clients **older than 2.1.243**, loading this plugin and `dev-browser` together via `--plugin-dir` left the dependency unresolved. Nothing to rewrite. |
| Hook stdout strictness (2.1.247 invalid-JSON stdout is now a hook error; 2.1.248 invalid `PermissionRequest`/`PreToolUse` answers no longer hang background sessions) | inert | The one shipped hook is a `UserPromptSubmit` `printf` emitting prose that starts `[ai-maestro-webdesign] …` — never a `{`, so it cannot be mistaken for malformed JSON — and it is neither a `PermissionRequest` nor a `PreToolUse` hook, so it never answers anything and never blocks. |
| `SendFeedback` tool (2.1.247), bundled `workflow-authoring` skill + slimmed Workflow description (2.1.248), `/claude-api cost-optimize` (2.1.247) | not applicable | Session-level tooling, not plugin surface. Worth knowing as a maintainer: 2.1.248 cut the Workflow tool's description from ~5.7k to ~1k tokens, so a session using this plugin alongside workflows now carries less base context. |
| `disallowed-tools` skill/command frontmatter (2.1.152) | not adopted | Verified: all four read-only/VETO candidates (`amw-accessibility-auditor-agent`, `amw-legal-expert-agent`, `amw-design-md-auditor-agent`, `amw-slop-verifier-agent`) write their findings to `reports/webdesigner/`, so denying Write would break them. The two gated skills (`amw-svg-creator`, `amw-excalidraw-illustrations`) are gated by **scope / API cost**, not tool access — restricting tools enforces neither gate. |
| `defaultEnabled: false` in plugin.json (2.1.154) | not adopted | webdesign is a deliberately-installed full design system; it should be enabled on install, not opt-in. |
| `Tool(param:value)` permission rules, e.g. `Agent(model:opus)` (2.1.178) | not adopted | the plugin ships no permission allow/deny list. |
| `SessionStart reloadSkills` / `sessionTitle`, `MessageDisplay` hook (2.1.152) | not adopted | the plugin ships one `UserPromptSubmit` nudge; none of these new hook surfaces are needed. |

**Maintenance tool, not a shipped feature:** `/claude-api prompt-audit` (2.1.221) audits prompt text for patterns written for older models. Run it **read-only** against `skills/`, `agents/`, and `commands/`, landing findings in gitignored `reports_dev/` — never apply its diff wholesale, since much of this plugin's imperative language is load-bearing (validator gates, satisfaction gates, veto rules).

Re-run this assessment when bumping the plugin's minimum CC version, and update the reviewed-against version above.

## Session gotchas for future Claude instances

- `SKILLS-TO-INTEGRATE/` is **read-only** by user directive — extract and adapt, do not modify sources.
- Deletion of anything in this repo requires the file to be git-tracked and committed **in the current session**. This repo **is** a git repo (it was not when this note was first written — corrected 2026-08-28), so the check is `git status` / `git log`, not an assumption. Before any delete or significant rewrite of an existing file, confirm it is committed; otherwise back it up into `docs_dev/` first.
- Inventory reports are authoritative for what each source skill does and depends on:
  - `docs_dev/2026-04-20-inventory-diagrams-skills.md`
  - `docs_dev/2026-04-20-inventory-image-generation.md`
  - `docs_dev/2026-04-20-inventory-web-design.md`
- When in doubt about a source skill's capability, read its inventory entry first — do not re-explore the source.
- The janitor SessionStart hook auto-appends a `JANITOR-WIKIMEM-INDEX` block to the working-tree end of THIS file: uncommitted hook-generated content in a tracked file. NEVER stage the block — default is stage-by-hunk; only when whole-file staging is unavoidable (merge/rebase resolution) remove the block lines first and expect that removal to ride the commit. The hook re-adds it on every session start (removal from HEAD was commit 4ca288f; root fix upstream: ai-maestro-janitor#328). REMOVE THIS LINE when #328 ships and the hook stops touching this file.

<+-+-JANITOR-WIKIMEM-INDEX-START-(do-not-modify)-+-+> v1 digest=d173d01223d8 generated=2026-10-30T04:20:37+0100
## Wikimem index (PROJECT scope) — recall by symptom, read on demand

Deep knowledge lives in these pages, not in this file. Search: `memgrep recall "<symptom>" .claude/project/memory`.

**architecture-hub** — webdesign plugin architecture overview
- [architecture-hub](.claude/project/memory/architecture-hub.md) — webdesign plugin architecture overview
  - [cpv-gate-blocked-by-hyperframes-submodule](.claude/project/memory/cpv-gate-blocked-by-hyperframes-submodule.md) — CPV full plugin validation says INVALID
  - [cpv-publish-pipeline-canon](.claude/project/memory/cpv-publish-pipeline-canon.md) — how does webdesign publish

**Other topics**
- [baseline-ruleset-definition-unresolved](.claude/project/memory/baseline-ruleset-definition-unresolved.md) — should I add required_linear_history to baseline-history-protect
- [skill-trigger-collision-ratchet](.claude/project/memory/skill-trigger-collision-ratchet.md) — why is HIGH_BASELINE 1 in test_skill_trigger_collisions
- [upstream-spec-drift-check](.claude/project/memory/upstream-spec-drift-check.md) — has the ai-maestro role-plugins spec changed since we conformed
<+-+-JANITOR-WIKIMEM-INDEX-END-(do-not-modify)-+-+>
