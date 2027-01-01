---
name: baseline-ruleset-definition-unresolved
description: "should I add required_linear_history to baseline-history-protect / our branch ruleset looks drifted from the documented baseline / is restoring the ratified baseline safe here / why does the rule list not match the live repo"
ocd: 2026-08-08
lmd: 2027-01-01
metadata:
  node_type: memory
  type: project
  tier: component
publish-globally: false
---

# baseline-ruleset-definition-unresolved


^ATOM-DTYE-62MD [desc: "§F documents required_linear_history on baseline-history-protect; the live ruleset omits it — and the rule list has NO provenance: cited janitor#14 never mentions the rule list", keywords: should_I_add_required_linear_history required_linear_history_missing_from_live_ruleset baseline-history-protect_looks_drifted rule_list_does_not_match_the_live_repo baseline-tag-protect_not_documented manager-approval-defaults_section_F documented_baseline_vs_live_ruleset rule_list_has_no_provenance janitor_14_zero_mentions_of_the_rules baseline-pr-and-checks_live_attributes is_the_documented_baseline_actually_ratified, type: project, ocd: 2026-08-08, lmd: 2026-09-30]
§F documents required_linear_history on baseline-history-protect; the live ruleset omits it — and the rule list has NO provenance: cited janitor#14 never mentions the rule list.


^ATOM-VRNX-Y00Q [desc: "DO NOT restore the 'drifted' baseline — the restore is Tier-0 exempt, good-faith, and blocks merge commits on a cross-plugin-PR repo; fleet inconsistent both ways — wait for the hub", keywords: restore_the_ratified_baseline_safely tier0_exempt_operation_trap good_faith_restore_blocks_merge_commits required_linear_history_blocks_merge_commits cross_plugin_prs_vs_linear_history fleet_state_inconsistent_both_directions no_unambiguous_as_is_to_restore wait_for_the_hub_answer do_not_reconcile_locally ai_maestro_140_upstream_tracking, type: project, ocd: 2026-08-08, lmd: 2026-09-29]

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


^ATOM-W1RJ-NI1S [desc: "audit says NO_PR_REVIEW / baseline-pr-and-checks missing pull_request: since owner ruling G39.1 (2026-12-06) the rule is REQUIRED here; old false-positive verdicts are stale", keywords: NO_PR_REVIEW_finding_again baseline-pr-and-checks_missing_rule_pull_request BASELINE_CONTENT_DRIFT_pull_request is_the_missing_pull_request_rule_a_false_positive solo_owner_repo_pull_request_rule pull_request_mandatory_for_everybody_but_the_owner G39.1_owner_ruling_2026-12-06 janitor_244f6365b_v3.12.0_unconditional_pull_request GitHub_config_gaps_issue should_I_add_the_pull_request_rule_to_the_ruleset owner_admin_bypass_RepositoryRole_5 EY2UT2IN_MLD76UUN_verdict_stale, type: project, ocd: 2027-01-01, lmd: 2027-01-01]

Since the owner's ruling of 2026-12-06 (janitor PRRD G39.1: "pull request must be mandatory for everybody but me. i must still be able to push at any time and even rewrite git history"), ruleset baseline-pr-and-checks MUST carry the pull_request rule on this repository too. The 2026-08-13 ruling that left the rule out on single-owner repositories is superseded; janitor v3.12.0 (commit 244f6365b) builds the rule for every repository. The earlier false-positive verdicts on GHCFG-001 NO_PR_REVIEW (TRDD-EY2UT2IN 2026-08-20, TRDD-MLD76UUN and TRDD-2THWZNK5 2026-10-02) were right at the time and are stale now: do not cite them to refuse the finding again.

Live shape since 2027-01-01 (issue #6, verified by reading all three rulesets back): baseline-pr-and-checks = pull_request (0 required approvals, stale reviews dismissed on push, review threads must be resolved) + required_status_checks (Commitlint, Lint, Test, Validate, Validate plugin cross-references, Workflow Security); baseline-history-protect = deletion only; baseline-tag-protect = deletion + update on v*.*.* tags; all three carry the admin bypass (RepositoryRole 5, always), so the owner and publish.py still push directly. The janitor payload builder (lib/branch_protection_lib.py baseline_ruleset_payloads) is the ratified definition; it also deliberately omits required_linear_history and non_fast_forward. No workflow here pushes to main (release.yml only creates releases from tags), so the rule blocks no automation.

## Notes and lessons learned

[^1]: [id:ATOM-VELL-SSDT, status:valid, keywords:"the_rule_cites_a_ratification_issue is_the_cited_source_actually_the_source prose_asserts_a_definition exempt_operation_still_caused_damage follow_the_citation_before_restoring", ocd:2026-08-08, lmd:2026-08-08] DO NOT treat a documented baseline as the thing to restore toward just because the doc cites a ratification, BECAUSE §F cites `janitor#14` and that issue contains ZERO mentions of the rule list it is cited for — the citation exists, the provenance does not. DO open the cited source and confirm it says what cites it, ESPECIALLY when the resulting action is classified EXEMPT: exempt means no second pair of eyes, so a wrong premise there goes straight to production with nobody asked. An exempt operation is a reason for MORE verification, not less.
