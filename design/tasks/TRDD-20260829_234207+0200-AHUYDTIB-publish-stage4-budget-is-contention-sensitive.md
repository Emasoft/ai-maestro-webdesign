---
trdd-id: AHUYDTIB
title: publish.py stage 4 exceeds its 600s budget under host contention while passing cleanly
column: backburner
created: 2026-08-29T23:42:07+0200
updated: 2026-08-29T23:42:07+0200
current-owner: webdesign main Claude
task-type: infra
severity: medium
review-after: 2026-09-30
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

If `user` + `sys` is a small fraction of `real`, the machine is the bottleneck: wait for it to
quiet down, do not touch the timeout. If `user` approaches `real`, the work itself has grown and
the budget question is genuinely open — reopen this card then, with that measurement attached.
The ratio needs no baseline, which is the point: it is the one reading that stays true as the
tree changes.

**This invocation has been executed, not merely prescribed** (2026-08-29): it returns
`real 403.93 / user 212.87 / sys 32.79` and exit 0. Two things that matters for — `time` DOES
account for `uvx`'s children (a `user` near zero would have meant the test could only ever say
"contention", i.e. a check incapable of returning the other answer), and the reading was **mixed**,
not a clean contention verdict: 246s CPU inside 404s wall. So expect a judgement call, not a
verdict. **Run it at least twice** — two runs 40 minutes apart on this same commit differed by
54% (262s and 404s wall), so one draw decides nothing.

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

The 403.93s run was taken under `/usr/bin/time -p`: `user 212.87` + `sys 32.79` = 245.7s of real
CPU against 403.9s wall. Two things follow, and they point in opposite directions — hold both.
Contention is real (39% of wall is not CPU). But the work is also genuinely heavy: ~246s of CPU
is a large fraction of a 600s budget on its own, so a quiet host is not unlimited headroom, and
further growth in this tree will blow the budget with no contention at all.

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
