---
trdd-id: AHUYDTIB
title: publish.py stage 4 exceeds its 600s budget under host contention while passing cleanly
column: complete
created: 2026-08-29T23:42:07+0200
updated: 2026-10-05T11:24:03+0200
current-owner: webdesign main Claude
task-type: infra
severity: medium
review-after: 2026-09-30
status: archived
---

# publish.py stage 4 exceeds its 600s budget under host contention while passing cleanly

## ⏵ STATE — READ THIS FIRST ON RESUME (authoritative; supersedes the body) — 2026-08-29

**No code change is owed. The recorded DECISION is: do NOT raise the stage-4 timeout again.**
The release pipeline is not broken — stage 4 passes with zero blocking findings. It is a
*duration* budget that goes marginal when the host is loaded, and the correct response is to
cut the release on a quiet host, not to widen the budget a third time.

**NEXT ACTION:** none until someone actually wants to cut a release. At that point, measure
CONTENTION rather than comparing against any stored number — the historical figures below were
recorded on a tree that has since grown, and a wall-clock threshold silently conflates "busy
machine" with "bigger repo". Run the validator under `/usr/bin/time` and read the ratio:

```bash
/usr/bin/time -p uvx --from git+https://github.com/Emasoft/claude-plugins-validation@v2.153.4 \
  --with pyyaml cpv-remote-validate plugin . --strict
```

**Do NOT reason from `user`/`real` as if it were a contention fraction.** `user` aggregates CPU
across every core; `real` is wall on one clock. Dividing them is only meaningful on a single-core
box, and this fleet is not — an earlier revision of this card made exactly that error (see [^3]).
`/usr/bin/time` still earns its place for one narrow thing: a `user` far above zero proves the
accounting includes `uvx`'s children, so the run really was measured.

**Read saturation directly instead — it needs no baseline and no ratio:**

```bash
sysctl -n hw.ncpu   # cores
uptime              # 1/5/15-minute load averages
```

**Sample load AFTER the timed run, and read the 5- and 15-minute columns, not the 1-minute one.**
A stage-4 run lasts several minutes, so the 1-minute average taken afterwards describes only the
minute after the work finished; sampling beforehand describes a window that predates it. Only the
longer averages provably span the run. This is not pedantry — the first version of this card cited
the 1-minute figure, which was both the wrong window and the largest of the three on offer.

Load meaningfully above the core count means the machine is oversubscribed and any wall-clock
timing taken on it is inflated by an unknown factor: wait, do not touch the timeout. Load at or
below the core count means the timing is trustworthy — and if stage 4 still approaches 600s under
those conditions, the budget question is genuinely open and this card should be reopened with that
measurement attached.

**Executed, not merely prescribed** (2026-08-29): `real 403.93 / user 212.87 / sys 32.79`, exit 0,
on a 14-core box whose 15-minute load average over the run window was **74.89 — 5.3x
oversubscribed** (a later sample read 83.88, and the 1-minute figure spiked to 127.85; saturation
was continuous, not a blip). That load reading, not any CPU ratio, is what makes the contention
half solid.

Observed average concurrency during that run was `(user+sys)/real` = **0.61x** — under one core.
Whatever stage 4 does, on that occasion it was not spreading across the 14 available; it was
starved, serial, or I/O-blocked. This is a further reason the idle-machine cost stays unknown.

**Run any timing at least twice**: two runs 40 minutes apart on this same commit returned 262s and
404s, so a single draw decides nothing (and two do not make a distribution either).

## What was measured (2026-08-29, first-hand)

| run | context | elapsed | verdict |
|---|---|---|---|
| `publish.py --dry-run` | in-pipeline, straight after the test suite, loaded host | **aborted at 600s** | pipeline exit 1 at stage 4/11; stages 5-11 never ran |
| CPV standalone | same host, same commit, minutes later | **262s** | `exit 0`, `CRITICAL=0 MAJOR=0 MINOR=0 NIT=0`, WARNING=64 |
| baseline in `scripts/publish.py` — **NOT measured here, see caveat** | three runs, quiet host, per the call-site comment | 67-123s | passing |

**The argument splits in two, and only one half is verified. Do not read it as one finding.**

*In-pipeline vs standalone — EXPLAINED, on direct evidence.* The aborted run carries exactly two
`WARNING` lines the standalone run does not, and they are `markdownlint timed out — skipping` and
`mypy timed out after 180s — skipping`. Three independent tools degrading together in the same run
is a statement about the machine, not about this repo. The validator also printed `✓ All checks
passed` inside the run its wrapper killed — the content was clean; only the clock ran out.

*Standalone vs "normal" — UNVERIFIED, and the earlier reason given here was wrong.* The 262s
figure is measured; the 67-123s it is compared against is **not** — it is prose from the call-site
comment, introduced by `9abf7d4` on 2026-08-08. An earlier revision of this card justified
distrusting it by claiming the tree had grown since; that claim was itself unmeasured and is
FALSE. Measured: 945 tracked `.md` files at `9abf7d4` against 958 now, +1.4% over 43 commits. The
tree that produced the baseline is, to within noise, this tree.

The denominator therefore stays suspect for a *different* and better reason — **variance**. Two
standalone runs of the identical command on the identical commit, roughly 40 minutes apart,
returned **262s and 404s**: a 54% spread. Any single timing here, including both of those and
whatever three runs produced the 67-123s figure, is one draw from a wide distribution. Do not
build a ratio out of two single draws.

