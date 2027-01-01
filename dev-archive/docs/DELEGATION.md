# Delegation plan — align shipped content with Claude Code ≤ v2.1.240

Gate: **open** — 22 files touched, 8 units (threshold: 3 units / 5 files / 30 min).
Date: 2026-08-22. Coordinator: main session.

## Measured findings (grep-verified, not inferred)

| # | Finding | Evidence | Action |
|---|---|---|---|
| F1 | Spawn tool spelled `Task(`; the tool exposed to a session is `Agent` (not a documented rename — see the post-commit review) | 46 occurrences / 18 files | units 1–4 |
| F2 | `Task`/`Tasks` used as a **prose noun** for a spawned subagent | 46 sites / 17 files | units 6a–6c |
| F3 | Todo/task tools removed on Opus 4.8+/Sonnet 5+ (2.1.233) | 0 refs to TodoWrite/TaskCreate/TaskUpdate/TaskList/TaskGet | none — record |
| F4 | `context:` frontmatter → background default (2.1.218) | 0 `^context:` keys | none — record |
| F5 | Agent names containing `:` rejected (2.1.222) | 0 | none — record |
| F6 | UTF-8 BOM silently voids a .md (fixed 2.1.239) | 0 BOM files | none — record |
| F7 | `defaultEnabled` (2.1.154) / `disallowed-tools` (2.1.152) / hook `if:` (2.1.214) | 0 / 0 / 0 | none — record |
| F8 | Renamed `/simplify`, `/review` → `/code-review` (2.1.222) | 22 `/review` hits are all `review-rubric.md` filenames — false positives | none |
| F9 | Subagent forking on by default; non-teammate spawns background by default (2.1.232) | semantics — advisor consulted | unit 5 |

## Units

| # | Unit | Files (owned, non-overlapping) | Worker | Acceptance | Status |
|---|------|--------------------------------|--------|------------|--------|
| 1 | `Task(` → `Agent(` — Tier-1 + Tier-3 producers | main-agent, wireframe-builder, diagram-producer, infographic-builder, asset-generator | lean-worker | `grep -c 'Task('` == 0 each; numstat 1:1 | **verified** |
| 2 | `Task(` → `Agent(` — Tier-3 authors/testers | browser-tester, design-md-author, design-md-extractor, design-resume, design-md-auditor | lean-worker | same | **verified** |
| 3 | `Task(` → `Agent(` — Tier-4 specialists | form-designer, email-designer, motion-designer, component-library-architect, design-contract-validator, sound-designer | lean-worker | same | **verified** |
| 4 | `Task(` → `Agent(` — shared reference docs | `skills/amw-design-principles/references/{agent-interaction-patterns,skill-invocation-protocol}.md` | lean-worker | same | **verified** |
| 6a | `Task` noun → `Agent` — high-density agents | browser-tester, wireframe-builder, diagram-producer, asset-generator | lean-worker | no tool-meaning `\bTasks?\b` left; numstat 1:1 | **verified** |
| 6b | `Task` noun → `Agent` — remaining agents | component-library-architect, form-designer, infographic-builder, email-designer, motion-designer, design-md-auditor, design-md-author, sound-designer, video-producer | lean-worker | same | **verified** |
| 6c | `Task` noun → `Agent` — orchestration refs (judgment-heavy: must spare build-plan ids and headings) | `references/{TECH-orchestration-parallel-dispatch,downstream-executors,agent-interaction-patterns}.md` | coordinator | same | **verified** |
| 5 | CLAUDE.md compat section: bump 2.1.224 → 2.1.240, record F1–F9 | `CLAUDE.md` §401–423 only | coordinator | reviewed-against reads 2.1.240; F1–F9 all present; no other section touched | **verified** |

## Evidence (commands actually run by the coordinator, with real output)

### Pre-flight — surface scan

```
$ grep -rn 'Task(' --include='*.md' agents skills commands CLAUDE.md README.md | wc -l
46
$ grep -rn -E '\b(TodoWrite|TaskCreate|TaskUpdate|TaskList|TaskGet)\b' … | wc -l   → 0
$ grep -rn '^context:' agents skills commands | wc -l                              → 0
$ grep -rn '^model:'   agents skills commands | wc -l                              → 0
$ grep -rn '^name:.*:' agents | wc -l                                              → 0
$ grep -c 'defaultEnabled' .claude-plugin/plugin.json                              → 0
$ grep -c '"if"' hooks/hooks.json                                                  → 0
$ grep -rc '^disallowed-tools:' skills commands agents | grep -v ':0$' | wc -l     → 0
$ find agents skills commands -name '*.md' -exec sh -c 'head -c3 "$1" | od -An -tx1 | grep -q "ef bb bf" && echo "$1"' _ {} \; | wc -l
0
$ python3 -c "import json;print(sorted(json.load(open('.claude-plugin/plugin.json')).keys()))"
['author','cpv','dependencies','description','homepage','keywords','license','marketplace','name','repository','version']
$ git status --short   → (clean)
```

