# The Daily Paper — December 22, 2026

**OpenCode 2.6.7 Ships While Its Rust Twin Reaches Preview 7**

*The agent the lab runs all day published its first release since yesterday — persistent mode, Markdown session export, inline HTML previews — and raised the Code Mode shell-output cap to 1 MiB, a contract our plugins script against.*

_Upstream for the lab_

Edition: https://wink-.github.io/daily-paper/2026-12-22.html · Data: https://wink-.github.io/daily-paper/data/2026-12-22.json

Window: Dec 21, 12:00:03 UTC → Dec 22, 12:00:03 UTC

[OpenCode 2.6.7](https://github.com/anomalyco/opencode/releases/tag/v2.6.7) published at 10:06 UTC. Its own notes: the Persistent mode reaches more Responses-API models so the agent works to a verified result ([#74258](https://github.com/anomalyco/opencode/pull/74258)), sessions export to Markdown or JSON ([#74448](https://github.com/anomalyco/opencode/pull/74448)), and local HTML previews inline in Files ([#72714](https://github.com/anomalyco/opencode/pull/72714)).

Beneath the release, the machinery moved: the Code Mode output-cap raise to 1 MiB [merged](https://github.com/anomalyco/opencode/pull/74292) at 20:35 UTC, open in yesterday's edition and landed in this window. The standalone webfetch tool removal [merged](https://github.com/anomalyco/opencode/pull/74271) at 03:54 UTC on 21 December, before this window began: the previous window's news, as yesterday's edition reported. The Orchestrator trio ([#74075](https://github.com/anomalyco/opencode/pull/74075), [#74076](https://github.com/anomalyco/opencode/pull/74076), [#74077](https://github.com/anomalyco/opencode/pull/74077)) and the MITNC-1.0 license proposal ([#74174](https://github.com/anomalyco/opencode/pull/74174)) are still open.

The same repository published [opencode-native 0.1.0-preview.7](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.7), a Rust terminal client on the same server, with a quiet transcript and a 3×3 activity indicator. Everything the lab scripts against — output caps, tool lists, plugin slots — changed shape twice in one day; the re-run cost is minutes and the alternative is drift.

## Signals for us

- Convergence [claim] the Claude 5.6 generation landed in a day: the AI SDK merged the 5.6 models and models.dev filled with missing-model reports. [ours] re-pin lab inference, re-run plugin tests against it. [the AI SDK PR](https://github.com/vercel/ai/pull/26590)
- Motion [claim] Baku deleted blender-sys and libbaku, moving the daemon, commands and farm render child onto its native engine. [ours] the 3D dependency we watch is becoming standalone; read its new API shape before we plan around it. [the deletion PR](https://github.com/anomalyco/baku/pull/454)
- Number [claim] Google says agents spend 40–60% of their token budget finding code, and its open-sourced SpannerCG cut input tokens up to 50% in internal benchmarks. [ours] a number we can re-measure on our own sessions this week. [card 13](https://x.com/mark_k/status/2134987138684899572)
- Use [claim] Vercel's AI SDK wave released @ai-sdk/harness-opencode 2.0.10 and 2.0.11 in one evening, alongside Claude Code, Codex and Cursor harnesses. [ours] a maintained bridge from our agent keeps shipping; read what it exposes before writing glue. [2.0.11](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.11)
- Price [claim] one 3D generation job cost $3.2 on Gemini Helium against $38 on astra, at the author's own numbers. [ours] the model-price spread decides which models a 3D pipeline pins; re-measure before pricing Baku-adjacent work. [card 12](https://x.com/JamesMalsawm/status/2134838768242663857)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 110 public repos scanned · 24 pushed in the window · 0 new
- 1129 commits on default branches
- 1247 pull requests opened · 1105 merged
- 480 issues opened · 15 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [opencode](https://github.com/anomalyco/opencode) | 440 | 501 | 440 | 210 | 2 |
| [rune](https://github.com/anomalyco/rune) | 378 | 398 | 378 | 98 | 0 |
| [models.dev](https://github.com/anomalyco/models.dev) | 116 | 141 | 116 | 17 | 0 |
| [darkline](https://github.com/anomalyco/darkline) | 56 | 70 | 58 | 14 | 4 |
| [hex](https://github.com/anomalyco/hex) | 26 | 29 | 26 | 26 | 0 |
| [browse (README)](https://github.com/anomalyco/browse) | 20 | 23 | 20 | 26 | 0 |
| [baku](https://github.com/anomalyco/baku) | 17 | 16 | 17 | 3 | 0 |
| [psychoscript](https://github.com/anomalyco/psychoscript) | 14 | 14 | 14 | 1 | 0 |
| [nightmail (README)](https://github.com/anomalyco/nightmail) | 10 | 10 | 10 | 4 | 0 |
| [tear](https://github.com/anomalyco/tear) | 8 | 20 | 8 | 52 | 0 |
| [thorn (README)](https://github.com/anomalyco/thorn) | 8 | 0 | 0 | 0 | 1 |
| [thorn-packages (README)](https://github.com/anomalyco/thorn-packages) | 6 | 0 | 0 | 0 | 0 |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | 5 | 6 | 5 | 6 | 3 |
| [wrath](https://github.com/anomalyco/wrath) | 5 | 3 | 5 | 0 | 0 |
| [crypt](https://github.com/anomalyco/crypt) | 5 | 4 | 5 | 11 | 4 |
| [casket (README)](https://github.com/anomalyco/casket) | 4 | 0 | 0 | 1 | 0 |
| [spaceman](https://github.com/anomalyco/spaceman) | 3 | 3 | 3 | 6 | 0 |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | 0 | 0 | 0 | 0 |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 2 | 0 | 0 | 0 | 0 |
| [thermite](https://github.com/anomalyco/thermite) | 2 | 0 | 0 | 0 | 1 |
| [isocast](https://github.com/anomalyco/isocast) | 1 | 6 | 0 | 4 | 0 |
| [opentui-index](https://github.com/anomalyco/opentui-index) | 1 | 0 | 0 | 0 | 0 |
| [deadbolt](https://github.com/anomalyco/deadbolt) | 0 | 3 | 0 | 1 | 0 |
| [radiant](https://github.com/anomalyco/radiant) | — | — | — | — | — |

### Anomaly Watch — OpenCode & Rune

- 2.6.7, in Its Own WordsPersistent mode on more models "keeping the agent working through a task to a verified result" ([#74258](https://github.com/anomalyco/opencode/pull/74258)), Markdown/JSON session export ([#74448](https://github.com/anomalyco/opencode/pull/74448)), inline HTML previews in Files ([#72714](https://github.com/anomalyco/opencode/pull/72714)), and screen-reader work across the desktop app.opencode · [v2.6.7](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)Why it matters the lab runs 2.6.x daily; export and previews change what our tooling can read back from a session.
- The Rust Client's Seventh Previewopencode-native 0.1.0-preview.7 adds a quiet, prose-first transcript with a single live activity line, and states plainly which platforms were actually run. A second front-end on one server is an architecture claim: the interface is swappable.opencode · [preview.7](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.7)Why it matters if the Rust client stabilizes, our TUI-facing assumptions get a second consumer to stay honest against.
- Code Mode Settles; the Big Proposals Don'tMerged in this window: the 1 MiB Code Mode shell-output cap ([#74292](https://github.com/anomalyco/opencode/pull/74292)). The webfetch removal ([#74271](https://github.com/anomalyco/opencode/pull/74271)) had merged at 03:54 UTC on 21 December, before the window began. Still open after two days: the Orchestrator trio ([#74075](https://github.com/anomalyco/opencode/pull/74075)–[#74077](https://github.com/anomalyco/opencode/pull/74077)) and the MITNC-1.0 license proposal ([#74174](https://github.com/anomalyco/opencode/pull/74174)).opencode · 1 merged, 4 openWhy it matters our automation reads output caps and fetches pages by URL; the cap moved this window, the fetch tool the window before.
- Rune Spends the Day on Allocation378 merged PRs are dominated by performance: SWAR scans for zstd and SVG ([#11606](https://github.com/anomalyco/rune/pull/11606), [#11592](https://github.com/anomalyco/rune/pull/11592)), AVIF and YUV chroma work ([#11608](https://github.com/anomalyco/rune/pull/11608), [#11601](https://github.com/anomalyco/rune/pull/11601)), pooled scratch buffers across text and kit-core.rune · 378 merged of 398 openedWhy it matters Rune renders every plugin surface we build on; its frame budget is our frame budget.
- Isocast Wants Agents to Run the ShowA self-described "free, open-source OBS alternative for Mac" — every source recorded as its own file, CLI and MCP control, Rust on Apple silicon — opened "Isocast 0.0.12: agents can run a show, with history and undo" ([#363](https://github.com/anomalyco/isocast/pull/363), open) plus setup checkpoints ([#362](https://github.com/anomalyco/isocast/pull/362), open), and packaging asks for Homebrew, Scoop, WinGet, AppImage ([#364](https://github.com/anomalyco/isocast/issues/364)–[#366](https://github.com/anomalyco/isocast/issues/366)).isocast · 1 commit, 6 PRs opened, 4 issuesWhy it matters an MCP-controlled studio is a computer-use target the lab could drive from opencode.

### Anomaly Watch — Releases & PRs

- Darkline's PDF Engine Gets Fast and Small[1.5.1](https://github.com/anomalyco/darkline/releases/tag/v1.5.1) ships streaming Flate image reduction, parallel Deflate and 64-bit xref fixes for 2 GB files; [1.5.0](https://github.com/anomalyco/darkline/releases/tag/v1.5.0) adds cross-tab copy-paste, drawing tools and auto-reload. Two iOS betas landed with them.darkline · 4 releases, 70 PRs opened, 58 merged
- Crypt Keeps Its Daily Cadence[v0.2.4](https://github.com/anomalyco/crypt/releases/tag/v0.2.4) through [v0.2.7](https://github.com/anomalyco/crypt/releases/tag/v0.2.7) between 12:36 and 18:30 UTC — the second consecutive day of four releases, after yesterday's v0.2.0–v0.2.3.crypt · 4 releases, 11 issues
- Thermite Seals Secrets Out of Its Drivers[v0.0.6](https://github.com/anomalyco/thermite/releases/tag/v0.0.6): plugin drivers now run with PsychoScript VM labels for secrets — unsupported operations on a secret handle fail closed with TypeError — and base64/hex transforms run host-side so secret bytes never enter the driver VM.thermite · 1 releaseWhy it matters fail-closed secret handling in a plugin VM is the exact property proofkit wants.
- Mobile Builds and a Thorn Tagopencode-mobile published iOS [v0.575.6](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.575.6), iOS [v0.575.2](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.575.2) and Android [v0.9.14](https://github.com/anomalyco/opencode-mobile/releases/tag/android%2Fv0.9.14); thorn tagged [v0.3.9](https://github.com/anomalyco/thorn/releases/tag/v0.3.9) with a README refresh ([5b01358](https://github.com/anomalyco/thorn/commit/5b01358f84c730fc45e4890412fd8c5b7bfe58a5)).opencode-mobile, thorn · 4 releases

### Anomaly Watch — Tools & Libraries

- Baku Cuts Blender Out Entirely"Port tear, ba-bench and test suites to NativeEngine and delete blender-sys / libbaku" ([#454](https://github.com/anomalyco/baku/pull/454), merged), the daemon, commands and farm child on the native engine ([#448](https://github.com/anomalyco/baku/pull/448)), and the bundled Cycles worker in the CLI and SDK ([#444](https://github.com/anomalyco/baku/pull/444)).baku · 17 commits, 17 mergedWhy it matters the lab's 3D path no longer needs Blender installed; the SDK split changes how we would call it.
- models.dev Becomes the 5.6 Switchboard116 commits of catalog sync, with Claude Opus 5.6 and Sonnet 5.6 added for several providers ([#17600](https://github.com/anomalyco/models.dev/pull/17600)) — while issue reports ask for the same models on Bedrock ([#17562](https://github.com/anomalyco/models.dev/issues/17562), open) and flag outdated providers ([#17626](https://github.com/anomalyco/models.dev/issues/17626), open).models.dev · 141 PRs opened, 116 merged, 17 issuesWhy it matters opencode reads this catalog; what is missing here is missing in our model list.
- Browse and Hex Polish the Capture Pathbrowse: fresh snapshots on stale-ref errors behind a Labs toggle ([#679](https://github.com/anomalyco/browse/pull/679)), press-and-hold ([#666](https://github.com/anomalyco/browse/pull/666)), one-at-a-time MCP calls per tab ([#678](https://github.com/anomalyco/browse/pull/678)). hex: 26 commits on screenshots, HUD and recordings, plus Indonesian dictation and an Italian interface.browse, hex · README refresh ([a256cc5](https://github.com/anomalyco/browse/commit/a256cc5386c6767eb91d13764ee1e2b7503a3d51))
- Nightmail and Tear Grind the Edgesnightmail: hosted sends now answer senders written as Name <address> ([#1472](https://github.com/anomalyco/nightmail/pull/1472)), transactions survive pooled connections ([#1462](https://github.com/anomalyco/nightmail/pull/1462)). tear opened 52 issues in its compatibility sweep — the tracking issue ([#329](https://github.com/anomalyco/tear/issues/329), open) orders the queue.nightmail, tear · 18 commits between them

### Anomaly Watch — Upstream for Our Lab

- The Plugin Surface the Lab Loads ThroughOpen PRs: a one-time toast when an enabled plugin fails to start ([#74863](https://github.com/anomalyco/opencode/pull/74863)), and refusing packages that reuse guarded plugin IDs ([#75105](https://github.com/anomalyco/opencode/pull/75105)). A third — passing the new value to GUI plugin Store value-changed listeners ([#74977](https://github.com/anomalyco/opencode/pull/74977)) — closed without merging mid-window.opencode · 2 open, 1 closed unmergedWhy it matters proofkit loads, fails and registers through exactly these paths.
- A Voice Front Door, Proposed"Call a session by voice with local speech models" is open as [#75130](https://github.com/anomalyco/opencode/pull/75130), with the matching feature request at [#75129](https://github.com/anomalyco/opencode/issues/75129) (open) — local speech models, no cloud round trip.opencode · PR + issue openWhy it matters the lab already runs local transcription; this is the same idea pointed at the agent.

### Anomaly Watch — What to Watch

- The Orchestrator trio and the license proposal have been open for two days; whichever merges first changes how the lab wires multi-step work — or how it may redistribute opencode at all.
- radiant pushed with no default-branch commits, and homebrew-tap's two were packaging — the thorn 0.3.9 formula and opencode-v2 at 2.6.7; re-check tomorrow.
- Strobe and OpenTUI did not push in the window; opentui-index did (1 commit). The Rune pin numbers in opencode keep falling elsewhere — watch whether the perf campaign reaches the TUI's first frame again.
- Re-check tomorrow: whether isocast's agents-run-a-show PR ([#363](https://github.com/anomalyco/isocast/pull/363)) merges, and whether models.dev's 5.6 rows fill in.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 248 public repos scanned · 22 pushed in the window · 0 new
- 149 commits on default branches
- 213 pull requests opened · 161 merged
- 39 issues opened · 146 releases published, 137 of them the AI SDK monorepo wave

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [eve](https://github.com/vercel/eve) | 58 | 55 | 58 | 9 | 5 |
| [ai](https://github.com/vercel/ai) | 34 | 66 | 45 | 16 | 137 |
| [next.js](https://github.com/vercel/next.js) | 23 | 37 | 22 | 4 | 0 |
| [turborepo](https://github.com/vercel/turborepo) | 13 | 8 | 13 | 1 | 1 |
| [streamdown](https://github.com/vercel/streamdown) | 7 | 6 | 7 | 2 | 0 |
| [chat](https://github.com/vercel/chat) | 3 | 3 | 3 | 2 | 0 |
| [flags](https://github.com/vercel/flags) | 2 | 12 | 4 | 0 | 0 |
| [workflow](https://github.com/vercel/workflow) | 2 | 10 | 2 | 2 | 0 |
| [storage](https://github.com/vercel/storage) | 2 | 1 | 2 | 0 | 1 |
| [sandbox](https://github.com/vercel/sandbox) | 1 | 2 | 1 | 0 | 0 |
| [vercel-rs](https://github.com/vercel/vercel-rs) | 1 | 1 | 1 | 0 | 0 |
| [sdk (README)](https://github.com/vercel/sdk) | 1 | 1 | 1 | 0 | 1 |
| [vercel-plugin](https://github.com/vercel/vercel-plugin) | 1 | 0 | 1 | 0 | 0 |
| [terraform-provider-vercel](https://github.com/vercel/terraform-provider-vercel) | 1 | 1 | 1 | 0 | 1 |
| [board](https://github.com/vercel/board) | 0 | 1 | 0 | 2 | 0 |
| [nomad](https://github.com/vercel/nomad) | 0 | 3 | 0 | 0 | 0 |
| [vercel-py](https://github.com/vercel/vercel-py) | 0 | 4 | 0 | 0 | 0 |
| [vercel](https://github.com/vercel/vercel) | 0 | 1 | 0 | 1 | 0 |
| [examples](https://github.com/vercel/examples) | 0 | 1 | 0 | 0 | 0 |
| [vercel-go](https://github.com/vercel/vercel-go) | — | — | — | — | — |
| [academy-starters](https://github.com/vercel/academy-starters) | — | — | — | — | — |
| [swr-site](https://github.com/vercel/swr-site) | — | — | — | — | — |

### Vercel Watch — Next.js, Turborepo & AI SDK

- The AI SDK Adds the 5.6 Models — Three Times Over"feat(anthropic): add the 5.6 models" merged on three lines ([#26590](https://github.com/vercel/ai/pull/26590), [#26591](https://github.com/vercel/ai/pull/26591), [#26592](https://github.com/vercel/ai/pull/26592)), with strict tool schemas adapted for Claude 5.6 ([#26609](https://github.com/vercel/ai/pull/26609)) and GPT-Live-1.2 plus speechEagerness ([#26587](https://github.com/vercel/ai/pull/26587)). Async client tools stream real outputs mid-loop ([#26481](https://github.com/vercel/ai/pull/26481)).ai · 137 releases, 45 merged, [ai@7.1.17](https://github.com/vercel/ai/releases/tag/ai%407.1.17)
- Next.js Pushes 23 Commits, Publishes NothingA buffered sendResponse fast path ([#103640](https://github.com/vercel/next.js/pull/103640), merged), cross-language LTO enabled ([#98001](https://github.com/vercel/next.js/pull/98001)) then disabled on macOS to fix canary builds ([#103693](https://github.com/vercel/next.js/pull/103693)), and Turbopack chunk-group fixes ([#103691](https://github.com/vercel/next.js/pull/103691)). No release in the window — canary.28 published Dec 20, 23:41 UTC, before it began.next.js · 22 merged, 4 issues
- Turborepo Bans Direct Env Access[v2.11.18-canary.1](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.1) carries a clippy rule banning direct process-environment access ([#15558](https://github.com/vercel/turborepo/pull/15558)), PTY resize on pane changes ([#15564](https://github.com/vercel/turborepo/pull/15564)), and pnpm catalog parsing fixes.turborepo · 1 release, 13 merged

### Vercel Watch — Releases & PRs

- eve published five releases to 1.24.0: workflow() returnable from defineDynamic() ([#8129](https://github.com/vercel/eve/pull/8129), merged), default per-turn step limit raised 50 → 200 ([#8191](https://github.com/vercel/eve/pull/8191), merged), and MCP tool allowlists, server instructions and authored titles ([#8174](https://github.com/vercel/eve/pull/8174), [#8175](https://github.com/vercel/eve/pull/8175), [#8176](https://github.com/vercel/eve/pull/8176)).
- Housekeeping releases: [sdk v1.28.80](https://github.com/vercel/sdk/releases/tag/v1.28.80) with [#478](https://github.com/vercel/sdk/pull/478) (1.28.81) already open, [@vercel/blob@3.0.1](https://github.com/vercel/storage/releases/tag/%40vercel%2Fblob%403.0.1), [terraform-provider v5.33.4](https://github.com/vercel/terraform-provider-vercel/releases/tag/v5.33.4).
- workflow merged a spec_version drift fix ([#6223](https://github.com/vercel/workflow/pull/6223)) and a hooks-tab fix ([#6183](https://github.com/vercel/workflow/pull/6183)) but published no release; sandbox merged its image-refresh PR ([#586](https://github.com/vercel/sandbox/pull/586)).

### Vercel Watch — Tools & Libraries

- Flags Learns Build-Time ImportsA Vite and Vitest plugin for .flags imports merged ([#782](https://github.com/vercel/flags/pull/782)) along with import-size reporting ([#786](https://github.com/vercel/flags/pull/786)); eight more PRs opened in the window — the SDK is becoming a build-step citizen.flags · 12 PRs opened, 4 merged
- Streamdown Hardens Streaming MarkdownMermaid diagrams get rehype-harden URL restrictions ([#840](https://github.com/vercel/streamdown/pull/840)), code blocks stay incomplete until the real closing fence ([#851](https://github.com/vercel/streamdown/pull/851)), and highlighters reload after failure ([#852](https://github.com/vercel/streamdown/pull/852)).streamdown · 7 merged
- Chat Gains Tool Filters; Board Hits a Version Skewchat merged tool include/exclude filters ([#1378](https://github.com/vercel/chat/pull/1378)) and mentionsBot with toMarkdown() ([#1377](https://github.com/vercel/chat/pull/1377)). board took no commits; an open issue reports CLI 68.5.0 updating grants via PATCH while board 0.87.1 serves only POST ([#1154](https://github.com/vercel/board/issues/1154), open).chat, board · 3 merged, 2 issues

### Vercel Watch — Leading edge for us

- The OpenCode Harness Kept Shipping Through the Wave@ai-sdk/harness-opencode released [2.0.10](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.10) and [2.0.11](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.11) hours apart, while the harness family gained providerOptions passthrough ([#26578](https://github.com/vercel/ai/pull/26578)) and Claude Code turn-ending via providerOptions.claudeCode.endTurn ([#26614](https://github.com/vercel/ai/pull/26614)). Our inference, from the release list: opencode is a maintained first-class backend there; worth reading the harness README before any lab glue is written.ai · 2 harness-opencode releases
- Code Mode's Failure Modes Are Our CanaryTwo open issues report code-mode tool signatures rendering unknown through $ref and union hops ([#26556](https://github.com/vercel/ai/issues/26556), [#26557](https://github.com/vercel/ai/issues/26557)). The lab scripts tools-as-code the same way; their edge cases are where ours will bite. Gateway quirks surfaced too: Token Pass cache misses ([#26561](https://github.com/vercel/ai/issues/26561)) and 413s on small webp ([#26562](https://github.com/vercel/ai/issues/26562)), both open.ai · 16 issues opened

### Vercel Watch — What to Watch

- Version skew is the day's Vercel lesson: an open issue reports @ai-sdk/harness-claude-code 2.0.11 pinning a Claude Code that does not recognize the 5.6 models ([#26624](https://github.com/vercel/ai/issues/26624), open); eve's container scans trip on a bundled parse5 CVE ([#8199](https://github.com/vercel/eve/issues/8199), open). Pin lists need a re-check after every wave.
- vercel-rs merged "feat(sandbox): snapshots" ([#46](https://github.com/vercel/vercel-rs/pull/46)) and opened [#72](https://github.com/vercel/vercel-rs/pull/72); vercel-py opened four PRs with none merged — both SDKs are mid-motion; re-check when snapshots land in the SDKs.
- Re-check tomorrow: whether the next.js canary train publishes into a window at last, and whether code-mode's unknown signatures get a fix.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 175 public repos scanned · 58 pushed in the window · 0 new
- 151 commits on default branches
- 89 pull requests opened · 103 merged
- 36 issues opened · 11 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [framework](https://github.com/laravel/framework) | 21 | 27 | 22 | 0 | 0 |
| [cloud-starter-kits](https://github.com/laravel/cloud-starter-kits) | 13 | 0 | 0 | 0 | 0 |
| [cloud-cli](https://github.com/laravel/cloud-cli) | 13 | 7 | 10 | 0 | 1 |
| [head](https://github.com/laravel/head) | 9 | 2 | 8 | 0 | 1 |
| [terraform-provider-laravel](https://github.com/laravel/terraform-provider-laravel) | 8 | 3 | 8 | 0 | 1 |
| [passkeys](https://github.com/laravel/passkeys) | 6 | 8 | 4 | 0 | 1 |
| [moat](https://github.com/laravel/moat) | 6 | 0 | 3 | 0 | 1 |
| [baton](https://github.com/laravel/baton) | 6 | 3 | 4 | 0 | 1 |
| [maestro](https://github.com/laravel/maestro) | 5 | 2 | 2 | 0 | 0 |
| [multiplex (README)](https://github.com/laravel/multiplex) | 5 | 4 | 4 | 0 | 1 |
| [doctor (README)](https://github.com/laravel/doctor) | 5 | 0 | 4 | 0 | 1 |
| [octane](https://github.com/laravel/octane) | 3 | 3 | 3 | 0 | 0 |
| [docs](https://github.com/laravel/docs) | 3 | 5 | 3 | 0 | 0 |
| [vite-plugin-wayfinder](https://github.com/laravel/vite-plugin-wayfinder) | 3 | 2 | 1 | 0 | 1 |
| [ai](https://github.com/laravel/ai) | 2 | 1 | 1 | 0 | 1 |
| [boost](https://github.com/laravel/boost) | 2 | 2 | 2 | 0 | 0 |
| [go](https://github.com/laravel/go) | 2 | 2 | 2 | 0 | 0 |
| [go-framework](https://github.com/laravel/go-framework) | 2 | 1 | 2 | 16 | 0 |
| [reverb](https://github.com/laravel/reverb) | 2 | 0 | 2 | 0 | 0 |
| [later](https://github.com/laravel/later) | 2 | 0 | 2 | 0 | 0 |
| [browser-kit-testing](https://github.com/laravel/browser-kit-testing) | 1 | 1 | 1 | 0 | 0 |
| [precognition](https://github.com/laravel/precognition) | 1 | 1 | 1 | 0 | 0 |
| [vue-starter-kit](https://github.com/laravel/vue-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [react-starter-kit](https://github.com/laravel/react-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [livewire-starter-kit](https://github.com/laravel/livewire-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [svelte-starter-kit](https://github.com/laravel/svelte-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [folio](https://github.com/laravel/folio) | 1 | 1 | 1 | 0 | 0 |
| [cloud-starter-laravel-rust](https://github.com/laravel/cloud-starter-laravel-rust) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-go](https://github.com/laravel/cloud-starter-laravel-go) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-svelte](https://github.com/laravel/cloud-starter-laravel-svelte) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-react](https://github.com/laravel/cloud-starter-laravel-react) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-livewire](https://github.com/laravel/cloud-starter-laravel-livewire) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-vue](https://github.com/laravel/cloud-starter-laravel-vue) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel](https://github.com/laravel/cloud-starter-laravel) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nuxt](https://github.com/laravel/cloud-starter-nuxt) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nextjs](https://github.com/laravel/cloud-starter-nextjs) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-rails](https://github.com/laravel/cloud-starter-rails) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-astro](https://github.com/laravel/cloud-starter-astro) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-express](https://github.com/laravel/cloud-starter-express) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-fastapi](https://github.com/laravel/cloud-starter-fastapi) | 1 | 0 | 0 | 0 | 0 |
| [blank-livewire-starter-kit](https://github.com/laravel/blank-livewire-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [blank-vue-starter-kit](https://github.com/laravel/blank-vue-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [blank-svelte-starter-kit](https://github.com/laravel/blank-svelte-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [blank-react-starter-kit](https://github.com/laravel/blank-react-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [rust-framework](https://github.com/laravel/rust-framework) | 1 | 2 | 1 | 15 | 0 |
| [pail](https://github.com/laravel/pail) | 1 | 1 | 1 | 0 | 0 |
| [sanctum](https://github.com/laravel/sanctum) | 1 | 1 | 1 | 0 | 0 |
| [converse](https://github.com/laravel/converse) | 1 | 1 | 1 | 0 | 0 |
| [vapor-cli](https://github.com/laravel/vapor-cli) | 1 | 1 | 1 | 0 | 0 |
| [rust](https://github.com/laravel/rust) | 1 | 1 | 1 | 4 | 0 |
| [chisel](https://github.com/laravel/chisel) | 1 | 0 | 1 | 0 | 0 |
| [cashier-stripe](https://github.com/laravel/cashier-stripe) | 1 | 0 | 1 | 0 | 0 |
| [passport](https://github.com/laravel/passport) | 1 | 0 | 1 | 0 | 0 |
| [bootcamp.laravel.com](https://github.com/laravel/bootcamp.laravel.com) | 0 | 1 | 0 | 0 | 0 |
| [nova-devtool](https://github.com/laravel/nova-devtool) | 0 | 4 | 4 | 0 | 0 |
| [telescope](https://github.com/laravel/telescope) | 0 | 1 | 0 | 0 | 0 |
| [mcp](https://github.com/laravel/mcp) | 0 | 1 | 0 | 1 | 0 |
| [pao](https://github.com/laravel/pao) | 0 | 0 | 0 | 0 | 1 |

### Laravel Watch — Framework & Core Packages

- framework 13.x Hoards Its Wins; 14.x Clears the Attic13.x caches trait boot methods across model reboots ([#63032](https://github.com/laravel/framework/pull/63032)), per-abstract resolving callbacks ([#63071](https://github.com/laravel/framework/pull/63071)) and NumberFormatter instances ([#63040](https://github.com/laravel/framework/pull/63040)), and builds terminable middleware only when terminating ([#63075](https://github.com/laravel/framework/pull/63075)). 14.x removes Bootstrap 3 and Semantic UI pagination views ([#63031](https://github.com/laravel/framework/pull/63031)) and fails tests that leak transactions ([#63063](https://github.com/laravel/framework/pull/63063)).framework · 22 merged, 27 openedWhy it matters these are boot-path and container wins our work app inherits on the next 13.x bump, our inference from the PR titles.
- Escaping Fixes Line Up, UnmergedOpen PRs would escape action text in notification mail subcopy ([#63091](https://github.com/laravel/framework/pull/63091) 13.x, [#63090](https://github.com/laravel/framework/pull/63090) 12.x) and @class, @style, @method attribute values ([#63093](https://github.com/laravel/framework/pull/63093), [#63092](https://github.com/laravel/framework/pull/63092)), plus a cursorPaginate() duplicate-rows fix with orWhere ([#63096](https://github.com/laravel/framework/pull/63096)).framework · 5 open, in-windowWhy it matters when they merge, both maintained lines change rendered output; our app uses mail and Blade attributes daily, our inference.
- laravel/ai Ships v1.7.0[v1.7.0](https://github.com/laravel/ai/releases/tag/v1.7.0) adds a Bedrock conversation cache point ([#1276](https://github.com/laravel/ai/pull/1276)), agent guidance ([#1296](https://github.com/laravel/ai/pull/1296)) and plain provider file IDs in store fake assertions ([#1295](https://github.com/laravel/ai/pull/1295)).ai · 1 release, 1 merged in windowWhy it matters the AI package our stack calls gained cache and guidance controls; worth reading before our next agent endpoint, our inference.
- mcp's OAuth Metadata Stumbles on %2FAn open issue reports the OAuth authorization-server metadata route 500s on an encoded trailing slash ([#450](https://github.com/laravel/mcp/issues/450)), with the fix open as [#451](https://github.com/laravel/mcp/pull/451).mcp · 1 issue, 1 PR, both openWhy it matters our MCP endpoints sit behind OAuth metadata discovery; a one-character URL breaks discovery, our inference.

### Laravel Watch — Releases & PRs

- Eleven releases: [head v0.4.0](https://github.com/laravel/head/releases/tag/v0.4.0) (Twitter player cards [#31](https://github.com/laravel/head/pull/31), JSON-LD @graph [#30](https://github.com/laravel/head/pull/30)), [cloud-cli v0.8.18](https://github.com/laravel/cloud-cli/releases/tag/v0.8.18) (model-gateway sync [#113](https://github.com/laravel/cloud-cli/pull/113)), [baton v0.1.6](https://github.com/laravel/baton/releases/tag/v0.1.6), [passkeys v0.4.2](https://github.com/laravel/passkeys/releases/tag/v0.4.2), [multiplex v0.4.6](https://github.com/laravel/multiplex/releases/tag/v0.4.6), [doctor v0.1.1](https://github.com/laravel/doctor/releases/tag/v0.1.1), [terraform-provider v1.15.0](https://github.com/laravel/terraform-provider-laravel/releases/tag/v1.15.0), [pao v1.1.7](https://github.com/laravel/pao/releases/tag/v1.1.7), [moat v1.0.10](https://github.com/laravel/moat/releases/tag/v1.0.10), [vite-plugin-wayfinder v0.1.12](https://github.com/laravel/vite-plugin-wayfinder/releases/tag/v0.1.12).
- cloud-cli merged ten, including taking a pasted redirect URL when the browser is on another machine ([#119](https://github.com/laravel/cloud-cli/pull/119)) and a mutation audit ([#123](https://github.com/laravel/cloud-cli/pull/123)). nova-devtool switched lodash for es-toolkit ([#125](https://github.com/laravel/nova-devtool/pull/125)) and enabled Laravel Prompts by default ([#124](https://github.com/laravel/nova-devtool/pull/124)).
- octane merged RoadRunner union/intersection return-type handling ([#1204](https://github.com/laravel/octane/pull/1204)) and the log manager's root app ([#1205](https://github.com/laravel/octane/pull/1205)); boost merged destructive-database guidance ([#1130](https://github.com/laravel/boost/pull/1130)) and trimmed guidelines to rules that change agent behavior ([#1124](https://github.com/laravel/boost/pull/1124)).

### Laravel Watch — Tools & Libraries

- The Rust and Go Ports Run Bug Sweepsrust-framework opened 15 issues and go-framework 16 in a day. The AI-shaped ones stand out: a tool call fixed by repair_tool_call runs without its approval check ([#1360](https://github.com/laravel/rust-framework/issues/1360), open); go's AI SDK merges streamed tool calls that carry no index ([#782](https://github.com/laravel/go-framework/issues/782), open) and reports a cut-off stream as finished ([#781](https://github.com/laravel/go-framework/issues/781), open); two overlapping routes stop the boot ([#787](https://github.com/laravel/go-framework/issues/787), open).rust-framework, go-framework · 31 issues between them
- Steady Core Packagesreverb fixed stale-connection channel pruning ([#432](https://github.com/laravel/reverb/pull/432)) and Redis presence on PHP 8.6 ([#433](https://github.com/laravel/reverb/pull/433)); cashier-stripe now fetches every page of invoice payments ([#1902](https://github.com/laravel/cashier-stripe/pull/1902)); passport resolves the resource server only when a bearer token is validated ([#1976](https://github.com/laravel/passport/pull/1976)); sanctum's push was CI-only.reverb, cashier-stripe, passport · 5 merges
- Docs Follow the CodePasskeys in starter kits documented ([#11535](https://github.com/laravel/docs/pull/11535), merged) and lockForNoKeyUpdate ([#11548](https://github.com/laravel/docs/pull/11548), merged); open PRs would warn that @lang and @choice do not escape output ([#11551](https://github.com/laravel/docs/pull/11551), [#11552](https://github.com/laravel/docs/pull/11552)).docs · 3 merged, 2 open

### Laravel Watch — For our Laravel app

- The Merge Set Our Next Bump InheritsCashier invoice pagination ([#1902](https://github.com/laravel/cashier-stripe/pull/1902)), reverb's pruning and PHP 8.6 fixes ([#432](https://github.com/laravel/reverb/pull/432), [#433](https://github.com/laravel/reverb/pull/433)), passport's lazy resource-server resolution ([#1976](https://github.com/laravel/passport/pull/1976)) and octane's RoadRunner type handling ([#1204](https://github.com/laravel/octane/pull/1204)) are all merged on the lines a work app runs. Our inference, checked against the PR titles: each is a drop-in on the next package bump; none changes an API we call.4 packages · 5 merged PRs
- Baton Is Becoming Laravel Cloud's Handsbaton v0.1.6 waits up to two seconds for piped input ([#28](https://github.com/laravel/baton/pull/28)) and cloud-cli now bumps @laravel/baton directly ([#125](https://github.com/laravel/cloud-cli/pull/125)) — the CLI's agent-facing tool is versioned and pinned like a dependency, our inference from the merge list.baton, cloud-cli · 2 releases

### Laravel Watch — What to Watch

- horizon, pulse, nightwatch and telescope's default branch stayed quiet in the window (telescope took one dependency PR, open); re-check tomorrow before assuming drift.
- The Rust/Go ports' sweeps are the loudest signal of where the rewrites hurt; re-check weekly on the AI tool-call fixes ([#1360](https://github.com/laravel/rust-framework/issues/1360), [#782](https://github.com/laravel/go-framework/issues/782)).
- Re-check before our next MCP deploy: whether the OAuth metadata fix ([#451](https://github.com/laravel/mcp/pull/451)) merges.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 113 public repositories in the listing; 20 forks, left out of every count, none pushed in the window
- 4 public repositories active in the window, 1 of them new
- 48 commits on default branches
- 11 pull requests opened · 10 merged · 1 closed without merging
- 0 issues opened · 0 releases in his own repositories

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [cad-workshop (README)](https://github.com/wink-/cad-workshop) | 23 | 5 | 4 | 0 | 0 |
| [engine-pattern (README)](https://github.com/wink-/engine-pattern) | 13 | 2 | 2 | 0 | 0 |
| [daily-paper (README)](https://github.com/wink-/daily-paper) | 11 | 4 | 4 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- engine-pattern: A New Public LaboratoryCreated at 00:20 UTC — "bounded browser replay/accessibility experiment (no new UI engine)". Two PRs merged in its first hours: an ubuntu-22.04 runner for sandboxed preflight ([#1](https://github.com/wink-/engine-pattern/pull/1)) and M1–M3: a hybrid WebGL2 fixture, Arm A H2/H3/H7 verification and an H5 benchmark ([#2](https://github.com/wink-/engine-pattern/pull/2)). Oracle Lab wrote 11 of its 13 commits; the README landed twice ([ea24e6f](https://github.com/wink-/engine-pattern/commit/ea24e6f3ebcdbf3913ce013152f8f46705707f6f)).engine-pattern · new, 13 commits, 2 merged
- cad-workshop's Imperial Week ContinuesTwenty-three commits: an English-unit board library with inch/foot filters, woodshop DFM warnings, Imperial defaults, and a 3D part viewer emitting standalone model.html. Rob Winkky wrote 12, CAD Workshop 9, Antigravity 2. The README churned five times ([ca813bb](https://github.com/wink-/cad-workshop/commit/ca813bbea56be27e91cb174a20482780299a2931)).cad-workshop · 23 commits, 4 of 5 PRs merged
- daily-paper Gains Its Third OrganizationEleven commits shipped Laravel Watch ([#13](https://github.com/wink-/daily-paper/pull/13), merged 18:07 UTC) — this edition is the first brief with it — plus five corrections to yesterday's edition ([#10](https://github.com/wink-/daily-paper/pull/10)), the six-check editor prompt ([#11](https://github.com/wink-/daily-paper/pull/11)) and Markdown link placement ([#12](https://github.com/wink-/daily-paper/pull/12)).daily-paper · 11 commits, 4 merged
- Twitter-bookmarks: Last Night's ArchiveThe nightly commit landed under Rob's own name: "Bookmarks for 2026-12-21 (14 posts)" — [f2a87cd](https://github.com/wink-/Twitter-bookmarks/commit/f2a87cd1caebe8a61e4176bffbe9955f92dead29) — the 14 cards this edition digests below.Twitter-bookmarks · 1 commit

### Rob's GitHub — Shipped & merged

- Ten of eleven pull requests merged. cad-workshop: [#5](https://github.com/wink-/cad-workshop/pull/5), [#6](https://github.com/wink-/cad-workshop/pull/6), [#7](https://github.com/wink-/cad-workshop/pull/7), [#8](https://github.com/wink-/cad-workshop/pull/8); engine-pattern: [#1](https://github.com/wink-/engine-pattern/pull/1), [#2](https://github.com/wink-/engine-pattern/pull/2); daily-paper: [#10](https://github.com/wink-/daily-paper/pull/10)–[#13](https://github.com/wink-/daily-paper/pull/13).
- The one that did not: cad-workshop [#9](https://github.com/wink-/cad-workshop/pull/9) (Imperial stock/offcut labels) closed unmerged at 02:26 UTC — its corner-notch sliver test landed separately as a direct commit.
- Attribution across the 48 commits: Rob Winkky 18, Oracle Lab 15, CAD Workshop 9, Antigravity 2, Oracle Newsroom 2, wink- 1, github-actions[bot] 1.

### Rob's GitHub — Open threads & next

- No issues were opened in Rob's public repositories in the window, and no pull requests remain open: every in-window PR is merged or closed.
- Elsewhere: the search finds no pull requests and no issues opened by wink- in public repositories that are not his in the window.
- Next sits below: one test from the bookmarks — an indexed code map against a measured opencode session.

## From the Bookmarks

### Themes

1. The opencode ecosystem found its balance sheet. OmO turned YC-backed Sisyphus Labs and demoed a 2,715-agent swarm; Pi Roam launched open source with generative UI and sharing — money and product landing on the agent CLI the lab runs. ([1](https://wink-.github.io/daily-paper/2026-12-22.html#bm-01), [6](https://wink-.github.io/daily-paper/2026-12-22.html#bm-06), [7](https://wink-.github.io/daily-paper/2026-12-22.html#bm-07))
2. The interface layer is the competition. A protocol pitch for agent–UI talk, a generative-UI desktop app, and other tools copying opencode's tab names all point the same way: agent UX is now product surface. ([4](https://wink-.github.io/daily-paper/2026-12-22.html#bm-04), [6](https://wink-.github.io/daily-paper/2026-12-22.html#bm-06), [14](https://wink-.github.io/daily-paper/2026-12-22.html#bm-14))
3. Agent costs are under the knife. A 12x price gap on one 3D job and a claim that half of agent tokens go to finding code: the unit economics of agents are being measured, and published. ([12](https://wink-.github.io/daily-paper/2026-12-22.html#bm-12), [13](https://wink-.github.io/daily-paper/2026-12-22.html#bm-13))
4. The checks are becoming the product. Formal proof for machine code an agent wrote, and a codebase index that answers "what breaks if I change this" — verification and lookup are where new tools point. ([5](https://wink-.github.io/daily-paper/2026-12-22.html#bm-05), [13](https://wink-.github.io/daily-paper/2026-12-22.html#bm-13))

### Every card

Verdicts: 1 Test · 6 Watch · 0 Adopt · 7 Park

Tags: agents opencode homestead web models 3d mobile trading

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #13 | [@mark_k](https://x.com/mark_k/status/2134987138684899572) | Google open-sources SpannerCG: codebase maps that cut agent input tokens up to 50% | news agents | 🖼1 | Test | [claim] finding code eats 40–60% of tokens [ours] map ours and count |
| #05 | [@ctatedev](https://x.com/ctatedev/status/2135111060508254699) | zero prove: formal verification that agent-written machine code meets a written spec | tool agents | 🖼1 ▶ | Watch | [claim] proofs gate agent machine code [ours] test when a repo lands |
| #06 | [@pidotdev](https://x.com/pidotdev/status/2135086931742728508) | Pi Roam: desktop Pi with generative UI, local server, sharing, plugins; open source | release agents web | — | Watch | [claim] generative-UI desktop ships open source [ours] proofkit comparison; re-check at docs |
| #04 | [@devopstoolbox](https://x.com/devopstoolbox/status/2135022965175488894) | pi-autoname plus Cloudflare tokens give Rex opencode-style tab names; extension gist included | how-to agents opencode | 🖼1 | Watch | [claim] model calls renamed Rex's tabs [ours] re-check if Rex adopts it |
| #01 | [@q_yeon_gyu_kim](https://x.com/q_yeon_gyu_kim/status/2135071577708626420) | OmO is now YC-backed Sisyphus Labs; 2,715-agent swarm demoed — substance in the video | news agents opencode | 🖼1 ▶ | Watch | [claim] opencode ecosystem got funded [ours] watch Sisyphus's first ship next archive |
| #12 | [@JamesMalsawm](https://x.com/JamesMalsawm/status/2134838768242663857) | Gemini Helium ran a 3D job for $3.2 against $38 on astra | opinion models 3d | 🖼1 ▶ | Watch | [claim] 12x price gap per 3D job [ours] re-measure before pinning Baku |
| #14 | [@ataiiam](https://x.com/ataiiam/status/2134801608844419502) | AG-UI protocol pitch: Anthropic, Google, AWS integrations; 12M weekly downloads claimed | opinion agents web mobile | 🖼1 | Watch | [claim] one protocol for agent–UI talk [ours] proofkit transport; re-check at need |
| #02 | [@beamnxw](https://x.com/beamnxw/status/2135057924972286377) | RuView open-source: point your agent at WiFi and it becomes a human radar | tool homestead | — | Park | — |
| #11 | [@betomoedano](https://x.com/betomoedano/status/2134851900025512419) | Use an iPhone, Duo or iPad as a Mac's mic, display, trackpad and biometrics | tool homestead | 🖼1 ▶ | Park | — |
| #09 | [@ggboy16888](https://x.com/ggboy16888/status/2134884067753726197) | Free gpt-6.2-astra via Antigravity, Neon and Dots sub-agents; Chinese thread | how-to agents | 🖼1 | Park | — quota arbitrage, not ours |
| #03 | [@Grow_withAI](https://x.com/Grow_withAI/status/2134979179443822917) | Eight prompts for Claude to build a monetizable YouTube channel in 90 days | list agents | — | Park | — |
| #07 | [@dillon_mulroy](https://x.com/dillon_mulroy/status/2135061477430067522) | Congratulating the earendil team on Pi Roam's launch | news agents | — | Park | — |
| #08 | [@brenthuff11](https://x.com/brenthuff11/status/2134940248199303506) | Ten stock picks from Palantir to Robinhood, pitched as a follow-me thread | list trading | ▶ | Park | — |
| #10 | [@natebirdman](https://x.com/natebirdman/status/2134806596698165370) | Yes, it's faster — substance in the images | opinion | 🖼1 | Park | — |

### Threads to Watch

- Two funded-looking bets in one day on the opencode ecosystem: Sisyphus Labs' swarm story ([card 1](https://wink-.github.io/daily-paper/2026-12-22.html#bm-01)) against Pi Roam's open-source desktop ([6](https://wink-.github.io/daily-paper/2026-12-22.html#bm-06), [7](https://wink-.github.io/daily-paper/2026-12-22.html#bm-07)) — which one ships something the lab can use first decides which gets a Test row.
- zero prove is the second verification tool from the same author in two days ([5](https://wink-.github.io/daily-paper/2026-12-22.html#bm-05)); if a repository lands it becomes a Test, like yesterday's zerolang nearly did.
- AG-UI's adoption numbers are the author's own ([14](https://wink-.github.io/daily-paper/2026-12-22.html#bm-14)); the checkable signal is whether Anthropic or Google ship AG-UI clients themselves, not the star count.

## Lab angles: try next

1. Hand opencode a code map and count the tokens Hypothesis a static code map — file outline plus a function/call index for daily-paper — pasted into an opencode session cuts the input tokens and tool calls a navigation-heavy task needs, per Google's 40–60% claim. Passes when the mapped run of a fixed task uses at least 20% fewer input tokens or tool calls than the unmapped run, both measured with the same counter. Fails when savings land under 20%, or the map itself costs more tokens than it saves. From [card 13](https://wink-.github.io/daily-paper/2026-12-22.html#bm-13) M · about half a day Test

## Editor's Note

The day ran on two clocks. OpenCode, Vercel's AI SDK and Laravel's framework all shipped their usual mountains — and underneath, the same three moves: a new model generation (Claude 5.6) spreading through every catalog, interfaces becoming products (Pi Roam, AG-UI, OmO's funding), and the tool surfaces that glue agents together (Code Mode caps, webfetch, plugin slots) being redrawn under our feet. The cheap response is the test above; the expensive one — adopting anything — waits for evidence.

Method: read-only gh api GET calls only, window Dec 21, 12:00:03 → Dec 22, 12:00:03 UTC; per-repository counts from paginated scans of commits, PRs, issues and releases on default branches of every pushed repository (Anomaly 24, Vercel 22, Laravel 58 of 175 listed pages read in full), cached and re-added before writing; no figure is a partial count. Rob's half from the public-repository listing only (113 repositories, 20 forks excluded); every repository named verified .private = false. Every issue's state re-asked with --jq .state, every merge with merged_at; every GitHub link resolved against the API before commit. Bookmarks: the 2026-12-21 archive, parsed with scripts/parse_cards.py (14 cards); no media opened, so cards whose substance is in images or video say so.
