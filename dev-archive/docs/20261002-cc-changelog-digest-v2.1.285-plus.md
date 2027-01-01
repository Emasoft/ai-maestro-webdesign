# Claude Code changelog digest — v2.1.285 → v2.1.287

- **Fetched at:** 2026-10-02 from https://code.claude.com/docs/en/changelog.md via curl -sL (the page is generated from anthropics/claude-code CHANGELOG.md). Raw copy kept at /tmp/cc-changelog-20261002.md (ephemeral).
- **Audited-through boundary:** v2.1.284. Prior audit: reports/webdesigner/20260929_144450+0200-cc-2.1.249-284-compat-audit.md (covered 2.1.249 through 2.1.284); 2.1.238–2.1.248 were reviewed earlier (root CLAUDE.md compatibility section, reviewed-against v2.1.248). The task brief phrased the window as 45 days (~2026-08-18) but resolved it to the audit boundary: everything from v2.1.285 through the newest entry. This digest implements that resolution.
- **Versions captured (newest first):** 2.1.287 (October 1, 2026), 2.1.286 (September 30, 2026), 2.1.285 (September 29, 2026). **No entry in this range is missing a date, and no version number is skipped inside the range.** (Gaps such as 2.1.279 exist only in the older, already-audited window.)
- **Reader:** a plugin maintainer deciding whether a change touches a plugin that ships skills / agents / commands / hooks / bin scripts.
- **Tags:** [PLUGIN] plugin manifest/install/config surface · [HOOKS] hooks · [SUBAGENT] Agent tool, subagent spawning, model behavior · [PERMS] permission rules, modes, prompts · [BASH] Bash/PowerShell/shell tool behavior · [SETTINGS] settings.json, env vars, managed settings · [REMOVED] removed, renamed, reserved, or newly refused behavior.

---

## 2.1.287 — October 1, 2026

**Maintainer headline:** Claude Mods arrive — plugins may now modify deeper behavior (new extension surface, no API detail in this entry). Also a tightening of whole-tool Bash allow rules and allowing hooks, several plugin install/reload fixes, SessionStart hooks from synced plugins in cloud sessions, and hook-count observability corrections.

