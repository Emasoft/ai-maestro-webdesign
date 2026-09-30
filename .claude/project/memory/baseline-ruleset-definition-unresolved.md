---
name: baseline-ruleset-definition-unresolved
description: "should I add required_linear_history to baseline-history-protect / our branch ruleset looks drifted from the documented baseline / is restoring the ratified baseline safe here / why does the rule list not match the live repo"
ocd: 2026-08-08
lmd: 2026-09-29
metadata:
  node_type: memory
  type: project
  tier: component
publish-globally: false
---

# baseline-ruleset-definition-unresolved


^ATOM-DTYE-62MD [desc: "§F documents required_linear_history on baseline-history-protect; the live ruleset omits it — and the rule list has NO provenance: cited janitor#14 never mentions the rule list", keywords: required_linear_history_on_no_ruleset baseline-history-protect_looks_drifted rule_list_does_not_match_the_live_repo baseline-tag-protect_not_documented manager-approval-defaults_section_F documented_baseline_vs_live_ruleset rule_list_has_no_provenance janitor_14_zero_mentions_of_the_rules baseline-pr-and-checks_live_attributes is_the_documented_baseline_actually_ratified, type: project, ocd: 2026-08-08, lmd: 2026-09-29]

**HOLD — do not "restore" this. Verified on this repo 2026-08-08.**

`~/.claude/rules/manager-approval-defaults.md` §F documents
`baseline-history-protect` as `deletion` + `non_fast_forward` +
**`required_linear_history`**. This repo's live ruleset (id 18894431,
`enforcement: active`, `bypass_actors: []`) carries only:

```
baseline-history-protect -> deletion, non_fast_forward
baseline-pr-and-checks   -> deletion, non_fast_forward, pull_request, required_status_checks
baseline-tag-protect     -> deletion, update          <- live here, §F does not mention it at all
```

`required_linear_history` is on **no** ruleset on this repo. Every other §F
attribute (bypass_actors, enforcement, target) matches.

**The rule list has NO PROVENANCE.** §F cites `janitor#14` as the ratification.
That issue was read first-hand: **zero** occurrences of `required_linear_history`,
`non_fast_forward`, or `baseline-history-protect` anywhere in its body. The
prose asserts a definition the cited source does not contain. [^1]


^ATOM-VRNX-Y00Q [desc: "DO NOT restore the 'drifted' baseline — the restore is Tier-0 exempt, good-faith, and blocks merge commits on a cross-plugin-PR repo; fleet inconsistent both ways — wait for the hub", keywords: restore_the_ratified_baseline_safely tier0_exempt_operation_trap good_faith_restore_blocks_merge_commits required_linear_history_blocks_merge_commits cross_plugin_prs_vs_linear_history fleet_state_inconsistent_both_directions no_unambiguous_as_is_to_restore wait_for_the_hub_answer do_not_reconcile_locally ai_maestro_140_upstream_tracking, type: project, ocd: 2026-09-29, lmd: 2026-09-29]

**Why this is a trap rather than a to-do.** "Restore drifted branch rules back
to the ratified baseline" is an explicitly **Tier-0 EXEMPT** operation — no
approval required. So a future session comparing §F to reality sees drift,
correctly believes it needs no sign-off, and adds the rule in good faith.
`required_linear_history` **blocks merge commits**, on a repo that now takes
cross-plugin PRs. Good-faith, exempt, and damaging.

Fleet state is inconsistent in BOTH directions (three repos lack the rule; at
least one peer has since ADDED it to match the prose), so there is no
unambiguous "as-is" to restore to. Tracked upstream at `Emasoft/ai-maestro#140`.
Wait for the hub's answer; do not reconcile locally.

## Notes and lessons learned

[^1]: [id:ATOM-VELL-SSDT, status:valid, keywords:"the_rule_cites_a_ratification_issue is_the_cited_source_actually_the_source prose_asserts_a_definition exempt_operation_still_caused_damage follow_the_citation_before_restoring", ocd:2026-08-08, lmd:2026-08-08] DO NOT treat a documented baseline as the thing to restore toward just because the doc cites a ratification, BECAUSE §F cites `janitor#14` and that issue contains ZERO mentions of the rule list it is cited for — the citation exists, the provenance does not. DO open the cited source and confirm it says what cites it, ESPECIALLY when the resulting action is classified EXEMPT: exempt means no second pair of eyes, so a wrong premise there goes straight to production with nobody asked. An exempt operation is a reason for MORE verification, not less.
