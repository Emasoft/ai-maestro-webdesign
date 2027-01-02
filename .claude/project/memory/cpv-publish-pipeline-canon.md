---
name: cpv-publish-pipeline-canon
description: "how does webdesign publish / why is the release pipeline set up this way / RC-PIPELINE-DRIFT-001 / why is CPV pinned to a version / where do SBOM + attestation + SHA256SUMS come from / green CI but cross-refs did not run / pull request BLOCKED although every check passed, a required check never reports, paths filter on a required workflow / release validator timed out after 600s / marketplace shows a version without a release tag / Lint fails on the release pull request, unknown word in CHANGELOG, cspell checked 0 files / can I push a branch / jscpd found too many duplicates, copy-paste check blocks the tag push / HEAD is not the tip of origin/main, unexpected auto-commit during the release"
ocd: 2026-07-13
lmd: 2027-01-02
metadata:
  node_type: memory
  type: project
  tier: component
  globs: ["scripts/publish.py", ".github/workflows/**", ".jscpd.json"]
publish-globally: false
---

^9NT9EMHZ [desc: "main and tags are pushed ONLY through scripts/publish.py and pull requests; a feature branch may be pushed by hand: the hook scans it for secrets and validates each commit", keywords: why_cant_i_git_push publish_only_through_publish.py bare_push_blocked pre_push_hook_g0_guard push_rejected_not_from_publish how_to_release_webdesign orchestrator_guard_blocks_push release_entry_point webdesign_publish_procedure push_hook_ancestry_check, type: project, ocd: 2026-07-13, lmd: 2027-01-02]
`main` changes only through a pull request, and release tags are pushed ONLY by
`scripts/publish.py`: the pre-push hook runs the full `publish.py --gate` for the default branch and
for any tag, and its G0 guard blocks a push that does not descend from publish.py. Any other branch
may be pushed by hand: the hook scans the pushed commits with trufflehog (missing trufflehog blocks)
and runs `publish.py --validate-commit` on each one, with the same 600 s limit as a release check.
The hooks work only with `git config core.hooksPath git-hooks`. The pipeline follows the CPV canon
since v0.1.6 (commit f83f3b1), which cleared the advisory **RC-PIPELINE-DRIFT-001**. [^3]

^DAIC8B34 [desc: "why the CPV canonical-pipeline migration happened: a drifted pipeline is a CPV WARNING and the provenance gaps were MAJORs (RC-PIPELINE-DRIFT-001)", keywords: rc_pipeline_drift_001 why_was_pipeline_migrated cpv_warning_drifted_pipeline provenance_majors what_is_the_canon_pipeline why_cpv_canonical_pipeline pipeline_drift_advisory cpv_advisory_webdesign migration_rationale_publish_pipeline, type: project, ocd: 2026-07-13, lmd: 2026-09-30]
**Why:** a drifted pipeline is a CPV WARNING and the provenance gaps were MAJORs. The
canon bundles idempotent atomic push, SHA-pinned actions, per-job `timeout-minutes`,
env-sanitized `run:` blocks, actionlint + commitlint gates, a dedicated zizmor
workflow-security job, a macOS test matrix, and SLSA supply-chain controls.

^PKNXDCPT [desc: "publish in two commands: publish.py --prepare --patch|--minor|--major on a branch, then --release-reviewed on main right after the merge (done so for 0.1.18)", keywords: how_do_i_publish_webdesign publish_command_version_bump what_stages_does_publish_run publish_py_flags_patch_minor_major auto_detect_version_bump publish_pipeline_stages ruff_mypy_pytest_cpv_gate git_cliff_changelog_step readme_badge_bump_step release_command_recipe prepare_and_release_reviewed, type: project, ocd: 2026-07-13, lmd: 2027-01-02]
**How to apply:**
- On a feature branch: `uv run scripts/publish.py --prepare --patch|--minor|--major` (no bump flag =
  auto-detect from conventional-commit types). Stages: bypass → clean-tree → ruff + mypy → pytest →
  CPV --strict → secret scan → fork parity → CI preflight → marketplace registration →
  version-consistency → bump → README badge → git-cliff changelog → one local commit.
