# Delegation plan — Claude Code 2.1.234→2.1.248 alignment

Units: 4

Goal: bring `CLAUDE.md` §"Claude Code compatibility" from its claimed review point
(v2.1.240) up to v2.1.248, and fix anything the newer versions actually break or
newly enable. Every claim must be re-measured against the repo, never recalled.

| # | Unit | Files (mine) | Worker | Acceptance | Status |
|---|------|--------------|--------|------------|--------|
| 1 | Mechanical hazard sweep of the shipped tree against the new loader rules (BOM in plugin.json + every shipped .md, skill frontmatter `name:` carrying a `<plugin>:` prefix, control/invisible chars in names, re-probe `context:` / todo-tools / model pins) | read-only over `.claude-plugin/`, `skills/`, `agents/`, `commands/`, `hooks/` | worker-1 | A report naming, per hazard, the exact probe command run and its literal output; every "clean" backed by a command that COULD have failed | verified |
| 2 | Adoption analysis of `experimental.cacheTtl` (2.1.248) for the 24 agents, plus `promptCacheTtl`/`subagentPromptCacheTtl` (2.1.243) — adopt or decline, with reasoning grounded in how these agents actually run | read-only over `agents/`; report only | worker-2 | A yes/no recommendation per agent class with the cost reasoning stated, not asserted | verified |
| 3 | Return-contract risk analysis: 2.1.247 subagent `maxTurns` partial returns + first-call model 404 fallback, against this plugin's YAML-header return contract and one-way tree | read-only over `skills/amw-design-principles/references/` | worker-3 | Names whether the contract can mis-parse a partial return, quoting the contract text it checked | verified |
| 4 | Loader-surface check: `plugin.json`, `commands/*.md`, `hooks/hooks.json` against 2.1.243–2.1.248 plugin changes (dependency `marketplace` resolution, `--restricted`, marketplace hardening, hook stdout JSON strictness) | read-only over `.claude-plugin/`, `commands/`, `hooks/` | worker-4 | States the `--restricted` verdict with the count of Bash-dependent shipped scripts backing it | verified |

Integration (mine, not delegated): merge findings into `CLAUDE.md` §compatibility,
bump the reviewed-against version, apply any real fix a unit surfaces.

## Evidence

Every mechanical claim below was re-run by the coordinator, not accepted on the
worker's word.

- **Unit 1** — `find bin -maxdepth 1 -type f | wc -l` → `53`. `find skills agents
  commands -name '*.md' -type f | wc -l` → `916`, each probed `head -c3 | od -An -tx1`
  → zero `ef bb bf`. `head -c3 .claude-plugin/plugin.json` → `7b 0a 20` (no BOM).
  `grep -rn '^context:' skills/ agents/ commands/ | wc -l` → `0`. `grep -rn '^model:'
  agents/ | wc -l` → `0`. No skill `name:` value contains a colon. 6 PASS, 0 FAIL.
- **Unit 2** — DECLINE `experimental.cacheTtl`. The verdict held throughout; both of
  its original reasons did not, and it took two correction rounds to get the reasoning
  right:
  - *Reason 1 (reuse)* — "one-shot, so no reuse benefit" was a worker's claim written
    into CLAUDE.md in my own voice unverified, the one load-bearing claim that escaped
    the verification pass I applied to the cheap mechanical ones. Wrong:
    `retry_with:<param>` (`sub-agent-return-contract.md:121,154`) re-invokes the same
    agent.
  - *Reason 2 (operator override)* — promoted to load-bearing after reason 1 fell, and
    **inverted**. The changelog clause quoted in the row itself ("when no subagent TTL
    setting is configured") puts the operator ON TOP: a plugin value cannot override a
    configured setting, it only fills a vacuum. The `model:`-pin analogy therefore
    breaks — that feature overrides the caller, this one defers to it.
  - *Reason 3 (no measured benefit)* — still not a measurement. Restated as an
    **absent** measurement, which is what is true. And the "invoked once per workflow"
    premise, inherited through all three revisions from the original worker report,
    was finally checked against `agent-interaction-patterns.md` directly: it is not
    stated there, and Phase A is explicitly iterative (":43 User iterates; main-agent
    re-synthesizes"). Struck rather than revised again.

  **Lessons, both general:**
  1. A correction cycle can trade one unverified claim for an *inverted* one. When a
     reason falls and another is promoted to load-bearing, re-read the quoted evidence
     against the NEW reason — not only against the one you just discarded.
  2. An unverified premise survives rewording. This one rode through three revisions
     because each round edited the sentence around it. Strike an unsourced premise;
     do not re-phrase it.
  3. **Never assert an absence while holding an unread pointer to the answer.** The
     row claimed a frequency was "not documented anywhere" on the strength of one
     keyword set over one file — while that same file's `:151` named the main-agent
     spec's §15 as holding "the exact spawn sequence". Reading it settled the question
     immediately and *against* the original claim: §15's Phase-A re-iteration path
     re-fans-out Phase B (`ai-maestro-webdesign-main-agent.md:637-642`), so
     sub-agents are re-spawned on an ordinary user revision. A negative claim is only
     as good as the search behind it, and a named unread source invalidates it.
- **Verification honesty** — `claude plugin validate .` does **not** parse the root
  `CLAUDE.md` (its own warning says that file "is not loaded as project context"), so
  its exit 0 proves only that the manifest is intact. The compat table's
  well-formedness rests on the `awk` row count (19), not on the validator.
- **Unit 3** — GAP CONFIRMED by reading `sub-agent-return-contract.md:148-165`
  myself: three `if` branches on `status`, no `else`, no guard after
  `parse_yaml_frontmatter`. Fixed with one paragraph; `grep -c harness` on that file
  → `1`.
- **Unit 4** — `plugin.json` name `ai-maestro-webdesign` v0.1.17, all-ASCII, no
  `defaultEnabled` (grep → 0 hits). Hook is `UserPromptSubmit` `printf` emitting
  prose starting `[`, never `{`.
- **Integration** — `claude plugin validate .` → `Validation passed with warnings`,
  exit 0, the same 3 known/deliberate warnings as before the edit (`marketplace` and
  `cpv` manifest keys, root `CLAUDE.md`). Compat table well-formed at 19 rows after
  adding 6 and deleting 1 duplicate.

**Not done, and why:** the working tree cannot be committed — `.git/index.lock` is
stale (0 bytes, `lsof` empty) and removing it needs the user's approval under RULE 0.
All edits are on disk and intact.
