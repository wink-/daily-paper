# The Daily Paper — December 29, 2026

**OpenCode 2.7.0 retires webfetch and moves fetching into Code Mode**

*The release replaces the standalone webfetch tool with fetch() in Code Mode, adds an opencode_api permission for opencode:// calls, and makes subagents wait for their background work before reporting — the same window Anomaly opened Switchblade, a keyboard launcher written in Blood with OpenCode wired in.*

_OpenCode 2.7.0 lands inside the window_

Edition: https://wink-.github.io/daily-paper/2026-12-29.html · Data: https://wink-.github.io/daily-paper/data/2026-12-29.json

Window: Dec 28, 12:00:11 UTC → Dec 29, 12:00:11 UTC

Anomaly published [OpenCode 2.7.0](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) at 08:51 UTC with the sharpest upgrade notes in weeks. Web fetching now runs through Code Mode's fetch() behind the same webfetch permission; the built-in explore agent is allowed execute by default; and a new opencode_api permission takes over opencode:// requests, so locked-down agents need a rule where shell rules used to cover them. Subagents now wait for their background jobs before reporting, persistent: true keeps servers running, and compaction checkpoints retain subagents and active work ([75741](https://github.com/anomalyco/opencode/pull/75741), [76081](https://github.com/anomalyco/opencode/pull/76081), [75744](https://github.com/anomalyco/opencode/pull/75744)).

Every agent and plugin in the lab touches these surfaces daily: the removal of webfetch is a migration, not a deprecation, and the release says leftover experimental.<flag> entries are ignored, so old opt-outs no longer apply. Session and worktree tools gained their own permission checks, and automations now move with their session across projects.

