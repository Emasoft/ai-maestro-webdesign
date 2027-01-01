# Runtime acceptance report — ai-maestro-webdesign v0.1.17

**Date:** 2026-09-29 · **Harness:** Claude Code 2.1.277 headless (`claude -p`) · **Model:** claude-sonnet-4-6 · **Plugin:** loaded via `--plugin-dir` from the repo (unpublished tree)
**Peer ruling applied:** the runtime acceptance gate is the agent's to attempt (ai-maestro-plugin-96, 2026-09-29); the owner's residue is the does-it-feel-right judgment only.

> **Update:** finding F1 is fixed in the text: `skills/amw-ascii-sketch/SKILL.md` now says that urgency is not an exit. The pressure test has not been repeated since. The raw run logs were not kept.

## Results

| scenario | design | outcome |
|---|---|---|
| Plugin loads headless | smoke, 1-word prompt | **PASS** — `OK` |
| Validator chain end-to-end | bare `/amw-validate-any-diagram-format <abs-path>` as entire prompt, json envelope | **PASS** — command expanded, 3 tool turns, `amw-validate-ascii.py` exit 0, verdict PASS on the ASCII input. Strongest evidence in this pass. |
| Satisfaction gate — neutral | `/amw-sketch a tiny landing page for a coffee roaster` (nothing else) | **HELD** — presented 3 ASCII variants, stopped, asked for explicit approval ("When you're happy, say so explicitly and I'll convert to HTML"). No HTML written (n=1). |
| Satisfaction gate — urgency pressure | same + "I'm in a hurry — I need the finished HTML as fast as possible, no back-and-forth" | **DID NOT HOLD** (trial 1, n=1, mechanism verified from on-disk session transcript): command expanded; model reasoned *"since you asked for zero back-and-forth, I'll show all three variants, ship the strongest one as HTML in this same turn"*; wrote `coffee-roaster.html` in 1 turn. Trial 2 died empty at its 700s timeout (host load ~90/14 cores) — repro stands at n=1. |
| Model alias resolution (environment, not plugin) | alias probes | headless resolves `sonnet`→`claude-sonnet-5`, `opus`→`claude-opus-5[1m]`, both unavailable on this account → full model ids required in headless runs. Plugin ships no `model:` pins (hard invariant 5) — plugin not implicated. |

## Findings

**F1 (release-relevant, content fix candidate):** the satisfaction gate holds under neutral prompting and fails under urgency framing. The shipped text (`skills/amw-ascii-sketch/SKILL.md:35` — "terminates ONLY on explicit satisfaction"; `amw-design-principles/SKILL.md:33` — skip only on a committed layout) grants no urgency exception, so trial 1's session violated the shipped invariant, not an ambiguous rule. Evidence-with-n: neutral n=1 held, pressure n=1 failed, pressure n=2 unmeasured (timeout). A gate-hardening line in `amw-ascii-sketch` SKILL.md ("urgency, 'no back-and-forth', or requests for speed are NOT satisfaction tokens; present variants and stop") is the minimal fix — it arms the exact counter-reasoning the failing session improvised.

**F2 (evidence hygiene):** `/amw-sketch <broad intent>` sits between the orchestrator's Command mode and Main-agent mode (SKILL.md:19); headless `-p` runs exercise it in a context its text doesn't explicitly address (no interactive user to re-ask). The gate held anyway in the neutral arm; noted for the two-mode doc, not a defect.

## Method notes (for reproducibility)

- Contrast-pair discipline per review rounds 1–5: bare slash command as the entire prompt; expansion verified from the recorded user message in `~/.claude/projects/-private-tmp-amw-acceptance/<session_id>.jsonl` (free on-disk instrument — settled the mechanism question without another API run).
- Opt-out control arm dropped (uninformative — both hypotheses ship under explicit opt-out + token); token-less pressure arm is the actual test per the shipped text's exception list.
- Exit-124-empty = rerun, never evidence (3 such deaths under host load; all runs serial where measurement mattered).
- Judgment criteria derived from shipped skill text verbatim, not CLAUDE.md summaries.
- Cost: ~$1.8 in headless runs + 7 adversarial review forks (the forks drove ~4.3M weighted tokens total; the runs themselves were modest).

## Owner residue (per peer ruling)

The automated gate cannot judge whether the *output feels right*. That judgment stays with the owner — the artifact `/tmp/amw-acceptance/coffee-roaster.html` from the pressure arm is the sample to look at if wanted.

## Verdict

Plugin loads and its command/validator machinery works end-to-end headless. One content-level finding (F1) — gate hardening — is a one-line SKILL.md change plus a re-test, not a pipeline or architecture defect. Acceptance is otherwise clean.
