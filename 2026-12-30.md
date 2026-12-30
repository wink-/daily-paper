# The Daily Paper — December 30, 2026

**Blood rewires its cryptography in a day, and the lab folds Rune Factory into it**

*Two Blood releases in the window replaced OpenSSL with AWS-LC and Argon2, pushed the MCP package catalog to 128, and drew a new prebuilt-libraries repository — while the lab parked rune-factory for Blood's own UI kit.*

_The compiler we pin_

Edition: https://wink-.github.io/daily-paper/2026-12-30.html · Data: https://wink-.github.io/daily-paper/data/2026-12-30.json

Window: Dec 29, 12:00:03 UTC → Dec 30, 12:00:03 UTC

Anomaly's [Blood 0.0.27](https://github.com/anomalyco/blood/releases/tag/v0.0.27) moved TLS and cryptography onto explicit tls.Tls and crypto.Crypto capabilities and grew the MCP package catalog to 128; [0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28) then replaced the Linux-only OpenSSL 3 backends with statically linked AWS-LC + Argon2 (crypto.awslc, tls.awslc, TLS 1.3 client and server). The same day the organization created [awslc](https://github.com/anomalyco/awslc) — "prebuilt, symbol-prefixed static libraries for AWS-LC and Argon2" — and released [v5.19.0-1](https://github.com/anomalyco/awslc/releases/tag/v5.19.0-1). The supply chain for the compiler we pin is being rebuilt around one repo, in one day.