- Merge its pull request, then at once on the tip of `main`:
  `uv run scripts/publish.py --release-reviewed`. It repeats the gates, pushes only the two tags,
  handles the GitHub release, and checks CI and an installation (completed here for the first time with 0.1.18 on 2027-01-02).
- The one-command form without `--prepare` also pushes to `main`. It was the route up to 0.1.17,
  before `main` required a pull request (2027-01-01).

^4L1PHCCN [desc: "CPV is PINNED to one version (v5.39.8 since 0.1.18) at all eight callsites: publish.py (6), ci.yml Validate, release.yml; bump the pin deliberately, in lockstep", keywords: why_is_cpv_pinned_to_a_version cpv_pin_v5_39_8 cpv_pin_v2_153_4 where_is_cpv_pinned bump_cpv_pin_lockstep uvx_cold_build_cached_per_tag future_cpv_release_red_lights_gate cpv_version_pinning_policy when_to_upgrade_cpv_pin cpv_callsites_list deliberate_pin_bump, type: project, ocd: 2026-07-13, lmd: 2027-01-02]
- CPV is PINNED to one version at ALL callsites: six in `scripts/publish.py`, plus the Validate jobs
  of `ci.yml` and `release.yml`. It is `@v5.39.8` since 0.1.18 (`@v5.21.1` and `@v2.153.4` before).
  Why: the cold `uvx --from git+…` build is cached per tag, and a stricter FUTURE CPV release cannot
  red-light the gate with no plugin change. Bump this pin deliberately, in lockstep across all
  callsites: `grep -rn 'claude-plugins-validation@v' scripts .github git-hooks`.

^IFDF2RLO [desc: "publish.py --gate mode cannot run standalone — its G0 guard only accepts the pre-push hook's process ancestry; verify locally by running the stages directly", keywords: gate_mode_cannot_run_standalone how_to_verify_gates_locally without_the_pre_push_hook cpv_remote_validate_locally g0_guard_process_ancestry local_gate_check_commands run_ruff_mypy_pytest_manually gate_mode_refuses_standalone local_validation_without_publish strict_cpv_check_command_line, type: project, ocd: 2026-07-13, lmd: 2027-01-02]
- `--gate` mode CANNOT be run standalone — its G0 guard only accepts the pre-push hook's
  process ancestry. To verify locally without the hook, run the stages directly:
  `uv run ruff check scripts/` · `uv run mypy scripts/ --ignore-missing-imports` ·
  `uv run pytest tests/ -q` ·
  `uvx --from git+<cpv-repo>@<pin> --with pyyaml cpv-remote-validate plugin . --strict`
  (`<pin>` = the version pinned in `scripts/publish.py`).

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

^A277FG5D [desc: "the cross-refs workflow runs on every pull request and every push to main; its check is required, so it must have no paths filter", keywords: green_ci_but_cross_refs_did_not_run cross_refs_workflow_paths_filter version_bump_only_push_no_cross_refs is_cross_refs_missing_or_correct what_triggers_cross_refs_workflow pull_request_blocked_with_all_checks_green required_check_never_reports paths_filter_on_a_required_check cross_refs_not_triggered_by_version_bump merge_blocked_without_a_failing_check, type: project, ocd: 2026-07-13, lmd: 2027-01-02]
- The `cross-refs` workflow runs on every pull request, on every push to `main` and on
  `cpv-release-stage/**`. "Validate plugin cross-references" is a required check, so a missing run
  means something is wrong. Until 2027-01-02 a paths filter skipped it (removed in pull request 10). [^2]



