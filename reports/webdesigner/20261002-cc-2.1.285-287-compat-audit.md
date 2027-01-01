# Claude Code v2.1.285–287 conformance audit — ai-maestro-webdesign

- **Date:** 2026-10-02 (read-only audit; no repo files edited)
- **Scope:** every change item in `docs_dev/20261002-cc-changelog-digest-v2.1.285-plus.md` (v2.1.285, 286, 287), judged against the shipped plugin surface: `.claude-plugin/plugin.json`, `hooks/hooks.json`, `skills/`, `agents/`, `commands/`, `bin/`.
- **Method:** per-item classification (AFFECTS / NOT APPLICABLE / WATCH), every N/A verified by a `grep -rn` probe over the shipped dirs, every AFFECTS candidate read at path:line. Same methodology as the prior audit (CLAUDE.md "Claude Code compatibility", reviewed against v2.1.248; then 2.1.249–284 in reports/webdesigner/20260929_144450+0200-cc-2.1.249-284-compat-audit.md).

## Bottom line

- **Changes REQUIRED: 0.**
- **Recommended new "reviewed-against" string for CLAUDE.md:** `## Claude Code compatibility (reviewed against v2.1.287, 2026-10-02)` (current header at CLAUDE.md:401 says v2.1.248 — updating it is the only follow-up edit this audit implies, and it was out of scope here by directive).
- **WATCH items: 6** (listed at the end).

## Verdict table

Legend: NA = not applicable (probe cited) · W = watch · A = affects.

### v2.1.287 (October 1, 2026)

| Verdict | Item | Evidence |
|---|---|---|
| W | Claude Mods — plugins may modify deeper behavior (new surface, no API documented) | Repo ships none; re-evaluate when the mod API lands |
| NA | cc-plugin-you-should-know builtin mod | First-party builtin, not a plugin-shipped surface |
| NA | Agents view `n:` filter | CC UI only |
| NA | `prompt_text` in OTel `user_prompt` event | Probe: no OTel/telemetry config shipped anywhere in the plugin |
| NA | URL prompts from MCP servers (`bareElicitationCapability`) | Probe: `grep mcpServers|mcpb|alwaysLoad .claude-plugin/plugin.json` → zero hits; plugin ships no MCP servers |
| NA | Windows PowerShell-off startup warning | CC-internal, session-level |
| NA | Self-hosted runner built-in `gh api` | Host/session-level |
| NA | Whole-tool `Bash` allow rules + allowing hooks now prompt on protected-file writes | Probe: `grep -rln '^permissions:' .claude-plugin hooks` → zero hits (plugin ships no permission rules); the single hook is a `printf` prose line (hooks/hooks.json), it writes no files |
| NA | `asyncRewake` missing-file fix | Probe: `grep -rn asyncRewake` across hooks/skills/agents/commands/bin → zero hits |
| NA | `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` structured-output fix | Shipped hook is a UserPromptSubmit printf (no structured-output prompt-hook requests) |
| NA | SessionStart hooks from synced plugins in cloud | Plugin ships only UserPromptSubmit (hooks/hooks.json) |
| NA | "N hooks ran" count fix | CC-internal observability |
| NA | marketplace `--sparse` / `git-subdir` http fix | Upstream CLI fix; distribution is git over https |
| NA | Plugin reload vs `--plugin-url` corruption | Not used by this plugin's install path |
| NA | Mid-session repo load in cloud/SDK | CC-internal |
| NA | `/skill` names mid-message incl. `disable-model-invocation` | Probe: `grep -rln disable-model-invocation skills commands agents` → zero hits |
| NA | stream-json `context: fork` skill streaming | Probe: `grep -rn '^context:'` → zero hits (re-verified this pass) |
| NA | `__proto__` MCP permission ceiling | No MCP tools shipped |
| NA | Bash prompt parser-name wording | CC-internal |
| NA | `rm` always-ask safeguard on redirect | CC-internal |
| NA | Sandboxed Bash Linux handle / Windows speed | CC-internal |
| NA | Folder CLAUDE.md double-attach after resume/compaction | CC-internal (a root CLAUDE.md exists but the fix reduces duplication, no action) |
| NA | MCP large-JSON Read pagination advice | No MCP servers |
| NA | Opus/Sonnet MCP announcement rewrite | Session-level |
| NA | Commit attribution reminder in tool result | CC-internal |
| NA | Not-plugin-facing fix list (fast mode, Remote Control, screen reader, etc.) | Out of plugin surface |
| NA | Marketplace error wording; dependency-not-installed listing | Upstream UX |
| NA | Tool-permission prompt dashed lines | CC UI |
| NA | SDK priority message, headless MCP retry, MCP memory, cloud file streaming | Session/host-level |
| NA | 1M context default on Bedrock/Vertex (`CLAUDE_CODE_DISABLE_1M_CONTEXT`) | User/enterprise settings; plugin ships no settings |
| NA | MCP `alwaysLoad: false` defers all server tools | Probe: zero `alwaysLoad`/`_meta` hits; no MCP servers in manifest |
| NA | `claude agents` queued messages; paste release; screen reader; effort retention; oldest-prompt-first; VSCode; cloud items | Session/UI-level |

