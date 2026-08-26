---
name: not-an-ai-maestro-agent-until-imported
description: "should I register this project with ai-maestro / can I call AMP or AIP or the ai-maestro scripts / does my work depend on the ai-maestro server being up / how do I coordinate with the ai-maestro or visual-communicator claude / am I an ai-maestro agent"
ocd: 2026-08-26
lmd: 2026-08-26
metadata:
  node_type: memory
  type: project
  tier: aspect
publish-globally: false
---

# not-an-ai-maestro-agent-until-imported


^ATOM-GAEV-ESTY [desc: "This is an ordinary external Claude Code plugin-dev project, NOT an ai-maestro agent: never self-register, never assume AMP/AIP or ai-maestro scripts, coordinate only via SendMessage.", keywords: not_an_ai-maestro_agent do_not_register_with_ai-maestro AMP_protocol_unavailable AIP_protocol_unavailable ai-maestro_scripts_unavailable coordinate_via_SendMessage ai-maestro_server_not_required imported_into_the_harness MAESTRO_USER_dashboard_import, type: project, ocd: 2026-08-26, lmd: 2026-08-26]

**A plugin-development session of Claude Code is NOT an ai-maestro agent.** It becomes one only
when BOTH hold: it runs inside the ai-maestro harness, AND the MAESTRO USER has imported the
instance through the ai-maestro server dashboard. Import is what confers agent status; nothing
this session does can confer it on itself.

**Until then:**

- **Never self-register with ai-maestro, in any form.** Registration is the MAESTRO USER's act via
  the dashboard, not an external instance's.
- **No AMP, no AIP, no ai-maestro scripts.** Those are granted automatically *by* import. An
  un-imported instance has no claim on them.
- **Coordinate ONLY via `SendMessage`** with the ai-maestro Claude — which is itself NOT an agent
  either, but an ordinary Claude instance running OUTSIDE the harness, because ai-maestro cannot be
  developed from inside ai-maestro.
- **Stay independent of the ai-maestro server.** This project is an ordinary Claude project; whether
  the ai-maestro API and services are running or down must not affect its work.

**Why:** an external instance that registers itself, or that reaches for harness-only protocols and
scripts, fabricates an agent identity the MAESTRO USER never granted — and couples a standalone
plugin repo to a server it must be able to run without.

## Notes and lessons learned
