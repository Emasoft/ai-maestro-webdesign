---
name: cpv-publish-pipeline-canon
description: "how does webdesign publish / why is the release pipeline set up this way / RC-PIPELINE-DRIFT-001 / why is CPV pinned to a version / where do SBOM + attestation + SHA256SUMS come from / green CI but cross-refs did not run"
ocd: 2026-07-13
lmd: 2027-01-01
metadata:
  node_type: memory
  type: project
  tier: component
  globs: ["scripts/publish.py", ".github/workflows/**", ".jscpd.json"]
publish-globally: false
---

^9NT9EMHZ [desc: "webdesign publishes ONLY through scripts/publish.py — a pre-push hook G0 orchestrator-guard blocks any push not descended from publish.py; never bare git push", keywords: why_cant_i_git_push publish_only_through_publish.py bare_push_blocked pre_push_hook_g0_guard push_rejected_not_from_publish how_to_release_webdesign orchestrator_guard_blocks_push release_entry_point webdesign_publish_procedure push_hook_ancestry_check, type: project, ocd: 2026-07-13, lmd: 2026-09-30]
webdesign publishes ONLY through `scripts/publish.py` — never a bare `git push` (a
pre-push hook's G0 orchestrator-guard blocks any push not descended from publish.py).
The pipeline is migrated to the CPV canonical pipeline to clear the CPV advisory
**RC-PIPELINE-DRIFT-001** and satisfy 5 provenance MAJORs (done in commit f83f3b1,
shipped v0.1.6 = f6ebf48).

^DAIC8B34 [desc: "why the CPV canonical-pipeline migration happened: a drifted pipeline is a CPV WARNING and the provenance gaps were MAJORs (RC-PIPELINE-DRIFT-001)", keywords: rc_pipeline_drift_001 why_was_pipeline_migrated cpv_warning_drifted_pipeline provenance_majors what_is_the_canon_pipeline why_cpv_canonical_pipeline pipeline_drift_advisory cpv_advisory_webdesign migration_rationale_publish_pipeline, type: project, ocd: 2026-07-13, lmd: 2026-09-30]
**Why:** a drifted pipeline is a CPV WARNING and the provenance gaps were MAJORs. The
canon bundles idempotent atomic push, SHA-pinned actions, per-job `timeout-minutes`,
env-sanitized `run:` blocks, actionlint + commitlint gates, a dedicated zizmor
workflow-security job, a macOS test matrix, and SLSA supply-chain controls.

^PKNXDCPT [desc: "publish: uv run python scripts/publish.py --patch|--minor|--major (no flag = auto-detect); stages: bypass, clean-tree, ruff, mypy, pytest, CPV strict, version-consistency, bump, changelog, atomic push", keywords: how_do_i_publish_webdesign publish_command_version_bump what_stages_does_publish_run publish_py_flags_patch_minor_major auto_detect_version_bump publish_pipeline_stages ruff_mypy_pytest_cpv_gate git_cliff_changelog_step readme_badge_bump_step atomic_push_github_release release_command_recipe, type: project, ocd: 2026-07-13, lmd: 2026-09-30]
**How to apply:**
- Publish with `uv run python scripts/publish.py --patch|--minor|--major` (no flag =
  auto-detect from conventional-commit types). Pipeline: bypass → clean-tree →
  ruff + mypy → pytest → CPV --strict → version-consistency → bump → README badge →
  git-cliff changelog → atomic push → GitHub release.

^4L1PHCCN [desc: "CPV is PINNED at @v2.153.4 at ALL callsites (publish.py gate, stage_validate, install_branch_rules, ci.yml Validate, release.yml); bump the pin deliberately, in lockstep, when adopting a newer CPV", keywords: why_is_cpv_pinned_to_a_version cpv_pin_v2_153_4 where_is_cpv_pinned bump_cpv_pin_lockstep uvx_cold_build_cached_per_tag future_cpv_release_red_lights_gate cpv_version_pinning_policy when_to_upgrade_cpv_pin cpv_callsites_list deliberate_pin_bump, type: project, ocd: 2026-07-13, lmd: 2026-09-30]
- CPV is PINNED at `@v2.153.4` at ALL callsites (publish.py gate + stage_validate +
  install_branch_rules; ci.yml Validate; release.yml). Why: the cold `uvx --from git+…`
  build is cached per tag, and a stricter FUTURE CPV release cannot red-light the gate
  with no plugin change. Bump this pin deliberately, in lockstep across all callsites,
  when adopting a newer CPV.

^IFDF2RLO [desc: "publish.py --gate mode cannot run standalone — its G0 guard only accepts the pre-push hook's process ancestry; verify locally by running the stages directly", keywords: gate_mode_cannot_run_standalone how_to_verify_gates_locally without_the_pre_push_hook cpv_remote_validate_locally g0_guard_process_ancestry local_gate_check_commands run_ruff_mypy_pytest_manually gate_mode_refuses_standalone local_validation_without_publish strict_cpv_check_command_line, type: project, ocd: 2026-07-13, lmd: 2026-09-30]
- `--gate` mode CANNOT be run standalone — its G0 guard only accepts the pre-push hook's
  process ancestry. To verify locally without the hook, run the stages directly:
  `uv run ruff check scripts/` · `uv run mypy scripts/ --ignore-missing-imports` ·
  `uv run pytest tests/ -q` ·
  `uvx --from git+<cpv-repo>@v2.153.4 --with pyyaml cpv-remote-validate plugin . --strict`.

^6Q8LT4XY [desc: "release.yml (tag push) emits an SPDX SBOM, per-asset SHA256SUMS, and build-provenance attestation; verify a downloaded asset with gh attestation verify --repo", keywords: where_do_sbom_and_attestation_come_from sha256sums_per_asset spdx_sbom_release attest_build_provenance id_token_write_attestations_write how_to_verify_downloaded_asset gh_attestation_verify_command release_artifact_provenance tag_push_release_job cryptographic_asset_verification, type: project, ocd: 2026-07-13, lmd: 2026-09-30]
- release.yml (tag push only) emits an SPDX **SBOM** (anchore/sbom-action), per-asset
  **SHA256SUMS**, and a build-provenance **attestation** (actions/attest-build-provenance;
  needs `id-token: write` + `attestations: write` on the job). Verify a downloaded asset
  with `gh attestation verify <asset> --repo <owner>/<repo>` (exit 0 = cryptographically
  verified against the repo's OIDC identity).

^6NG3KEVB [desc: "cpv.pipeline.intentional_divergence: [.mega-linter.yml] in plugin.json protects the one deliberately-customized canon file from cpv standardize --force-templates; preserve the array", keywords: intentional_divergence_mega_linter why_is_mega_linter_customized cpv_standardize_force_templates_clobber preserve_custom_canon_file canon_resync_overwrites_customization plugin_json_pipeline_divergence_array which_canon_files_are_deliberate protect_mega_linter_yml, type: project, ocd: 2026-07-13, lmd: 2026-09-30]
- `cpv.pipeline.intentional_divergence: [".mega-linter.yml"]` in plugin.json declares the
  one deliberately-customized canon file, so `cpv standardize --force-templates` will not
  clobber it. Preserve this array across canon re-syncs.

^A277FG5D [desc: "the cross-refs workflow has a paths filter (md dirs + validate script + its own yml) — a version-bump-only push does NOT trigger it; green CI with no cross-refs run is CORRECT, not missing", keywords: green_ci_but_cross_refs_did_not_run cross_refs_workflow_paths_filter version_bump_only_push_no_cross_refs is_cross_refs_missing_or_correct last_green_cross_refs_stands what_triggers_cross_refs_workflow paths_filter_agents_skills_commands cross_refs_not_triggered_by_version_bump, type: project, ocd: 2026-07-13, lmd: 2026-09-30]
- The `cross-refs` workflow has a `paths:` filter (`agents|skills|commands/**/*.md` +
  `bin/amw-validate-cross-refs.sh` + its own yml). A version-bump-only or pipeline-only
  push does NOT trigger it — that is CORRECT (not a missing run); its last green stands.



^ATOM-9VLJ-V75U [desc: "release route since CPV 5.39.8, NOT YET PROVEN here: publish.py --prepare on a branch, merge the PR, then --release-reviewed on main; never --install-branch-rules", keywords: how_do_I_release_a_new_version publish_0.1.18 prepare_then_release-reviewed release_through_a_pull_request main_needs_a_pull_request_now merge_blocked_although_all_checks_are_green unresolved_review_threads_block_the_merge install-branch-rules_changes_live_rulesets cspell_or_bandit_blocks_the_release_only ci-preflight_lints_the_whole_repository integrity_manifest_mismatch_old_CPV_pin, type: project, ocd: 2027-01-01, lmd: 2027-01-01]
Since 2027-01-01 (issue #7) the pipeline is CPV 5.39.8 and main needs a pull request. NOT PROVEN YET: nobody has completed this route here. The intended steps are `uv run scripts/publish.py --prepare --patch` on a branch (tests, validation, preflight, then a version and changelog commit), a merged pull request, then `uv run scripts/publish.py --release-reviewed` on an up-to-date main, which should push only the two tags. Correct this entry after the first real release.

The validator step has a fixed limit of 600 s and fails on a busy machine; the validator keeps running after that, so read its verdict in the log later. A merge can be blocked with every check green: the ruleset needs each review comment resolved. The preflight lints the whole repository, CI only the changed files, so spelling (.cspell-words.txt) or bandit can fail only at release time. Do not run --install-branch-rules: it changes the live rulesets, and the guard that refused was lost in adc3b08. Known pipeline defects: claude-plugins-validation issues 377, 393, 396 (the release secret scan skips .github) and 423.

## See also

- [[cpv-gate-blocked-by-hyperframes-submodule]] — the SECURITY / vendored-submodule gate, a DIFFERENT axis from pipeline drift
- [[architecture-hub]]

## Notes and lessons learned

[^1]: [ocd:2026-07-13 lmd:2026-07-13] The canon migration was authored by a background
  plugin-fixer agent that DIED on a session limit before committing. Its work was verified
  INDEPENDENTLY before commit (ruff + mypy scripts/ clean, pytest 238-pass/6-skip, CPV
  --strict @v2.153.4 = CRITICAL=0 MAJOR=0 MINOR=0 NIT=0) — NOT trusted from the agent's
  self-report. Lesson: when taking over a background agent's uncommitted work, re-run the
  objective gate yourself before committing; a dead agent's self-report is a claim, not
  evidence.
