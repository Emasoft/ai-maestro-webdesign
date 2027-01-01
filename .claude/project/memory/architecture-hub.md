---
name: architecture-hub
description: "webdesign plugin architecture overview / where is X / how is the plugin structured / orchestrator-priority + ASCII-first + dev-browser-only invariants — PROJECT-scope landing page"
ocd: 2026-06-16
lmd: 2026-09-30
metadata:
  node_type: memory
  type: project
  tier: hub
  globs: ["skills/**", "agents/**", "bin/**", "commands/**", "hooks/**"]
publish-globally: false
---

^7VPEAIRC [desc: "webdesign PROJECT-scope wiki-memory hub: the landing page for contributor knowledge NOT derivable from code or CLAUDE.md; project lessons and decisions are added and linked here", keywords: webdesign_project_memory_hub where_do_project_notes_go contributor_knowledge_not_in_code what_is_not_in_the_codebase project_scope_wiki_memory where_to_add_project_lessons landing_page_for_contributor_facts ai_maestro_webdesign_shared_memory git_tracked_project_memory where_are_decisions_recorded, type: project, ocd: 2026-06-16, lmd: 2026-09-30]
PROJECT-scope wiki-memory hub for the **ai-maestro-webdesign** plugin (git-tracked + shared). This is the landing page for contributor-facing knowledge that is NOT derivable from the code or `CLAUDE.md` — add PROJECT-scope notes here and link them from this hub.

^LH2MUIES [desc: "authoritative webdesign architecture lives in CLAUDE.md — never duplicate the plugin layout, agent roster, bin/ script table or build state into memory pages; memory holds only lessons and decisions", keywords: where_is_the_plugin_layout_documented do_not_duplicate_claude_md authoritative_architecture_source agent_roster_where_recorded bin_script_table_where build_state_where_single_source memory_must_not_mirror_docs where_does_structural_documentation_live one_source_of_truth_architecture plugin_structure_documented_where, type: project, ocd: 2026-06-16, lmd: 2026-09-30]
**Authoritative architecture lives in `CLAUDE.md`** (full plugin layout, the 4-tier agent roster, the `bin/` shared-script table, build state). Do NOT duplicate it here — this scope is for *lessons and decisions* a contributor needs that the code doesn't already state.

^S12DFMDW [desc: "orchestrator-priority invariant: amw-design-principles owns the broad design vocabulary; executor skills keep narrow technical triggers — an executor re-claiming broad vocabulary breaks skill routing", keywords: orchestrator_priority_design_vocabulary executor_skill_claimed_generic_design_trigger skill_routing_broken which_skill_owns_design_wording broad_design_intent_routes_to_design_principles narrow_technical_triggers_only landing_page_ui_mockup_wireframe_trigger why_did_the_wrong_skill_activate amw_design_principles_first trigger_vocabulary_collision load_bearing_invariants, type: project, ocd: 2026-06-16, lmd: 2026-09-30]
**Load-bearing invariants** (full rationale in `CLAUDE.md` + `skills/amw-design-principles/`):

- **Orchestrator-priority** — `amw-design-principles` owns the broad design vocabulary (design / UI / landing page / mockup / wireframe / …); every other skill carries narrow technical triggers only. Never let an executor skill re-claim broad design vocabulary — it breaks routing.

^I92Q7EH8 [desc: "ASCII-first plan phase invariant: a new webpage iterates in ASCII (/amw-sketch) before any HTML; the Phase A to Phase B approval-token gate is a hard invariant — do not shortcut to HTML", keywords: ascii_first_plan_phase new_webpage_starts_as_ascii shortcut_to_html_forbidden phase_a_approval_gate satisfaction_tokens_required amw_sketch_before_html why_html_before_approval html_iteration_too_expensive ascii_iteration_cheap low_fi_wireframe_first phase_b_needs_explicit_yes, type: project, ocd: 2026-06-16, lmd: 2026-09-30]
- **ASCII-first plan phase** — a new webpage iterates in ASCII (`/amw-sketch`) before any HTML; the Phase A → Phase B satisfaction gate (explicit approval tokens) is a hard invariant. Do not shortcut to HTML on a new-webpage intent.

