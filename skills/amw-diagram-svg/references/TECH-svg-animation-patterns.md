# TECH-svg-animation-patterns

## Table of Contents

- [What it does](#what-it-does)
- [When to use](#when-to-use)
- [Data-flow pulse on a connector line](#data-flow-pulse-on-a-connector-line)
- [Blinking / pulsing active node](#blinking--pulsing-active-node)
- [Accessibility — prefers-reduced-motion guard](#accessibility--prefers-reduced-motion-guard)
- [Gotchas](#gotchas)

## What it does

Adds subtle SMIL animation to an SVG diagram so connection lines or active
nodes convey movement, flow, or "data moving" without breaking the static
read of the image.

## When to use

If the brief explicitly mentions movement, flow, or "show data moving", add
subtle SMIL animations to connection lines or active nodes. Every animation
MUST specify both `dur` (e.g. `1s`, `2s`, `3s`) and
`repeatCount="indefinite"`. Keep it low-key — the diagram must still read as
a static image when the animation freezes.

## Data-flow pulse on a connector line

**1. Data-flow pulse on a connector line** — a small dot follows a `<path>`
from source to target, repeating. Use `<animateMotion>` attached to a
`<circle>`, with `<mpath href="#…">` pointing at the line path:

```xml
<path id="flow-a-b" d="M 200 500 L 400 500" stroke="#0f172a"
      stroke-width="4" fill="none" marker-end="url(#arrow)"/>
<circle r="6" fill="#38bdf8">
  <animateMotion dur="2s" repeatCount="indefinite">
    <mpath href="#flow-a-b"/>
  </animateMotion>
</circle>
```

## Blinking / pulsing active node

**2. Blinking / pulsing active node** — an `<animate>` on `opacity` or `r`
drives a gentle pulse on a focal component (e.g. the node being described
"right now"):

```xml
<circle cx="500" cy="500" r="40" fill="#38bdf8">
  <animate attributeName="opacity" values="1;0.4;1"
           dur="1.5s" repeatCount="indefinite"/>
</circle>
```

## Accessibility — prefers-reduced-motion guard

**Accessibility — `prefers-reduced-motion` guard.** Any diagram with animation
MUST include a CSS rule that pauses the animation when the user has enabled
reduced motion. Embed inside a single `<style>` element inside the SVG:

```xml
<style>
  @media (prefers-reduced-motion: reduce) {
    * { animation: none !important; }
    animate, animateMotion, animateTransform { display: none; }
  }
</style>
```

## Gotchas

Keep animations to one or two focal elements. Animating every edge at once
turns the diagram into noise and is the fast-track to an AI-slop pattern.
