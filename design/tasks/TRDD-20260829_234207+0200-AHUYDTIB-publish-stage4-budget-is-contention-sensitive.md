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

**NEXT ACTION:** none until someone actually wants to cut a release. At that point, re-run
`uvx --from git+https://github.com/Emasoft/claude-plugins-validation@v2.153.4 --with pyyaml
cpv-remote-validate plugin . --strict` on its own first and read the elapsed time. If it comes
back near the 67-123s baseline the host is quiet and `publish.py` will clear stage 4; if it is
several times that, wait rather than editing the timeout.

## What was measured (2026-08-29, first-hand)

| run | context | elapsed | verdict |
|---|---|---|---|
| `publish.py --dry-run` | in-pipeline, straight after the test suite, loaded host | **aborted at 600s** | pipeline exit 1 at stage 4/11; stages 5-11 never ran |
| CPV standalone | same host, same commit, minutes later | **262s** | `exit 0`, `CRITICAL=0 MAJOR=0 MINOR=0 NIT=0`, WARNING=64 |
| baseline recorded in `scripts/publish.py` | three consecutive runs, quiet host | 67-123s | passing |

Two further signals from the aborted in-pipeline run, both consistent with contention rather
than a repo regression: `markdownlint` timed out and was skipped, and `mypy` timed out after
180s and was skipped. The validator nevertheless printed `✓ All checks passed` inside the run
that the wrapper killed — the content is clean; only the clock ran out.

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
