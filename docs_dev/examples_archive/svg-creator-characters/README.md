# Archived examples — NOT templates for this skill

The four files in this folder (`cat-astronaut.svg`, `cat-astronaut_preview.png`, `fox-yoga-static.svg`, `fox-yoga-static_preview.png`) are **archived examples from the upstream `svg-creator` skill**, kept for licensing and attribution purposes only.

They are **deprecated in this plugin**. The output category they represent — AI-drawn character / scene / mascot illustrations — is explicitly banned by `../../design-principles/ai-slop-avoid.md` item 3 ("AI-drawn SVG illustrations / mascots / scenes"). The plugin's `svg-creator` skill refuses those requests and routes the user to a placeholder box + real asset.

## Do NOT use these as templates

- Do **not** read them expecting to match their style.
- Do **not** copy their character-construction patterns (thick rounded lines, joint-cover circles, incremental torso → limb assembly) into new output.
- Do **not** cite them as evidence that character SVG is allowed here — it is not.

## What this skill ships instead

The in-scope example categories are:

- 24×24 stroke icons
- Geometric logos and badges (gradient / multi-stop)
- SVG patterns (repeating tiles via `<pattern>`)
- Data-visualisation primitives (computed geometry + gradient fills)
- SVG animations (CSS / SMIL + reduced-motion fallback)

When adding real examples to this skill, place them in this folder with filenames that make the category obvious (for example, `icon-home-24.svg`, `logo-acme-badge.svg`, `pattern-dots-tile.svg`, `spinner-animated.svg`). Each example should be the output of a successful render-verify-finish loop via `../../../bin/svg-render.py`.

## Why keep the archived files at all

Two reasons:

1. **Attribution and license traceability.** The upstream skill (Apache 2.0, retained in `../LICENSE`) distributes these as its canonical examples. Deleting them would obscure the provenance of the adaptation.
2. **Negative reference.** If a future contributor proposes relaxing the scope ban, these files are a concrete demonstration of the output category `ai-slop-avoid.md` item 3 forbids — stiff lines, coordinate mismatches, fake "charm" that an AI model cannot self-correct because it cannot see what it drew.

If the plugin's policy on AI-drawn characters ever changes (it will not, as of this version), these examples can be re-evaluated. Until then: archived, not templates.