^ATOM-9VLJ-V75U [desc: "release route since CPV 5.39.8: publish.py --prepare on a branch, merge the PR, then --release-reviewed on main at once; never --install-branch-rules", keywords: how_do_I_release_a_new_version publish_0.1.18 prepare_then_release-reviewed release_through_a_pull_request main_needs_a_pull_request_now merge_blocked_although_all_checks_are_green unresolved_review_threads_block_the_merge install-branch-rules_changes_live_rulesets cspell_or_bandit_blocks_the_release_only ci-preflight_lints_the_whole_repository integrity_manifest_mismatch_old_CPV_pin, type: project, ocd: 2027-01-01, lmd: 2027-01-02]
Since 2027-01-01 (issue #7) the pipeline is CPV 5.39.8 and main needs a pull request. The route: `uv run scripts/publish.py --prepare --patch` on a branch, a merged pull request, then at once `uv run scripts/publish.py --release-reviewed` on the tip of main, which pushes only the two tags. 0.1.18 was released this way on 2027-01-02. The last step needed four tries: a validator timeout on a busy machine, the jscpd version of the push hook, an auto-commit that moved HEAD during the run, then success in 34 minutes.

A merge can be blocked with every check green until each review comment is resolved. Do not run --install-branch-rules: it changes the live rulesets, and the guard that refused was lost in adc3b08. Known pipeline defects: claude-plugins-validation issues 377, 393, 396 (the release secret scan skips .github) and 423.


^ATOM-YQ25-9HQE [desc: "the release validator has a fixed 600 s limit and --release-reviewed runs it three times: use a quiet machine, and merge the version bump only when one is ready", keywords: release_validator_timed_out_after_600s the_verdict_is_UNKNOWN_not_clean publish.py_times_out_on_a_busy_machine release-reviewed_failed_after_the_merge marketplace_shows_version_without_release_tag main_has_the_new_version_but_no_tag how_long_does_the_validator_take can_I_repeat_release-reviewed local_tags_left_after_a_failed_release high_load_average_release_fails MAJOR_and_MINOR_findings_after_a_timeout, type: project, ocd: 2027-01-02, lmd: 2027-01-02]

Each validator run in publish.py has a fixed limit of 600 s. --release-reviewed needs three: the normal gate, a clean checkout of the merged commit, and the pre-push hook. Measured on one Mac on 2027-01-02: 301 s at a load of 160 to 190, more than 600 s at a load of 290 and above. The same job takes about 3 minutes on GitHub.

Merging the version bump already makes the marketplace list the new version, because its update workflow reads plugin.json on main. So merge only when a quiet machine is ready for --release-reviewed. The step can be repeated while no tag is on GitHub; tags left on the local machine are no problem. After a timeout the validator can keep running and print findings about its deleted checkout (0.1.18: MAJOR=1 MINOR=1284, missing files). That is the likely cause, not a confirmed one: run the validator again on a clean checkout before you believe them.


^ATOM-W300-LBBF [desc: "checks that pass in --prepare and still fail on the release pull request: spelling in the regenerated changelog, and cspell reading no files in a worktree under .claude/", keywords: lint_fails_on_the_release_pull_request cspell_unknown_word_in_CHANGELOG preflight_passed_but_CI_lint_failed cspell_checked_0_files worktree_under_.claude_skipped changelog_links_to_issues_that_do_not_exist cliff.toml_link_rule job_was_not_acquired_by_Runner macOS_test_job_cancelled spelling_fails_only_at_release_time jscpd_not_found_on_PATH, type: project, ocd: 2027-01-02, lmd: 2027-01-02]

The preflight lints the whole repository, CI only the changed files, so spelling (.cspell-words.txt) or bandit can fail only at release time. The other way round, in a worktree under .claude/ cspell reads no files and still reports a pass, and jscpd is skipped when it is not installed: trust the Lint check of the pull request for both. The push hook still runs its own jscpd later, see the entry on "too many duplicates".

The regenerated changelog brings in old commit messages. Check its spelling, and check for links to issues that do not exist here, because the rule in cliff.toml links every number. A macOS job cancelled with "not acquired by Runner" had no free runner and needs only a rerun of the failed jobs.


^ATOM-KGUD-IHKF [desc: "the release tag push is blocked by 'jscpd found too many duplicates' although CI passes: the hook runs npx jscpd without a version; put jscpd 4.0.5 (CI's version) on the PATH", keywords: jscpd_found_too_many_duplicates copy-paste_check_blocks_the_release BLOCKED_jscpd_over_threshold duplication_7.6_percent_over_5 npx_jscpd_unpinned_version CI_lint_passes_but_the_push_is_blocked release-reviewed_blocked_at_the_tag_push G2b_copy-paste_gate should_I_raise_the_jscpd_threshold jscpd_4.0.5_versus_5.5.0, type: project, ocd: 2027-01-02, lmd: 2027-01-02]

On 2027-01-02 the tag push of 0.1.18 was blocked by gate G2b of the pre-push hook. It runs `npx jscpd` without a version and got 5.5.0, which counts 7.6% duplication, over the limit of 5%. GitHub's Lint uses 4.0.5 (Mega-Linter v8.8.0) and counts 2.5% on the same files. The preflight does not warn: without a jscpd on the PATH it only says SKIPPED.

Before --release-reviewed, install CI's version outside the repository (`npm install jscpd@4.0.5 --ignore-scripts` in an empty folder) and put its node_modules/.bin on the PATH: the gate prefers a jscpd found there. Do not raise the limit in .jscpd.json. Remove this step when claude-plugins-validation issue 429 is fixed.


^ATOM-6RIK-6Z9M [desc: "release stopped with 'HEAD is not the tip of origin/main': an auto-commit plugin committed a temporary file of publish.py during the run; opt the release checkout out first", keywords: HEAD_is_not_the_tip_of_origin_main the_reviewed_commit_must_be_the_merged_one Pull_the_merge_first unexpected_commit_during_the_release auto-commit_during_publish cpv-forkparity_sitecustomize_committed claude-autocommit_trailer no-auto-commit_file main_is_ahead_1_after_a_failed_release turn-end_commit_breaks_the_release, type: project, ocd: 2027-01-02, lmd: 2027-01-02]

On 2027-01-02 --release-reviewed stopped with "HEAD is not the tip of origin/main ... Pull the merge first". Nobody had merged anything: the plugin claude-autocommit commits at the end of each agent turn, and it had committed `.cpv-forkparity/sitecustomize.py`, a temporary file that publish.py creates for its fork test and deletes again.

Before a release, create an empty `.no-auto-commit` file at the root of the release checkout and list that name in `.git/info/exclude`, so the tree stays clean. If it has happened, do not pull: point the local main back to origin/main (`git switch -C main origin/main`) after you have checked that the extra commit holds nothing else, and run the step again.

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
[^2]: [id: ATOM-P7KH-6785, status: valid, supersedes: A277FG5D, desc: "a required status check must not have a paths filter", keywords: "required_check_never_reports pull_request_stays_BLOCKED_with_every_check_green paths_filter_on_a_required_workflow cross-refs_did_not_run_on_my_pull_request merge_blocked_no_failing_check Validate_plugin_cross-references_missing release_pull_request_cannot_be_merged expected_check_not_reported path_filtered_workflow_and_branch_ruleset version_bump_only_pull_request_blocked", ocd: 2027-01-02, lmd: 2027-01-02] DO NOT put a paths filter on a workflow whose check is required on main, BECAUSE a pull request without matching files never gets the check and stays BLOCKED with every other check green (pull request 10, 2027-01-02). DO run the workflow on every pull request and push. SUPERSEDED BODY: - The `cross-refs` workflow has a `paths:` filter (`agents|skills|commands/**/*.md` + `bin/amw-validate-cross-refs.sh` + its own yml). A version-bump-only or pipeline-only push does NOT trigger it — that is CORRECT (not a missing run); its last green stands.
[^3]: [id: ATOM-FMRW-LV1I, status: valid, desc: "not every push must come from publish.py: the hook lets feature branches through", keywords: "never_bare_git_push publish_only_through_publish.py can_I_push_a_feature_branch bare_push_blocked G0_orchestrator_guard_scope push_a_branch_by_hand pre_push_hook_feature_branch push_not_from_publish.py release_branch_push hook_blocks_my_push", ocd: 2027-01-02, lmd: 2027-01-02] DO NOT assume that every push must descend from publish.py, BECAUSE since the CPV 5.39.8 hook (2027-01-01) only the default branch and tags go through the G0 guard, and the release route itself needs a hand push of its branch. DO push a feature branch with plain git push and let the hook check it. OLD TEXT (true for the pipeline of v0.1.6, commit f6ebf48): webdesign publishes ONLY through `scripts/publish.py` — never a bare `git push` (a pre-push hook's G0 orchestrator-guard blocks any push not descended from publish.py). The pipeline is migrated to the CPV canonical pipeline to clear the CPV advisory RC-PIPELINE-DRIFT-001 and satisfy 5 provenance MAJORs (done in commit f83f3b1, shipped v0.1.6 = f6ebf48).