^NY2B6S7B [desc: "dev-browser is the ONLY live-page input-automation primitive; output-only render backends stay inside their emitters — no new Playwright/Puppeteer/Chrome-DevTools MCP wrapper", keywords: dev_browser_only_input_automation live_page_inspection_primitive adding_a_second_browser_wrapper screenshot_dom_interactive_fill_route new_puppeteer_mcp_forbidden chrome_devtools_mcp_forbidden playwright_mcp_forbidden output_render_backend_vs_input_automation which_browser_tool_should_i_use page_inspection_goes_through_amw_dev_browser, type: project, ocd: 2026-06-16, lmd: 2026-09-30]
- **dev-browser is the only input-automation primitive** — live-page inspection (screenshot / DOM / interactive fill) routes through `skills/amw-dev-browser/`; output-only render backends (Playwright, cairosvg) stay inside their emitters. No new puppeteer/Chrome-DevTools/Playwright MCP wrapper.

^HMQ51HJS [desc: "the three hard design rules: gather context before designing (fallback amw-ui-ux-reasoning, never guess), always produce at least 3 variants, reject AI-slop per ai-slop-avoid.md", keywords: three_hard_design_rules gather_context_before_designing never_guess_the_design always_three_variants single_variant_output_is_a_failure reject_ai_slop design_fallback_library amw_ui_ux_reasoning_fallback variant_baseline_advanced_experimental ai_slop_avoid_check design_rules_every_skill_inherits, type: project, ocd: 2026-06-16, lmd: 2026-09-30]
- **Three hard rules** — (1) gather context before designing (fallback: `amw-ui-ux-reasoning`, never "guess"); (2) always produce ≥3 variants; (3) reject AI-slop per `skills/amw-design-principles/ai-slop-avoid.md`.

^NGFT21CC [desc: "validation gates invariant: every ASCII emitter passes bin/amw-validate-ascii.py, every HTML output is graded against ai-slop-avoid.md, diagrams pass bin/amw-validate-diagram.sh — before delivery", keywords: ascii_validation_gate_before_delivery validate_ascii_required html_ai_slop_grading diagram_validation_script output_must_pass_validators amw_validate_ascii amw_validate_diagram which_validator_for_ascii html_output_final_check ai_slop_grade_before_delivery mandatory_gates_before_delivering_artifacts, type: project, ocd: 2026-06-16, lmd: 2026-09-30]
- **Validation gates** — every ASCII emitter must pass `bin/amw-validate-ascii.py`; every HTML output is graded against `ai-slop-avoid.md` before delivery; diagrams pass `bin/amw-validate-diagram.sh`.

^LUZXE8RR [desc: "webdesign memory system: the ai-maestro 3-scope wiki memory (LOCAL/PROJECT/USER); PROJECT scope is this dir; recall via amw-memory-recall or janitor-memory-recall per the memory-protocol rules", keywords: webdesign_memory_system three_scope_wiki_memory local_project_user_scopes which_scope_for_this_note project_scope_is_this_dir amw_memory_recall janitor_memory_recall how_to_recall_project_memory memory_protocol_rules where_memory_scope_rules_live scope_routing_for_memories, type: project, ocd: 2026-06-16, lmd: 2026-09-30]
- **Memory system** — webdesign uses the ai-maestro 3-scope wiki memory (LOCAL / PROJECT / USER). PROJECT scope = THIS dir. See `rules/memory-protocol.md` + the global `~/.claude/rules/markdown-memory-recall.md`; recall via `amw-memory-recall` (or the janitor's `janitor-memory-recall`).

## Applies to (governed component notes)

- [[cpv-gate-blocked-by-hyperframes-submodule]] — why `cpv ... plugin .` reports INVALID (the vendored submodule, not webdesign's own code) and how to resolve it.


## See also

- [[cpv-publish-pipeline-canon]]

## Notes and lessons learned