The lab answered before breakfast: Rob's [rune-factory](https://github.com/wink-/rune-factory) was [parked](https://github.com/wink-/rune-factory/commit/b776463e9b599d8f94b03cab975e4c9587618485) — "superseded by Blood pkg/ui" — and its pin-drift watcher issue [closed](https://github.com/wink-/rune-factory/issues/10). In the wild, a cross-platform launcher [written in Blood](https://x.com/kitlangton/status/2137776063476601055) sits in today's bookmarks while [switchblade](https://github.com/anomalyco/switchblade) cut 16 releases, and blood-web declared [v4](https://github.com/anomalyco/blood-web/commit/84b98590412bd3a321cf437b4eb7f6838eec04ff) with zero-marker SSR and a smaller runtime. An ecosystem is forming around 0.0.x faster than our pin moves.

Meanwhile Vercel's AI SDK published a whole [harness family](https://github.com/vercel/ai/releases/tag/%40ai-sdk/harness-opencode%402.0.17) — adapters for OpenCode, Claude Code, Codex, Cursor and more, in two release trains, 46 releases in all — and Laravel shipped [framework v13.50.0](https://github.com/laravel/framework/releases/tag/v13.50.0) with queue-worker and signed-URL hardening. Details, counts and what to do about each are below.

## Signals for us

- Motion [claim] the AI SDK published harness adapters for OpenCode, Claude Code, Codex and Cursor in two release trains. [ours] agent-harness interop is consolidating where our plugins live. [harness-opencode@2.0.17](https://github.com/vercel/ai/releases/tag/%40ai-sdk/harness-opencode%402.0.17)
- Number [claim] Blood counted 548 default-branch commits, 612 pull requests opened and 2 releases in the window. [ours] our pinned 0.0.22 moves too fast for weekly re-checks; re-check per release. [anomalyco/blood](https://github.com/anomalyco/blood)
- Use [claim] a developer runs daily work on OpenCode Rune bots plus BetterUI and calls it personal. [ours] Rune's pull is real as we fold rune-factory into Blood pkg/ui. [card 2](https://x.com/Anak1n_I/status/2137958418635792464)
- Convergence [claim] OpenAI builds and previews iPhone apps on the phone; Hardwire flashes ESP32 boards with any model. [ours] agents are absorbing the device layer we still build by hand. [card 3](https://x.com/OpenAIDevs/status/2137619257206976604)

## Anomaly Watch

**The Anomaly window in numbers**

- 120 public repos scanned · 28 pushed in the window · 1 new (awslc)
- 1473 commits on default branches · 1462 pull requests merged · 41 releases
- 1709 pull requests opened organization-wide · 1311 issues opened organization-wide

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood · README](https://github.com/anomalyco/blood) | 548 | 612 | 550 | 420 | 2 |
| [switchblade](https://github.com/anomalyco/switchblade) | 283 | 302 | 300 | 480 | 16 |
| [bloodshot](https://github.com/anomalyco/bloodshot) | 137 | 137 | 137 | 96 | 0 |
| [opencode](https://github.com/anomalyco/opencode) | 87 | 189 | 87 | 117 | 0 |
| [rune](https://github.com/anomalyco/rune) | 81 | 95 | 81 | 55 | 0 |
| [models.dev](https://github.com/anomalyco/models.dev) | 59 | 62 | 59 | 13 | 0 |
| [crypt](https://github.com/anomalyco/crypt) | 36 | 36 | 36 | 8 | 1 |
| [browse · README](https://github.com/anomalyco/browse) | 31 | 30 | 30 | 2 | 1 |
| [thorn · README](https://github.com/anomalyco/thorn) | 30 | 1 | 1 | 2 | 2 |
| [tear](https://github.com/anomalyco/tear) | 28 | 29 | 28 | 11 | 0 |
| [darkline](https://github.com/anomalyco/darkline) | 26 | 44 | 37 | 21 | 13 |
| [witness · README](https://github.com/anomalyco/witness) | 21 | 0 | 0 | 11 | 0 |
| [hex](https://github.com/anomalyco/hex) | 17 | 71 | 64 | 44 | 0 |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 15 | 2 | 1 | 0 | 0 |
| [thorn-packages](https://github.com/anomalyco/thorn-packages) | 15 | 2 | 0 | 0 | 0 |
| [nightmail](https://github.com/anomalyco/nightmail) | 14 | 14 | 14 | 0 | 2 |
| [blood-web · README](https://github.com/anomalyco/blood-web) | 13 | 28 | 12 | 2 | 0 |
| [spaceman · README](https://github.com/anomalyco/spaceman) | 7 | 12 | 11 | 2 | 0 |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | 4 | 7 | 4 | 7 | 2 |
| [awslc · README](https://github.com/anomalyco/awslc) | 4 | 0 | 0 | 0 | 1 |
| [baku](https://github.com/anomalyco/baku) | 4 | 6 | 4 | 3 | 0 |
| [isocast](https://github.com/anomalyco/isocast) | 3 | 3 | 0 | 1 | 0 |
| [opentunnel](https://github.com/anomalyco/opentunnel) | 3 | 3 | 3 | 1 | 0 |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | 0 | 0 | 0 | 0 |
| [blood-benchmarks · README](https://github.com/anomalyco/blood-benchmarks) | 2 | 4 | 2 | 0 | 0 |
| [thermite](https://github.com/anomalyco/thermite) | 2 | 0 | 0 | 0 | 1 |
| [wrath](https://github.com/anomalyco/wrath) | 1 | 10 | 1 | 0 | 0 |
| [psychoscript](https://github.com/anomalyco/psychoscript) | 0 | 7 | 0 | 9 | 0 |

### Anomaly Watch — OpenCode & Rune

- OpenCode desktop learns focus mode — Three merged pull requests add a full-panel focus mode with a floating composer, adaptive frosted glass, and a hover layout tray with panel shortcuts; the v2.7.0 release train ([#77115](https://github.com/anomalyco/opencode/pull/77115), merged 12:20 UTC) carried them onto dev. A separate proposal for a propose(spec, block) macro with editable approval cards ([#77155](https://github.com/anomalyco/opencode/pull/77155)) was closed without merge. — opencode · [#77009](https://github.com/anomalyco/opencode/pull/77009), [#77011](https://github.com/anomalyco/opencode/pull/77011), [#77012](https://github.com/anomalyco/opencode/pull/77012) — Why it matters: the desktop is where the lab's seven plugins render; approval cards are the shape our worker-reporting prompts want.
- Rune updates learn consent — Rune's updater gained an optional quiet period after an update lands ([#13502](https://github.com/anomalyco/rune/pull/13502)) and a may_auto_install hook with a quit-consent origin ([#13505](https://github.com/anomalyco/rune/pull/13505)), both merged within ten minutes of the window's start. A macOS notification-threading fix ([#13508](https://github.com/anomalyco/rune/pull/13508)) stays open. — rune · [PR](https://github.com/anomalyco/rune/pull/13502) — Why it matters: the lab pins Rune SHAs and re-evals on drift; consent-gated auto-install changes what a pin even pins.

### Anomaly Watch — Releases & PRs

- Blood 0.0.27 and 0.0.28: capabilities, then crypto swap — 0.0.27 moved TLS/crypto behind explicit capabilities, added eight MCP packages (catalog to 128), a pure-Blood font parser and a Parquet writer, and shipped an UPGRADE.md. 0.0.28 swapped OpenSSL 3 for AWS-LC + Argon2 backends with TLS 1.3 client and server, added discrete mouse-wheel scrolling and OTLP user-agent headers, and closed remaining MCP 2026-07-28 conformance helpers. — blood · [v0.0.27](https://github.com/anomalyco/blood/releases/tag/v0.0.27) · [v0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28) — Why it matters: both releases change what our pinned 0.0.22 toolchain can declare and ship.
- Switchblade: 16 releases in a day — The Blood-written launcher cut v0.1.4 through v0.1.19 across the window — [v0.1.19](https://github.com/anomalyco/switchblade/releases/tag/v0.1.19) at 10:55 UTC, the last push of the batch — with 302 pull requests opened and 300 merged behind them. — switchblade · [v0.1.4](https://github.com/anomalyco/switchblade/releases/tag/v0.1.4)–[v0.1.19](https://github.com/anomalyco/switchblade/releases/tag/v0.1.19) — Why it matters: the bookmarks' "written in blood" app ships at agent pace; its author's commits also ride Rob's fork.
- Darkline: 11 stable cuts and 2 iOS betas — Thirteen releases from [v1.9.3](https://github.com/anomalyco/darkline/releases/tag/v1.9.3) to [v1.9.13](https://github.com/anomalyco/darkline/releases/tag/v1.9.13) in about 23 hours, with two prerelease iOS betas ([d9022b04](https://github.com/anomalyco/darkline/releases/tag/ios-beta-d9022b048766), [7ae21b67](https://github.com/anomalyco/darkline/releases/tag/ios-beta-7ae21b677aff)) between them. — darkline · releases — Why it matters: release cadence like this is the lab's model for nightly experiments; the betas show an iOS target in motion.
- Nightmail doubles its minor, mobile ships both stores — Nightmail published [v0.8.0](https://github.com/anomalyco/nightmail/releases/tag/v0.8.0) and [v0.9.0](https://github.com/anomalyco/nightmail/releases/tag/v0.9.0) just over three hours apart. opencode-mobile released [iOS v0.587.1](https://github.com/anomalyco/opencode-mobile/releases/tag/ios/v0.587.1) and [Android v0.9.18](https://github.com/anomalyco/opencode-mobile/releases/tag/android/v0.9.18) ten minutes apart; thermite ([0.0.8](https://github.com/anomalyco/thermite/releases/tag/v0.0.8)), crypt ([0.3.4](https://github.com/anomalyco/crypt/releases/tag/v0.3.4)), browse ([v0.5.3](https://github.com/anomalyco/browse/releases/tag/v0.5.3)) and thorn ([0.3.16](https://github.com/anomalyco/thorn/releases/tag/v0.3.16), [0.3.17](https://github.com/anomalyco/thorn/releases/tag/v0.3.17)) each cut one or two. — nightmail · opencode-mobile · thermite · crypt · browse · thorn — Why it matters: nightmail and thorn arm64 builds ([CI now publishes linux-arm64](https://github.com/anomalyco/thorn/commit/6fc95cc436ffcb99992718d0ff7c8ae5450b6235)) run where the lab runs.

### Anomaly Watch — Tools & Libraries

- models.dev absorbs a provider-metadata wave — 62 pull requests opened, 59 merged: new model metadata for AIHubMix's minimax-m4 ([#18192](https://github.com/anomalyco/models.dev/pull/18192)), Vultr's qwen4-35b-a3b ([#18299](https://github.com/anomalyco/models.dev/pull/18299)), Hetzner's Aleph-Alpha pair ([#18315](https://github.com/anomalyco/models.dev/pull/18315)), and corrected GPT-4 release dates ([#18203](https://github.com/anomalyco/models.dev/pull/18203)). — models.dev · [PR](https://github.com/anomalyco/models.dev/pull/18299) — Why it matters: the lab's free-model rotation reads catalogs like this one; today's edits name models we may route to.
- Hex rebuilds capture and points it at OpenCode — A capture wave landed: the redesigned macOS Shot Editor ([#4795](https://github.com/anomalyco/hex/pull/4795), merged), Capture Lab parity ([#4814](https://github.com/anomalyco/hex/pull/4814)), and a proposal bundling "Send to OpenCode" ([#4811](https://github.com/anomalyco/hex/pull/4811)) that was closed without merge. The site updated its Blood page for 4.0.0-beta.24 ([#4817](https://github.com/anomalyco/hex/pull/4817)). — hex · [PR](https://github.com/anomalyco/hex/pull/4814) — Why it matters: screenshots flowing into OpenCode sessions is a plugin-shaped idea the lab could imitate.
- Tear hardens the browser shell; baku melts snow — Tear merged fixes for WebSocket handshake headers ([#467](https://github.com/anomalyco/tear/pull/467)), timers surviving downloads ([#473](https://github.com/anomalyco/tear/pull/473)) and XMLHttpRequest charsets ([#485](https://github.com/anomalyco/tear/pull/485)). Baku released fractured dry snow ([#715](https://github.com/anomalyco/baku/pull/715)) and live liquids in render.sequence ([#716](https://github.com/anomalyco/baku/pull/716)), while three open glTF-export issues ([#712](https://github.com/anomalyco/baku/issues/712), [#713](https://github.com/anomalyco/baku/issues/713), [#714](https://github.com/anomalyco/baku/issues/714)) name dropped bone and morph data. — tear · baku · [issue](https://github.com/anomalyco/baku/issues/714) — Why it matters: tear is the browser-in-a-session layer; its charset and timer fixes are exactly where our scrapes break.

### Anomaly Watch — Upstream for Our Lab

- awslc: the new repo behind the crypto swap — Created 17:04 UTC with one commit — "reproducible symbol-prefixed AWS-LC and Argon2 static builds" ([c1662ee](https://github.com/anomalyco/awslc/commit/c1662eeacb2d502ff63e904b012b92b707e8f3d5)) — and released [v5.19.0-1](https://github.com/anomalyco/awslc/releases/tag/v5.19.0-1) about nineteen minutes later. Blood 0.0.28's notes name the crypto.awslc and tls.awslc backends it feeds. — awslc · [repo](https://github.com/anomalyco/awslc) — Why it matters: when the lab moves past its pinned 0.0.22 sysroot, these prebuilt statics are what it will link.
- blood-web v4: zero-marker SSR and HMR — Seven README-touching commits crowned "blood-web v4 (Blood 0.0.26, zero-marker SSR, smaller runtime, HMR)" ([84b9859](https://github.com/anomalyco/blood-web/commit/84b98590412bd3a321cf437b4eb7f6838eec04ff)), with fetches routed through App.listen and RequestId ([7412d56](https://github.com/anomalyco/blood-web/commit/7412d56cddabaea5ac5cc3f9e91298f279488f10)). blood-benchmarks moved its pinned toolchain to 0.0.23, then 0.0.26 ([510e46f](https://github.com/anomalyco/blood-benchmarks/commit/510e46f8465c8fdc10e6c19ef990510a5fadd637)) the same evening. — blood-web · [repo](https://github.com/anomalyco/blood-web) — Why it matters: Blood's UI-and-web story is the thing rune-factory was parked for; the benchmarks pin is already four minors ahead of ours.
- psychoscript files three of the nine sharp edges in the runtime — Issues opened in a batch: 4 = 1 compiles ([#553](https://github.com/anomalyco/psychoscript/issues/553)), spreading a long string into an object uses 1 GB under a 64 MiB heap limit ([#552](https://github.com/anomalyco/psychoscript/issues/552)), undeclared++ in a loop stops the process ([#547](https://github.com/anomalyco/psychoscript/issues/547)). All open at writing. — psychoscript · [issue](https://github.com/anomalyco/psychoscript/issues/552) — Why it matters: these are Blood-runtime edges; the lab's nightly experiments inherit every one of them.

### Anomaly Watch — What to Watch

- Blood's 420 issues opened is a conformance push, not noise: the window's first batch, at 12:01:54 UTC, is a [bjq] suite covering path expressions, recurse and eager evaluation ([#11736](https://github.com/anomalyco/blood/issues/11736) among them). The lab's jq-shaped needs should read that suite before filing duplicates.
- radiant shows a push in the window but nothing on the counted surfaces — default branch, pull requests, issues, releases — so it takes no row; watch where its work actually lands.
- thorn's two open threads are worth an eye: a license question ([#23](https://github.com/anomalyco/thorn/issues/23)) and a "receipt layer" proposal binding checker results to package revisions ([#24](https://github.com/anomalyco/thorn/issues/24)).
- opentunnel's pairing path has a TLS handshake failure on one edge while the tunnel stays online ([#122](https://github.com/anomalyco/opentunnel/issues/122), open) — the same failure mode the lab's tailscale-adjacent tooling should recognize.

## Vercel Watch

**The Vercel window in numbers**

- 12 curated repositories in the watchlist · 0 new since 2026-12-29 · 10 pushed in the window
- 45 commits on default branches · 99 pull requests opened · 47 merged · 18 issues opened · 49 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [eve](https://github.com/vercel/eve) | 14 | 9 | 14 | 1 | 2 |
| [ai](https://github.com/vercel/ai) | 7 | 40 | 10 | 12 | 46 |
| [next.js](https://github.com/vercel/next.js) | 7 | 18 | 6 | 2 | 1 |
| [chat](https://github.com/vercel/chat) | 5 | 6 | 5 | 1 | 0 |
| [turborepo](https://github.com/vercel/turborepo) | 5 | 8 | 5 | 0 | 0 |
| [vercel-plugin](https://github.com/vercel/vercel-plugin) | 4 | 0 | 4 | 1 | 0 |
| [board](https://github.com/vercel/board) | 2 | 3 | 2 | 0 | 0 |
| [workflow](https://github.com/vercel/workflow) | 1 | 11 | 1 | 1 | 0 |
| [flags](https://github.com/vercel/flags) | 0 | 3 | 0 | 0 | 0 |
| [sdk](https://github.com/vercel/sdk) | 0 | 1 | 0 | 0 | 0 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- Next.js runs TypeScript 7 without Node — Canary moved to [v16.6.0-canary.40](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.40) and landed "Run TypeScript 7's native compiler without its Node.js wrapper" ([#103975](https://github.com/vercel/next.js/pull/103975)), plus a Turbopack change resolving client code to next/dist/esm with CJS-compat bridges ([#103972](https://github.com/vercel/next.js/pull/103972)). CI now revokes Turborepo cache tokens after jobs ([#104013](https://github.com/vercel/next.js/pull/104013)). — next.js · [PR](https://github.com/vercel/next.js/pull/103975) — Why it matters: type checking without the Node wrapper is the same move the lab's agent tooling would love for large Blood trees.
- Turborepo re-parses every lockfile once — Four open pull requests rewrite lockfile parsing as single typed passes — Bun ([#16048](https://github.com/vercel/turborepo/pull/16048)), Yarn Classic ([#16049](https://github.com/vercel/turborepo/pull/16049)), legacy pnpm ([#16050](https://github.com/vercel/turborepo/pull/16050)), Yarn Berry ([#16051](https://github.com/vercel/turborepo/pull/16051)) — while merged work modeled task cancellation explicitly ([#16038](https://github.com/vercel/turborepo/pull/16038)) and boxed CLI errors ([#16046](https://github.com/vercel/turborepo/pull/16046)). — turborepo · [PR](https://github.com/vercel/turborepo/pull/16048) — Why it matters: monorepo cache behavior is the lab's model for blood-forge's build graph.
- The AI SDK ships a harness family — OpenCode included — 46 releases in two trains (7.1.x and the 6.0.x maintenance line) delivered @ai-sdk/harness-* adapters: [harness-opencode@2.0.17](https://github.com/vercel/ai/releases/tag/%40ai-sdk/harness-opencode%402.0.17) alongside Claude Code, Codex, Cursor, Cline, DeepAgents, Copilot and more. Gateway model settings were updated ([#26909](https://github.com/vercel/ai/pull/26909), merged) and a harness fix landed for canonical path newlines ([#26910](https://github.com/vercel/ai/pull/26910)). — ai · [ai@7.1.23](https://github.com/vercel/ai/releases/tag/ai%407.1.23) — Why it matters: Vercel now maintains an OpenCode adapter at package cadence; what it supports is what our plugins can assume.

### Vercel Watch — Releases & PRs

- eve releases self-improvement, literally — eve cut [eve@1.31.0](https://github.com/vercel/eve/releases/tag/eve%401.31.0) and [@eve/self-improvement@0.10.0](https://github.com/vercel/eve/releases/tag/%40eve/self-improvement%400.10.0) at 01:50 UTC. Behind them: agents, agent({ models }) and agentRouter migrated to resumable child-session tools ([#8290](https://github.com/vercel/eve/pull/8290)), and an agent-production-stress suite wired into CI ([#8417](https://github.com/vercel/eve/pull/8417)). — eve · [PR](https://github.com/vercel/eve/pull/8290) — Why it matters: resumable sessions are the exact problem the lab's session-handoff plugin carries; versioned self-improvement is a posture worth tracking.
- workflow trims QuickJS, board documents agent scoping — workflow merged a fix for QuickJS handle retention in step input serialization ([#6269](https://github.com/vercel/workflow/pull/6269)). board merged skill docs for personal agents ([#1181](https://github.com/vercel/board/pull/1181)) and for scoping an agent's access and sync ([#1183](https://github.com/vercel/board/pull/1183)). chat shipped the Chat SDK skill ([#1418](https://github.com/vercel/chat/pull/1418)). vercel-plugin synced four skills with current docs ([#580](https://github.com/vercel/vercel-plugin/pull/580)–[#583](https://github.com/vercel/vercel-plugin/pull/583)). — workflow · board · chat · vercel-plugin — Why it matters: Vercel keeps turning its docs into agent-readable skills — the lab's llms.txt instinct, productized.

### Vercel Watch — Tools & Libraries

- flags: two open scheduler fixes — await in-flight flushes during Scheduler.shutdown() ([#808](https://github.com/vercel/flags/pull/808)) and no polling while the stream is still connecting ([#809](https://github.com/vercel/flags/pull/809)).
- sdk: the generated SDK moved to VERCEL 1.28.83 ([#485](https://github.com/vercel/sdk/pull/485), open) — the API surface our Cloudflare-side scripts would target.
- next.js: 18 pull requests opened, 6 merged, including a client-runtime perf pass to named React imports ([#104007](https://github.com/vercel/next.js/pull/104007), merged).

### Vercel Watch — Leading edge for us

- The harness family names every major coding agent as a supported runtime. Our inference, to be checked against the AI SDK's own docs before any test: tool-calling written against @ai-sdk/harness-opencode should port across the other harnesses with the provider glue left to the SDK — one integration, many agents. Worth a doc read in a worktree before believing.
- eve's @eve/self-improvement package versioning implies self-modifying agents ship as reviewable artifacts, not live edits. That maps onto the lab's promote-and-tag discipline; watch what the package actually contains before drawing more.

### Vercel Watch — What to Watch

- workflow's open security posture: tighten the default loopback-only access check ([#6287](https://github.com/vercel/workflow/pull/6287)), check the dev server client's address ([#6288](https://github.com/vercel/workflow/pull/6288)), and fix serialization of plain objects with a constructor field ([#6286](https://github.com/vercel/workflow/pull/6286)) — three open pull requests that say where the sharp edges are.
- eve's open fix on eve__search namespace queries ([#8420](https://github.com/vercel/eve/pull/8420), closed unmerged at 23:47 UTC) plus a dedicated error for the same namespace in commit history — the naming-collision class the lab's plugins live with.

## Laravel Watch

**The Laravel window in numbers**

- 18 curated repositories in the watchlist · 0 new since 2026-12-29 · 9 pushed in the window
- 47 commits on default branches · 41 pull requests opened · 51 merged · 6 issues opened · 1 release

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [framework](https://github.com/laravel/framework) | 16 | 18 | 21 | 0 | 1 |
| [go-framework](https://github.com/laravel/go-framework) | 15 | 8 | 15 | 3 | 0 |
| [rust-framework](https://github.com/laravel/rust-framework) | 11 | 5 | 11 | 3 | 0 |
| [ai](https://github.com/laravel/ai) | 2 | 3 | 2 | 0 | 0 |
| [docs](https://github.com/laravel/docs) | 2 | 1 | 1 | 0 | 0 |
| [cloud-cli](https://github.com/laravel/cloud-cli) | 1 | 2 | 1 | 0 | 0 |
| [baton](https://github.com/laravel/baton) | 0 | 2 | 0 | 0 | 0 |
| [nightwatch](https://github.com/laravel/nightwatch) | 0 | 1 | 0 | 0 | 0 |
| [telescope](https://github.com/laravel/telescope) | 0 | 1 | 0 | 0 | 0 |

### Laravel Watch — Framework & Core Packages

- framework v13.50.0: quieter workers, stricter signed URLs — The release (published 21:49 UTC) carries "Do not sleep before stopping when the queue is empty" ([#63236](https://github.com/laravel/framework/pull/63236)) and "Delete finished database jobs with a single query" ([#63237](https://github.com/laravel/framework/pull/63237)), plus signed-URL hardening: a single numeric expires value accepted ([#63252](https://github.com/laravel/framework/pull/63252)) and resolved parameter names passed to ignoreQuery closures ([#63248](https://github.com/laravel/framework/pull/63248)). A debounce fix landed for jobs that never ran when max wait was long ([#63247](https://github.com/laravel/framework/pull/63247)). — framework · [v13.50.0](https://github.com/laravel/framework/releases/tag/v13.50.0) — Why it matters: three of these touch exactly what a long-running Laravel app does hourly: workers, signed URLs, debounces.
- Collection and validation polish — Merged alongside: the Collection::mode() return type fix ([#63231](https://github.com/laravel/framework/pull/63231)), any int or string key in Collection lookup docblocks ([#63225](https://github.com/laravel/framework/pull/63225)), once() re-enabled after each test ([#63233](https://github.com/laravel/framework/pull/63233)), array values shown in AssertableJson whereNot failures ([#63235](https://github.com/laravel/framework/pull/63235)), and emails with leading whitespace rejected ([#63229](https://github.com/laravel/framework/pull/63229)), backported down the line. — framework · [PR](https://github.com/laravel/framework/pull/63229) — Why it matters: the email rule and test-output changes are the kind our work app inherits on the next composer update.

### Laravel Watch — Releases & PRs

- One release in the window, framework [v13.50.0](https://github.com/laravel/framework/releases/tag/v13.50.0) — the tracked set's only tag, so the half's release story is entirely that cut.
- laravel/ai: batch embeddings now preserve input order on the remaining providers ([#1327](https://github.com/laravel/ai/pull/1327), merged), and MCP tool names get provider-rejected characters replaced ([#1321](https://github.com/laravel/ai/pull/1321), merged). Open: preserve streamed OpenAI output items when the final output is empty ([#1328](https://github.com/laravel/ai/pull/1328)); return malformed tool arguments to the model instead of running the tool ([#1329](https://github.com/laravel/ai/pull/1329)).
- cloud-cli: "Sync environments: build add-on versions" merged ([#136](https://github.com/laravel/cloud-cli/pull/136)); docs merged a Folio typo fix ([#11559](https://github.com/laravel/docs/pull/11559)) and holds an open PR on authenticated GitHub MCP client examples ([#11561](https://github.com/laravel/docs/pull/11561)).
- baton, nightwatch and telescope show only dependabot bumps this window ([#33](https://github.com/laravel/baton/pull/33), [#34](https://github.com/laravel/baton/pull/34), [#467](https://github.com/laravel/nightwatch/pull/467), [#1799](https://github.com/laravel/telescope/pull/1799), open).

### Laravel Watch — Tools & Libraries

Nothing beyond the items above moved in the tracked tooling today; the Go and Rust ports are covered under What to Watch.

### Laravel Watch — For our Laravel app

- The empty-queue stop fix ([#63236](https://github.com/laravel/framework/pull/63236)) means workers idle cheaper after upgrade; our inference is an immediate CPU drop for the app's long-lived workers, worth confirming against Laravel's own queue docs before any test.
- Signed-URL hardening ([#63252](https://github.com/laravel/framework/pull/63252), [#63248](https://github.com/laravel/framework/pull/63248)) rejects repeated or malformed expires values. If the app signs URLs, the upgrade deserves a regression pass on every signed route — a cheap, reversible check in a worktree.
- The debounce fix ([#63247](https://github.com/laravel/framework/pull/63247)) concerns any scheduled debounce whose max wait exceeds the lock; if the app uses debounces with long max waits, those jobs were silently skipped, and the fix changes behavior on upgrade.

### Laravel Watch — What to Watch

- The AI layer is spreading beyond PHP: go-framework and rust-framework landed matching fixes the same evening — "Fail the parent's tool call when a sub-agent needs approval" ([go #1078](https://github.com/laravel/go-framework/pull/1078) / [rust #1659](https://github.com/laravel/rust-framework/pull/1659)) — and matched social-login callback URLs per login ([go #1056](https://github.com/laravel/go-framework/pull/1056) / [rust #1654](https://github.com/laravel/rust-framework/pull/1654)). Watch how fast the three ports converge; drift there predicts where Laravel's own stack is going.
- go-framework's open issues name real failover edges: a mail failover that can submit the same email twice when the first provider's response is lost ([#1085](https://github.com/laravel/go-framework/issues/1085)) and auth.Validate putting errors on the wrong field ([#1088](https://github.com/laravel/go-framework/issues/1088)). Our app's failover patterns should inherit these lessons without inheriting the bugs.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window**

- 125 public repositories in the listing; 21 forks, left out of every count
- 11 public repositories active in the window
- 43 commits on default branches · 11 pull requests opened, 11 merged · 0 issues opened · 3 releases
- Elsewhere: both searches answered, 0 pull requests or issues in public repositories that are not his

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [daily-paper](https://github.com/wink-/daily-paper) | 12 | 4 | 4 | 0 | 0 |
| [blood-forge](https://github.com/wink-/blood-forge) | 5 | 0 | 0 | 0 | 3 |
| [opencode-worker-reporting](https://github.com/wink-/opencode-worker-reporting) | 4 | 1 | 1 | 0 | 0 |
| [opencode-lab-guard](https://github.com/wink-/opencode-lab-guard) | 4 | 1 | 1 | 0 | 0 |
| [opencode-model-failover](https://github.com/wink-/opencode-model-failover) | 4 | 1 | 1 | 0 | 0 |
| [opencode-free-models](https://github.com/wink-/opencode-free-models) | 4 | 1 | 1 | 0 | 0 |
| [opencode-session-handoff](https://github.com/wink-/opencode-session-handoff) | 3 | 1 | 1 | 0 | 0 |
| [opencode-automation-sentinel](https://github.com/wink-/opencode-automation-sentinel) | 3 | 1 | 1 | 0 | 0 |
| [opencode-tasks](https://github.com/wink-/opencode-tasks) | 2 | 1 | 1 | 0 | 0 |
| [rune-factory](https://github.com/wink-/rune-factory) | 1 | 0 | 0 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- Seven plugins, one train — All seven OpenCode plugins took a merged fix in one batch: automation-sentinel gained control-room status and tracked follow-ups ([PR 1](https://github.com/wink-/opencode-automation-sentinel/pull/1)), free-models a fail-closed catalog refresh ([PR 1](https://github.com/wink-/opencode-free-models/pull/1)), session-handoff hardened rotation ([PR 1](https://github.com/wink-/opencode-session-handoff/pull/1)), tasks ensured a clear or replace never drops an unsent decision ([PR 10](https://github.com/wink-/opencode-tasks/pull/10), 0.1.7), model-failover gained a status tool and stream and switch hardening ([PR 1](https://github.com/wink-/opencode-model-failover/pull/1)), worker-reporting alerts the coordinator when a cancellation is buffered before the report receipt ([PR 1](https://github.com/wink-/opencode-worker-reporting/pull/1)), and lab-guard fixed a lister exemption at a pipe and pinned its docs policy with tests ([PR 1](https://github.com/wink-/opencode-lab-guard/pull/1)). Merges ran 05:01–05:04 UTC; pushes landed 05:05. — wink-/opencode-* · [PR](https://github.com/wink-/opencode-tasks/pull/10) — Why it matters: this is the lab's plugin fleet on a release cadence now, not on demand.
- blood-forge shipped three times — [v0.14.0](https://github.com/wink-/blood-forge/releases/tag/v0.14.0) (fractional-inch mode, pin/clevis joints), [v0.15.0](https://github.com/wink-/blood-forge/releases/tag/v0.15.0) (FEA/joint units, exploded packet PNGs) and [v0.16.0](https://github.com/wink-/blood-forge/releases/tag/v0.16.0) (watertight multi-hole CSG, dual-axis buckling, Scorecard v2) landed 15:29, 16:31 and 21:18 UTC, then canonical glTF 2.0 .glb export ([550e176](https://github.com/wink-/blood-forge/commit/550e176e05ec59b114b976e794eba71dbb02c8d8)) at 01:47. — wink-/blood-forge · [v0.16.0](https://github.com/wink-/blood-forge/releases/tag/v0.16.0) — Why it matters: the forge is Rob's fastest-moving public project and it now exports a standard 3D format.
- The paper's own housekeeping — daily-paper merged four pull requests: the Nightly Blood card (#32), the release-enumeration prompt (#33), seven fact corrections to yesterday's edition (#34), and the watchlist curation (#35) that both this edition's Vercel and Laravel halves run on. — wink-/daily-paper · [PR 35](https://github.com/wink-/daily-paper/pull/35) — Why it matters: the rules this edition was written under were written yesterday afternoon.

### Rob's GitHub — Shipped & merged

- Eleven pull requests opened, eleven merged, all inside Rob's own repositories: the four daily-paper housekeeping merges above and the seven plugin fixes.
- rune-factory was parked at 03:22 UTC — ["docs: park rune-factory (superseded by Blood pkg/ui)"](https://github.com/wink-/rune-factory/commit/b776463e9b599d8f94b03cab975e4c9587618485) — and the pin-drift watcher issue ([#10](https://github.com/wink-/rune-factory/issues/10), "upstream dev is 1,822 commits ahead of the pin") was closed with it, as was the standing-rule issue ([#2](https://github.com/wink-/rune-factory/issues/2)).
- Attribution, by the name on each of the 43 commits: Rob himself (wink-) 17; his lab agents — oracle 21, Oracle Lab 3, Oracle-lab 1; github-actions[bot] 1 (the feed rebuild).

### Rob's GitHub — Open threads & next

- No issues were opened in Rob's public repositories in the window, and none of the window's items remain open: both rune-factory issues closed with the parking commit.
- Elsewhere: the pull-request search (11 hits) and the issue search (0 hits) both answered, and every hit sits in Rob's own repositories — nothing to name outside them.
- The account's one active fork, switchblade, synced five upstream commits by kitlangton at 12:59 UTC on the window's first hour; forks are left out of every count above.

## Nightly Blood

- Talus — the Abelian sandstone press — A pure-Blood 0.0.22 Unix filter: stdin bytes drop as grains onto a finite lattice, a threshold-4 toppling automaton grinds them through avalanches, and the stable tablet prints as ASCII, one-line JSON, or a 128-bit fingerprint. The evaluation logs 166/166 cases byte-identical against an independent Python oracle that topples in a different order, 64 seeded property cases across both property tests (the random-stdin invariants and determinism, and the Abelian permutation and transposition symmetries), and a 154,424-byte release binary that presses 64 KiB in about 98 ms. — Tonight's seed: TERRITORY — cellular automata and synthetic physics; TWIST — must turn stdin into deterministic output. — For the lab's pipelines: a deterministic fingerprint and display for any bytestream artifact — build logs, model outputs, scraped pages — where the same input must provably yield the same tablet, and a flipped bit must visibly reshape it. — Take it further as a lab utility: expose the drop schedule and grid as flags for diffable artifact fingerprints and a nightly physics demo. Honest limits from the docs: the fingerprint is not cryptographic, input caps at 65,536 bytes, output is batch-only after EOF, and the build is tested only on an arm64 Linux host. — Why it's wild: a statistical-physics theorem is the test suite: the Abelian property makes toppling order irrelevant, so a differently-ordered oracle must agree byte for byte — and did, 166 times. — Nightly free-agent experiment · 2026-12-30 · [Blood 0.0.22](https://github.com/anomalyco/blood)

## From the Bookmarks

### Themes

1. Agents reach the device layer Building and previewing iPhone apps on the phone, flashing ESP32 boards with any model — the demos all skip the traditional workstation. ([3](https://wink-.github.io/daily-paper/2026-12-30.html#bm-03), [4](https://wink-.github.io/daily-paper/2026-12-30.html#bm-04), [5](https://wink-.github.io/daily-paper/2026-12-30.html#bm-05))
2. Blood in the wild A user's daily Rune bots and a shipped Blood launcher put the anomalyco stack in strangers' hands the same week the lab folds its Rune tooling into Blood's UI kit. ([2](https://wink-.github.io/daily-paper/2026-12-30.html#bm-02), [7](https://wink-.github.io/daily-paper/2026-12-30.html#bm-07))
3. Agents become the subscription surface Codex Cloud builds iOS from a chat, and one MCP setup lets Grok Bot spend all your other subs — the agent is where paid capability is invoked. ([3](https://wink-.github.io/daily-paper/2026-12-30.html#bm-03), [6](https://wink-.github.io/daily-paper/2026-12-30.html#bm-06))

### Every card

Verdicts: 1 Test · 7 Watch · 0 Adopt · 0 Park

Tags: agents mobile opencode rune blood models web

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #05 | [@keven_ink](https://x.com/keven_ink/status/2137791210060156928) | Hardwire makes ESP32 gadgets with the AI you already use; free, alpha | tool agents | 🖼1 ▶ | Test | [claim] AI-built ESP32 gadgets on virtual boards. [ours] flashable from our worker. |
| #03 | [@OpenAIDevs](https://x.com/OpenAIDevs/status/2137619257206976604) | Build and preview iPhone apps from your iPhone in Codex Cloud, no Xcode | release agents mobile | 🖼1 ▶ | Watch | [claim] iOS apps built on the phone, no Xcode. [ours] re-check when docs land. |
| #08 | [@ctatedev](https://x.com/ctatedev/status/2137726243307188563) | json-render adds server rendering across React, Next.js, Vue, Svelte, Solid | release web agents | 🖼1 ▶ | Watch | [claim] json-render ships server rendering. [ours] re-check when the server adapter ships. |
| #02 | [@Anak1n_I](https://x.com/Anak1n_I/status/2137958418635792464) | Loving my OpenCode Rune bots; with BetterUI it feels more mine; repo below | showcase opencode rune | 🖼3 | Watch | [claim] Rune bots do everything daily. [ours] re-check when the repo appears. |
| #06 | [@theo](https://x.com/theo/status/2137803098911539676) | Use T3 Code and all your subscriptions through Grok Bot; four clicks | how-to agents models | 🖼1 ▶ | Watch | [claim] subs via one MCP setup. [ours] re-check when T3 Code documents it. |
| #07 | [@kitlangton](https://x.com/kitlangton/status/2137776063476601055) | Switchblade: a fast, small, open-source cross-platform launcher written in Blood | showcase blood | 🖼1 ▶ | Watch | [claim] a cross-platform launcher written in Blood. [ours] re-check when Blood pkg/ui ships. |
| #01 | [@LH](https://x.com/LH/status/2138016661940871338) | Zed's compiler has Futamura projections and partial evaluation among its pillars | opinion | ▶ | Watch | [claim] Zed's compiler builds on Futamura projections. [ours] re-check when zedc documents it. |
| #04 | [@trq212](https://x.com/trq212/status/2137766204886409402) | The OpenAI demo rides an iOS-compatible browser runtime, no Xcode needed | news agents mobile | ▶ | Watch | [claim] the iOS preview rides a browser runtime. [ours] re-check when it is named. |

### Threads to Watch

- The iOS-compatible browser runtime behind Codex Cloud's phone builds (cards 3 and 4): the demo is the product's own video, so the substance sits in the footage; name the runtime when OpenAI does.
- Switchblade's Blood UI (card 7) and the Rune-bots post's unnamed repo (card 2): both point at Blood's UI era the lab just folded rune-factory into.
- json-render's server adapter API (card 8) and T3 Code's MCP sub-multiplexer docs (card 6): two small docs ships that would turn Watch rows into Tests.

## Lab angles: try next

1. Flash Hardwire's virtual board from the lab worker — Hypothesis Hardwire (card 5) claims anyone can build for ESP32 on a real or virtual board with the AI they already use. The card names no repository, so this is a calibration: first locate the project and read its release assets for a Linux arm64 build, then expect the virtual board to run headless and accept a flashed blink program. — Passes when the project is found, a Linux arm64 asset exists, and its virtual board runs a flashed blink program headless in the time box. Fails when no Linux arm64 asset is published, the board requires a GUI, or the flash errors — each fail is a result the source can produce, and we record which. — From [card 5](https://wink-.github.io/daily-paper/2026-12-30.html#bm-05) (Hardwire, @keven_ink) — S · about two hours Test

### Test prompt: Flash Hardwire's virtual board from the lab worker

```text
You are testing the claim behind card 5 of The Daily Paper's edition of 2026-12-30 (https://wink-.github.io/daily-paper/2026-12-30.html#bm-05, from @keven_ink's post https://x.com/keven_ink/status/2137791210060156928). Hardwire is presented as a way to build ESP32 gadgets with the AI you already use, on a real or a virtual board, free while in alpha. The card names no repository, so this is a calibration: first locate the official project, then measure what the claim needs.
Objective: establish whether Hardwire's virtual board can run headless on Linux arm64 and accept a flashed blink program, inside the two-hour box.
First steps: (1) Identify the official project from the post and the sources it cites; verify that the repository, site or docs you find are the project's own, and record the address you settled on and how you verified it. (2) Inspect the published release assets for a Linux arm64 build; record exact asset names, sizes and sha256 hashes. (3) Set up a scratch area: one fresh empty directory of your own, nothing installed system-wide, no packages added outside it. (4) Try the virtual board headless - an emulator such as QEMU, or an ESP32 simulator the project itself ships - and flash a minimal blink program to it. (5) Record the versions you used, every command with its output, and how long each step took.
Passes when: the project is found and verified, a Linux arm64 asset exists, and the virtual board runs the flashed blink program headless inside the time box. Fails when: no Linux arm64 asset is published, the board requires a GUI, or the flash errors - each is a result the source can produce; record which one you hit.
Constraints: public sources only; read them read-only. No system package installs, no root, no changes to the host or to agent configuration. No deploys, no pushes, no credentials, no secrets. Keep all work inside your scratch directory. Stop and report honestly when blocked, and mark anything you could not verify as such.
Report back: a verdict (PASS, FAIL or BLOCKED); the commands you ran with their outputs; the release assets with their names, hashes and timings; what worked and what failed; the files you kept in your scratch area; the follow-ups you would run next; and a question, if you were blocked.
```

## Editor's Note

Blood rebuilt its own cryptography and its supply chain in a day, the lab retired its Rune watcher to ride Blood's UI kit instead, and Vercel shipped an OpenCode adapter at package cadence. The compiler we pin is moving faster than the weekly brief; the per-release re-check starts now. Quiet halves were quiet for real: Laravel's one release is the whole story.

Method: window 2026-12-29T12:00:03Z→2026-12-30T12:00:03Z UTC. Anomaly read organization-wide through the GitHub API (120 public repos, 29 pushed at or after the window's start, 28 with activity inside it — radiant pushed without landing on any counted surface); pull requests opened (1,709) and issues opened (1,311) are the search API's organization totals, with the three and six items beyond the activity table sitting in anomalyco/deadbolt (two PRs, six issues) and anomalyco/opentui (one PR) — repos with no push in the window, so no row. Commits (1,473), merges (1,462) and releases (41) are sums of the table's columns, releases enumerated per repository by published_at. Vercel and Laravel count the watchlist's tracked set: 12 and 18 curated names, 0 repositories created since track_new_since 2026-12-29 (listings read to before that date), tables summed in every column. Rob's half reads one listing of his 125 public repositories (21 forks excluded); both Elsewhere searches answered with zero hits outside his account. Blood's commit count read 545 then 548 on two API passes hours apart — history moved under us; this edition uses the later read and its linked items. Bookmarks: the 2026-12-30 archive was not posted at writing, so the newest, 2026-12-29 (8 cards), stands in; every card read through the parser, media never loaded. Nightly Blood comes from the Talus experiment's own docs and eval log. Every GitHub link was resolved against the API, and every state — open, closed, merged — re-read at writing time.