*Is the work itself heavy? — STILL UNKNOWN, and an earlier revision of this card wrongly said it
was.* That revision divided 245.7s of `user`+`sys` by 403.9s of `real` and concluded the work was
"genuinely heavy" at ~246s of CPU against a 600s budget. **That is a units error and the claim is
withdrawn.** `user` aggregates across cores; this host has 14, so 245.7 CPU-seconds could be as
little as ~18s of wall at full parallelism. Nothing here establishes how long stage 4 takes on an
idle machine, and CPV's 15-language lint over 1151 files is exactly the shape that parallelizes.

What was established correctly and without arithmetic: the host's **15-minute load average over the
run window was 74.89 across 14 cores**, 5.3x oversubscribed. That is direct evidence for the
contention half and is stronger than the ratio it replaces. (An earlier revision cited 88.31 here —
the 1-minute average, sampled after the run had already finished. See [^4].)

## Why the decision is "do not raise it"

The budget has already been raised once, from 300s to 600s, and `stage_validate`'s own comment
records why: *"The 300s blanket killed four releases in a row on a validation that PASSES."* A
third raise would be the same move a second time, and it trades away the only signal that
distinguishes "this repo got slower" from "this machine was busy". The budget is not a quality
gate — `--strict` is — so widening it buys nothing except a longer wait before the same
question is asked again.

The variable that actually moved is load, and it is observable: measure CPV solo before
releasing. That check costs one command and answers the question the timeout only guesses at.

## Scope note

The contention itself is a property of whatever machine the release runs on, not of this repo,
so no host-specific state is recorded here. What IS a property of this repo is the shape: a
1151-markdown-file tree makes stage 4 the longest stage in the pipeline by a wide margin, which
is what leaves it with the least headroom when the machine is busy. Any contributor cutting a
release from a loaded machine will meet this.

## Notes and lessons learned

[^1]: [id=ATOM-AHUY-DENOM status=active keywords="baseline from a code comment, ratio with an
    unmeasured denominator, timeout threshold in a card, slower than baseline, contention vs
    regression, promoted a comment to a threshold" ocd=2026-08-29 lmd=2026-08-29]
    DO NOT build a "N times slower than baseline" argument on a baseline you read in a comment,
    and above all DO NOT copy that number into a card's NEXT ACTION, BECAUSE a measured numerator
    over an inherited denominator is not a measurement, and a threshold written into a durable
    artifact gets acted on months later as though it were one — here the number came from
    `9abf7d4` (2026-08-08). DO measure a ratio that carries its own reference instead: `user`+`sys`
    against `real` answers "is the machine busy" with no historical figure at all, and stays true
    as the repo grows.

[^2]: [id=ATOM-AHUY-PRESCRIBE status=active keywords="prescribed a command without running it,
    untested procedure in a document, wrote a recipe I never executed, fix that repeats the bug it
    fixes, single timing run, timing variance" ocd=2026-08-29 lmd=2026-08-29]
    DO NOT write a diagnostic command into a durable artifact without EXECUTING it first, BECAUSE
    replacing an untested number with an untested command is the same defect with a wider blast
    radius — a wrong threshold yields a wrong conclusion, a wrong command yields none and the
    reader improvises. Running it here changed the finding twice over: it disproved that the metric
    might ignore `uvx`'s children, and it exposed a 54% spread between two runs of the same command
    on the same commit. DO run it, at least twice, and record the spread beside the figure.

[^3]: [id=ATOM-AHUY-CORES status=active keywords="user time divided by real time, CPU percentage
    from time output, is the work heavy or the machine busy, contention fraction, multi-core time
    accounting, units error in a ratio" ocd=2026-08-29 lmd=2026-08-29]
    DO NOT divide `user`+`sys` by `real` and read the result as a contention fraction, BECAUSE
    `user` sums CPU across every core while `real` is a single wall clock — the quotient is only
    meaningful on a one-core machine, and on this 14-core host it made 245.7 CPU-seconds look like
    "61% of 404s wall" when full parallelism would put the same work near 18s. That error survived
    into a committed card and inverted its conclusion from "contention" to "the work is heavy". DO
    read saturation directly instead: `sysctl -n hw.ncpu` against `uptime`'s load average answers
    "is this machine oversubscribed" with no division and no assumption about parallelism.

[^4]: [id=ATOM-AHUY-WINDOW status=active keywords="load average which column, 1-minute vs 15-minute,
    sampled after the run, attributed a reading to the wrong moment, picked the number that helped,
    measurement window does not cover the event" ocd=2026-08-29 lmd=2026-08-29]
    DO NOT quote a 1-minute load average for a job that ran for minutes and had already finished
    when you sampled, BECAUSE that window describes the time AFTER the work, not during it — and
    when three figures are on offer, reaching for the largest is how a moment-substitution turns
    into a thumb on the scale. Here 88.31 (1-min, post-run) was cited where 74.89 (15-min, spanning
    the run) was the only defensible figure; the conclusion held at 5.3x instead of 6.3x, but the
    error favoured the argument being made. DO sample AFTER the run and read the 5- or 15-minute
    column, and say which column and which moment the number came from.

## Acceptance

- [x] DECISION RECORDED: do not raise the stage-4 timeout a third time (it stands at 600s, _CPV_TIMEOUT_SEC in scripts/publish.py)
- [x] Measurement protocol recorded: /usr/bin/time + uptime 5/15-min load vs hw.ncpu, sampled AFTER the run, run twice
- [x] Wrong conclusions retracted in-card with dated lessons (units error, 1-min window, comment-derived baseline)
- [x] Verified 2026-10-05: 600s budget unchanged at scripts/publish.py:207; no LOCAL-scope cards incomplete

## Approval log

- 2026-10-05T11:24:03+0200 — COMPLETE by user. archived → complete.