### v2.1.286 (September 30, 2026)

| Verdict | Item | Evidence |
|---|---|---|
| NA | Hooks/tools must return text (API 400 fix) | Shipped hook output is a printf prose line (hooks/hooks.json) — text by construction; compliant |
| NA | Foreground subagents missing task-tracking tools | Probe: `grep -rln 'TaskCreate\|TodoWrite\|TaskUpdate'` → zero hits (also consistent with prior audit) |
| NA | Worktree subagent CLAUDE.md double-load | CC-internal |
| NA | Workflow subagent restart; hand-back raw id | CC-internal |
| NA | claude.ai plugin disappearance; plugin error wording | Upstream |
| W | Skill named `verify` auto-run before commits (docs/tests-only exempt) | Probe: `grep -rn '^name:' skills/*/SKILL.md` → all `amw-*`, no `verify` — naming a future skill `verify` would opt it in by name alone |
| NA | MCP fixes (connectors, sign-in, /usage, credential leaks) | No MCP surface |
| NA | Session fixes (`--resume`, model alias retry, /compact in bg view) | CC-internal |
| NA | Slash-command suggestion responsiveness | CC UI |
| NA | Permission prompt look alignment | CC UI |
| NA | Send-now backgrounding; /hooks wording; retry budget 14; list-screen alignment; /exit worktree cleanup; claude-api examples; Windows case; VSCode Stop/Escape; cloud items | CC-internal/session-level |
| W | Plugin installs refuse npm git/folder sources; deps registry-only | Probe: plugin.json `dependencies` = dev-browser via `dev-browser-marketplace` (marketplace/git source, not npm) — unaffected; applies only if distribution ever adds npm deps |
| NA | `--bare` strips reminders/bg tasks; bg shell timeout stops | Session-level flag |
| NA | ctrl+enter moves skill shell command to background | CC UI |
| NA | `/ultrareview` browser link removed | Probe: `grep -rln ultrareview` across shipped dirs → zero hits |

### v2.1.285 (September 29, 2026)

