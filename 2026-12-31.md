# The Daily Paper — December 31, 2026

**OpenCode rebuilt its front end in one window: a Rust client preview, a Desktop browser relay, four mobile trains**

*Anomaly shipped opencode-native 0.1.0-preview.11 with the 2.7.0 server bundled, made browse v0.5.4 the relay peer for Desktop's embedded browser, and published two iOS and two Android builds — while Blood prepared v0.0.29.*

_The client layer, rebuilt overnight_

Edition: https://wink-.github.io/daily-paper/2026-12-31.html · Data: https://wink-.github.io/daily-paper/data/2026-12-31.json

Window: Dec 30, 12:00:03 UTC → Dec 31, 12:00:03 UTC

The most consequential work of the day sits where the lab's agents meet their tools. [opencode-native 0.1.0-preview.11](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) landed at 21:05 UTC: a Rust terminal client that "looks and works like the opencode TUI and uses the same server, which is included in the download" — the bundled server bumped to opencode 2.7.0, up from 2.6.7 in preview.10, with sign-in, onboarding and OpenCode Go rebuilt in. The notes carry their own caveat: the macOS, Windows and Linux arm64/musl downloads are built and signed in CI, but "we have not interactively tested every platform yet."

Then [browse v0.5.4](https://github.com/anomalyco/browse/releases/tag/v0.5.4) turned OpenCode Desktop's embedded browser into a peer of the browse relay: each open Desktop session, and its subagents, gets its own isolated pane, hidden from TUI/CLI sessions and other MCP clients, with file: and artifact: supported. Add [two iOS](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.590.1) and [two Android](https://github.com/anomalyco/opencode-mobile/releases/tag/android%2Fv0.9.20) trains from opencode-mobile and the client surface moved on every axis it has.

For us: the lab runs opencode headless and glues browser isolation by hand today; browse shipping it upstream is the pattern to adopt rather than rebuild. And the cli-rs train now moves daily — its arm64 assets are the ones our machines would run, still untested by its own authors. Blood, meanwhile, spent the window preparing [v0.0.29](https://github.com/anomalyco/blood/commit/1ea0c996e2c3e5355aa0bc1c3262e40e0f22590c) after 0.0.27 and 0.0.28 left yesterday morning.

## Signals for us

- Motion [claim] OpenCode's Rust client shipped preview.11 in the window with the 2.7.0 server bundled and signed arm64 and musl assets. [ours] the client train now moves daily; re-check per preview, not per week. [preview.11](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11)
- Use [claim] browse v0.5.4 makes Desktop's embedded browser a relay peer with an isolated pane per session and its subagents. [ours] the isolation our paper and sentinel flows glue by hand, shipped upstream. [browse v0.5.4](https://github.com/anomalyco/browse/releases/tag/v0.5.4)
- Convergence [claim] one Kimi K3.2 Flash route landed on models.dev and three more were proposed in one day while Vercel's gateway catalog synced too. [ours] new-model propagation is measurable in catalogs within hours. [#18487](https://github.com/anomalyco/models.dev/pull/18487)
- Use [claim] eve now ships its coding skill inside the npm package. [ours] product-carried agent skills are the pattern our plugins already ride; ours stay OpenCode-native. [PR 8443](https://github.com/vercel/eve/pull/8443)
- Number [claim] Blood counted 582 default-branch commits and 634 pull requests opened in the window while hex and baku pinned 0.0.28. [ours] the lab's 0.0.22 nightly pin drifts from the front; re-check per release. [hex #4963](https://github.com/anomalyco/hex/pull/4963)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 122 public repositories · 26 pushed in the window · 0 new
- 1491 commits on default branches · 1361 pull requests merged · 23 releases
- 1610 pull requests opened organization-wide · 1038 issues opened organization-wide

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood · README](https://github.com/anomalyco/blood) | 582 | 634 | 585 | 358 | 0 |
| [bloodshot](https://github.com/anomalyco/bloodshot) | 172 | 191 | 172 | 73 | 0 |
| [switchblade · README](https://github.com/anomalyco/switchblade) | 129 | 133 | 134 | 315 | 5 |
| [opencode](https://github.com/anomalyco/opencode) | 99 | 155 | 99 | 112 | 1 |
| [rune](https://github.com/anomalyco/rune) | 74 | 90 | 74 | 69 | 0 |
| [models.dev](https://github.com/anomalyco/models.dev) | 71 | 92 | 71 | 7 | 0 |
| [bleed · README](https://github.com/anomalyco/bleed) | 59 | 1 | 0 | 3 | 3 |
| [witness · README](https://github.com/anomalyco/witness) | 52 | 0 | 0 | 0 | 0 |
| [blood-web · README](https://github.com/anomalyco/blood-web) | 49 | 45 | 49 | 26 | 0 |
| [isocast](https://github.com/anomalyco/isocast) | 41 | 60 | 0 | 3 | 0 |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | 34 | 33 | 34 | 5 | 4 |
| [tear](https://github.com/anomalyco/tear) | 28 | 32 | 28 | 5 | 0 |
| [darkline](https://github.com/anomalyco/darkline) | 17 | 33 | 21 | 12 | 5 |
| [hex](https://github.com/anomalyco/hex) | 15 | 29 | 26 | 21 | 2 |
| [wrath](https://github.com/anomalyco/wrath) | 13 | 4 | 13 | 0 | 0 |
| [baku](https://github.com/anomalyco/baku) | 12 | 21 | 12 | 11 | 0 |
| [nightmail](https://github.com/anomalyco/nightmail) | 12 | 13 | 12 | 1 | 0 |
| [crypt](https://github.com/anomalyco/crypt) | 10 | 10 | 10 | 7 | 0 |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 6 | 2 | 1 | 1 | 0 |
| [browse · README](https://github.com/anomalyco/browse) | 5 | 8 | 4 | 1 | 1 |
| [blood-p2p · README](https://github.com/anomalyco/blood-p2p) | 4 | 4 | 4 | 0 | 2 |
| [spaceman · README](https://github.com/anomalyco/spaceman) | 4 | 11 | 11 | 5 | 0 |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | 0 | 0 | 0 | 0 |
| [blood-benchmarks · README](https://github.com/anomalyco/blood-benchmarks) | 1 | 1 | 1 | 0 | 0 |
| [openmono](https://github.com/anomalyco/openmono) | 0 | 1 | 0 | 0 | 0 |
| [psychoscript](https://github.com/anomalyco/psychoscript) | 0 | 2 | 0 | 1 | 0 |

### Anomaly Watch — OpenCode & Rune

- opencode-native preview.11: the Rust client ships daily now — Landed at 21:05 UTC with sign-in, onboarding and OpenCode Go rebuilt in, ACP mode sync, and the bundled server at opencode 2.7.0, up from 2.6.7 in preview.10. The notes' own caveat: the macOS, Windows and Linux arm64/musl downloads are built and signed in CI, but "we have not interactively tested every platform yet." — anomalyco/opencode · [release](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) — Why it matters: the lab pins opencode releases; the Rust client is where the TUI's future lands, and its arm64 assets are the ones our machines would run — untested interactively, by its authors' own words.
- browse v0.5.4: Desktop's embedded browser joins the relay — OpenCode Desktop can now connect its embedded browser to the local browse relay as in-app, giving each open Desktop session — and its subagents — their own isolated pane while staying hidden from TUI/CLI sessions and other MCP clients, with file: and artifact: supported. Cancellable handoffs and a Labs toggle to copy the setup prompt came with it. — anomalyco/browse · [v0.5.4](https://github.com/anomalyco/browse/releases/tag/v0.5.4) — Why it matters: our agents share browse today; per-session isolation is the boundary the paper and sentinel flows currently glue by hand.
- Rune lands X11, Android and popup work under the desktop — Seventy-four commits, seventy-four merges: X11 XIM commit drops prevented and diagnosed ([#13791](https://github.com/anomalyco/rune/pull/13791)), Android pointer lock via API 26+ capture ([#13771](https://github.com/anomalyco/rune/pull/13771)), selection highlight corners ([#13798](https://github.com/anomalyco/rune/pull/13798)) and popups on the app's own state ([#13801](https://github.com/anomalyco/rune/pull/13801)). Open issue [#13808](https://github.com/anomalyco/rune/issues/13808) still tracks macOS motion freezing inside press handlers; open opencode pull request [#77712](https://github.com/anomalyco/opencode/pull/77712) bumps Desktop to a fresh Rune build. — anomalyco/rune · [PR](https://github.com/anomalyco/rune/pull/13771) — Why it matters: Rune is the UI layer Hex, Desktop and blood-web's siblings ride; the X11 and Android fixes are the portability our own Rune experiments need.

### Anomaly Watch — Releases & PRs

The window's 23 releases all come from the app and client cluster: switchblade five ([v0.1.24](https://github.com/anomalyco/switchblade/releases/tag/v0.1.24) ends a v0.1.20–24 run, adding opt-in AES-256-GCM clipboard encryption at rest), Darkline five ([1.9.16](https://github.com/anomalyco/darkline/releases/tag/v1.9.16) closes a 1.9.14–16 run plus [two iOS betas](https://github.com/anomalyco/darkline/releases/tag/ios-beta-f6120199e37b)), opencode-mobile four ([two iOS](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.590.1), [two Android](https://github.com/anomalyco/opencode-mobile/releases/tag/android%2Fv0.9.20)), Bleed three desktop alphas ([alpha.11](https://github.com/anomalyco/bleed/releases/tag/v0.1.0-alpha.11)), blood-p2p two — [its first releases](https://github.com/anomalyco/blood-p2p/releases/tag/v0.1.0) — Hex [two iOS betas](https://github.com/anomalyco/hex/releases/tag/ios-beta-fe45b4cf3171), and browse and opencode one each. Blood itself released nothing inside the window: its [0.0.27](https://github.com/anomalyco/blood/releases/tag/v0.0.27) (03:19 UTC) and [0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28) (09:29 UTC) left yesterday morning before the window opened, and v0.0.29 is in preparation ([landed 11:17 UTC](https://github.com/anomalyco/blood/commit/1ea0c996e2c3e5355aa0bc1c3262e40e0f22590c)).

### Anomaly Watch — Tools & Libraries

- tear hardens its hosts — Twenty-eight commits, twenty-eight merges: refuse a malformed wrangler.jsonc however long ([#552](https://github.com/anomalyco/tear/pull/552)), give ws's sockets a url and report unreadable Blobs once ([#551](https://github.com/anomalyco/tear/pull/551)), compare Headers, URLSearchParams and FormData by content in expect ([#548](https://github.com/anomalyco/tear/pull/548)). Open issues keep the backlog honest: a js preload importing node:crypto breaks replay on Bun before 1.5.0 ([#555](https://github.com/anomalyco/tear/issues/555)), and browser() drops queued tasks after a real click ([#554](https://github.com/anomalyco/tear/issues/554)). — anomalyco/tear · [PR](https://github.com/anomalyco/tear/pull/552) — Why it matters: baku's black-box farm suites run on tear; its host fixes are our fixes when we next run them.
- models.dev: a new model propagates in hours — Ninety-two provider pull requests opened, seventy-one merged: one Kimi K3.2 Flash route landed, fireworks-ai ([#18418](https://github.com/anomalyco/models.dev/pull/18418), merged 15:12 UTC), and three more are proposed — tokendance ([#18398](https://github.com/anomalyco/models.dev/pull/18398)), ollama-cloud ([#18492](https://github.com/anomalyco/models.dev/pull/18492)) and fireworks-ai US ([#18487](https://github.com/anomalyco/models.dev/pull/18487)) — in one day, while the automation bot synced Wafer, OpenRouter, Respan, the Vercel AI Gateway and more (forty-seven commits). Pricing fixes still arrive by hand ([#18489](https://github.com/anomalyco/models.dev/issues/18489)). — anomalyco/models.dev · [sync](https://github.com/anomalyco/models.dev/pull/18484) — Why it matters: the catalog the lab reads before any model test; the lag between a launch and its price row is measurable now.
- blood-p2p ships its first two releases — [v0.1.0](https://github.com/anomalyco/blood-p2p/releases/tag/v0.1.0) hardened the protocol layers and added a SHA-256-pinned Blood toolchain mirror; [v0.2.0](https://github.com/anomalyco/blood-p2p/releases/tag/v0.2.0), just over two hours later, closed the remaining FFI gaps and exposed p2p_pair. — anomalyco/blood-p2p · [v0.2.0](https://github.com/anomalyco/blood-p2p/releases/tag/v0.2.0) — Why it matters: browser-as-peer transport in pure Blood is the connective tissue for agent-to-agent links, and its API is settling fast.

### Anomaly Watch — Upstream for Our Lab

- Hex records meetings, shares a format, pins 0.0.28 — In-person meeting recording and transcription shipped behind Labs ([#4960](https://github.com/anomalyco/hex/pull/4960)), the shared .hexwords v1 format landed ([#4956](https://github.com/anomalyco/hex/pull/4956)), a Kaiser-sinc resampler covers 48 and 44.1 kHz down to 16 kHz ([#4957](https://github.com/anomalyco/hex/pull/4957)), and the toolchain bumped Blood 0.0.26 to 0.0.28 ([#4963](https://github.com/anomalyco/hex/pull/4963)). — anomalyco/hex · [PR](https://github.com/anomalyco/hex/pull/4960) — Why it matters: Hex is Anomaly's voice surface on Rune; its toolchain bump marks where the supported Blood version sits for apps we would mimic.
- Nightmail moves its web UI to pure Blood — The web UI was rebuilt on blood-web v4 with Tier 2 WASM serving ([#1533](https://github.com/anomalyco/nightmail/pull/1533)), forwards now activate without confirmation ([#1532](https://github.com/anomalyco/nightmail/pull/1532)), and the abuse monitor reads recent acceptance events first to avoid timeouts ([#1530](https://github.com/anomalyco/nightmail/pull/1530)). — anomalyco/nightmail · [PR](https://github.com/anomalyco/nightmail/pull/1533) — Why it matters: a production service betting on the same blood-web stack the lab's nightly experiments compile against.
- Bleed's alpha train runs on Blood 0.0.25 and Dawn — Three desktop alphas in the window; [alpha.11](https://github.com/anomalyco/bleed/releases/tag/v0.1.0-alpha.11) was the first published from anomalyco/bleed after the move from R44VC0RP, built with pkg/ui and Dawn (WebGPU) — "no bundled browser, webview, or Electron." — anomalyco/bleed · [alpha.11](https://github.com/anomalyco/bleed/releases/tag/v0.1.0-alpha.11) — Why it matters: the design tool is the largest public pkg/ui application; its alpha cadence is the pulse of that stack.
- Baku Farm drops its Rust daemons — Baku Farm was rewritten in pure Blood 0.0.28 and the Rust ba-farm/ba-daemon removed ([#746](https://github.com/anomalyco/baku/pull/746)), with Windows Blood 0.0.28 zip fixes around it ([#747](https://github.com/anomalyco/baku/pull/747), [#748](https://github.com/anomalyco/baku/pull/748)). Open issues hold real gaps: non-ASCII text renders nothing on dev ([#733](https://github.com/anomalyco/baku/issues/733)), and EEVEE still falls back to Cycles with a per-frame worker restart ([#734](https://github.com/anomalyco/baku/issues/734)). — anomalyco/baku · [PR](https://github.com/anomalyco/baku/pull/746) — Why it matters: the agent-first Blender is the lab's 3D upstream; its move off Rust mirrors Blood's own all-Blood push.

### Anomaly Watch — What to Watch

- opentui had no push in the window, but three pull requests ([#2343](https://github.com/anomalyco/opentui/pull/2343), [#2344](https://github.com/anomalyco/opentui/pull/2344), [#2346](https://github.com/anomalyco/opentui/pull/2346)) and one repaint bug report ([#2345](https://github.com/anomalyco/opentui/issues/2345)) opened — the terminal kit moves in others' hands while its resize handling draws fixes.
- The ecosystem's 0.0.28 wave: hex pinned it ([#4963](https://github.com/anomalyco/hex/pull/4963)), baku fixed around it ([#747](https://github.com/anomalyco/baku/pull/747)), and blood-watch queued its own upgrade ([#14](https://github.com/anomalyco/blood-watch/pull/14), open) — while the lab's nightlies still pin 0.0.22 and Blood prepares 0.0.29 ([#13696](https://github.com/anomalyco/blood/commit/1ea0c996e2c3e5355aa0bc1c3262e40e0f22590c)).
- thorn-packages queued "marrow" — pure-Blood MDX docs and an agent hub CLI ([#6](https://github.com/anomalyco/thorn-packages/pull/6), open) — and opentunnel took a report of 50–80 second reattach waits on route_conflict ([#123](https://github.com/anomalyco/opentunnel/issues/123), open).
- Rune's open macOS motion freeze ([#13808](https://github.com/anomalyco/rune/issues/13808)) is the desktop bug to watch if we build Rune UIs on macOS.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 12 curated repositories in the watchlist · 0 new since 2026-12-29 · 9 pushed in the window
- 75 commits on default branches · 91 pull requests opened · 74 merged · 17 issues opened · 3 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [turborepo](https://github.com/vercel/turborepo) | 24 | 8 | 24 | 3 | 1 |
| [chat](https://github.com/vercel/chat) | 22 | 20 | 22 | 1 | 0 |
| [eve](https://github.com/vercel/eve) | 18 | 18 | 18 | 4 | 1 |
| [next.js](https://github.com/vercel/next.js) | 9 | 15 | 8 | 3 | 1 |
| [board](https://github.com/vercel/board) | 1 | 2 | 1 | 1 | 0 |
| [workflow](https://github.com/vercel/workflow) | 1 | 5 | 1 | 0 | 0 |
| [ai](https://github.com/vercel/ai) | 0 | 15 | 0 | 5 | 0 |
| [sdk](https://github.com/vercel/sdk) | 0 | 1 | 0 | 0 | 0 |
| [vercel-plugin](https://github.com/vercel/vercel-plugin) | 0 | 7 | 0 | 0 | 0 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- Next.js trims the App Router's client runtime — [canary.41](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.41) shipped the merged half: an optimized HTML streaming pipeline with the Flight escaper inlined ([#103969](https://github.com/vercel/next.js/pull/103969)), compression skipped on static 304s ([#104028](https://github.com/vercel/next.js/pull/104028)) and Turbopack tracing and Google-font fixes ([#104030](https://github.com/vercel/next.js/pull/104030), [#104029](https://github.com/vercel/next.js/pull/104029)); parallel SST writes in turbo-persistence merged to main after the canary cut and is in no canary yet ([#104031](https://github.com/vercel/next.js/pull/104031)). Three sit open, all aimed at client runtime size: deep hydration code-golf ([#104036](https://github.com/vercel/next.js/pull/104036)), a lazy-loaded navigation and prefetch runtime ([#104033](https://github.com/vercel/next.js/pull/104033)) and inline const enums ([#104032](https://github.com/vercel/next.js/pull/104032)). — vercel/next.js · [PR](https://github.com/vercel/next.js/pull/103969) — Why it matters: a smaller hydration runtime is free performance for any Next deployment we stage, at the next upgrade.
- Turborepo tracks Rust traits, replaces its websockets — [v2.11.19](https://github.com/vercel/turborepo/releases/tag/v2.11.19) landed with Rust source-edit tracing through consumers; in-window merges track trait receivers through struct constructors ([#16066](https://github.com/vercel/turborepo/pull/16066)), resolve inherited and overridden trait methods ([#16067](https://github.com/vercel/turborepo/pull/16067)), replace axum and tungstenite in devtools and the microfrontends proxy ([#16045](https://github.com/vercel/turborepo/pull/16045)) and stop Rayon worker stack overflows during hashing ([#16068](https://github.com/vercel/turborepo/pull/16068)). Open issue [#16055](https://github.com/vercel/turborepo/issues/16055) reports incorrect input hashes in SHA-256 repositories — a correctness bug in a cache's bread and butter. — vercel/turborepo · [PR](https://github.com/vercel/turborepo/pull/16066) — Why it matters: our monorepos are small, but a hashing bug is the kind that silently breaks cache correctness; watch its fix.
- The AI SDK queued fifteen pull requests and merged none — Fifteen opened, zero merged, no default-branch commits in the window: Deepgram voice-name fixes ([#26970](https://github.com/vercel/ai/pull/26970), backport [#26971](https://github.com/vercel/ai/pull/26971)), a pure singleton mark for the default gateway to help tree-shaking ([#26966](https://github.com/vercel/ai/pull/26966)), timeout preservation after non-terminal error parts ([#26962](https://github.com/vercel/ai/pull/26962)) and a tools-registry addition ([#26969](https://github.com/vercel/ai/pull/26969)). Two new issues matter: provider-utils resolving inherited Object.prototype properties ([#26972](https://github.com/vercel/ai/issues/26972)) and harness-claude-code passing arrays, numbers and booleans where hosts expect strings ([#26967](https://github.com/vercel/ai/issues/26967)). — vercel/ai · [PR](https://github.com/vercel/ai/pull/26966) — Why it matters: the SDK is what our Vercel-side experiments sit on; the prototype-pollution issue is the one to read first.

### Vercel Watch — Releases & PRs

Three releases from the tracked set, each one train: [eve@1.32.0](https://github.com/vercel/eve/releases/tag/eve%401.32.0) (defineDynamic() tools with session-scoped ctx.memo(), and batched session-event flushes for storage adapters implementing SessionStorage.casMany()), [next.js v16.6.0-canary.41](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.41) (a prerelease, as the API lists it) and [Turborepo v2.11.19](https://github.com/vercel/turborepo/releases/tag/v2.11.19). No other tracked repository published in the window.

### Vercel Watch — Tools & Libraries

- eve ships its coding skill in the npm package — [#8443](https://github.com/vercel/eve/pull/8443) puts the eve coding skill inside the package; [#8444](https://github.com/vercel/eve/pull/8444) externalizes CommonJS dependencies, .node addons and agent.ts externals in the compiler; [#8445](https://github.com/vercel/eve/pull/8445) lets subscriptions' onEvent return metadata alongside the message. Two open regressions carry version tags: eve dev ignores agent/sandbox/Dockerfile since 1.26.0 ([#8448](https://github.com/vercel/eve/issues/8448)), and a turn cancelled before its definitions restore fails the whole session since 1.30 ([#8446](https://github.com/vercel/eve/issues/8446)). — vercel/eve · [PR](https://github.com/vercel/eve/pull/8443) — Why it matters: product-carried agent skills are the pattern; the two open regressions name the versions to avoid if we touch eve.
- chat SDK hardens its agent surfaces — Twenty-two commits, twenty-two merges: Linear sessions honor LINEAR_MODE and fetch details in parallel ([#1444](https://github.com/vercel/chat/pull/1444)), a stopped agent session cancels its running turn ([#1441](https://github.com/vercel/chat/pull/1441)), Slack keeps threads across pages and respects modal limits ([#1440](https://github.com/vercel/chat/pull/1440), [#1442](https://github.com/vercel/chat/pull/1442)), Markdown images survive as links on Discord, Google Chat and Teams ([#1443](https://github.com/vercel/chat/pull/1443)), and the skill docs now point agents at Vercel CLI searches ([#1438](https://github.com/vercel/chat/pull/1438)). — vercel/chat · [PR](https://github.com/vercel/chat/pull/1441) — Why it matters: the chat SDK's agent plumbing is the closest public analog to our notification-relay needs.

workflow upgraded pnpm to 12.31.0 ([#6291](https://github.com/vercel/workflow/pull/6291)) with a world-postgres stream-read fix open ([#6295](https://github.com/vercel/workflow/pull/6295)); board fixed the skill docs "what tripped up personal agents in a first real run" ([#1184](https://github.com/vercel/board/pull/1184)) and took a host-verifier feature request ([#1186](https://github.com/vercel/board/issues/1186), open); sdk generated its routine update ([#486](https://github.com/vercel/sdk/pull/486), open); vercel-plugin queued seven docs-sync pull requests for its skills, all open.

### Vercel Watch — Leading edge for us

The direction to copy is packaging. eve ships its agent skill as part of the npm package ([#8443](https://github.com/vercel/eve/pull/8443)); board fixes docs from a real agent run ([#1184](https://github.com/vercel/board/pull/1184)); chat swaps guide lists for CLI searches an agent can execute ([#1438](https://github.com/vercel/chat/pull/1438)). Agent-readable product docs are becoming a deliverable — the lane our plugins' documentation already occupies, now with Vercel company. On the model side, models.dev merged Vercel AI Gateway catalog sync ([#18484](https://github.com/anomalyco/models.dev/pull/18484)) the same day providers queued Kimi K3.2 Flash routes: the catalogs our model tests read are cross-checked within hours.

### Vercel Watch — What to Watch

- ai's quiet merge queue: fifteen opened, none merged, zero default-branch commits; its pushed_at moved by a branch push. Re-check when its next merge lands.
- turborepo's input-hash bug in SHA-256 repositories ([#16055](https://github.com/vercel/turborepo/issues/16055), open) — cache-correctness bugs travel quietly; re-check when it closes.
- next.js's three open perf pull requests ([#104032](https://github.com/vercel/next.js/pull/104032), [#104033](https://github.com/vercel/next.js/pull/104033), [#104036](https://github.com/vercel/next.js/pull/104036)) — re-check when one merges into a canary.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 18 curated repositories in the watchlist · 0 new since 2026-12-29 · 8 pushed in the window
- 33 commits on default branches · 24 pull requests opened · 34 merged · 10 issues opened · 0 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [framework](https://github.com/laravel/framework) | 16 | 17 | 17 | 0 | 0 |
| [go-framework](https://github.com/laravel/go-framework) | 6 | 2 | 6 | 2 | 0 |
| [rust-framework](https://github.com/laravel/rust-framework) | 5 | 1 | 5 | 8 | 0 |
| [ai](https://github.com/laravel/ai) | 3 | 2 | 3 | 0 | 0 |
| [mcp](https://github.com/laravel/mcp) | 1 | 1 | 1 | 0 | 0 |
| [octane](https://github.com/laravel/octane) | 1 | 0 | 1 | 0 | 0 |
| [telescope](https://github.com/laravel/telescope) | 1 | 0 | 1 | 0 | 0 |
| [cloud-cli](https://github.com/laravel/cloud-cli) | 0 | 1 | 0 | 0 | 0 |

### Laravel Watch — Framework & Core Packages

- framework sharpens types and replica guarantees — Sixteen commits, seven of the seventeen merges: conditional return types landed for when() and unless() ([#63276](https://github.com/laravel/framework/pull/63276)) and the collection whenEmpty() methods ([#63279](https://github.com/laravel/framework/pull/63279)), with follow-ups open for whenHas(), whenFilled(), whenEnum() and whenMissing() ([#63281](https://github.com/laravel/framework/pull/63281)) and for the email, password and file rules passing only the validated attribute ([#63268](https://github.com/laravel/framework/pull/63268)). The replica guards merged: PreventStaleDatabaseReads can now check the replica caught up ([#63196](https://github.com/laravel/framework/pull/63196)) and read-through disks may fall back to a read-only connection ([#63272](https://github.com/laravel/framework/pull/63272)), plus Worker::stopWhen() ([#63260](https://github.com/laravel/framework/pull/63260)). The 14.x branch took two merges: Artisan command dependency injection ([#63192](https://github.com/laravel/framework/pull/63192)) and removal of the deprecated ValidateCsrfToken middleware ([#62975](https://github.com/laravel/framework/pull/62975)). — laravel/framework · [PR](https://github.com/laravel/framework/pull/63196) — Why it matters: the replica guards and stopWhen() are deploy-day tools for our Laravel app; the type sweep lands value at the next 13.x tag.
- Octane cleans up after its sandboxes — [#1210](https://github.com/laravel/octane/pull/1210) fixes duplicate model listeners and leftover state in WithApplicationSandbox — the kind of leak that surfaces as flaky behavior under long-running Octane workers. — laravel/octane · [PR](https://github.com/laravel/octane/pull/1210) — Why it matters: if our work app runs Octane, this is the upgrade-day fix to watch for.

### Laravel Watch — Releases & PRs

No releases from the tracked set in the window — nothing to upgrade on this train yet. Twenty-four pull requests opened, thirty-four merged; the merged count runs ahead of the opened one because older pull requests merged inside the window too.

### Laravel Watch — Tools & Libraries

- The Rust and Go frameworks move in lockstep — rust-framework merged five: seeders truncate on MySQL and MariaDB ([#1684](https://github.com/laravel/rust-framework/pull/1684), taylorotwell), S3 batch deletes send Content-MD5 ([#1675](https://github.com/laravel/rust-framework/pull/1675)), the test runner compiles once per return type ([#1676](https://github.com/laravel/rust-framework/pull/1676)), origin-only CSRF runs without a session ([#1677](https://github.com/laravel/rust-framework/pull/1677)) and queues use a named cache store ([#1679](https://github.com/laravel/rust-framework/pull/1679)). go-framework merged the same ideas the same day ([#1090](https://github.com/laravel/go-framework/pull/1090), [#1080](https://github.com/laravel/go-framework/pull/1080), [#1083](https://github.com/laravel/go-framework/pull/1083)) plus compile-time queue.Job requirements ([#1079](https://github.com/laravel/go-framework/pull/1079)) and stable AI request JSON for prompt caching ([#1081](https://github.com/laravel/go-framework/pull/1081)). — laravel/rust-framework · [PR](https://github.com/laravel/rust-framework/pull/1684) — Why it matters: two young runtimes keeping parity with each other, one commit at a time; whichever our tooling tracks, the other follows.

Their issue queues carry the sharp edges: rust-framework's workflow store can lose its own writes after a lost connection ([#1687](https://github.com/laravel/rust-framework/issues/1687), open) and MariaDB skips a vector index when ordering by cosine_distance ([#1686](https://github.com/laravel/rust-framework/issues/1686), open); go-framework's OnOneRunner locks pile up in cache_locks ([#1092](https://github.com/laravel/go-framework/issues/1092), open). Its two AI SDK tool-call issues ([#1682](https://github.com/laravel/rust-framework/issues/1682), [#1683](https://github.com/laravel/rust-framework/issues/1683)) closed. laravel/ai preserved streamed OpenAI output items when the final output is empty ([#1328](https://github.com/laravel/ai/pull/1328)), routed conversation JSON writes through one encoder ([#1302](https://github.com/laravel/ai/pull/1302)) and throws when OpenRouter returns an error on the choice ([#1331](https://github.com/laravel/ai/pull/1331)), with "keep failed tool calls failed" open ([#1332](https://github.com/laravel/ai/pull/1332)). mcp pinned its dev tooling ([#455](https://github.com/laravel/mcp/pull/455)); telescope took a dependabot bump ([#1799](https://github.com/laravel/telescope/pull/1799)); cloud-cli queued one ([#141](https://github.com/laravel/cloud-cli/pull/141), open).

### Laravel Watch — For our Laravel app

The merge train is upgrade inventory, not news to act on today. Conditional return types ([#63276](https://github.com/laravel/framework/pull/63276), [#63279](https://github.com/laravel/framework/pull/63279)), replica catch-up checks ([#63196](https://github.com/laravel/framework/pull/63196)), read-only fallbacks ([#63272](https://github.com/laravel/framework/pull/63272)) and Worker::stopWhen() ([#63260](https://github.com/laravel/framework/pull/63260)) all land their value at the next 13.x tag, and the 14.x merges ([#63192](https://github.com/laravel/framework/pull/63192), [#62975](https://github.com/laravel/framework/pull/62975)) say the next major is taking shape. The Octane sandbox fix ([#1210](https://github.com/laravel/octane/pull/1210)) matters only if the app runs Octane. When the next framework tag ships: run our test suite against it in a worktree and read the replica guards against our connection setup — under an hour, reversible.

### Laravel Watch — What to Watch

- 14.x is being seeded ([#63192](https://github.com/laravel/framework/pull/63192), [#62975](https://github.com/laravel/framework/pull/62975), both merged): re-check when a 14.x release branch or tag appears.
- rust-framework's lost-write bug ([#1687](https://github.com/laravel/rust-framework/issues/1687), open) is the same class of failure our queue layer fears; re-check when it closes.
- The lockstep pattern: the same seeder fix merged to rust-framework ([#1684](https://github.com/laravel/rust-framework/pull/1684)) and go-framework ([#1090](https://github.com/laravel/go-framework/pull/1090)) inside one window; re-check when the runtimes' release trains diverge.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 126 public repositories in the listing; 21 forks, left out of every count
- 6 public repositories active in the window
- 35 commits on default branches · 4 pull requests opened, 4 merged · 0 issues opened · 2 releases
- Elsewhere: both searches answered, 0 pull requests or issues in public repositories that are not his

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [opencode-session-handoff · README](https://github.com/wink-/opencode-session-handoff) | 13 | 1 | 1 | 0 | 0 |
| [daily-paper · README](https://github.com/wink-/daily-paper) | 9 | 3 | 3 | 0 | 0 |
| [blood-forge · README](https://github.com/wink-/blood-forge) | 5 | 0 | 0 | 0 | 2 |
| [opencode-hardwire · README](https://github.com/wink-/opencode-hardwire) | 5 | 0 | 0 | 0 | 0 |
| [opencode-tasks](https://github.com/wink-/opencode-tasks) | 2 | 0 | 0 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- opencode-hardwire: the lab's hardware workbench goes public — A new public repository, created 15:45 UTC on the window's first day: an initial public release, a workbench tab GUI plugin with view RPC, the hardwire_skill tool with a bundled OpenCode skill, and the upstream Hardwire watcher with a verified checkout bump — five commits by Oracle Lab, the README live from the first hour. — wink-/opencode-hardwire · [initial release](https://github.com/wink-/opencode-hardwire/commit/0cc1c5ea75be27f99712b513699d8b282e1a5d19) — Why it matters: the hardware layer the lab drives from OpenCode now has a public face.
- session-handoff: /rotate becomes a wizard — Thirteen commits: the Desktop /rotate wizard with a shared rotation RPC merged as [PR 2](https://github.com/wink-/opencode-session-handoff/pull/2) at 22:40 UTC, an install-unix.sh landed for Linux and macOS, the status RPC schema learned to accept sessions without handoffs, and four PASS evaluations were recorded — Oracle Lab nine commits, Ubuntu four. — wink-/opencode-session-handoff · [PR 2](https://github.com/wink-/opencode-session-handoff/pull/2) — Why it matters: rotation is the lab's resilience story; the wizard puts it in the desktop UI where Rob can run it himself.
- blood-forge ships twice, then Studio v2 — [v0.16.1](https://github.com/wink-/blood-forge/releases/tag/v0.16.1) (Blood 0.0.28, --lto full, withArena trap-retirement hardening) landed 14:09 UTC and [v0.17.0](https://github.com/wink-/blood-forge/releases/tag/v0.17.0) (reusable component ecosystem phases 1–4, NDS pocket-screw physics, MDF bans) at 21:57. Overnight and this morning: a Dog Feeding Station preview published under docs/studio-v2/ ([00:14 UTC](https://github.com/wink-/blood-forge/commit/074fd727d2d656f54f441f588a5a1d114c4e7d00)), Studio v2 and Studio v1 served on the blood-forge-mcp Cloud Run endpoint ([01:38](https://github.com/wink-/blood-forge/commit/ff533e8baad61220ba10272af44d680c719c79f3)), and a generalized Studio v2 engine with a Heavy Workshop Workbench ([07:28](https://github.com/wink-/blood-forge/commit/5957fd95a0bfb7fb977bbc364cebde5f6eacfcd9)). — wink-/blood-forge · [v0.17.0](https://github.com/wink-/blood-forge/releases/tag/v0.17.0) — Why it matters: the forge is Rob's fastest-moving public project, and its Studio preview is now browsable documentation.
- The paper's own housekeeping merged — Three pull requests merged at 13:36 and 14:08 UTC: the editor-prompt wording guards ([#36](https://github.com/wink-/daily-paper/pull/36)), fact corrections to yesterday's edition ([#37](https://github.com/wink-/daily-paper/pull/37)), and the Try Next Test badge that copies an editor-authored test prompt ([#38](https://github.com/wink-/daily-paper/pull/38)) — the machinery this edition's own Lab angles section runs on. The feed rebuild came from github-actions[bot]. — wink-/daily-paper · [PR 38](https://github.com/wink-/daily-paper/pull/38)

### Rob's GitHub — Shipped & merged

- Four pull requests opened, four merged, all inside Rob's own repositories: the three daily-paper housekeeping merges above and session-handoff's wizard ([PR 2](https://github.com/wink-/opencode-session-handoff/pull/2)). Two releases, both blood-forge.
- Attribution, by the name on each of the 35 commits: Rob himself nine — "Rob Winkky" eight (five blood-forge, three daily-paper merges) and wink- one (the bookmarks post); the lab's agents: Oracle Lab sixteen, Oracle Newsroom five, Ubuntu four; github-actions[bot] one, the feed rebuild.
- opencode-tasks grew an [install-unix.sh installer](https://github.com/wink-/opencode-tasks/commit/f889dbdbd027e3284c5798066bbcc62287b27d2d) and [fixed its final note to name only server-write](https://github.com/wink-/opencode-tasks/commit/a765a34f09f2661f870f61917876993d0105013a) — the plugin fleet is gaining one-command installs.

### Rob's GitHub — Open threads & next

- No issues were opened in Rob's public repositories in the window, and nothing from the window's items remains open: all four pull requests merged.
- Elsewhere: the pull-request search answered with four hits, all inside Rob's own repositories, and the issue search answered with zero — nothing to name outside his account.
- Twitter-bookmarks now carries the 2026-12-30 archive, posted by Rob himself (wink-) at 03:50 UTC — the 8 cards this edition reads below.

## Nightly Blood

- Jostle — version control with no branches and no ordered history — A repository is an unordered deck of content-addressed patches — key, parent id, before, after — and the document is rebuilt from those contents alone, so a seeded Fisher-Yates shuffle of the deck file provably leaves the digest unchanged. Merge is set union, cherry-pick pulls a patch's required context prefix, and unapply rolls a key back to a valid prefix. The evaluation records ten Blood tests (4 VM unit, 2 VM property and 4 native CLI tests, 32 seeds) and 73 black-box checks passing against the release binary — a 286,328-byte build from 2,082 lines of std-only Blood 0.0.22 — with a negative control that rejects a pinned 0.0.19 toolchain. — Tonight's seed: TERRITORY — storage engines, indexes and version control internals; TWIST — must have zero non-std dependencies and no FFI. — For the lab's state that wants history without coordination: an append-only key-value store whose replicas sync by exchanging patch sets — no branches to name, no ordering to agree on — which is exactly the handoff shape the nightly free-agent experiments need. — Take it toward a real sync engine. The docs' own limits are the roadmap: printable-token values only, no concurrency control (two racing writers can lose one deck update), no garbage collection, and no fork-resolution tool. Multi-line values and a resolution command would make it usable for the lab's machine-state files; today it is a toy, and says so. — Why it's wild: the deck file has no order on purpose: shuffle it and the document digest must not move — and the store cannot even represent the corruption, because forks and detached patches are rejected at write time, not warned about later. — Nightly free-agent experiment · 2026-12-31 · [Blood 0.0.22](https://github.com/anomalyco/blood)

## From the Bookmarks

### Themes

1. Blood grows an ecosystem Third parties now ship for the language — a web SDK and a sandbox machine — while its own developers swap whole subsystems through its dependency injection. (3, 4, 6: [3](https://wink-.github.io/daily-paper/2026-12-31.html#bm-03), [4](https://wink-.github.io/daily-paper/2026-12-31.html#bm-04), [6](https://wink-.github.io/daily-paper/2026-12-31.html#bm-06))
2. The agent window redraws itself A Rune devtools tease, Hex floating a glass composer over its own browser, and another agent tool adding notification threads: the surfaces agents work in are converging on IDE chrome. ([1](https://wink-.github.io/daily-paper/2026-12-31.html#bm-01), [2](https://wink-.github.io/daily-paper/2026-12-31.html#bm-02), [5](https://wink-.github.io/daily-paper/2026-12-31.html#bm-05))
3. New languages carry audit debt A published checklist for compiler verification lands the same week Blood's crypto waits for its audit — the fastest languages are borrowing assurance from outside. ([6](https://wink-.github.io/daily-paper/2026-12-31.html#bm-06), [7](https://wink-.github.io/daily-paper/2026-12-31.html#bm-07))

### Every card

Verdicts: 3 Test · 4 Watch · 0 Adopt · 1 Park

Tags: agents blood computer-use homestead models rune web

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #03 | [@olostep](https://x.com/olostep/status/2138131474003947586) | Olostep open-sources its SDK for Blood: search, scrape, crawl, extract — MIT | release blood agents web | 🖼1 | Test | [claim] web access for Blood scripts. [ours] measure in scratch today. |
| #04 | [@olostep](https://x.com/olostep/status/2138099257403940902) | Blood Sandbox: a fresh Linux VM per run, compiler and browser in, no Docker | release blood agents computer-use | 🖼1 | Test | [claim] local agent VMs with Blood inside. [ours] verify arm64, then run. |
| #07 | [@LH](https://x.com/LH/status/2138201373401547116) | an LLM skill: a checklist to audit compiler completeness, correctness, stability and performance | tool blood agents | — | Test | [claim] compilers can be audited by checklist. [ours] calibrate on Blood. |
| #01 | [@LukeParkerDev](https://x.com/LukeParkerDev/status/2138450141887754675) | what if i lowkey add browser devtools; substance in the image | showcase rune | 🖼1 | Watch | [claim] Rune may add devtools. [ours] inspect Rune. Re-check when a devtools PR opens. |
| #02 | [@RhysSullivan](https://x.com/RhysSullivan/status/2138318514763305400) | two t3 code mods i'm loving: agent notifications and projects, orchestrated on Opus | showcase agents models | 🖼1 | Watch | [claim] t3 code adds agent notifications. [ours] opencode-tasks could. Re-check when opencode ships notifications. |
| #05 | [@iamdavidhill](https://x.com/iamdavidhill/status/2137979931682340933) | full-screen mode: the session timeline one rolling line; glass composer floats over the browser | showcase rune agents | 🖼1 ▶ | Watch | [claim] Rune-drawn UI lets composers float. [ours] agent-desktop pattern. Re-check when Hex ships glass. |
| #06 | [@thdxr](https://x.com/thdxr/status/2138082413150626211) | Blood's built-in dependency injection: point crypto at awslc until the native code is audited | how-to blood | 🖼1 | Watch | [claim] Blood's DI swaps crypto. [ours] our nightlies could. Re-check when Blood documents DI. |
| #08 | [@skaronis](https://x.com/skaronis/status/2138148707908657327) | Cloudflare WARP free for up to 50 devices; blocking 14-day-old domains cuts a lot | how-to homestead agents web | ▶ | Park | — host network changes are Rob's call, not the paper's |

### Threads to Watch

- Olostep's pair of Blood ships (cards [3](https://wink-.github.io/daily-paper/2026-12-31.html#bm-03) and [4](https://wink-.github.io/daily-paper/2026-12-31.html#bm-04)): the SDK pins blood 0.0.26 and calls its TLS layer early pre-alpha and unaudited; the Sandbox promises local agent VMs. The lab tests the SDK this week; the Sandbox waits on an arm64 read of its release assets.
- Rune's chrome era (cards [1](https://wink-.github.io/daily-paper/2026-12-31.html#bm-01) and [5](https://wink-.github.io/daily-paper/2026-12-31.html#bm-05)): a devtools tease from a Rune core developer and Hex floating a composer over its own browser. Re-check when a Rune pull request names devtools.
- The audit checklist (card [7](https://wink-.github.io/daily-paper/2026-12-31.html#bm-07)) is this edition's second test below: if one bounded slice yields verifiable findings against Blood, it becomes a nightly harness candidate.
- t3 code's notifications tab (card [2](https://wink-.github.io/daily-paper/2026-12-31.html#bm-02)): the pattern to watch for in opencode-tasks; re-check when opencode ships a notifications surface.

## Lab angles: try next

1. Olostep's Blood SDK: build and run its quickstart without a key — Hypothesis Olostep (card 3) says its MIT SDK lets Blood programs search, scrape, crawl and extract. The SDK's own README pins it to exactly blood 0.0.26, marks it experimental, and calls the http package's TLS early pre-alpha and unaudited. No API key is allowed under the paper's rules, so this is a calibration: it measures the build-and-run story, not the API's results. — Passes when the SDK's quickstart example compiles with a blood 0.0.26 toolchain on Linux arm64 and, run without a key, fails with the SDK's own clean, typed error rather than a hang, panic or stack trace. Fails when no arm64 asset of the required Blood version is published, the quickstart does not compile, or the keyless run crashes or hangs — each is a result the source can produce, and we record which. — From [card 3](https://wink-.github.io/daily-paper/2026-12-31.html#bm-03) (Olostep, @olostep) — S · about 90 minutes Test
2. ZedPL's language-debugging checklist: one bounded slice against Blood — Hypothesis the checklist skill (card 7, ZedPL/language-debugging-checklist) claims it can verify a language implementation's completeness, correctness, stability, scalability and performance. The full audit cannot fit a time box and cannot decide the card's claim for Blood in one run, so this is a calibration: apply the checklist's lexer and parser stage checks to the public Blood repository and measure whether the method yields findings a reader can verify. — Passes when at least one checklist step produces a concrete, reproducible result - a malformed-input behavior or a documented check with its evidence - confirmed by running the compiler, or one step ends with an evidence-backed clean bill naming what it checked. Fails when the checklist's steps cannot be run against the clone, or every finding is unverifiable — both are results the source can produce. — From [card 7](https://wink-.github.io/daily-paper/2026-12-31.html#bm-07) (Luke Hutchison, @LH) — M · about two hours Test

### Test prompt: Olostep's Blood SDK: build and run its quickstart without a key

```text
You are testing the claim behind card 3 of The Daily Paper's edition of 2026-12-31 (https://wink-.github.io/daily-paper/2026-12-31.html#bm-03, from Olostep's post https://x.com/olostep/status/2138131474003947586). Olostep says it open-sourced an SDK for Blood, MIT-licensed, covering search, scrape, crawl and extract from Blood programs. The public repository is olostep-api/olostep-blood on GitHub; verify it is the project's own by checking it links olostep.com and docs.olostep.com, then work from it. The machine you run on is Linux arm64.
Objective: establish whether the SDK builds and runs honestly under its own stated toolchain, without any API key. This is a calibration test: it measures the build-and-run story, not the API's results, because no credentials are allowed here.
First steps: (1) Read the repository's README and record the exact Blood version it supports, its license, and what it says happens without a key. (2) Check the releases of anomalyco/blood on GitHub for a Linux arm64 asset of the version the SDK names; record the asset name, size and sha256. (3) Make one fresh empty scratch directory and keep everything inside it: the toolchain download, the SDK clone, and your notes. Nothing installed system-wide, no root, no changes to agent configuration. (4) Build the SDK's quickstart example with that toolchain. (5) Run the quickstart without any key and record exactly how it fails: the error text, the exit code, and whether it was clean, a hang, or a crash.
Passes when: the quickstart compiles with the toolchain the SDK names, and the keyless run fails with the SDK's own clean, typed error rather than a hang, panic or stack trace. Fails when: no Linux arm64 asset of the required Blood version is published, the quickstart does not compile, or the keyless run crashes or hangs - each is a result the source can produce; record which one you hit. The pass must be earned from the starting state: a fresh directory without the SDK fails every part of it until you build one.
Time box: ninety minutes. If the box closes first, report BLOCKED with what you finished.
Constraints: public sources only, read read-only. Work only in your scratch directory. No installs on a system, no root, no host or configuration changes, no deploys, no pushes, no secrets, no API keys of any kind. Stop and report honestly when blocked, and mark what you could not verify.
Report back: the verdict (PASS, FAIL or BLOCKED); every command with its output; the toolchain asset with its name, hash and download time; the files kept; what worked and what failed; follow-ups; and a question if you were blocked.
```

### Test prompt: ZedPL's language-debugging checklist: one bounded slice against Blood

```text
You are testing the claim behind card 7 of The Daily Paper's edition of 2026-12-31 (https://wink-.github.io/daily-paper/2026-12-31.html#bm-07, from Luke Hutchison's post https://x.com/LH/status/2138201373401547116). The card says an LLM skill at ZedPL/language-debugging-checklist on GitHub holds a detailed checklist for verifying the completeness, correctness, stability, scalability and performance of compilers and interpreters, and that its steps are too heavy to run whole. The machine you run on is Linux arm64.
Objective: run one bounded slice of the checklist against one real language repository, and measure whether the checklist yields findings a reader can verify. This is a calibration test: it cannot decide the card's full claim, only whether the method produces checkable evidence.
First steps: (1) Clone https://github.com/ZedPL/language-debugging-checklist and read SKILL.md; name in your notes which part you will run and why it fits the time box. (2) Take the checklist's lexer and parser stage checks - the source-to-AST validation steps - as the slice. (3) Clone https://github.com/anomalyco/blood, the Blood language repository, read-only, as the target. (4) Work in one fresh empty scratch directory that holds both clones and your notes; nothing installed on a system, no root, no change to the host or to agent configuration. (5) Before applying the slice, run its baseline on the untouched clone and record what the checklist step reports, so the test has a starting state to differ from. (6) Apply the slice: feed the lexer and parser a small set of malformed and boundary inputs, record exactly what the compiler does for each - the error text and exit code - and check those behaviors against what the repository's own tests assert.
Passes when: at least one checklist step produces a concrete, reproducible result - a malformed-input behavior or a documented check with its evidence - that you confirm by running the compiler, or one step ends with an evidence-backed clean bill naming what it checked. Fails when: the checklist's steps cannot be run against the clone, or every finding is unverifiable - both are results the source can produce; record which you hit.
Time box: two hours. If the box closes first, report BLOCKED with the slice you completed.
Constraints: public sources only, read read-only; do not modify either clone. No installs on a system, no root, no deploys, no pushes, no secrets. Keep everything in your scratch directory. Stop and report honestly when blocked.
Report back: the verdict (PASS, FAIL or BLOCKED); the slice you ran; every command with its output; the findings with their inputs and evidence; the files kept; what worked and what failed; follow-ups; and a question if you were blocked.
```

## Editor's Note

The agent's front door is being rebuilt daily — a Rust client, a Desktop browser relay, four mobile trains — and each is a surface the lab's plugins glue by hand today. Blood spent the window preparing 0.0.29 while its ecosystem pinned 0.0.28; our nightlies stay on 0.0.22, and the gap widens nightly. Laravel's framework branch merged replica-lag guards, conditional return types and a worker stop condition that its next tag will hand our work app for free; seeders, origin-only CSRF and a named queue cache store landing in Rust and Go the same day tells you the org now ships three runtimes in lockstep. The quiet parts were quiet for real: Laravel's tracked set published no releases, and Vercel's ai merged nothing while fifteen pull requests queued.

Method: window 2026-12-30T12:00:03Z→2026-12-31T12:00:03Z UTC. Anomaly read organization-wide through the GitHub API (122 public repositories; 28 pushed at or after the window's start, 26 with activity inside it — radiant and thermite pushed without landing anything inside the window). Pull requests opened (1,610) and issues opened (1,038) are the search API's organization totals, with the five pull requests and two issues beyond the activity table sitting in anomalyco/opentui (three pull requests, one issue), anomalyco/blood-watch (one pull request), anomalyco/thorn-packages (one pull request) and anomalyco/opentunnel (one issue) — repositories with no push in the window, so no row. Commits (1,491), merges (1,361) and releases (23) are sums of the table's columns, releases enumerated per repository by published_at. Vercel and Laravel count the watchlist's tracked set: 12 and 18 curated names, 0 repositories created since track_new_since 2026-12-29 (listings read back past that date). Of Vercel's 12, eleven were pushed at or after the window's start (flags was not), nine with activity inside it — sandbox and vercel-rs pushed without landing anything inside the window; every box column is its table's sum. Of Laravel's 18, the eight pushed all had activity; the other ten were not pushed. Rob's half reads one listing of his 126 public repositories (21 forks, none active; both Elsewhere searches answered, zero hits outside his account); states re-read at writing time. Bookmarks: the 2026-12-31 archive was not posted at writing, so the 2026-12-30 archive (8 cards) stands in; every card read through the parser, media never loaded. Nightly Blood comes from the Jostle experiment's own docs and eval log. Every GitHub link was resolved against the API, and every state — open, closed, merged — re-read before writing.