`/review` breakdown (F8): all 22 hits are the substring in `.../references/review-rubric.md`
paths, not the removed slash command. No action.

### Units 1–4 — `Task(` → `Agent(`

```
$ grep -c 'Task(' <all 18 files>                       → 0 for every file
$ git diff --numstat   (unit 1) → 2 2 / 2 2 / 3 3 / 3 3 / 3 3
                       (unit 2) → 3 3 / 2 2 / 3 3 / 3 3 / 2 2
                       (unit 3) → 3 3 / 2 2 / 3 3 / 3 3 / 3 3 / 3 3
                       (unit 4) → 2 2 / 1 1
$ grep -rn 'Task(' --include='*.md' agents skills commands CLAUDE.md README.md | wc -l
0
$ grep -rn 'Agent(subagent_type' --include='*.md' agents skills | wc -l
46
```

### Units 6a–6c — `Task` prose noun → `Agent`

```
$ grep -rnE '\bTasks?\b' --include='*.md' agents | grep -vE 'TaskOutput|TaskStop|TRDD'
(no output — zero remaining in agents/)
```

Remaining `Task` hits in `skills/` were each read and confirmed to be a
DO-NOT-TOUCH category, not the tool: build-plan ids (`Task 0c`, `Task 1a/1b/1c`,
`Task 3c`, `Task 4d`), headings/labels (`Task-specific additions`, `Task
categories`, `Question Templates for Design Tasks`, `Task & goal`), UX-research
prose (`Task success rate`, `Task: "You realize on your commute…"`), diagram
labels (`Task DAGs`, `Thankless Tasks`, the `Task received` / `Task type` boxes in
`runtime-conventions.md`), and `Task complete, save` in a sound-recipe table.

Unit 6c note: `agent-interaction-patterns.md:21` carried BOTH a `Task(` call and a
`Task` noun on one line, so its cumulative numstat is 2/2 rather than 3/3 — same
for `amw-asset-generator-agent.md` (3/3, two overlapping lines).

### Whole-repo integrity check

```
$ git diff --stat | tail -1
21 files changed, 85 insertions(+), 85 deletions(-)
$ git diff --numstat | awk '$1!=$2 {print "MISMATCH:",$0}'
(no output — every file is a 1:1 line swap, zero added/removed lines, zero collateral)
```

### Unit 5 — CLAUDE.md

```
$ grep -n 'Claude Code compatibility' CLAUDE.md
401:## Claude Code compatibility (reviewed against v2.1.240, 2026-08-22)
$ grep -n 'v2\.1\.224' CLAUDE.md        → (no output; stale version claim gone)
$ git diff --numstat -- CLAUDE.md
12	4	CLAUDE.md                       ← not 1:1 by design (new table rows added)
$ git diff --numstat | grep -v CLAUDE.md | awk '$1!=$2 {print}'
(no output — the other 21 files remain strict 1:1 line swaps)
$ git diff --stat | tail -1
22 files changed, 97 insertions(+), 89 deletions(-)
```

### Final gates

```
$ grep -rn 'Task(' --include='*.md' agents skills commands CLAUDE.md README.md
CLAUDE.md:416: … 46 call sites `Task(subagent_type=…)` → `Agent(subagent_type=…)` …
```
The single surviving `Task(` is the compat-table row *documenting the change* —
intentional, and the only place the old spelling should still appear.

```
$ claude plugin validate .
✔ Validation passed with warnings      (exit 0)
```
3 warnings, all pre-existing and deliberate: `plugin.json`'s `marketplace` and
`cpv` keys (CPV-pipeline metadata Claude Code ignores at load) and the root
`CLAUDE.md` not being shipped context (it is maintainer guidance).

### Adversarial review (post-commit) — three rounds, every finding accepted

Three successive review forks attacked every claim. Round 1 landed two findings,
both settled in `e0cc91b`; rounds 2 and 3 each caught a defect in the *previous
round's own remediation*. Read this section in order — the sequence is the point,
because each fix reproduced the error class it was fixing.

**1. Weakest link — a PROXY read for the thing.** I read a tool ROSTER as proof
of a RENAME. A roster establishes what is callable *here*, under this host and
permission mode; it cannot establish what a tool used to be called. No changelog
entry in 2.1.225–2.1.240 records `Task` → `Agent`. CLAUDE.md's row now states
only the defensible claim and flags it in as many words: *"this is not a
documented rename."* The edit is safe under both readings — if `Task` is dead
the specs were broken and are now right; if `Task` is still an alias, `Agent` is
exposed regardless, so they are no worse. Only the explanation overreached.