| Verdict | Item | Evidence |
|---|---|---|
| NA | `CLAUDE_CODE_DISABLE_WEB_FETCH` env var | Probe: zero hits in shipped content; user-level env |
| NA | `claude --desktop` | Session-level |
| W | `claude plugin configure` + `<server>.<key>=<value>` install config | New install-time options surface; plugin declares no options today — free capability if it ever adds user options |
| NA | `allowedProviders` managed setting; `CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES` | Managed/user settings; plugin ships none |
| NA | Fork subagent foreground Agent call; fork keeps parent permission mode / cannot exit plan mode | Probe: `grep -rln 'plan mode\|plan-mode\|ExitPlanMode' agents` → zero hits; plugin design forbids forks (one-way tree) |
| NA | `-p --permission-prompt-tool` bg subagent; auto-mode redundant reply | Session-level |
| NA | Synchronous hooks hung on hook-spawned background children | Shipped hook is `printf …\n` — exits immediately, spawns nothing (hooks/hooks.json) |
| NA | ExitPlanMode plan timing; cancelled shell/hook setup | CC-internal |
| W | Plugin id-collision installs refused (`.`/`-`/`@`/case variants) | id `ai-maestro-webdesign` is unique today; matters only if sibling plugins with confusable ids are ever published to ai-maestro-plugins |
| NA | `.mcpb` config notice; GIT_SSH; disable/enable letter-case; managed-settings read refusal; PowerShell permission check; settings.local outside git; Artifact allow rule; MCP fixes | No MCP, no settings shipped; repo is a git repo so the settings.local git check is moot; `.claude/settings.local.json` verified gitignored (not shipped) |
| NA | Sandbox auto-allow for inline `python3 -c`/`node -e` with `=` | CC behavior fix (a benefit for bin/ scripts that shell out inline python — no repo change) |
| NA | Session/auth, Artifact, /ultrareview, /claude-api fixes | CC-internal |
| NA | Subagent early end in auto mode; marketplace git-address errors; perms perf; Bedrock fallback; /resume bg; SDK ping; Artifact suggestions; Chrome/BMP | Session-level |
| W | Background Bash/PowerShell hard time limit (default 30 min, max 2 h; Claude notified on kill) | Closest item to a real exposure: skills/amw-infographics/references/TECH-preview-server.md:38 instructs launching the preview server backgrounded (`python scripts/preview_server.py &`), and interactive-builder flows expect it to persist. A `&` child inside a foreground call is not a `run_in_background` Bash command, so it is likely unaffected — but if a host session backgrounds the whole call, the server dies at the 30-min default mid-session. The `__mtime__` liveness probe (TECH-preview-server.md:42-45) already documents restart-on-miss, so no edit is required; do not author future docs that promise an indefinitely-lived background process. Same caution for backgrounded long MP4 renders (amw-hyperframes-bridge) — render is foreground today. |
| NA | MCP `_meta['anthropic/alwaysLoad']` | No MCP servers |
| NA | `widgets` MCP server name reserved | Probe: `grep -rn widgets .claude-plugin hooks` (excluding getBoundingClientRect DOM matches) → zero hits |
| NA | 1M context via `ANTHROPIC_BASE_URL`; `-p`/SDK auto-mode default; WebFetch withheld pending policy; /memory restriction; auto-mode offer; SigV4 port; `claude mcp get` hiding plugin stdio secrets; `/claude-api` remote-control removal; `/config chrome=true` | Session/host-level. (Note only: amw-diagram-editorial's URL onboarding relies on WebFetch availability — the policy-withhold fix is transparent once policy loads, no action.) |
| NA | Sandbox settings cannot be loosened by project settings; Windows env `ALLUSERSPROFILE` removal | Probe: plugin ships no settings/env blocks; `.claude/settings.local.json` is gitignored user-local |
| NA | `disableWorkflows` + Code Review; /tasks System row; /ultrareview git 2.31; VSCode plugin options form; cloud `MCP_DISCOVERY_CACHE`; Claude Tag items | Session/host-level |

## WATCH list (record for future maintenance)

1. **Claude Mods (2.1.287)** — deepest plugin extension surface yet, no mod API documented in the entry. When real capability needs arrive, weigh mod vs skill/agent/hook before choosing a mechanism.
2. **Background-command time limit (2.1.285)** — 30-min default / 2-h max on backgrounded Bash. Preview-server guidance (skills/amw-infographics/references/TECH-preview-server.md:38) backgrounded via `&` is likely unaffected, and its `__mtime__` liveness probe already covers restart; future skill docs must not promise an indefinitely-lived background process, and any future backgrounded render path (e.g. hyperframes MP4) must expect the kill.
3. **Skill named `verify` (2.1.286)** — Claude is told to run such a skill before every non-docs/tests commit, by name alone. Never name a future amw skill `verify` unless that behavior is wanted.
4. **Install-time plugin config (2.1.285/287)** — `claude plugin configure`, `<server>.<key>=<value>`, VSCode options form. The plugin declares no options; if it ever gains user-facing options they get an install-time config UI for free.
5. **npm distribution restrictions (2.1.286)** — npm git/folder sources refused, deps registry-only. Current dependency (`dev-browser` via marketplace) unaffected; revisit only if distribution moves to npm.
6. **Bash allow-rule prompting (2.1.287)** — if a future version ships Bash permission allow rules or allowing hooks, shell writes to protected files now prompt instead of silently running. Plugin ships none today (verified zero `^permissions:` hits).
