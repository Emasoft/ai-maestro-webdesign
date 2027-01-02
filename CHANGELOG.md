# Changelog

All notable changes to this project will be documented in this file.

## [0.1.18] — 2027-01-02

### Bug Fixes

- **agents:** Rename the spawn tool Task -> Agent across all shipped specs (ef84dd5)
- **skills:** Harden the ASCII satisfaction gate against urgency framing (f611e74)
- **bin:** Restore executable bit on amw-design-md-contrast.py (1321688)
- **cpv:** Clear the remaining validator, type and spelling findings ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (6d7ac38)
- **cpv:** Clear the last validator and spelling findings ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (83c88ce)
- **security:** Refuse file URLs and SVG entities, and clear the release preflight ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (538675d)
- **security:** Refuse non-http URLs before dev-browser opens them ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (0cc74de)
- **security:** Quote addresses in generated browser scripts ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (e8dabac)
- **security:** Keep the protections in a form the validator accepts ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (d97f020)
- **security:** See through quoted identifiers in the SVG document type ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (323444b)
- **security:** Quote addresses, refuse local URLs, clear the release preflight ([#9](https://github.com/Emasoft/ai-maestro-webdesign/issues/9)) (7a7557b)

### Documentation

- Hold TRDD-EY2UT2IN — GHCFG-001 NO_PR_REVIEW is a janitor#283 detector false positive (1dc44e8)
- Archive 3 terminal TRDDs (18787976, MHJL3HY2, K3N7QW82) (f26df24)
- Stop claiming Task -> Agent was a documented rename (e0cc91b)
- Drop the last "rename" framing from the compat verdict line (41691a0)
- Archive TRDD-EY2UT2IN -> superseded (janitor#283 fix landed) (13f86a7)
- Hold TRDD-C3KG2HSF blocked on janitor v3.3.27 release (0a3a0bc)
- **memory:** Record that this project is NOT an ai-maestro agent until imported (cc923b0)
- **memory:** Drop duplicate ai-maestro-agent note, USER scope already owns it (2cd96a3)
- Move the proxy-read gotcha into TRDD-C3KG2HSF STATE block (092adb4)
- Correct a false claim in TRDD-C3KG2HSF and finish de-stranding it (2f537f7)
- **memory:** Normalize publish-globally on the 5 PROJECT-scope pages (f091ff5)
- Align compatibility review to Claude Code 2.1.248 (a9d41b6)
- Correct the bin/ script count 53 -> 52 in the --restricted row (eec4641)
- Close TRDD-C3KG2HSF as refused — upstream fix shipped in janitor v3.4.1 (52335e7)
- Add TRDD-AHUYDTIB — publish stage 4 is contention-sensitive, do not raise its budget (d8661d5)
- **TRDD-AHUYDTIB:** Strip the unmeasured baseline from NEXT ACTION (f1cb8f8)
- **TRDD-AHUYDTIB:** Run the prescribed command; it corrects the card twice (aa2c602)
- **TRDD-AHUYDTIB:** Withdraw a units error — user/real is not a contention fraction (f22a789)
- **TRDD-AHUYDTIB:** Cite the load average that actually spans the run (9853e7f)
- Add TRDD-2THWZNK5 - janitor proposal GHCFG-001 (GitHub config off-baseline) (7019824)
- **trdd:** Refuse MLD76UUN and 2THWZNK5 — GHCFG-001 NO_PR_REVIEW false positive (EY2UT2IN precedent) (8b91b00)
- Bump compatibility reviewed-against stamp to v2.1.287 (2026-10-02 delta audit) (dd84fd2)
- Remove janitor-generated wikimem index block from CLAUDE.md; correct dd84fd2 record (4ca288f)
- Never-stage guard for the janitor wikimem block on CLAUDE.md (4dbcbb4)
- Harden never-stage guard wording per adversarial review of 4dbcbb4 (7ae7bd4)
- Close TRDD-AHUYDTIB — decision was final, acceptance checklist added (4b44603)
- Track TRDD-P18FLYME (withdrawn janitor GHCFG-001 proposal, kept as record) (231683a)
- Drop trailing blank line in CLAUDE.md (4811cb5)
- **toc:** Attach embedded contents lines to their list items ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (6ee7632)
- Track the picked development files and final reports (a327046)
- Bring main up to date with all work since v0.1.17 ([#8](https://github.com/Emasoft/ai-maestro-webdesign/issues/8)) (76be9d5)

### Miscellaneous Tasks

- Track the two .trashcan markers the design mandates (5d23d43)
- **gitignore:** Ignore credential files (janitor TRDD-V4DQJ1NV) (fcb2fe9)
- Automatic turn-end checkpoint (1 file) (489cb41)
- **commitlint:** Allow the memory type (0012847)
- Add a test word to the dictionary (5bcecf1)
- Merge main into fix/release-preflight (f393796)
- Run the cross-reference check on every pull request ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (262be11)

### Refactor

- **bin:** Extract shared WCAG/design-md helpers into amw_design_md_common.py (jscpd stage-8 dedup pass) (d7f1a46)
- **security:** Share the SVG document type check ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (aced9b4)

### Styling

- **bin:** Normalize shell formatting via shfmt -w (22 scripts) (5abe808)

### Testing

- **security:** Quote backslashes and line breaks too ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (fde4a88)

### Build

- **publish:** Migrate the CPV pipeline v2.153.4 -> v5.21.1 (TRDD-AHUYDTIB) (adc3b08)
- **publish:** Migrate the CPV pipeline v5.21.1 -> v5.39.8 ([#7](https://github.com/Emasoft/ai-maestro-webdesign/issues/7)) (4f1c915)

### Memory

- Atomize cpv-gate page into 5 atoms (janitor atomize chore) (efa5d33)
- Promote HOLD lesson to atom, widen recall keywords (baseline-ruleset page) (c232fdc)
- Apply adversarial-review corrections to baseline-ruleset page (c232fdc follow-up) (30e034c)
- Atomize two free-prose PROJECT pages (janitor atomize chore) (a6fb225)
- Repair cpv-publish-pipeline-canon page shape (janitor repair chore) (4b3d9ad)
- Restore canon<->hub link edge lost in repair commit 4b3d9ad (review finding 1) (aaa9065)
- Restore different-axis qualifier on gate link (review finding, stale deferral) (c8894ea)
- Pull_request rule is required on baseline-pr-and-checks since G39.1 ([#6](https://github.com/Emasoft/ai-maestro-webdesign/issues/6)) (6672415)
- The new release route is not proven yet (31f17af)

## [0.1.17] — 2026-08-19

### Bug Fixes

- **bin:** Portable empty-array expansion for /bin/bash 3.2 under set -u (1f9dbbd)

### Documentation

- **memory:** Record the TRDD-0TBHW83S trigger-collision adjudication rationale (600fa8c)
- **panel:** Auth shape + delivered semantics from the hub's authed e2e (59001f0)
- **panel:** Reword the owner-approval note so skillaudit does not misread it (5740f87)

### Features

- **preview:** Wire the AI Maestro dashboard side panel into /amw-preview (d9743cf)
- **tests:** Bash-3.2 compatibility guard on shipped bin/*.sh (7c01e5e)

## [0.1.16] — 2026-08-19

### Bug Fixes

- **triggers:** Adjudicate the 37 frozen HIGH collisions, ratchet 37 -> 1 (TRDD-0TBHW83S) (68fe6a2)

### Documentation

- Add TRDD-0TBHW83S — adjudicate the 37 frozen HIGH trigger collisions (0082a31)
- Archive TRDD-0TBHW83S -> completed (c2d8a8c)

## [0.1.15] — 2026-08-18

### Bug Fixes

- **tests:** Shell sibling-ref check now catches fully-missing amw siblings (TRDD-XDFOJS0O) (a5bf672)

### Documentation

- **readme:** The "no automated test suite" non-goal was false (5b3e888)
- Add 6 Phase-2 remediation TRDDs from the Phase-1 self-audit (0e2d17e)
- Migrate two v1 status TRDDs to v2 column and archive them (TRDD-8ED76GM5) (36ba629)
- Archive TRDD-8ED76GM5 -> completed (acceptance verified: grep -L '^column:' empty, both files in design/archived/) (b7df370)
- Fix CLAUDE.md inventory drift — 24 agents, fresh counts (TRDD-EUEQNC1V) (32bf227)
- Record the baseline-tag-protect ruleset and its approval (TRDD-676DDBYL) (12570ce)
- Defang a scanner false-positive in an archived TRDD changelog line (f5d55f0)

### Features

- **tests:** Wire amw-skill-trigger-collision.py into a pytest ratchet gate (TRDD-NN3X00Q6) (9b9308d)
- **tests:** R22 self-ID byline guard on GitHub-bound templates (TRDD-LR5ERAXT) (0acfa8a)

### Testing

- **governance:** Gate bare at-sign handles, and remove six real accounts (63bf137)

## [0.1.14] — 2026-08-12

### Bug Fixes

- **publish:** Mint the {name}--v{version} dependency tag alongside v{version} ([#3](https://github.com/Emasoft/ai-maestro-webdesign/issues/3)) (92cbbb0)

## [0.1.13] — 2026-08-08

### Bug Fixes

- **skills:** Neutralize GitHub-paging handles in output-bound ASCII templates ([#5](https://github.com/Emasoft/ai-maestro-webdesign/issues/5)) (3b4a59c)
- **publish:** Give the CPV step 600s, matching the gate path it disagreed with (9abf7d4)

### Miscellaneous Tasks

- **changelog:** Commit git-cliff residue from the interrupted publish (d3fd57a)

## [0.1.12] — 2026-08-08

### Documentation

- **memory:** HOLD on the baseline-history-protect rule list — documented definition has no provenance (75db0ce)
- **memory:** Record that gh api contents can serve a stale blob (2cceb37)

## [0.1.11] — 2026-08-08

### Bug Fixes

- **publish:** Refuse --install-branch-rules on a repo carrying the ratified baseline (87ea22d)

## [0.1.10] — 2026-08-08

### Documentation

- **memory:** Record the upstream spec-drift check and the fingerprint gap (a1c50e7)

## [0.1.9] — 2026-08-08

### Bug Fixes

- **agents:** Drop the main-agent model pin; RP-MODEL-01 was reversed in spec 1.0.1 (ccad8cf)

## [0.1.8] — 2026-08-08

### Bug Fixes

- **diagram-architecture:** Replace removed assistant-prefill with structured outputs (96e4cc1)
- **agents:** Drop per-subagent model pins; refresh CC compat to v2.1.224 (e3d1626)

### Documentation

- **trdd:** Mark TRDD-K3N7QW82 published in v0.1.7; record the branch-ruleset choice (f195603)
- **readme:** Add version and license badges so the publish pipeline can auto-update them (be03201)

## [0.1.7] — 2026-07-13

### Documentation

- **memory:** Add publish-pipeline-canon wikimem page + reciprocal link ([#126](https://github.com/Emasoft/ai-maestro-webdesign/issues/126)) (3269491)
- **trdd:** Close TRDD-MHJL3HY2 on the ai-maestro#41 ruling; open TRDD-K3N7QW82 (dc59b72)
- **trdd:** Close TRDD-K3N7QW82 -- governance section landed at f904efc (5cdfcbd)

### Features

- **agent:** Carry the MEMBER governance graph in the main-agent persona (TRDD-K3N7QW82) (f904efc)

## [0.1.6] — 2026-07-12

### Bug Fixes

- **pipeline:** Restore CPV canonical publish pipeline — clear RC-PIPELINE-DRIFT-001 ([#126](https://github.com/Emasoft/ai-maestro-webdesign/issues/126)) (f83f3b1)

## [0.1.5] — 2026-07-10

### Bug Fixes

- **cross-refs:** Resolve bare-basename see-also refs; skip on-demand hyperframes dep (a2dc960)
- **docs:** Point canonical-spec-google-alpha.md at amw-design-md-spec (20381b9)

### Documentation

- Add CODE_OF_CONDUCT, CONTRIBUTING, SECURITY, ACKNOWLEDGMENTS (fb6d408)
- **acknowledgments:** Fix Tailwind sync-script path (2c96a18)
- **trdd:** Add TRDD-MHJL3HY2 — role-plugin conformance ([#124](https://github.com/Emasoft/ai-maestro-webdesign/issues/124)) (6f0486a)
- **contributing:** Document the lint commands CI actually runs (2f9e02f)

### Refactor

- **bin:** Remove dead _is_alias from amw-dtcg-export.py (9afc116)

## [0.1.4] — 2026-07-09

### Bug Fixes

- **ci:** Add ruff + mypy to the dev extra — unblocks the Release Lint step (4720b32)

## [0.1.3] — 2026-07-09

### Bug Fixes

- **ci:** Clear CPV shellcheck MINOR + exempt distillation-provenance cross-refs (6cd3480)

## [0.1.2] — 2026-07-09

### Bug Fixes

- **ci:** Clear CI red — gitleaks false positives + broken cross-ref link (8c6d4f6)

## [0.1.1] — 2026-07-08

### Bug Fixes

- **audit:** Apply P0-4 + P0-5 from consolidated audit fix plan (1154a29)
- **audit:** Apply P0-1 + P0-3 from consolidated audit fix plan (468f344)
- **audit:** Apply P1-2 + P1-3 + P1-4 + P1-5 from consolidated audit fix plan (3dd277f)
- **audit:** Apply P1-1 — Phase A.5 spec freeze (~30K-token saver) (0dba23b)
- **audit:** Apply P2 batch + P3 cosmetic fixes from consolidated audit (5eda15c)
- **cpv:** Clear all CRITICAL findings + 79% MAJOR reduction (ee1437b)
- **cpv:** Plugin-fixer mechanical pass — 80% WARNING reduction (a5f7867)
- **cpv:** Codemod pass — backtick→link + add-TOC + dead-URL hand fixes (1bc6dc4)
- **cpv:** Plugin-fixer 2.50.4 pass — 96% MAJOR + 89% MINOR + 100% NIT cleared (3001fc3)
- **cpv:** Aggressive plugin-fixer pass — 100% MAJOR cleared via progressive disclosure (af83d21)
- **cpv:** Trim TECH-cjk-localization.md frontmatter to surface TOC in first 200 chars (08dc256)
- **cpv:** Tighten 34/37 long-description frontmatters — preserve narrow triggers + 'Trigger with' line (7f8c1f9)
- **cpv:** Trim 3 stubborn long-description frontmatters under 500-char cap (fd7933a)
- **cpv:** Clear all 63 partial-TOC-embedding MINORs + size MAJOR regression (94e4bdb)
- **cpv:** Trim 2 oversized SKILL.md files (pretext-art redirect stub + shadcn-ui) (e2f189b)
- **cpv:** Clear all CPV 2.80.1 CRITICAL/MAJOR/NIT (1/18/20 → 0) + 73% MINOR (c98760b)
- **cpv:** RC-PIPELINE-DRIFT migration + progressive disclosure on 3 oversized SKILL.md (f3287ea)
- **cpv:** Canonical-pipeline migration wins — CRITICAL 13→6, WARNING 44→9 (a1759ab)
- Audit + repair react-components integration (CRITICAL YAML + size/desc/TOC + plugin wiring) (fd33c83)
- Snap all SKILL.md versions to 0.1.0 + reword dangling CI validator-script ref (4912381)
- **cpv:** Clear skill MAJORs (sections + use-when) + suppress skillaudit FPs (277c275)
- Repair bin/ delegation-bug class (amw- prefix) + dead-code cleanup + tests (1f25a85)
- **dev-browser:** Rewrite wrapper onto current QuickJS script API (839acc6)
- **diagram-architecture:** Refresh stale Sonnet-4 dated pin to claude-sonnet-4-6 (33ac100)
- **tests:** Declare pyyaml in dev extra — fixes 17 figma-tokens test failures (897cb45)
- **agents:** Quote slop-verifier description — repairs malformed YAML frontmatter (CPV CRITICAL) (48ac33b)
- **plugin:** Scrub placeholder-username example paths + ruff F541 (1d449c8)
- **plugin:** Ruff test lint + broken TECH-28 links (CPV MAJOR) (917c9a0)
- **docs:** Correct stale runtime claims + wrong bin invocations (audit) (5c18258)
- **bin:** Cross-ref validator resolves against plugin root + skips templates (ecf9bf3)
- **docs:** Repair ~206 broken cross-references across 100+ reference files (c3deeb9)
- **docs:** Quote 7 invalid YAML `also-in` frontmatter values (audit) (9093d73)
- **bin,tests:** Code audit — cross-platform, fail-fast, broken-flag fixes (7476ba6)
- **refs:** Drive all 5 dangling cross-refs to zero (5c1adb4)
- **audit:** Reconcile greenfield exception + precise hyperframes license (ef2d177)
- **readme:** Disclose hyperframes' transitive GSAP dependency (e6035b2)
- **cpv:** Resolve genuine v2.126.1 scan findings across manifest, paths, URLs, docs (492259b)
- **toc:** Complete all ref-TOC embeds + repair design-md split cross-links → CPV-clean (TRDD-18787976 / #116) (ca9b625)
- **toc:** Repair design-md split cross-refs in agents + commands (TRDD-18787976 / #116) (eaba7ea)
- **security:** Eliminate command injection in amw-sound-analyze.mjs ffmpeg call (a5d3e11)
- **deps:** Drop external/hyperframes submodule; make it a runtime dependency ([#122](https://github.com/Emasoft/ai-maestro-webdesign/issues/122)) (0a207db)
- **cpv:** Clear all CPV CRITICAL/MAJOR/MINOR to publishable ([#123](https://github.com/Emasoft/ai-maestro-webdesign/issues/123)) (40010b0)
- **manifest:** Point homepage/repository at own repo + declare dev-browser dep (42c2518)
- **cpv:** Pass CPV --strict validation cleanly (0 blocking findings) (ed949b1)
- **security:** Devitalize CPV security-scan false positives to inert prose (5f060e7)
- **security:** Harden echo lines to printf %s to clear unquoted-expansion findings (89dace3)
- **ci:** Point notify-marketplace at Emasoft/ai-maestro-plugins (5c8d131)
- **cpv:** Drop redundant version: field from 22 skill frontmatters (d3a416f)
- **cpv:** Drop redundant version: field from all remaining skill frontmatters (40cf3a0)

### Documentation

- **audit:** Apply 12 quick-wins from pipeline-coverage audit + zero broken cross-refs (f81f3c1)
- **batch9:** Log Wave 0 + wrapper-fix milestones in TRDD-6d8ffed6 (3160053)
- **batch9:** Log Wave 1 Track A complete in TRDD-6d8ffed6 (544270a)
- **batch9:** Log Wave 1 Tracks B-H0 in TRDD-6d8ffed6 (P1 100% complete) (833b6de)
- **batch9:** Mark TRDD-6d8ffed6 as completed (Wave 1 100% done) (b6b10ea)
- **readme:** Cite confirmed gsap 3.15.0 license (GreenSock No-Charge) (55222b0)
- **license:** Settle GSAP/hyperframes decision (accept, video-path-only) + TRDD (92134ef)
- **cpv:** Add Table of Contents to 46 reference files (TOC contract, part 1) (356d38c)
- **cpv:** Refresh stale partial TOC embeds in 25 files (TOC contract, part 2a) (3998e1c)
- **cpv:** Normalize title/TOC ordering in 11 reference files (TOC contract, part 2b-i) (d4a041f)
- **cpv:** Embed referenced-file TOCs + normalize relative links (TOC contract, part 2c) (9d6be81)
- Add TRDD-18787976 — TOC-contract full-fit program + publishing prep (ccd2632)
- **mermaid-render:** Prose-trim under CPV caps + embed all ref TOCs (TRDD-18787976) (280bad7)
- **trdd-18787976:** Record mermaid-render done + 2 over-cap skills deferred; weekly-limit reality (90fc0ed)
- **skills:** Prose-trim 8 skills to fit CPV caps + embed ref TOCs (TRDD-18787976 / #116 batch A) (eddc818)
- **ui-ux-reasoning:** Prose-trim to fit CPV caps + embed ref TOCs (TRDD-18787976 / #116 batch A) (4c0fabf)
- **trdd-18787976:** 10/14 skills done (Batch A); capacity back; remaining-4 plan + no-shared-edits lesson (005e6ab)
- **design-principles:** Prose-trim orchestrator to fit CPV caps + embed all 31 ref TOCs (TRDD-18787976 / #116) (0126b81)
- **diagram-svg,ascii-diagrams-reference:** Aggressive prose-trim to fit CPV caps + embed ref TOCs (TRDD-18787976 / #116) (8dcf233)
- **trdd-18787976:** 13/14 skills done; only design-md SPLIT remains (974ff2a)
- **design-md:** SPLIT into 5 children + thin backward-compat router (TRDD-18787976 / #116, 14/14) (40fbc89)
- **trdd-18787976:** Full CPV re-validate FAILED — embed-mismatch + split-cascade; fix plan recorded (919f141)
- **trdd-18787976:** CORRECT the embed diagnosis — partial-TOCs in the split, not all-14 paraphrased (e850abb)
- **trdd-18787976:** #116 TOC full-fit COMPLETE + CPV-clean (MAJOR 176->0, embed/broken/over-cap all 0) (855c10d)
- **trdd-18787976:** #119 publishing-prep DONE (CPV infra regenerated); pre-publish TODOs noted (f738a5e)
- **trdd-18787976:** Column dev->complete — restructure + publishing-prep done + CPV-verified; awaiting future publish (6ce2b48)
- Re-align webdesign memory docs to final 3-scope config per janitor v0.8.0 (92ce3d7)
- Record Claude Code v2.1.178 compatibility assessment in CLAUDE.md (aeedc25)
- **memory:** Record CPV INVALID verdict is the vendored hyperframes submodule, not webdesign code (d391b49)
- **memory:** Refine CPV-gate note — one own-code finding was a real injection (fixed), add verify-each lesson (735277a)
- **memory:** Cpv#123 closed (no security-exclude by policy) — record submodule resolution = deinit/strip/remove + shadcn-hack retired (62171c9)
- **memory:** Correct cpv.strip.extract dead-end; re-verify gate on CPV 2.132.0 (35d61de)

### Features

- Integrate react-components — 5 MIT component skills + spatial page→ASCII (4282751)
- **batch9:** Wave 0 — fcvvdp screenshot-parity verification harness (9009a16)
- **batch9:** Wave 1 Track A1 — anti-slop reference docs (T-041/T-045/T-046) (58c8e42)
- **batch9:** Wave 1 Track A2 — content anti-slop + forbidden fonts + Refactoring-UI rules (ffb2f10)
- **batch9:** Wave 1 Track A3 — content-layer slop checks (T-030) (35b6740)
- **batch9:** Wave 1 Track B1 — vision slop-verifier agent + self-review screenshot (T-025/T-029) (3b96020)
- **batch9:** Wave 1 Track B2 — wire slop-verifier gate into wireframe-builder + browser-tester (a1f46c7)
- **batch9:** Wave 1 Track C1 — DESIGN.md reasoning (T-063 + T-064) (169a478)
- **batch9:** Wave 1 Track C2 — bundled brand DESIGN.md library (T-040) (2cb5373)
- **batch9:** Wave 1 Track D — extraction fidelity (T-084/T-085/T-088) (aec54ba)
- **batch9:** Wave 1 Track E — structured UX scorecard (T-097) (60ab3e6)
- **batch9:** Wave 1 Track F — UI sound design (T-001 + T-026 + T-028) (4cd81ba)
- **batch9:** Wave 1 Track G — CJK web typography (T-139) (f5fcc91)
- **batch9:** Wave 1 Track H0 — design-system-presets skill scaffold (T-004) (3cd0952)
- **batch9:** Wave 1 Tracks H1-H9 — 45 graphic-style preset files (S-001..S-045) (10386b5)
- **batch9:** Wave 2 batch 1 — extractor enrichments + motion taxonomy (b7f611f)
- **batch9:** Wave 2 batch 2 — 8 opus-swarm tracks (T-003/T-032/T-033/T-035/T-092/T-131-T-136/T-144-T-158) (a06ec77)
- **batch9:** Wave 2 batch 3 — 10 opus-swarm R2 tracks (T-006..T-073 cluster) (02a5f99)
- **batch9:** Wave 2 Round 3 — 10-opus swarm (T-027/T-065/T-074..T-176, ~38 P2/P3 items shipped) (e14a03a)
- **batch9:** Wave 2 Round 4 — 10-opus swarm closes the style ledger + 5 deferred refs + Stitch MCP gated stub (ebd810a)
- **batch9:** Execute per-style parity sweep — stamp all 84 style verdicts (74 PASS / 10 A-class-exempt / 0 FAIL) (c64cd86)
- **ai-slop:** Add Section X production-test tells from taste-skill (MIT) (40a2622)
- **design-principles:** Add Phase A.0 Design Read + signal->dial inference (taste-skill R2) (8fdc3cc)
- **design-principles:** Add TECH-full-output-enforcement + wire into builders (taste-skill R3) (2c81ae2)
- **design-principles:** Add TECH-pattern-vocabulary (taste-skill R4) (bc69b46)
- **design-principles:** Extract 3 stitch-DESIGN.md craft rules (taste-skill R5) (ce0a12a)
- **design-principles:** Add TECH-layout-discipline + public-sector systems (taste-skill R6) (bf94cc2)
- **design-principles:** Add TECH-art-direction-tells QA-pass (anydesign AD1) (9e9aa34)
- **design-md-extractor:** Confidence-by-method + Open Questions discipline (anydesign AD2) (57a5454)
- **pillars:** Adopt 3-pillars — design/ 4-zone model + initial PRRD (G1.1 + 7 silver) (461fe99)
- **memory:** Add amw-memory-recall + amw-memory-write skills + memory-protocol (TRDD-18787976 / #117) (849ff7f)
- **memory:** Tests for memory skills + wire recall-before-acting into main-agent ([#117](https://github.com/Emasoft/ai-maestro-webdesign/issues/117)) (2b7d8c2)
- Bootstrap PROJECT-scope memory under .claude/project/memory + gitignore exception per ai-maestro 3-scope config (87298bf)
- **role-plugin:** Add root ai-maestro-webdesign.agent.toml — MEMBER role profile (51ab529)

### Miscellaneous Tasks

- Initial baseline before audit-driven cleanup (c3e4bd5)
- Pin external/hyperframes submodule to v0.4.30 (audit MAJ-03) (ac06ec7)
- Add cross-references validator workflow (200c1ee)
- Gitignore .codegraph/ (CodeGraph MCP index cache — regeneratable) (5ee6bef)
- **mermaid-render:** Adopt as owned first-party MIT code + acknowledge (74aef86)
- **publish:** Regenerate CPV-owned infra via standardize-plugin --force-templates (TRDD-18787976 / #119) (016e7d0)
- **cpv:** Un-ignore shadcn docs + add cpv.exclude_paths (retire tracked+gitignored hack) (5a05012)

### Refactor

- Drop Perl ASCII validator, keep Python only (audit MAJ-04) (c297be6)
- Rename main-agent webdesigner -> webdesign (audit NIT-01) (d8b7cd2)
- Drop dead Tailwind .ts duplicate, keep .mjs (audit MAJ-02) (8130bd9)
- Strip Mermaid emit path from amw-diagram-architecture (audit MAJ-01) (72146dd)
- **skills:** Trim 9 over-long descriptions under 200 tokens (CPV MAJOR) (c1dfff4)
---
*Generated by [git-cliff](https://git-cliff.org)*
