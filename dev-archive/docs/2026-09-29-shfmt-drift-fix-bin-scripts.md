# shfmt drift fix — bin/*.sh (publish stage 8 CI-parity preflight)

Date: 2026-09-29 · Operator: lean-worker (Sonnet 5.5) · shfmt: /opt/homebrew/bin/shfmt

## What was done

1. Confirmed 0 pre-existing `bin/*.orig` files before starting.
2. `shfmt -d bin/amw-design-md-diff.sh` — 67 diff lines (usage() heredoc tab indent, case reformatting).
3. `shfmt -w bin/amw-design-md-diff.sh` — fixed in place.
4. Sweep: `shfmt -d bin/*.sh` showed **21 additional** drifting files (4160 diff lines). Fixed all with `shfmt -w` (none named *.orig).
5. No commits made. No other files touched.

## Files modified (22 total)

bin/amw-design-md-diff.sh (the assigned target) plus:
amw-design-md-from-url.sh, amw-design-md-lint.sh, amw-designlang-wrapper.sh,
amw-dev-browser-wrapper.sh, amw-diagram-detect-format.sh, amw-freeze-phase-a.sh,
amw-html-design-grep-audit.sh, amw-html-validate.sh, amw-image-search.sh,
amw-mermaid-lint.sh, amw-mermaid-render.sh, amw-mjml-render.sh, amw-panel-preview.sh,
amw-screenshot-compare.sh, amw-self-review-screenshot.sh, amw-validate-cross-refs.sh,
amw-validate-diagram.sh, amw-validate-html-diagram.sh, amw-validate-svg-diagram.sh,
amw-validate-touch-targets.sh, amw-verify-parity.sh

## Verification

| Check | Result |
|---|---|
| `shfmt -d bin/amw-design-md-diff.sh` | exit 0, no output |
| `shfmt -d bin/*.sh` (whole dir) | exit 0, 0 lines |
| `bash -n` on all 22 modified files | exit 0 each |
| `ls bin/*.orig` after | 0 (none created; shfmt's .orig diff labels are virtual, not files) |
| `git status bin/` | exactly the 22 M entries above |

## Note for the pipeline

No `.editorconfig` and no in-repo shfmt invocation found — the gate runs shfmt with
default settings (tab indent), so the fixes write tab indentation. If the gate ever
switches to `-i 2`, the same files will drift again; consider pinning `-i 2` explicitly
or adding an `.editorconfig` at that point.