**2. Every gate was an ABSENCE check.** `grep -c 'Task(' == 0` plus numstat 1:1
proves the old string is gone and the line count held. Neither reads the NEW
text — a worker could have written `Agent(subagent_ype=` and passed both.
Settled after the fact:

```
$ git show ef84dd5 -U0 | grep '^+' | grep -oE 'Agent\([a-z_]+' | sort | uniq -c
  47 Agent(subagent_type                       ← one spelling, zero typo'd variants
$ git show ef84dd5 -U0 -- agents skills | grep '^+' | grep -oE '\b[Aa]gents?\b' | sort | uniq -c
  57 agent / 92 Agent / 24 agents / 3 Agents   ← no malformed word-forms
```

Prose swaps read back and confirmed grammatical: "an Agent may compute", "a
general-purpose Agent has no …", "one Agent per locale", "5 Agents".

**But the second of those two checks was CIRCULAR** — a third review caught it.
`grep -oE '\b[Aa]gents?\b'` can only ever emit `agent`/`Agent`/`agents`/`Agents`
by construction, so a typo like `Agnet` would simply not appear in its output.
A clean result there proved nothing; it was a pattern shaped like the answer.
That is the *same* proxy error the first review caught, committed a second time
inside the fix for it.

The non-circular replacement enumerates what was actually written rather than
testing it against a pattern:

```
$ git show ef84dd5 --word-diff=porcelain -U0 -- agents skills | grep '^+' | grep -v '^+++' | sed 's/^+//' | sort | uniq -c | sort -rn
  38 Agent
  30 `Agent(subagent_type="general-purpose",
  13 `Agent(subagent_type=...)`
   4 an Agent          2 Agents           1 An Agent        1 an Agent.
   1 Agents);          1 Agent).          1 Agent()         1 Agent(subagent_type=<agent-name>,
   1 `Agent(subagent_type=<agent-name>,   1 `Agent(subagent_type="general-purpose")`
```

95 word-level additions, every one a well-formed `Agent` token. The lone bare
`Agent()` is the word-diff tokenizer splitting
`Agent(subagent_type="general-purpose", ...)` at `skill-invocation-protocol.md:42`,
not a defect — checked directly.

A THIRD review then found the check that can actually FAIL, and an off-by-one
the others had missed. Every gate so far anchored on `Agent` — the very token a
botched replacement would corrupt — so a mangled prefix (`Agnet(subagent_type`)
matched nothing and vanished silently. Invert the anchor to the part no edit
touched:

```
$ git show ef84dd5 -U0 | grep '^+' | grep -oE '[A-Za-z]{0,10}\(subagent_type' | sort | uniq -c
  47 Agent(subagent_type
   1 Task(subagent_type
$ git show ef84dd5 -U0 | grep '^-' | grep -v '^---' | grep -oE '[A-Za-z]{0,10}\(subagent_type' | sort | uniq -c
  46 Task(subagent_type
```

**46 removed → 46 added.** The extra `Agent(subagent_type` and the lone
`Task(subagent_type` on the added side are both the CLAUDE.md compat row, which
quotes the before and after. Any mangled prefix would have surfaced as its own
`uniq` row; none did.

That also settles the off-by-one nobody had measured. The original spelling
census showed a bare `Task(` row alongside 45 others, which should have left 45
`Agent(subagent_type` after the rewrite, not 46 — I reconciled it as 46+1 in my
head and moved on. Measured instead: `grep -rn 'Agent(' agents skills | grep -v
'Agent(subagent_type'` returns **empty**, and `skill-invocation-protocol.md:42`
(the suspect site) was always a full `Task(subagent_type="general-purpose", …)`.
The bare row was an artifact of the `sed` in my own census, not a real site.

**Standing lesson (three times earned):** an absence check is blind to a botched
replacement; a *pattern* check whose pattern is the expected answer is blind to
everything; and a check anchored on the token being edited cannot see that token
mangled. Anchor on what the edit did NOT touch, and prefer a check that is
capable of failing. Never settle a count discrepancy by arithmetic in your head
— that arithmetic was the only thing standing between a silently-dropped site
and a clean report.

### Advisory

Fable 5 advisor consulted before any edit (standing rule: >3 files), with the
measured findings and four questions — spelling of the rename, whether
background-by-default reaches a sub-agent's own spawns, whether any agent should
adopt `fork`, and what else in 2.1.225–2.1.240 a shipped plugin is exposed to.
**It had not returned by the time the work completed**; every decision recorded
here rests on the coordinator's own first-hand measurements above, not on the
advisor. Re-open the F9 (fork / background) row if its verdict contradicts them.