### Added
- [PLUGIN] **Claude Mods: plugins may now modify deeper behavior.** Deepest extension point yet; no mod API documented in this entry — watch for follow-up docs before adopting.
- [PLUGIN] You should know, a built-in mod where a side agent watches and flags things you or Claude might miss; enabled with `/plugin enable cc-plugin-you-should-know@builtin` (first-party sessions with telemetry on). Evidence that mods distribute through the plugin system.
- Agents view: `n:<text>` filter matching session names and tasks; a filter shows matches in collapsed sections; Enter opens the first match. UI only.
- `prompt_text` added to the OpenTelemetry `user_prompt` event — a copy of `prompt` for backends that nest dotted keys; drop or mask it wherever `prompt` is dropped or masked (anthropics/claude-code#70763).
- URL prompts from MCP servers on the 2025-11-25 protocol (for example to sign in). If a server no longer connects after this update, add `"bareElicitationCapability": true` to its MCP config entry.
- Windows: startup warning when denying the Bash tool also turns off the PowerShell tool, leaving no shell tool. [BASH]
- Self-hosted runner: built-in `gh api` (REST only) for sessions using Anthropic-managed git on machines without the GitHub CLI.

### Fixed
- [PERMS][HOOKS][BASH] **Whole-tool `Bash` allow rules and allowing hooks now prompt for, rather than run, shell writes to files the Claude Code file tools refuse outright (the Anthropic profile store, the host credentials file).** A plugin shipping Bash allow rules or allowing hooks must expect a prompt where silent execution used to happen.
- [HOOKS] Hooks configured with `asyncRewake` woke Claude over and over with "found issues" notifications when the hook script file was missing; the broken hook is now reported once.
- [HOOKS][SETTINGS] `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` did not remove the structured-output format from session-title and prompt-hook requests, which Bedrock-backed gateways reject.
- [HOOKS][PLUGIN] SessionStart hooks from synced plugins did not run in new cloud sessions.
- [HOOKS] The transcript "N hooks ran" summary and the verbose matched-hooks count included internal callbacks, so one configured hook showed as two.
- [PLUGIN] `claude plugin marketplace add --sparse` and `git-subdir` installs failed with "transport 'http' not allowed" when the repository is served over plain http.
- [PLUGIN] A plugin reload overlapping the startup `--plugin-url` download could corrupt the cached copy of the plugin archive.
- [PLUGIN] Repositories added mid-session in cloud and SDK sessions did not load their skills and plugins, and loaded CLAUDE.md late, after a directory change.
- [PLUGIN] `/skill` names typed mid-message: Claude is now told they are skills, including `disable-model-invocation` ones (frontmatter key named verbatim).
- [PLUGIN] `--output-format stream-json` and the SDK did not stream the turns of a `context: fork` skill run typed as `/<skill>` as the prompt; they now stream as they do for the Skill tool fork.
- [PERMS] Organization per-tool permission ceilings were silently dropped for an MCP tool named `__proto__`.
- [PERMS] Bash permission prompts showed internal parser names such as "Contains simple_expansion" instead of a plain explanation.
- [BASH] A dangerous `rm` (on `/` or the home directory) lost its always-ask safeguard when the same command also redirected output to a `~` or wildcard path.
- [BASH] Sandboxed Bash on Linux no longer inherits an open handle on the Claude Code executable.
- [BASH] Windows Bash tool speed improved by removing a subshell that ran before every command (listed under Improved).
- A folder CLAUDE.md was attached a second time after resuming a session or after a compaction.
- Claude was wrongly told to page large MCP results saved as JSON with Read offset and limit, which cannot split one long line.
- Switching Opus 5.5 ↔ Sonnet 5.5 (`/model`, `opusplan`) rewrote earlier MCP tool announcements, which could drop earlier extended thinking.
- Commit attribution reminder was delivered inside a tool result after a compaction.
- Not plugin-facing: fast mode in remote sessions; Remote Control reconnect (gives up after 30 s and retries); tool heartbeats to SDK hosts during a stalled stream; Chrome browser picker JSON error; Fable default-model id saving in /model; Bedrock Guardrails mid-response blocks; repeated model fallback in `-p`/SDK; background sessions not reopenable from `claude agents` after worktree removal; /advisor pairing (Sonnet 5.5 may now advise Opus 4.7/4.8); fullscreen interface error while holding scroll key; screen reader mode (nine separate fixes: search-box cursor, /rewind Enter, stale Tab hint, /permissions and /mcp arrows, missing diff lines, repeated announcements, missing top lines, per-second timestamps); `--include-partial-messages` late or missing `message_stop`; `claude agents` hiding a waiting permission prompt; /ultrareview advice on unreadable `.gitattributes` and on a settings-variable suggestion; `claude remote-control` behind HTTP proxy (#97352); Reduce-motion spinners; revoked-login error text; /feedback issue contents; cloud compaction data loss; /desktop quoting; MCP connector duplicate or failing calls after a protocol-version change; upload timeouts (30→35 s) and one-retry delivery; oversized image scaling; 17–20 attachments delivering 16; headless MCP false auth-required; macOS idle-sleep mid-turn; Windows piped-input "Raw mode is not supported"; `CLAUDE_CODE_SKIP_*_AUTH` Authorization header mismatch.

### Improved
- [PLUGIN] Plugin marketplace errors now say in plain words why a marketplace was ignored or refused, and what to do.
- [PLUGIN] Plugin listings note when dependencies were not installed; updating a plugin now retries an install that did not finish.
- [PERMS] MCP and other tool permission prompts show the tool call between dashed lines, matching file edit prompts.
- SDK: a priority "now" message no longer cancels a running web fetch or web search.
- Headless MCP startup retries a transient first-connect failure without waiting for the slowest server.
- Large MCP tool results: less memory, smaller session files, no extra token-count upload.
- Files Claude sends from cloud/Remote Control: streamed from disk; oversized refused with the server limit named.
- Not plugin-facing: /config cycling settings UI; /memory arrow keys; gateway Bedrock model-ID error detail; prompt-input contrast; held-message and file-send messaging; image conversion previews.

### Changed
- [SETTINGS] Opus 4.7+ and Fable use a 1M context window by default on Bedrock, Vertex, Foundry and the Claude apps gateway, with no `[1m]` suffix; `CLAUDE_CODE_DISABLE_1M_CONTEXT=1` keeps 200K.
- [PLUGIN] MCP server `alwaysLoad: false` defers ALL of that server tools behind tool search.
- Replies from `claude agents` arrive as queued messages; slash commands other than `/stop` sent while a turn runs now run when it ends.
- Right-click paste (Windows/Linux) and middle-click paste (Linux) fire on button release.
- Screen reader mode writes new lines without the pre-pause; `CLAUDE_AX_PREPARK_MS=50` restores it.
- Automatic model switches after a flagged message keep the current effort level.
- Waiting permission prompts show oldest first. [PERMS]
- [VSCode] "Run in background" for a running command or sub-agent; background shells/Monitors output on cards; Manage plugins dialog failure explanations; Chrome "Enabled by default" switch also connects editor sessions; ~15 UI fixes.
- [Cloud sessions] GitHub fetch/push failures after brief token refusal fixed. [Claude Tag] background-event warning posts, spend-limits channel coverage, task-list repost suppression. [Code Review] comment truncation, skipped-PR-after-failed-reviews, locked-conversation review card.

---

## 2.1.286 — September 30, 2026

**Maintainer headline:** plugin installs refuse npm sources that are git repositories or folders and install dependencies only from registry packages; `--bare` strips system reminders and background tasks; a skill named `verify` gets commit-time treatment; confirmed contract that hooks and tools must return text (API 400s fixed); the `/ultrareview` browser link is removed.

### Fixed
- [HOOKS] **API 400 errors after a tool or hook returned an object, number or boolean instead of text, including in resumed sessions.** Contract confirmed: hooks and tools must return text.
- [SUBAGENT] Foreground subagents sometimes missed the task-tracking tools (TaskCreate/Get/Update/List, TodoWrite) in sessions that have them enabled.
- [SUBAGENT] Subagents spawned with worktree isolation loaded the project CLAUDE.md and its imports a second time from the worktree copy on the first file read.
- [SUBAGENT] Workflow tool subagents were restarted from their original prompt when a connection stalled mid-response.
- [SUBAGENT] Hand-back messages showed a raw task id instead of the agent name when the subagent had no registered name; messages typed into a running subagent showed twice in its transcript.
- [PLUGIN] Plugins enabled on claude.ai occasionally went missing from Claude Code for a session after a transient server error.
- [PLUGIN] Plugin errors for a marketplace Claude Code refuses to load now say why and how to fix it, instead of "not found".
- **Commit guidance: when your project or user skills include one named `verify`, Claude is now told to run it right before committing, except for docs-only and tests-only commits.** A skill named `verify` changes orchestration behavior by name alone. [PLUGIN]
- MCP: connectors listing no tools for up to a day after a dropped older handshake; repeat sign-in replacing a pending link; /usage not crediting a call made while still connecting; headless false "require authentication" with discovery cache; error messages leaking credential values (Bearer/Basic prefix, percent-encoded tokens, zero-width space in key names, URL passwords with punctuation).
- Sessions: `--resume`/`--continue` losing turns after parallel tool calls when the earlier session crashed or was killed; every turn failing when the API refuses the model a default or alias resolves to (one retry now on the previous same-tier model); `/compact`, `/clear`, `/rewind` typed in a background-agent transcript view now ask which conversation they target.
- Not plugin-facing: stacked permission-prompt count "2 of 5" (Added); mouse for "N more" rows (Added); multiple login browsers on credential expiry; cloud very-large-history wake; gateway spend-meter pricing; macOS stale login notice; Remote Control policy disconnect, attachment retries, exiting-message queueing; `claude auth status` reporting an API key as claude.ai (now `api_key`); /status dual-profile display; long file names to cloud; background jobs showing done while awaiting approval; commit reminder re-send on one-turn fallback; fullscreen row/list rendering; /feedback transcript zip JSON after redaction.

### Improved
- [PLUGIN] Slash command suggestion responsiveness with many skills or plugin commands installed; command descriptions now match by word prefix.
- [PERMS] Fetch, skill, file read, sandbox network, Claude in Chrome, workflow script and notebook edit permission prompts match the file-edit prompt look; Bash/PowerShell/Monitor prompts show the command between dashed lines.
- [SUBAGENT] Send now (ctrl+enter) in a subagent view backgrounds the running command so the message is read immediately.
- [HOOKS] /hooks detail screen wording ("this hook" instead of "it") — cosmetic.
- Model fallback and autocompact errors state when a fallback dropped the context window from 1M to 200K.
- Background agent replies no longer open with a recap; claude.ai artifact WebFetch aligned with the Artifact tool read; Ctrl+G opens on the cursor line; output style picker opens on current style; fullscreen scrollbars.

### Changed
- [PLUGIN] **Plugin installs refuse npm sources that are git repositories or folders, and install plugin dependencies only from registry packages.**
- [BASH][PLUGIN] **`--bare` connects only the MCP servers named on the command line, sends the model no system reminders, and starts no background tasks; under `--bare` a shell command reaching its timeout now stops instead of moving to the background.**
- [PLUGIN] The send-now key (ctrl+enter) moves a skill own shell command to the background instead of ending it.
- [REMOVED] **Removed the browser link from `/ultrareview` and `claude ultrareview` output.**
- [HOOKS] /hooks opens on one list of configured hooks grouped by event (one Enter instead of three).
- Failed API request retries: one limit covers a whole model call — at most 14 requests with default settings.
- List screens (/artifacts, /mcp, /skills, /hooks and others) align row details; overflow rows read "↑ N more" / "↓ N more"; theme picker scrolls.
- /exit Remove-worktree runs after Claude Code stops the servers and shells it started there (Windows folder-deletion hang).
- claude-api skill Managed Agents examples create environments with limited networking.
- Windows: `--bg`/agents view no longer refuses a folder trusted under different letter case.
- [VSCode] Bookmarks; question/answer rows; option previews; message attachment rows; **Stop and Escape now end only the current turn — background agents keep running and are stopped one by one from the agent map**; status bar item in every window; Manage plugins explains a still-on plugin and folder clashes.
- [Cloud sessions] idle-session question/approval delivery; stale env setup script; routine run status; audio/video playback; "Due" wording for late runs. [Claude Tag] Add-channel button on spend limits; memory recall without default Sonnet; Enterprise Grid channel move; fresh-machine restart loss; session titles.

---

## 2.1.285 — September 29, 2026

**Maintainer headline:** new plugin commands and install-time config (`claude plugin configure`, `<server>.<key>=<value>` for bundled .mcpb servers); plugin id-collision installs refused; fork subagents run under the parent permission mode and cannot exit plan mode; synchronous hooks no longer hang on background children; background Bash/PowerShell commands get a hard time limit (default 30 min, max 2 h); the `widgets` MCP server name is reserved; project sandbox settings can no longer loosen admin-required sandbox settings.

### Added
- `CLAUDE_CODE_DISABLE_WEB_FETCH` environment variable turns off the WebFetch tool. [SETTINGS]
- `claude --desktop` opens the Claude desktop app on the current directory, or on a session with `--continue` / `--resume <id>`.
- [PLUGIN] `claude plugin configure <plugin>` shows a plugin options and which are unset, or saves new values read from stdin with `--values-stdin`.
- [PLUGIN] `<server>.<key>=<value>` accepted by `claude plugin install --config`, so a bundled `.mcpb` MCP server settings can be set at install time and it starts without visiting /plugin → Configure.
- `allowedProviders` managed setting limits which API providers a machine may use (Anthropic API, custom endpoint, Bedrock, Mantle, Vertex AI, Foundry, Claude Platform on AWS, Cloud gateway). [SETTINGS]
- `CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES` caps re-sends of a timed-out non-streaming fallback request. [SETTINGS]

### Fixed
- [SUBAGENT] `claude -p` with `CLAUDE_CODE_FORK_SUBAGENT=1`: an Agent call made by the subagent now runs in the foreground, so the subagent gets the child result.
- [SUBAGENT][PERMS] **Fork subagents now keep plan mode / `dontAsk` mode: a fork runs under its parent permission mode and cannot exit plan mode.**
- [SUBAGENT][PERMS] `claude -p --permission-prompt-tool`: a background subagent permission request now goes to the prompt tool instead of being auto-denied.
- [SUBAGENT] Background subagents in auto mode prompted a second redundant reply after each report.
- [HOOKS] **Synchronous hooks hung Claude Code while a background process the hook started (for example `some-daemon &`) kept its output open; the hook now finishes shortly after its own process exits.**
- [HOOKS] Hooks and SDK permission callbacks saw a missing or outdated plan on ExitPlanMode when the plan was written in the same response.
- [HOOKS][BASH] A cancelled shell command or hook still started and ran to its end when the cancel arrived while it was being set up.
- [PLUGIN] Installing a plugin whose id differs from an installed one only by `.`, `-`, `@` or (macOS/Windows) capitals put it into the other plugin cache or data folder; the install is now refused.
- [PLUGIN] Plugins silently skipped a bundled `.mcpb` MCP server that still needed configuration; /plugin, the install message and `claude plugin install` now say so and point to Configure.
- [PLUGIN] Plugin and marketplace installs/updates over SSH ignored `GIT_SSH` and git config `core.sshCommand`.
- [PLUGIN][SETTINGS] `claude plugin disable`/`enable` with a full `name@marketplace` id changed a settings entry in another letter case instead of the installed plugin own entry.
- [SETTINGS] Claude Code refused to start when the OS denied reading the managed settings file; it now warns and starts without that file policies. Other read errors and unparseable files still stop every session.
- [PERMS][BASH] The PowerShell tool permission check skipped deny and ask rules, and cached that failure, when its command parser failed to start (for example out of memory).
- [PERMS][SETTINGS] `.claude/settings.local.json` allow rules were held back outside a git repository when git trace2 output was configured.
- [PERMS] An Artifact allow rule ("don not ask again") let the Artifact tool publish outside the working directories without asking; add the folder with `--add-dir`. Auto mode also skipped its classifier for artifact uploads/reads approved earlier in another permission mode.
- MCP: a server switched off mid-session in SDK/-p sessions left its tools available; `claude mcp list` omitted WebSocket (ws) servers; `claude mcp get` showed nothing for stdio servers whose config omitted `type`; list/get and not-found errors printed line breaks and terminal escapes from server names and values.
- [BASH] Sandbox auto-allow demanded approval on every run of many inline scripts (`python3 -c`, `node -e`) just because they contain `=`.
- Sessions/auth: compact or resume failing or crashing on a transcript with a malformed compaction marker or loop-wakeup entry; `CLAUDE_CODE_RESUME_INTERRUPTED_TURN` re-running a turn ended at `--max-turns`; `ANTHROPIC_AUTH_TOKEN` sessions never loading org policy; login refresh lock race; sign-in waiting forever; output content-filter blocks retried for minutes; a failing API request retried up to 21 times on streaming failures (non-streaming fallback now shares the retry budget); `set_model` leaving the built-in output-token limit and auto-compact window until restart; SSH prompts from worktree and /teleport fetches failing fast; /cost and SDK modelUsage wrong-model attribution; URL-password redaction (`@` / `%40`).
- Artifact tool: publish after rewind (Esc Esc) overwriting newer content; overwrite without re-read when an earlier read was cut short; conflict misreport after a server-error retry; /artifacts row dismiss unlinking the file.
- /ultrareview: worktree `core.longpaths`; credential files with a colon before the extension (`server:8443.key`); unusual file-name slowness; symbolic-ref branches refused; (Windows) home-rooted repo linked worktree; (WSL) colon/dot/space file names.
- /claude-api: eval runner writing through a planted symlink or hard link; max_tokens-truncated responses counted in score averages (now marked truncated and counted separately).
- Not plugin-facing: cloud compaction artifact refusal; first-reply latency (2.1.283 regression); remote-control --help chrome text; cloud environment list capped at 20; `claude agents` reply approving a pending command; `claude attach/logs/stop/respawn/rm` with alias-placed options; uploads-folder notice; vim Ctrl+G placeholder; approved Edit to a device file via IDE diff; `&nbsp;` rendering; transient fullscreen freeze.

### Improved
- [SUBAGENT] In auto mode, a subagent run ends as soon as it hands its report back to its caller, instead of taking extra turns that reach no one.
- [PLUGIN] Marketplace errors name why a git address is refused instead of citing enterprise policy; git-URL validation improved for plugins, marketplaces and the repository remote.
- [PERMS] Per-turn performance improved when many permission deny rules and MCP tools are configured.
- Bedrock/Vertex fall back to an older same-tier model instead of failing when an admin removes the default model; startup model checks remembered up to a day and send Claude Code identifying headers.
- /resume and `claude --resume` on a background-running session now open it; `claude --resume <id> "prompt"` sends the prompt as its next turn.
- SDK ping every 30 s during a non-streaming fallback with partial messages on.
- Artifact results suggest publishing in the same step as writing/editing; publish results use fewer tokens.
- Chrome native host reports the computer name; BMP/HEIC/HEIF/AVIF/TIFF previews where convertible.

### Changed
- [BASH] **Background Bash and PowerShell commands stop after a time limit — their `timeout` with `run_in_background`, default 30 min, max 2 h; Claude is notified when one is stopped.** Skills or agents that background long-running processes must expect the kill.
- [PLUGIN] MCP tools: a tool that sets its own `_meta['anthropic/alwaysLoad']` to false stays deferred even when its `--mcp-config`, Agent SDK or plugin server is set to `alwaysLoad`.
- [PLUGIN][REMOVED] **The MCP server name `widgets` is reserved in cloud sessions and on self-hosted runners: a server under it, or a close spelling such as `widgets_`, no longer loads — rename it.**
- [SETTINGS] Sessions behind a custom `ANTHROPIC_BASE_URL` use the 1M context window of models that have one (Opus 4.7+, Sonnet 5+, Fable); run `/autocompact 200k` if the gateway stops at 200K.
- [PERMS] `claude -p` and Python Agent SDK sessions on third-party providers or with telemetry off start in auto mode when no permission mode is configured (matching interactive sessions); `--permission-mode` still overrides.
- [SETTINGS] Team/Enterprise sessions, and sessions whose sign-in plan cannot be determined, withhold WebFetch until the organization policy loads if it failed at startup.
- /memory: Auto-memory can no longer be turned on from a background session or from a session one of the Claude Code tools started; turning it off still works.
- One-time auto-mode-default offer also appears on third-party providers and with telemetry off.
- Bedrock/Mantle/Claude Platform on AWS: a base URL with a non-default port includes the port in the SigV4-signed Host header.
- [PLUGIN] `claude mcp get` hides the command, arguments and environment values of stdio MCP servers provided by plugins; variable names still shown.
- [REMOVED] `/claude-api` can no longer be run from Remote Control clients.
- `/config chrome=true` now directs to the /config panel instead of enabling Claude in Chrome; `chrome=false` still disables.
- [SETTINGS][PERMS] **Sandbox settings: project settings can no longer widen or turn off an admin-required sandbox, replace the proxy behind a managed deny list, extend a strict allowlist, or reopen managed read-denies.**
- [SETTINGS][REMOVED] Windows: project and local settings `env` no longer set `ALLUSERSPROFILE`, `SystemDrive` or `CommonProgramFiles`; set them in user or managed settings instead.
- [SETTINGS] Code Review PR reviews and /ultrareview now run when `disableWorkflows` is on, unless the review machine has it set by MDM or the managed-settings file.
- /tasks folds background work Claude Code runs for itself under one "System tasks" row.
- /ultrareview macOS/Linux requires git 2.31 or newer; `--separate-git-dir` checkouts refused; partial clones upload as working-tree snapshots on git 2.31+; clones missing working-tree files refused on older git.
- [VSCode] Plugin options form in Manage plugins (installing a plugin with options asks for the unset ones; a gear edits them later); the dialog asks before removing a marketplace or turning off a plugin that the project `.claude/settings.json` enables; project-scoped plugin uninstall fix; on-demand diagnostics tool reading the Problems panel; ~25 UI fixes.
- [Cloud sessions] `MCP_DISCOVERY_CACHE=1` set in cloud environment variables (not a settings file) reuses connector tool lists after restart; other MCP servers are no longer cached and connect at startup; routine Run Now error text.
- [Claude Tag] DMs for Enterprise Standard/Usage-Based seats with Cowork; Default-model setting limited to usable models; fallback-model note persistence. [Code Review] org menu scrolling; check run says when REVIEW.md was not applied (very large PR, symlinked REVIEW.md).

---

## Cross-cutting watch list for this plugin (maintainer quick read)

1. [2.1.287] Claude Mods — a new plugin modification surface; this plugin ships none, but future capability decisions should weigh mod vs skill/agent/hook.
2. [2.1.287] Whole-tool `Bash` allow rules and allowing hooks now prompt on shell writes to protected files — check any shipped Bash permission guidance.
3. [2.1.285] Fork subagents inherit the parent permission mode and cannot exit plan mode; background Bash/PowerShell commands get a 30-min default / 2-h max time limit — relevant to any skill or agent that backgrounds processes.
4. [2.1.285/286] Plugin install surface changed: npm git/folder sources refused, id-collision installs refused, dependency installs registry-only — relevant only if distribution ever moves beyond the current git source.
5. [2.1.285] `widgets` MCP server name reserved in cloud/self-hosted sessions; project settings can no longer loosen admin sandbox settings.
6. [2.1.286] A skill named `verify` is auto-run before commits (except docs-only/tests-only) — this plugin has no skill with that name; naming one in the future would opt it into that behavior.
