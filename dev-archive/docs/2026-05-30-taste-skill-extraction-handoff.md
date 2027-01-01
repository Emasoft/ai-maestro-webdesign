# Handoff — taste-skill extraction & reimplementation (2026-05-30)

Repo: ai-maestro-webdesign. Branch main. Nothing pushed. Working tree clean
after R1 commit `40a2622`.

## Context
User asked to evaluate https://github.com/Leonxlnx/taste-skill (MIT,
"Anti-Slop Frontend Framework"), then: "do as you say, but dig more, extract
any useful thing no matter how small, and reimplement it our way."

Verdict given: genuinely good, same mission as amw-design-principles +
ai-slop-avoid; harvest ideas, don't copy (87KB monolith, hype personas, and a
dubious research/laziness folder are NOT worth importing; we're ahead on
architecture, validators, 84-style catalogue, ASCII-first plan phase).

Cached taste-skill files for reading (re-fetch via
`gh api repos/Leonxlnx/taste-skill/contents/<path> -H "Accept: application/vnd.github.raw"`):
- /tmp/ts-flagship.md (87KB flagship design-taste-frontend SKILL.md, 1206 lines)
- /tmp/ts-output.md (full-output-enforcement, 49 lines)
- /tmp/ts-stitch-design.md (stitch DESIGN.md, 121 lines)
- /tmp/ts-minimalist.md, /tmp/ts-redesign.md

## DONE
- **R1 (commit 40a2622):** Added Section X "Production-test tells" to
  `skills/amw-design-principles/ai-slop-avoid.md` (~30 tells from taste-skill
  §9.F/§9.G, our ❌→✅→📝 idiom, scoped to GENERATED output not our docs, MIT-
  attributed). TOC updated.
- **R2 (commit 8fdc3cc):** Phase A.0 "Design Read" one-liner + signal→dial
  inference. 4 files: `references/two-mode-workflow.md` (authoritative Phase
  A.0 subsection), `agents/ai-maestro-webdesign-main-agent.md` (new A.1.5 step
  between resource-discovery and low-fi), `question-templates.md` ("Design Read
  — declare before iterating" section + TOC), `references/TECH-dial-configuration.md`
  (new "Design-read signal → dial inference" section in OUR 6-dial scale +
  redesign-preserve/overhaul DELTA rows we lacked + three-lens precedence rule).
  §1.B use-case presets were NOT duplicated — our 11 archetype bundles × 6 dials
  already exceed their 9 × 3. Verified: YAML valid, no broken cross-refs, no
  duplicate headings/TOC, no test deps. Tree clean.
- **R3 (commit 2c81ae2):** Anti-truncation / full-output enforcement. New
  `references/TECH-full-output-enforcement.md` (baseline; two-faces split
  adapted to our architecture — on-disk artifact = complete-file-or-status=partial,
  inline = PAUSED protocol; banned elision-pattern table; the content-placeholder-
  vs-code-elision distinction resolving the apparent contradiction with our
  no-fabrication rules; scope-count lock; pre-return check). Wired as rule 8
  (artifact-completeness gate, companion to each fail-fast rule) into
  `amw-wireframe-builder-agent` + `amw-infographic-builder-agent`. Verified: YAML
  valid, TOC anchors match, no dup rule numbers, no broken cross-refs.
- **R4 (commit bc69b46):** Pattern vocabulary. New
  `references/TECH-pattern-vocabulary.md` — ~50 named patterns in 8 families
  (hero/nav/layout/cards/scroll/galleries/typography/micro-interactions), each
  with a one-line meaning + an amw-status column ("→ hub file" / "vocab-only" /
  "scroll-care" / "⚠ restraint" for the slop-adjacent ones cross-linked to
  ai-slop-avoid). Animation-stack OVERRIDE: taste-skill recommends
  Motion/GSAP/Three.js; we explicitly replace that with animations.html →
  native scroll-driven CSS → Popmotion-physics-only (NO Framer Motion/GSAP/
  Three.js). Wired a discoverability bullet into TECH-microinteractions-catalog.md.
  Verified: YAML valid, 12 link targets exist, 12 TOC anchors match, clean.
- **R5 (commit ce0a12a):** stitch-DESIGN.md cross-pollination (the "quick look"
  item). After comparing /tmp/ts-stitch-design.md against our coverage, 3 small
  genuine gaps extracted: (A) Inline Image Typography → TECH-signature-move.md §6
  (once/hero-only/no-overlap/mobile-stack constraints baked in); (B) 100dvh-not-
  100vh rule + (C) CSS-Grid-over-flexbox-%-math → new "Layout & viewport
  correctness" section in TECH-css-modern-syntax.md. Deliberately REJECTED
  stitch's distinctive-serif allowlist (Fraunces/Instrument Serif) — our
  typography-system treats Fraunces as an AI "editorial" cliché, the opposite
  stance; importing it would contradict us. Verified clean.
- **R6 (commit bf94cc2):** FULL-repo sweep + the last two genuine gaps. New
  `references/TECH-layout-discipline.md` — §4.7 layout hard-rules + §14 pre-flight
  mechanical counts (hero-fit / hero-stack ≤4 / nav single-line ≤80px / bento
  exact-cell-count / eyebrow ≤ceil(sections/3) / zig-zag ≤2 / ≥4 layout-families
  per 8 sections / logo-wall-under-hero + Simple Icons + logo-only), reimplemented
  stack-neutral. Wired into TECH-landing-anatomy.md (what-vs-how-not-to-break-it
  sibling) + amw-wireframe-builder-agent (runs counts at HTML-emit). Plus a
  public-sector subsection (govuk-frontend, uswds) in TECH-enterprise-system-overrides.md
  closing the loop on R2's trust-first design-read signal. Verified clean.

## REMAINING
None — the taste-skill repo is FULLY MINED (R1-R6 complete). Full sweep
confirmed: flagship §0/§1/§9/§10 → R1-R4; stitch → R5; §4.7/§14 layout +
§2 public-sector → R6. Everything else is either (a) already-covered
duplicate (§3/§4.1-4.6/§6/§8 motion/color/type/dark-mode/a11y — all verified
present in our 70+ refs), (b) deliberately REJECTED (§5 GSAP/Motion canonical
skeletons — we keep those vocab-only/our-stack per R4; the research/ folder),
or (c) deferred to batch9's amw-design-system-presets catalogue (the
minimalist-ui style preset belongs there, not bolted on ad-hoc). The
redesign-existing-projects file's novel items (tabular-nums, text-wrap:balance,
tinted shadows) were all verified already covered.

The stitch amw-stitch-mcp-integration ↔ amw-design-md MCP wiring is a separate,
larger effort tracked under the batch9 plan (Wave 2 "Stitch MCP
first-integration"), NOT part of this extraction.

## Prior audit context (separate, already reported)
Whole-plugin audit completed earlier this session: 7 commits
(c1dfff4 descriptions, 917c9a0 ruff+links, 1d449c8 path scrub, 5c18258 doc
runtime/invocation fixes, ecf9bf3 cross-ref validator fix, c3deeb9 206 ref
fixes, 9093d73 7 frontmatter fixes, 7476ba6 code audit). CPV false positives
filed upstream as Emasoft/claude-plugins-validation#59. 5 genuinely-dangling
cross-refs remain (offered to fix; user hasn't said). Suite 226 passed.