The same window showed what Anomaly builds on top: [Switchblade](https://github.com/anomalyco/switchblade), a native launcher for macOS, Windows and Linux written in Blood, appeared at 21:47 UTC and shipped four releases inside the window with an "Ask OpenCode" widget on its root — while [Darkline 1.9.0](https://github.com/anomalyco/darkline/releases/tag/v1.9.0) turned OpenCode setup into a first-use handoff. Anomaly is wiring OpenCode into shipped products as the agent surface, not a demo.

## Signals for us

- Use [claim] Blood runs in other people's production: 157k lines in Cloudflare Durable Objects, iOS apps on Limrun, GPT training at 2.53M tokens/s. [ours] Rob's Blood experiments have company; the language is crossing from demo to production. [card 20](https://x.com/ribelo_/status/2137287081697411493)
- Convergence [claim] Turborepo's own advocate teases Blood in the next release while Anomaly's dax ships a Blood web framework. [ours] The two orgs this paper watches daily are building on each other's rails. [card 7](https://x.com/anthonyshew/status/2137615086500053021)
- Motion [claim] Agent fleets trend: 100 Antigravity agents share 20 workers with pause/resume; 50-DeepSeek research swarms. [ours] The lab's few-workers-many-agents shape is now a public pattern, cheap to borrow. [card 4](https://x.com/Saboo_Shubham_/status/2137447476391199208)
- Number [claim] Context taxes fall: agent memory at ~170 tokens per session instead of 6,000+; Bloodwright's MCP replies 95% smaller than Playwright's. [ours] The per-call token cost of our agents is being engineered away; re-measure ours. [card 19](https://x.com/thimorrowr/status/2136869712935924174)
- Price [claim] Inputs go free: Treg's 10k free API calls a month across people and company data; Google plans free agent deploys to AI Studio. [ours] Data and deploy prices for agents are collapsing; revisit anything the lab pays for. [card 21](https://x.com/tomosman/status/2137504992038879714)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 119 public repos scanned · 22 pushed in the window · 2 new (switchblade, witness)
- 1469 commits on default branches · 1735 pull requests opened · 1524 merged
- 1170 issues opened · 24 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood · README](https://github.com/anomalyco/blood) | 604 | 628 | 605 | 408 | 1 |
| [bloodshot · README](https://github.com/anomalyco/bloodshot) | 191 | 191 | 191 | 102 | 0 |
| [rune](https://github.com/anomalyco/rune) | 166 | 198 | 166 | 164 | 0 |
| [switchblade · README](https://github.com/anomalyco/switchblade) | 137 | 145 | 143 | 239 | 4 |
| [opencode](https://github.com/anomalyco/opencode) | 84 | 169 | 84 | 112 | 1 |
| [models.dev](https://github.com/anomalyco/models.dev) | 84 | 98 | 84 | 14 | 0 |
| [darkline](https://github.com/anomalyco/darkline) | 35 | 58 | 46 | 23 | 12 |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | 35 | 13 | 35 | 7 | 4 |
| [hex](https://github.com/anomalyco/hex) | 26 | 96 | 80 | 61 | 0 |
| [tear](https://github.com/anomalyco/tear) | 23 | 29 | 23 | 5 | 0 |
| [browse · README](https://github.com/anomalyco/browse) | 19 | 13 | 19 | 1 | 0 |
| [baku](https://github.com/anomalyco/baku) | 18 | 19 | 18 | 3 | 0 |
| [wrath](https://github.com/anomalyco/wrath) | 14 | 12 | 14 | 0 | 0 |
| [crypt](https://github.com/anomalyco/crypt) | 9 | 3 | 9 | 8 | 0 |
| [isocast · README](https://github.com/anomalyco/isocast) | 8 | 30 | 0 | 4 | 1 |
| [nightmail](https://github.com/anomalyco/nightmail) | 4 | 4 | 4 | 0 | 1 |
| [witness · README](https://github.com/anomalyco/witness) | 4 | 0 | 0 | 0 | 0 |
| [blood-web · README](https://github.com/anomalyco/blood-web) | 3 | 15 | 1 | 12 | 0 |
| [spaceman](https://github.com/anomalyco/spaceman) | 2 | 2 | 2 | 3 | 0 |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | 0 | 0 | 0 | 0 |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 1 | 2 | 0 | 0 | 0 |
| [radiant](https://github.com/anomalyco/radiant) | 0 | 0 | 0 | 0 | 0 |

### Anomaly Watch — OpenCode & Rune

- OpenCode 2.7.0 removes webfetch — fetching now lives in Code Mode — The release folds web fetching into Code Mode's fetch(), still gated by the webfetch permission, and turns on execute for the built-in explore agent. A new opencode_api permission governs opencode:// requests; subagents now wait for their background work before reporting, and compaction checkpoints keep subagents and running jobs. [Release notes](https://github.com/anomalyco/opencode/releases/tag/v2.7.0), published 08:51 UTC. — opencode · [75741](https://github.com/anomalyco/opencode/pull/75741) · [76081](https://github.com/anomalyco/opencode/pull/76081) — Why it matters: Every lab plugin and agent that called the old webfetch tool needs the Code Mode path and an opencode_api rule on upgrade.
- Rune lands 166 merged pull requests, Windows D3D12 zero-copy among them — The native UI framework merged [#13491](https://github.com/anomalyco/rune/pull/13491), a public Windows D3d12Frame zero-copy handoff, plus fullscreen-restore fixes on macOS and X11 and a configurable ready-refresh interval for rune-update. — rune · [#13491](https://github.com/anomalyco/rune/pull/13491) — Why it matters: Rune renders OpenCode's desktop shell; the Windows handoff path is the kind of change that shifts frame-pacing bugs between platforms.
- Switchblade: a new repo, four releases on day one, written in Blood — Anomaly's [keyboard launcher](https://github.com/anomalyco/switchblade) for macOS, Windows and Linux appeared at 21:47 UTC and shipped [v0.1.0](https://github.com/anomalyco/switchblade/releases/tag/v0.1.0) through [v0.1.3](https://github.com/anomalyco/switchblade/releases/tag/v0.1.3) inside the window: unified search, clipboard history with local OCR, widgets, and MCP tools for config, with an "Ask OpenCode" widget on the root. — switchblade · [initial commit](https://github.com/anomalyco/switchblade/commit/1e7a24172f62be1c64af7a045a72f112129b5779) — Why it matters: The first large desktop app written in Blood, and it ships with OpenCode integration built in — a working template for lab tools that want both.
- Witness: Anomaly opens an on-set VFX capture camera for iPhone Pro — Created 19:32 UTC: synced video, LiDAR, TrueDepth, IMU, spatial audio and HDRI capture. Three README commits in the window document a redesigned iOS 26 Liquid Glass UX and saved script projects. — witness · [initial commit](https://github.com/anomalyco/witness/commit/bc08927cd28072594b5f0706c7f0e97828e66600) — Why it matters: A second new app in one window; watch which Anomaly stacks it pulls from next.

### Anomaly Watch — Releases & PRs

- Darkline ships 12 releases, 1.7.10 → 1.9.2 — The PDF reader reached [1.9.0](https://github.com/anomalyco/darkline/releases/tag/v1.9.0) with CSC API v2 cloud signing (only the document hash leaves the device), opt-in EU Trusted List verification with QES badges, and an "Ask OpenCode about this PDF" handoff that appears once a live OpenCode session registers the app's tools. — darkline · [v1.9.0](https://github.com/anomalyco/darkline/releases/tag/v1.9.0) — Why it matters: Anomaly keeps wiring OpenCode into its shipped products as an agent surface, not a demo.
- Nightmail 0.7.0: SMTP logins for send-only keys, own inbound MX for new domains — The release list runs from screening inbound mail with the hosted content classifier to production MX slot registration — four merged pulls, all by one author, ending in [v0.7.0](https://github.com/anomalyco/nightmail/releases/tag/v0.7.0) at 20:40 UTC. — nightmail · [v0.7.0](https://github.com/anomalyco/nightmail/releases/tag/v0.7.0) — Why it matters: Nightmail is the mail leg of agent infrastructure; own-MX onboarding is a real capacity step.
- OpenCode Mobile: two iOS and two Android releases in the window — [iOS v0.579.0](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.579.0) and [Android v0.9.16](https://github.com/anomalyco/opencode-mobile/releases/tag/android%2Fv0.9.16) were followed by [iOS v0.586.1](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.586.1) and [Android v0.9.17](https://github.com/anomalyco/opencode-mobile/releases/tag/android%2Fv0.9.17) hours later. — opencode-mobile · releases — Why it matters: The relay-and-notification pattern the lab's phones depend on is shipping at a two-release-a-day cadence.
- Blood 0.0.26 lands with a rewrite tool; Baku adopts it the same night — The release is explicit about breakage before 1.0 and ships blood rewrite --to 0.0.26 plus to-0.0.26.blood. Baku's [#697](https://github.com/anomalyco/baku/pull/697) upgraded its toolchain to 0.0.26 hours later, and Switchblade was born on it. — blood · [v0.0.26](https://github.com/anomalyco/blood/releases/tag/v0.0.26) · baku · [#697](https://github.com/anomalyco/baku/pull/697) — Why it matters: Rob's Blood-based work (the CAD experiments) tracks this toolchain; the rewrite tool is the migration path.
- Isocast 0.0.18 alpha published — The audio publishing tool cut [v0.0.18](https://github.com/anomalyco/isocast/releases/tag/v0.0.18) at 23:43 UTC and cleaned the archived scoop-bucket install command out of its README. — isocast · [v0.0.18](https://github.com/anomalyco/isocast/releases/tag/v0.0.18) — Why it matters: Quiet progress on Anomaly's media side; nothing for the lab to act on.

### Anomaly Watch — Tools & Libraries

- Hex: 80 merged pulls, meeting bar v2, asynchronous macOS Vision OCR — The dictation app hardened cold starts for Vision OCR ([#4788](https://github.com/anomalyco/hex/pull/4788)), shipped a floating meeting bar on shared HexGlassRim ([#4779](https://github.com/anomalyco/hex/pull/4779)), and refreshed its Blood documentation pages twelve times. — hex · [#4788](https://github.com/anomalyco/hex/pull/4788) — Why it matters: Hex is the voice-input reference for agent workstations; the OCR hardening is the part worth copying.
- Tear: allocation-free protocol encoding, timer fixes in the simulated browser — [#480](https://github.com/anomalyco/tear/pull/480) encodes commands and timers without per-call allocation; fixes keep timers running after mailto: links and send Blob payloads over WebSockets. — tear · [#480](https://github.com/anomalyco/tear/pull/480) — Why it matters: The lab's model-based tests run on Tear; timer determinism fixes land directly in our flaky-test pile.
- models.dev: 84 sync commits, Vercel AI Gateway catalog among them — The open model database refreshed provider catalogs across the window, including [Vercel AI Gateway](https://github.com/anomalyco/models.dev/pull/18314) and OpenRouter, and OpenCode's release notes say its bundled catalogs were refreshed from here. — models.dev · [#18314](https://github.com/anomalyco/models.dev/pull/18314) — Why it matters: The lab reads model metadata from this database through OpenCode; catalog churn is upstream churn for us.
- Browse: credential redaction for captures, CDP iframe fixes — [#1004](https://github.com/anomalyco/browse/pull/1004) redacts compound credential names and encoded secrets from captures; iframe hit-testing and paused-child resume got unblocking fixes. — browse · [#1004](https://github.com/anomalyco/browse/pull/1004) — Why it matters: The lab's browser-agent work rides on capture hygiene; redaction improvements reduce leak surface.

### Anomaly Watch — Upstream for Our Lab

- Blood: 604 default-branch commits and 605 merged pulls in one window — The compiler, stdlib and packages moved at a pace only automation explains, topped by the [v0.0.26](https://github.com/anomalyco/blood/releases/tag/v0.0.26) release. Issues opened in the window (408) read like a compiler team's queue: SIMD spills, quadratic match-walking, FFI struct copies. — blood · [#11724](https://github.com/anomalyco/blood/issues/11724) — Why it matters: Rob's Blood experiments sit on this toolchain; the blood rewrite tool is how to move between versions without hand-editing.
- Baku keeps its Blender-replacement cadence: GPU point clouds, farm scale-out — [#699](https://github.com/anomalyco/baku/pull/699) added GPU-driven point clouds with velocity motion blur; [#701](https://github.com/anomalyco/baku/pull/701) made pod readiness resilient with staged 1→N scale-out and live remote-run telemetry. — baku · [#699](https://github.com/anomalyco/baku/pull/699) — Why it matters: Baku's farm/supervisor work is the closest public analogue to the lab's own agent-farm problem.
- Blood-web: VDOM-free slots escape hatch and a single-binding JS fast path — The README-recorded commit [49f7dca595](https://github.com/anomalyco/blood-web/commit/49f7dca595840836a4edbdd2894113de9f5e3cd0) adds the escape hatch, and a second adds clock, location and canvas2d ops with audio fallback — the web runtime under the framework dax demonstrated. — blood-web · [49f7dca595](https://github.com/anomalyco/blood-web/commit/49f7dca595840836a4edbdd2894113de9f5e3cd0) — Why it matters: Pairs with the Blood web framework teased in the bookmarks; watch this repo for the framework's runtime.

### Anomaly Watch — What to Watch

Two brand-new repositories (switchblade, witness) on their second day — watch whether both keep a release cadence. Ten pull requests and four issues landed in repositories without a push in the window (deadbolt, opentui, bpack, psychoscript, opentunnel, openauth) — deadbolt's five perf pulls are worth a look when it next pushes. Strobe has been quiet since December 11; its performance-benchmark CLI is due a move. Darkline's release train (12 in a day) is the fastest shipping rhythm in the organization; watch whether 1.9.x settles.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 248 public repos scanned · 13 pushed in the window · 0 new
- 72 commits on default branches · 161 pull requests opened · 75 merged
- 35 issues opened · 48 releases: 42 package publishes from the ai monorepo, 6 from five other repositories

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [turborepo](https://github.com/vercel/turborepo) | 42 | 55 | 42 | 0 | 2 |
| [next.js](https://github.com/vercel/next.js) | 9 | 18 | 8 | 6 | 1 |
| [eve](https://github.com/vercel/eve) | 8 | 25 | 8 | 14 | 1 |
| [ai](https://github.com/vercel/ai) | 3 | 24 | 7 | 8 | 42 |
| [board](https://github.com/vercel/board) | 3 | 8 | 3 | 0 | 1 |
| [chat](https://github.com/vercel/chat) | 3 | 4 | 3 | 3 | 0 |
| [satori](https://github.com/vercel/satori) | 2 | 4 | 2 | 0 | 1 |
| [workflow](https://github.com/vercel/workflow) | 1 | 6 | 1 | 1 | 0 |
| [vercel-plugin · README](https://github.com/vercel/vercel-plugin) | 1 | 2 | 1 | 0 | 0 |
| [sandbox](https://github.com/vercel/sandbox) | 0 | 2 | 0 | 0 | 0 |
| [nomad](https://github.com/vercel/nomad) | 0 | 1 | 0 | 0 | 0 |
| [vercel-rs](https://github.com/vercel/vercel-rs) | 0 | 0 | 0 | 0 | 0 |
| [academy-starters](https://github.com/vercel/academy-starters) | 0 | 0 | 0 | 0 | 0 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- Turborepo replaces its query HTTP server and GraphQL executor — [#16013](https://github.com/vercel/turborepo/pull/16013) replaces the query HTTP server and GraphQL executor; dialoguer prompts gave way to a console prompt module, and pnpm lockfile parsing dropped saphyr-parser. The Rust-side work of the window is performance and typed test outcomes. — turborepo · [#16013](https://github.com/vercel/turborepo/pull/16013) — Why it matters: Turborepo is the lab's build graph; a slimmer query path is faster daemon responses for our monorepos.
- Next.js: vendored React ESM-split for tree-shaking, use-cache race fix — Canary merged [polyfill pruning against the modern browser baseline](https://github.com/vercel/next.js/pull/103971) and opened [ESM-splitting vendored React/Flight so optional features tree-shake](https://github.com/vercel/next.js/pull/103988); open PRs take on use-cache handler races reviving stale entries ([103982](https://github.com/vercel/next.js/pull/103982)) and self-accepted HMR namespaces. — next.js · [#103971](https://github.com/vercel/next.js/pull/103971) — Why it matters: Our Vercel-deployed surfaces ride Next.js; cache-correctness fixes are the ones that bite quietly.
- AI SDK indexes tool parts in processUIMessageStream; harness adapters keep publishing — Merged fixes index tool parts in processUIMessageStream ([26886](https://github.com/vercel/ai/pull/26886), backported to v6), and gateway model settings files updated. The monorepo's 42 window releases include fresh @ai-sdk/harness-claude-code, harness-codex, harness-cursor and code-mode packages. — ai · [#26886](https://github.com/vercel/ai/pull/26886) — Why it matters: The AI SDK now ships first-class adapters for other agents' harnesses — the tool boundary our own agents live behind.

### Vercel Watch — Releases & PRs

Forty-eight releases published in the window: the [ai](https://github.com/vercel/ai) monorepo's forty-two package publishes between 02:12 and 02:24 UTC, and six more — [eve@1.30.0](https://github.com/vercel/eve/releases/tag/eve@1.30.0) at 15:52 UTC, turborepo's [v2.11.18-canary.12](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.12) at 19:57 and [v2.11.18](https://github.com/vercel/turborepo/releases/tag/v2.11.18) at 22:21, [board@0.89.0](https://github.com/vercel/board/releases/tag/@vercel%2Fboard@0.89.0) at 22:29, next.js's [v16.6.0-canary.39](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.39) at 23:45, and satori's [0.67.2](https://github.com/vercel/satori/releases/tag/0.67.2) at 08:02 UTC. Twelve pull requests opened in repositories without a push in the window: [streamdown keeps CR and CRLF inside Markdown cells](https://github.com/vercel/streamdown/pull/890), [swr skips useSWRInfinite fetch when the fetcher is null](https://github.com/vercel/swr/pull/4421), [nft detects module-sync on Node 20.19+](https://github.com/vercel/nft/pull/670), and [the platform includes <distDir>/package.json in Node middleware](https://github.com/vercel/vercel/pull/17944). Board merged [a Range-request answer with the download's part](https://github.com/vercel/board/pull/1170), plus a linear-time refusal for malformed headers; chat merged [Express bot scaffolds](https://github.com/vercel/chat/pull/1411) and [Astro as a framework option](https://github.com/vercel/chat/pull/1409) for create-chat-sdk.

### Vercel Watch — Tools & Libraries

- eve: self-improvement triage memory and parallel cold-stack restore — [#8336](https://github.com/vercel/eve/pull/8336) adds Sentry-style top-10 triage, attribution and investigation memory; [#8334](https://github.com/vercel/eve/pull/8334) parallelizes cold stack restore, install hooks and read-only harness observers. Open PRs unify hosted and local sessions on WorldActor. — eve · [#8336](https://github.com/vercel/eve/pull/8336) — Why it matters: eve is Vercel's agent runtime; its compaction and session-unification work mirrors what OpenCode shipped the same night.
- workflow: direct Postgres LISTEN client; sandbox documents Android — [#6265](https://github.com/vercel/workflow/pull/6265) adds a shared LISTEN client with prepared statements for world-postgres. In sandbox, open PRs document [running Android on Vercel Sandboxes](https://github.com/vercel/sandbox/pull/597) and add [code and status to APIError](https://github.com/vercel/sandbox/pull/598). — workflow · [#6265](https://github.com/vercel/workflow/pull/6265) — Why it matters: Durable execution and a documented Android-on-sandbox path are both shapes the lab's agent infra could borrow.
- vercel-plugin: a Codex marketplace manifest lands — [#585](https://github.com/vercel/vercel-plugin/pull/585) adds a Codex marketplace manifest to the README-recorded commit; another open PR makes Vercel spend questions start with billing. — vercel-plugin · [#585](https://github.com/vercel/vercel-plugin/pull/585) — Why it matters: Vercel's own agent plugin now ships manifest metadata for a second agent platform — plugin distribution is going multi-harness.

### Vercel Watch — Leading edge for us

The direction in this window is agents-as-first-class-consumers: the AI SDK publishes harness adapters for Claude Code, Codex and Cursor while eve reworks session continuity and compaction. Checked against Vercel's own docs and release tags, these are packages, not proposals. For the lab that reads two ways: OpenCode's new opencode_api permission and Code Mode fetch land in the same week, so the two platforms are converging on "agents calling services" from opposite sides — and the Daily Paper's own agent tooling could point at either. Rune Factory and Blood have no Vercel-side movement yet, but Turborepo's query-engine rebuild ([#16013](https://github.com/vercel/turborepo/pull/16013)) is the piece our monorepo feels first.

### Vercel Watch — What to Watch

nomad and academy-starters were pushed in the window with nothing countable inside it — idle pushes. The twelve outside-the-table pull requests concentrate in streamdown's Markdown-table handling (four PRs), a sign of active table-rendering churn worth re-checking when streamdown next releases. Six releases shipped outside the ai monorepo (eve, turborepo twice, board, next.js, satori); watch for the next.js stable cutting after the ESM-split work lands.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 176 public repos scanned · 27 pushed in the window · 0 new
- 61 commits on default branches · 76 pull requests opened · 44 merged
- 25 issues opened · 2 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [framework](https://github.com/laravel/framework) | 13 | 26 | 15 | 0 | 0 |
| [cloud-starter-kits](https://github.com/laravel/cloud-starter-kits) | 12 | 0 | 0 | 0 | 0 |
| [nova-devtool](https://github.com/laravel/nova-devtool) | 7 | 7 | 8 | 0 | 1 |
| [rust-framework](https://github.com/laravel/rust-framework) | 6 | 12 | 6 | 11 | 0 |
| [terraform-provider-laravel · README](https://github.com/laravel/terraform-provider-laravel) | 3 | 3 | 7 | 0 | 0 |
| [cloud-starter-fastapi](https://github.com/laravel/cloud-starter-fastapi) | 2 | 0 | 0 | 0 | 0 |
| [go-framework](https://github.com/laravel/go-framework) | 0 | 16 | 0 | 7 | 0 |
| [cloud-cli](https://github.com/laravel/cloud-cli) | 0 | 4 | 0 | 0 | 0 |
| [multiplex](https://github.com/laravel/multiplex) | 1 | 1 | 1 | 0 | 0 |
| [nova-pennant](https://github.com/laravel/nova-pennant) | 1 | 1 | 1 | 0 | 1 |
| [cashier-paddle](https://github.com/laravel/cashier-paddle) | 1 | 1 | 1 | 0 | 0 |
| [vapor-core](https://github.com/laravel/vapor-core) | 1 | 1 | 1 | 0 | 0 |
| [echo](https://github.com/laravel/echo) | 1 | 0 | 1 | 0 | 0 |
| [package-skeleton](https://github.com/laravel/package-skeleton) | 1 | 0 | 1 | 0 | 0 |
| [later](https://github.com/laravel/later) | 1 | 0 | 1 | 0 | 0 |
| [pint](https://github.com/laravel/pint) | 1 | 0 | 1 | 0 | 0 |
| [cloud-starter-laravel-rust](https://github.com/laravel/cloud-starter-laravel-rust) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-svelte](https://github.com/laravel/cloud-starter-laravel-svelte) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-vue](https://github.com/laravel/cloud-starter-laravel-vue) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-react](https://github.com/laravel/cloud-starter-laravel-react) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nextjs](https://github.com/laravel/cloud-starter-nextjs) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nuxt](https://github.com/laravel/cloud-starter-nuxt) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-livewire](https://github.com/laravel/cloud-starter-laravel-livewire) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel](https://github.com/laravel/cloud-starter-laravel) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-astro](https://github.com/laravel/cloud-starter-astro) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-express](https://github.com/laravel/cloud-starter-express) | 1 | 0 | 0 | 0 | 0 |
| [mcp](https://github.com/laravel/mcp) | 0 | 0 | 0 | 0 | 0 |

### Laravel Watch — Framework & Core Packages

- framework: 15 merged pulls, validation strictness and schedule honesty — The validator [compares rule names strictly](https://github.com/laravel/framework/pull/63221) and [keeps children of excluded attributes readable](https://github.com/laravel/framework/pull/63198); schedule:run now [reports failures using the task result](https://github.com/laravel/framework/pull/63197) instead of printing DONE, and a password hash is [stored in the session when restoring a user from the remember cookie](https://github.com/laravel/framework/pull/63210) (12.x and 13.x). — framework · [#63197](https://github.com/laravel/framework/pull/63197) — Why it matters: Our Laravel app runs on the 13.x line; the remember-cookie hash and the scheduler truthfulness are behavior changes, not refactors.
- The Rust and Go ports work on agent-era behavior — rust-framework opened PRs to [keep completed AI tool results when a prompt or stream drops](https://github.com/laravel/rust-framework/pull/1661) and to [pause and resume delegated agent approvals with the parent](https://github.com/laravel/rust-framework/pull/1659); go-framework opened [keeping AI tool results on the provider that handled failover](https://github.com/laravel/go-framework/pull/1068) and [keeping OpenAI reasoning with tool results](https://github.com/laravel/go-framework/pull/1067). Issue [1666](https://github.com/laravel/rust-framework/issues/1666) asks whether Laravel becomes a language-agnostic application definition framework. — rust-framework · [#1661](https://github.com/laravel/rust-framework/pull/1661) — Why it matters: Agent tool-call durability is moving into the framework layer itself — where our work app's own agent features would inherit it.

### Laravel Watch — Releases & PRs

Two releases: [nova-devtool v1.13.0](https://github.com/laravel/nova-devtool/releases/tag/v1.13.0) at 16:38 UTC and [nova-pennant v1.4.0](https://github.com/laravel/nova-pennant/releases/tag/v1.4.0). Framework merged fifteen pulls; terraform-provider-laravel merged seven, including subdomain management for organization domains (its README-recorded commit). Four pull requests opened in repositories without a push in the window: prompts fixes the NumberPrompt cursor position when stepping changes the value length ([291](https://github.com/laravel/prompts/pull/291)), ai preserves input order for batch embeddings on the remaining providers ([1327](https://github.com/laravel/ai/pull/1327)), and docs documents Sleep::preventStraySleeping ([11560](https://github.com/laravel/docs/pull/11560)) plus a Folio typo fix ([11559](https://github.com/laravel/docs/pull/11559)).

### Laravel Watch — Tools & Libraries

- cloud-cli: deploy:rollback and deployment:cancel proposed — [PR 138](https://github.com/laravel/cloud-cli/pull/138) adds deploy:rollback and deployment:cancel; others sync add-on versions, accept failed-job IDs in common formats, and log a mutation audit. — cloud-cli · [#138](https://github.com/laravel/cloud-cli/pull/138) — Why it matters: A rollback verb in the CLI is exactly the control our deploy runbooks want before we need it.
- cloud-starter-kits: twelve commits across eleven starters, six syncing upstream — cloud-starter-kits made twelve commits — six carry "sync with upstream" (laravel, livewire, react, vue, svelte, rust); the other six are dependency updates, across nextjs, nuxt, astro, express and fastapi, which took two, one upgrading fastapi itself to 0.170.1. — cloud-starter-kits · [repo](https://github.com/laravel/cloud-starter-kits) — Why it matters: Starter templates the lab scaffolds from moved together; any local drift from upstream starters is now visible.

### Laravel Watch — For our Laravel app

Checked against Laravel's own docs and the merged PRs, the 13.x changes are upgrade notes our work app should test in a worktree: strict rule-name comparison can surface silently-mismatched rule strings; the remember-cookie session hash is a security-relevant behavior change; and schedule:run failure reporting changes what our cron monitors see. The AI-flavored work in the Rust and Go ports (tool-result durability, delegated approval pause/resume) is our inference from the PR titles alone — nothing merged there yet — but it signals where the framework family is heading: agents and their tool calls as framework-managed state. The mcp repository pushed in the window with nothing on its main branch inside it — worth a look when it moves.

### Laravel Watch — What to Watch

horizon pushed 86 minutes before the window opened, and ai, boost, passport and baton all pushed the same day, ahead of the window — the busy family is one notch ahead of it; re-check at the next push. boost, octane, reverb, pulse, telescope, sanctum, cashier-stripe, nightwatch and docs had no push inside the window. Seven of the window's issues went to laravel/rust and laravel/go, concentrated on AI skills and eager-loading — the port work is where the issue volume is moving.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 124 public repositories in the listing; 20 forks, left out of every count
- 5 public repositories active in the window · 1 new: opencode-worker-reporting
- 28 commits on default branches · 5 pull requests opened · 5 merged
- 0 issues opened · 10 releases · 0 pulls or issues opened elsewhere

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood-forge · README](https://github.com/wink-/blood-forge) | 12 | 0 | 0 | 0 | 7 |
| [opencode-tasks · README](https://github.com/wink-/opencode-tasks) | 8 | 3 | 3 | 0 | 3 |
| [daily-paper](https://github.com/wink-/daily-paper) | 6 | 2 | 2 | 0 | 0 |
| [opencode-worker-reporting · README](https://github.com/wink-/opencode-worker-reporting) | 1 | 0 | 0 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- blood-forge: seven releases in fifteen hours, v0.11.3 → v0.13.3 — Rob's Blood WASM + WebGPU CAD builder shipped [v0.13.0](https://github.com/wink-/blood-forge/releases/tag/v0.13.0) (1D cut-list SVG, exploded callouts, fastener primitives, remote MCP Worker), then blind-eval P0/P1/P2 fixes in [v0.13.1](https://github.com/wink-/blood-forge/releases/tag/v0.13.1)–[v0.13.3](https://github.com/wink-/blood-forge/releases/tag/v0.13.3), keeping the remote MCP Worker on the free tier with cached isolate WASM and disjoint CSG batching. — blood-forge · [v0.13.0 commit](https://github.com/wink-/blood-forge/commit/88352bae9e502fb47bc86c8b4ee5fa93521f6286) — Why it matters: The CAD-for-agents bet is iterating at release-train speed, and its MCP Worker is the same surface OpenCode's new opencode_api permission governs.
- opencode-worker-reporting: a new public plugin, v0.1.0 — Created 22:28 UTC by Oracle Lab: registered worker assignments, the worker_report tool, delivery receipts and shadow/active watchdog for OpenCode V2 servers. — opencode-worker-reporting · [initial commit](https://github.com/wink-/opencode-worker-reporting/commit/616e4967c60296d2d5feef6cf2044ca10442280a) — Why it matters: The lab's worker-coordination loop is now a public, versioned OpenCode plugin.

### Rob's GitHub — Shipped & merged

opencode-tasks merged three pull requests and cut three releases: [click a task to open it wide](https://github.com/wink-/opencode-tasks/pull/7) (v0.1.4), [expanded task text wraps inside the panel](https://github.com/wink-/opencode-tasks/pull/8) (v0.1.5), and [show when each task was added](https://github.com/wink-/opencode-tasks/pull/9) (v0.1.6) — each committed by Oracle Lab and merged by Rob. The Daily Paper merged [release-link and fact fixes for the December 27–28 editions](https://github.com/wink-/daily-paper/pull/30) and [editor-prompt rule tightening](https://github.com/wink-/daily-paper/pull/31) before yesterday's edition. All five merged pulls carry merged_at inside the window.

### Rob's GitHub — Open threads & next

Nothing open: no pull request or issue created in the window's repositories remained open when this edition was written, and both elsewhere searches (pull requests and issues by wink- in public repositories, window-bounded) answered with zero hits outside Rob's own repositories. The commits split: 18 carry Rob's own name or account (blood-forge's twelve, the Twitter-bookmarks archive commit, five merge commits), and ten carry the agents' — Oracle Lab (eight: five in opencode-tasks, two in daily-paper, the initial opencode-worker-reporting commit), Oracle Newsroom (one), github-actions[bot] (one, the feed rebuild).

## Nightly Blood

- Palimpsest — a versioned page store with its own tiny language — Palimpsest is a page-addressed, copy-on-write, branchable key/value store written in pure Blood 0.0.22 and scripted through Ink, a tiny language with its own lexer, recursive-descent parser and tree-walking interpreter, also written in Blood. Every write appends CRC32-checksummed 512-byte pages to an append-only file; a persistent treap with deterministic priorities indexes the keys, a second treap maps branch names to commit pages, and each commit ends in an atomic whole-file snapshot. Branches, commit chains, checkout, rollback, log, diff, status, gc and a strict verify are all there, together with recovery from a torn tail or a corrupted latest snapshot, and about thirty store builtins are wired into Ink. — The recorded evaluation: bash eval/evaluate.sh passes with 0 lint findings, 6 VM unit tests, 2 Tape property tests and 13 native tests; the release binary is 326,584 bytes; identical scripts from fresh databases produce identical bytes; an independent Python reference implementation agreed on 80 entries and 28 diff lines before and after gc; and the median CLI wall time over 7 spawns is 0.80 ms for --version, 0.96 ms for a warmed get and 4.86 ms for the fresh tour script. The limits are stated just as plainly: recovery is tested by corrupting and truncating files between runs, not by power loss or syscall-level crash injection; there is no concurrency control, file locking or multi-writer safety; and Ink has no lists, maps or closures. — Seed: storage engines, indexes and version control internals — must be a tiny language or DSL with its own interpreter — Use case: safe mutation of local-first state or an agent's working state — branch before a risky change, diff the result, roll it back when it goes wrong — plus batch jobs a script drives end to end, as its catalog and ledger examples do. — Take it further: a pocket versioned database for local-first apps and agents — branches, history, rollback and scripts in one crash-recoverable file. The road there runs through an embeddable API, a real merge, concurrency, durability tests that pull the plug for real, and an honest comparison with SQLite. That is vision, not tonight's build: today it is single-writer and its recovery is simulated. — Why it's wild: a whole storage engine and the language to script it, both from scratch in one night, in one pure-Blood package that replays byte for byte. — Nightly free-agent experiment · 2026-12-29 · [Blood 0.0.22](https://github.com/anomalyco/blood)

## From the Bookmarks

### Themes

1. Blood goes to production. The language runs 157k lines of Durable Objects, iOS apps, ML training and agent memory — real workloads, not demos. ([20](https://wink-.github.io/daily-paper/2026-12-29.html#bm-20), [15](https://wink-.github.io/daily-paper/2026-12-29.html#bm-15), [13](https://wink-.github.io/daily-paper/2026-12-29.html#bm-13), [18](https://wink-.github.io/daily-paper/2026-12-29.html#bm-18))
2. Tooling forms around Blood. An ecosystem directory, packaged agent skills, a sandbox VM and a web framework — infrastructure is being built at the language's edges. ([6](https://wink-.github.io/daily-paper/2026-12-29.html#bm-06), [10](https://wink-.github.io/daily-paper/2026-12-29.html#bm-10), [17](https://wink-.github.io/daily-paper/2026-12-29.html#bm-17), [22](https://wink-.github.io/daily-paper/2026-12-29.html#bm-22))
3. Agents run as fleets. 100 agents sharing 20 workers with pause/resume, and 50-DeepSeek research swarms: many cheap agents over few workers. ([4](https://wink-.github.io/daily-paper/2026-12-29.html#bm-04), [9](https://wink-.github.io/daily-paper/2026-12-29.html#bm-09))
4. The two watched platforms reach for each other. Turborepo teases Blood; Google opens free agent deploys that name OpenCode. ([7](https://wink-.github.io/daily-paper/2026-12-29.html#bm-07), [8](https://wink-.github.io/daily-paper/2026-12-29.html#bm-08))
5. The context tax gets attacked. Memory at ~170 tokens per session and MCP replies 95% smaller — per-call token costs are being engineered down. ([18](https://wink-.github.io/daily-paper/2026-12-29.html#bm-18), [19](https://wink-.github.io/daily-paper/2026-12-29.html#bm-19))

### Every card

Verdicts: 4 Test · 12 Watch · 0 Adopt · 6 Park

Tags: blood agents models web computer-use vercel opencode mobile 3d

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #10 | [@ItsCuthulhu](https://x.com/ItsCuthulhu/status/2137604285655286240) | BloodBag packages 18 SHA-verified Blood tools and 120 coreutils into one portable agent skill | tool blood opencode agents | 🖼1 ▶ | Test | [claim] 41x DOM, 183x sort. [ours] measure on our corpus first. |
| #19 | [@thimorrowr](https://x.com/thimorrowr/status/2136869712935924174) | Bloodwright: Playwright rebuilt in Blood, 4.3x faster, 82% less memory, MCP included | tool blood computer-use agents | 🖼1 ▶ | Test | [claim] 4.3x faster than Playwright. [ours] calibrate on our arm64 worker. |
| #04 | [@Saboo_Shubham_](https://x.com/Saboo_Shubham_/status/2137447476391199208) | 100 Antigravity agents pause and resume, sharing 20 workers on open-source Agent Substrate | showcase agents | 🖼1 | Test | [claim] many agents, few workers, context kept. [ours] our lab's exact shape. |
| #09 | [@jjpcodes](https://x.com/jjpcodes/status/2137416837260509617) | DeepSeek swarm: 50 cheap agents scour literature, one synthesizes, then experiments | how-to agents | — | Test | [claim] swarm-of-50 beats one model. [ours] test on a lab question. |
| #02 | [@mumblinglewis](https://x.com/mumblinglewis/status/2137463803227131919) | TailRemote's TailVision hits ~0.7ms average delay, goes always-on in v2.6 | tool computer-use | — | Watch | [claim] 0.7ms delay, half the bandwidth. [ours] re-check when TailRemote v2.6 ships. |
| #05 | [@elonmusk](https://x.com/elonmusk/status/2137706627075809637) | Codebench v5 created because Grok 4.8 found v4 too easy | benchmark models | ▶ | Watch | [claim] Grok 4.8 saturated Codebench v4. [ours] re-check when v5 scores publish. |
| #13 | [@tribaxat](https://x.com/tribaxat/status/2137472301922717793) | BloodTorch trains a GPT in Blood at 2.53M tokens/s, claims 35% over PyTorch | benchmark blood models | 🖼1 | Watch | [claim] 35% over PyTorch. [ours] re-check when an independent rerun appears. |
| #15 | [@limrun](https://x.com/limrun/status/2137276555361735017) | Limrun: Blood iOS apps as fast as Swift, 71x smaller than React Native | benchmark blood mobile | 🖼1 ▶ | Watch | [claim] Blood matches Swift on iOS. [ours] re-check when methodology publishes. |
| #17 | [@tonychang430](https://x.com/tonychang430/status/2137564300919161005) | bloodbox: a new orchestrator and VM for agents, taking on Modal and Daytona | tool blood agents | 🖼1 ▶ | Watch | [claim] Blood VM for agents. [ours] re-check when arm64 assets land. |
| #18 | [@francogalfredev](https://x.com/francogalfredev/status/2137269786421678362) | Launching tomorrow: Blood-built agent memory, 4ms hooks, ~170 tokens per session | tool blood agents | — | Watch | [claim] 170 tokens/session instead of 6,000+. [ours] re-check when it launches tomorrow. |
| #22 | [@thdxr](https://x.com/thdxr/status/2137296405991436303) | Anomaly's Blood web framework: static HTML, SSR, islands, no user-written JavaScript | release blood web 3d | — | Watch | [claim] sites in Blood, no JS. [ours] re-check when it ships alone. |
| #06 | [@magomaev](https://x.com/magomaev/status/2137538389666619511) | blood.directory: a directory of the Blood ecosystem; substance in the images | showcase blood | 🖼1 | Watch | [claim] Blood's ecosystem, indexed. [ours] re-check when blood.so links the directory. |
| #16 | [@rammcodes](https://x.com/rammcodes/status/2137506937898230111) | v8-blood: a V8 port; substance in the video | showcase blood web | ▶ | Watch | [claim] a V8 in Blood. [ours] re-check when it tags a release. |
| #20 | [@ribelo_](https://x.com/ribelo_/status/2137287081697411493) | 157k lines of Blood wasm+JSPI now run 5 production Durable Objects | showcase blood web | 🖼1 ▶ | Watch | [claim] Blood runs his production. [ours] re-check when he posts the writeup. |
| #07 | [@anthonyshew](https://x.com/anthonyshew/status/2137615086500053021) | Turborepo maintainer teases Blood in the next Turborepo version | news vercel blood | 🖼1 | Watch | [claim] Blood in Turborepo's next release. [ours] re-check when Turborepo ships it. |
| #08 | [@OfficialLoganK](https://x.com/OfficialLoganK/status/2137237622418530322) | Google: deploy to AI Studio free from any coding agent, early access | news models agents | — | Watch | [claim] free agent-to-AI Studio deploys. [ours] re-check when the launch lands. |
| #01 | [@LyalinDotCom](https://x.com/LyalinDotCom/status/2137724764278210983) | Vertical charts land in Google's gemini-api CLI for models, media and analysis | tool models | — | Park | — a Google CLI we don't run |
| #11 | [@NeuralNine](https://x.com/NeuralNine/status/2137521604565336264) | Two-minute video on why Pi Roam is genius; substance in the video | showcase | 🖼1 ▶ | Park | — can't judge a video we don't load |
| #03 | [@reatools](https://x.com/reatools/status/2137351495058428077) | REA claims third-largest GitHub project by stars, aiming for first | news | — | Park | — star counts, not signal |
| #12 | [@pidotdev](https://x.com/pidotdev/status/2137613884689379665) | Pi endorses the Pi Roam explainer: "we couldn't have said it better" | opinion | ▶ | Park | — same product, same video |
| #14 | [@limdauto](https://x.com/limdauto/status/2137205182903582773) | An X article, link only; substance in the article | off-topic | — | Park | — nothing readable in the card |
| #21 | [@tomosman](https://x.com/tomosman/status/2137504992038879714) | Treg goes free: 10k API calls monthly across people, company, social data | pricing web | — | Park | — no API we call today |

### Threads to Watch

- Turborepo × Blood (card [7](https://wink-.github.io/daily-paper/2026-12-29.html#bm-07)): re-check when Turborepo ships the version that mentions it.
- Agent memory launch (card [18](https://wink-.github.io/daily-paper/2026-12-29.html#bm-18)): re-check when it ships tomorrow, and measure the 4ms/170-token claims.
- Blood's web framework (card [22](https://wink-.github.io/daily-paper/2026-12-29.html#bm-22)): re-check when it separates from the blood repo — blood-web's window commits are the runtime moving first.
- Google's free agent deploys (card [8](https://wink-.github.io/daily-paper/2026-12-29.html#bm-08)): re-check when the early access opens; OpenCode is named.
- Codebench v5 (card [5](https://wink-.github.io/daily-paper/2026-12-29.html#bm-05)): re-check when v5 scores publish.

## Lab angles: try next

1. Thimorrow's Bloodwright vs Playwright on the lab worker (Linux arm64) — Hypothesis Bloodwright (github.com/Thimorrow/bloodwright) runs Playwright's TypeScript test suite on our arm64 worker at least twice as fast with half the memory — the author claims 4.3x and 82% on his machine. His 32 tests are his: our run calibrates his claim on our worker, it does not prove it. — Passes when Bloodwright completes the same 32 tests in at most half the Playwright baseline's time and half its peak memory — baseline measured the same morning, before install — after its release assets confirm Linux arm64. Fails when it is slower or heavier than that baseline, blocks on missing arm64 assets, or disagrees with Playwright's test results. — From [card 19](https://wink-.github.io/daily-paper/2026-12-29.html#bm-19) — M · about half a day Test
2. Cuth's BloodBag speedups on our own corpus — Hypothesis BloodBag (github.com/ItIsCuthNotCup/bloodbag) claims 183x faster sort, 41x faster headless DOM and 1.75x ripgrep with SHA-256-verified tools. On our corpus and worker the real gains should be smaller but measurable; this test calibrates the author's numbers against our own baseline. — Passes when after installing the skill, a Blood sort of our 1M-line corpus and a headless DOM extract each run at least 2x faster than the coreutils baseline measured before install, same machine, same day, with identical outputs. Fails when any gain is under 2x, install fails, or outputs differ. — From [card 10](https://wink-.github.io/daily-paper/2026-12-29.html#bm-10) — S · about two hours Test

## Editor's Note

Two new Anomaly repositories in one window, an OpenCode release with real upgrade work in it, and Blood showing up in Turborepo teasers: the language story is no longer Anomaly's alone. The week's quietest number is also the loudest — Laravel's framework merged fifteen pulls with no release, while its Rust and Go ports filed the agent-behavior PRs the mainline hasn't needed yet.

Accounting: Anomaly's box counts 1735 pull requests and 1170 issues opened, the search API's totals — 1725 and 1166 sit in the table's repositories; the rest lie outside them (deadbolt 6 PRs and 1 issue, opentui 2 PRs, bpack 1 PR, psychoscript 1 PR and 1 issue, opentunnel 1 issue, openauth 1 issue). Vercel's box counts 161 and 35: 149 and 32 in the table, the rest in streamdown (4 PRs), swr (2), fun (2), vercel (1 PR, 2 issues), nft (1), ms (1), serve-handler (1), terraform-provider-vercel (1 issue). Laravel's box counts 76 and 25: 72 and 18 in the table, the rest in prompts (1 PR), docs (2 PRs), ai (1 PR), rust (4 issues), go (3 issues). Commits, merges and releases are sums of each table's columns; the ai repository's release listing exceeds GitHub's 10,000-entry cap, so its 42 in-window releases were read newest-first until the window's edge — complete for the window; the six releases outside ai (turborepo 2, next.js 1, eve 1, board 1, satori 1) came from their per-repository listings. Radiant and mcp were pushed inside their windows with nothing countable inside; their rows show zeros. vercel's per-repository pull-request and issue counts came from the search API, because several of its listings are too large to page completely; its org-wide totals were item-verified and reconcile with the table exactly.

Method: one window, Dec 28 12:00:11 UTC → Dec 29 12:00:11 UTC. Read through the GitHub API only: per-repository commits, pull requests, issues, releases and README commits for every repository pushed since the window began (22 Anomaly, 13 Vercel, 27 Laravel, 5 Rob), each organization's PR and issue totals set against the search API and item-verified; Rob's half from one listing of his public repositories, 124 of them, private repositories never read; pull-request and issue states re-read from the API before writing. Bookmarks from the 2026-12-28 archive of wink-/Twitter-bookmarks, 22 cards through scripts/parse_cards.py. Every github.com link resolved against the API; figures re-added against their boxes after the last edit.
