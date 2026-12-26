# The Daily Paper — December 26, 2026

**Bloodshot ships: Anomaly's GPU film studio went public and cut two releases overnight**

*Anomaly created bloodshot at 22:13 UTC and published v0.1.0 two minutes later — "a deterministic, code-first GPU motion graphics and film studio written in Blood" — then v0.1.1 with signed Linux builds, while the Blood repository absorbed 1,203 pull requests.*

_Yesterday's thread, answered_

Edition: https://wink-.github.io/daily-paper/2026-12-26.html · Data: https://wink-.github.io/daily-paper/data/2026-12-26.json

Window: Dec 25, 12:00:04 UTC → Dec 26, 12:00:04 UTC

The day's answer belonged to [bloodshot](https://github.com/anomalyco/bloodshot), the name yesterday's edition left at "re-check today". The repository appeared at [v0.1.0](https://github.com/anomalyco/bloodshot/releases/tag/v0.1.0) on December 25 at 22:15 UTC, within three minutes of its first commit, with the release notes doing the describing: a deterministic, code-first GPU motion graphics and film studio written in Blood. [v0.1.1](https://github.com/anomalyco/bloodshot/releases/tag/v0.1.1) followed at 23:58 with Linux x86_64 CLI builds signed with Anomaly's ed25519 release key, distributed through Homebrew and AUR. In its first hours the repository took 68 commits, 76 pull requests, 67 merges, 52 issues and three README rewrites.

Beneath it, the language moved at full pace: [blood](https://github.com/anomalyco/blood) took 1,045 commits on dev — 745 of them under Kit Langton's name — 1,203 pull requests opened, 1,040 merged and 651 issues filed, with no release of its own (v0.0.23 had landed at 08:48 UTC, before the window opened). Anomaly also shipped four repositories' worth of native Windows x64 support in one window, from thermite to blood-watch.

The wider current ran the same way: a bookmark-born Blood browser, [blood-browser](https://github.com/context-dot-dev/blood-browser), collected 1,146 stars within a day of creation; Rysana launched FTLC with a 405×-faster-builds claim; and Vercel's [eve](https://github.com/vercel/eve) showed the other direction, merging a fix that feeds AI Gateway models into the pinned OpenCode binary its benchmarks run ([vercel/eve#8358](https://github.com/vercel/eve/pull/8358)).

## Signals for us

- Convergence [claim] three Blood browsers from scratch in days: Hemoglobin, blood-browser, dormer. [ours] the agent-browser layer is being rebuilt cheap; test one. [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser)
- Use [claim] Vercel's eve agent framework benchmarks through a pinned opencode@2.4.2 binary and AI Gateway models. [ours] OpenCode is other labs' harness; keep our plugin surface stable. [vercel/eve#8358](https://github.com/vercel/eve/pull/8358)
- Motion [claim] thermite, psychoscript and thorn merged native Windows x64 support in one window; blood-watch's fix landed just after it closed. [ours] platforms we don't run get first-class builds before we need them. [psychoscript#522](https://github.com/anomalyco/psychoscript/pull/522)
- Number [claim] FTLC claims 405× faster C/C++ builds, 1.21× faster runs, 1.74× smaller binaries than GCC 16 at -O3, its own RocksDB replay. [ours] a compiler claim to calibrate on our scratch C. [rysana.com/ftlc](https://rysana.com/ftlc)
- Price [claim] an open models.dev PR adds GLM-5.4 to lyceum; the AI SDK merged gateway settings files v5 and v6. [ours] our failover plugin rides these catalogs; re-price weekly. [vercel/ai#26802](https://github.com/vercel/ai/pull/26802)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 114 public repos scanned · 21 pushed in the window · 1 new (bloodshot)
- 1423 commits on default branches
- 1726 PRs opened · 1408 merged
- 1146 issues opened · 12 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood](https://github.com/anomalyco/blood) | 1045 | 1203 | 1040 | 651 | 0 |
| [opencode](https://github.com/anomalyco/opencode) | 53 | 95 | 53 | 125 | 0 |
| [browse](https://github.com/anomalyco/browse) | 53 | 91 | 53 | 111 | 0 |
| [bloodshot · README](https://github.com/anomalyco/bloodshot) | 68 | 76 | 67 | 52 | 3 |
| [models.dev](https://github.com/anomalyco/models.dev) | 71 | 81 | 71 | 8 | 0 |
| [rune](https://github.com/anomalyco/rune) | 0 | 56 | 0 | 141 | 0 |
| [baku](https://github.com/anomalyco/baku) | 54 | 34 | 55 | 3 | 0 |
| [darkline](https://github.com/anomalyco/darkline) | 26 | 37 | 32 | 19 | 8 |
| [hex · README](https://github.com/anomalyco/hex) | 14 | 14 | 14 | 19 | 0 |
| [psychoscript](https://github.com/anomalyco/psychoscript) | 6 | 11 | 6 | 6 | 0 |
| [tear](https://github.com/anomalyco/tear) | 10 | 8 | 10 | 0 | 0 |
| [thorn · README](https://github.com/anomalyco/thorn) | 9 | 2 | 2 | 5 | 1 |
| [thermite · README](https://github.com/anomalyco/thermite) | 2 | 3 | 2 | 0 | 0 |
| [thorn-packages](https://github.com/anomalyco/thorn-packages) | 4 | 1 | 0 | 1 | 0 |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 4 | 0 | 0 | 0 | 0 |
| [spaceman](https://github.com/anomalyco/spaceman) | 1 | 1 | 1 | 1 | 0 |
| [opentunnel](https://github.com/anomalyco/opentunnel) | 1 | 1 | 1 | 0 | 0 |
| [nightmail](https://github.com/anomalyco/nightmail) | 1 | 1 | 1 | 0 | 0 |
| [blood-watch](https://github.com/anomalyco/blood-watch) | 0 | 3 | 0 | 0 | 0 |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | 0 | 2 | 0 | 2 | 0 |
| [opentui-index](https://github.com/anomalyco/opentui-index) | 1 | 0 | 0 | 0 | 0 |

### Anomaly Watch — OpenCode & Rune

- OpenCode fixed what our plugins sit on — Two merges touch the plugin path directly: core now loads "disk and MCP skills before external plugins" ([#76371](https://github.com/anomalyco/opencode/pull/76371), merged) and the CLI reloads local plugins when symlink targets change ([#76382](https://github.com/anomalyco/opencode/pull/76382), merged). A new issue reports Code Mode execute and opencode.session.* ignoring ask permission rules ([#76373](https://github.com/anomalyco/opencode/issues/76373), open). — opencode · [PR](https://github.com/anomalyco/opencode/pull/76371) — Why it matters: our plugins and Code Mode sessions live exactly on this path; the permission gap is worth a look before we rely on ask.
- Rune ran a validation sweep without merging — Zero commits reached dev, but 56 pull requests were opened and 141 issues filed — a GPU hardening campaign: Metal render-pass and Vulkan bind-group validation, SPIR-V backend wrapping bugs. [#12210](https://github.com/anomalyco/rune/issues/12210) and [#12211](https://github.com/anomalyco/rune/issues/12211) are open. — rune · [issue](https://github.com/anomalyco/rune/issues/12211) — Why it matters: Rune is the GPU layer under the tools we watch; a validation sweep this size usually precedes a release.

### Anomaly Watch — Releases & PRs

- bloodshot v0.1.0 and v0.1.1 — "Initial public 0.1.0 release of Bloodshot, a deterministic, code-first GPU motion graphics and film studio written in Blood." v0.1.1 added signed Linux x86_64 CLI builds with Homebrew and AUR distribution. Three releases counted, including a pinned Linux sysroot. — bloodshot · [v0.1.0](https://github.com/anomalyco/bloodshot/releases/tag/v0.1.0) · [v0.1.1](https://github.com/anomalyco/bloodshot/releases/tag/v0.1.1)
- thorn v0.3.15, Windows finished — "finish native Windows x64 build, runtime, and tests" landed on the README, and "recatalog 0.3.15 approved builds (95 packages)" — the installer now covers Windows too. — thorn · [v0.3.15](https://github.com/anomalyco/thorn/releases/tag/v0.3.15) · [README commit](https://github.com/anomalyco/thorn/commit/7f46c885c1388b51f11577f62bf5fbc7ca86820a)
- darkline cut six stable releases — v1.6.0 brought "Direct PDF editing and tables" — move, resize, reflow and delete text blocks with O(1) undo — plus v1.5.18 through v1.5.22 for redaction, search, undo freezes and Windows printing, and two iOS betas. — darkline · [v1.6.0](https://github.com/anomalyco/darkline/releases/tag/v1.6.0)

### Anomaly Watch — Tools & Libraries

- browse: the agent's tab, kept — 53 commits and 91 pull requests around agent browser control: Firefox BiDi fixes, shadow-root snapshots, and a README change so "an agent's tab stays open when the user takes it back with the toolbar button". A merged PR now accepts Mistral Vibe's inline mcp_servers list ([#942](https://github.com/anomalyco/browse/pull/942)). — browse · [README commit](https://github.com/anomalyco/browse/commit/e5f40299bf86cf78e6ce36ae43b3c4797b99ab92)
- hex gains a Korean model and steadier streams — The README now recommends "KoASR Nano 450M as the recommended Korean model" ([#4465](https://github.com/anomalyco/hex/commit/69e2a6186538e24f62e4768af58ae3f62969c998)), while six merged PRs fixed the SDK's stream ordering, retries and the 64 Ki SSE limit. — hex · [README commit](https://github.com/anomalyco/hex/commit/69e2a6186538e24f62e4768af58ae3f62969c998)
- tear turns known bugs into tests — Merged: "export a run that ends on a known bug as a passing test" ([#407](https://github.com/anomalyco/tear/pull/407)), plus virtual-clock ordering fixes for host time. — tear · [PR](https://github.com/anomalyco/tear/pull/407)
- baku hardened its sandbox, dropped its past — 55 merges: Landlock allowances for CUDA, a garment-solver contact fix, removal of the dead ba-ext v1 subsystem and deprecated CLI flags, and the legacy unwrapped session_rpc transport gone ([#612](https://github.com/anomalyco/baku/pull/612), [#611](https://github.com/anomalyco/baku/pull/611)). — baku · [PR](https://github.com/anomalyco/baku/pull/612)
- nightmail binds DMARC to one From — Merged: "Inbound mail: bind DMARC PASS to one literal From and emit dmarcDomain" ([#1496](https://github.com/anomalyco/nightmail/pull/1496)) — a stricter inbound-mail identity story. — nightmail · [PR](https://github.com/anomalyco/nightmail/pull/1496)
- models.dev keeps swallowing catalogs — 71 commits: OpenRouter, NanoGPT, Hugging Face and Kilo catalog syncs merged, new providers (BuildItOmi, DropRouter), and an open PR adding GLM-5.4 to the lyceum catalog ([#18061](https://github.com/anomalyco/models.dev/pull/18061)). — models.dev · [PR](https://github.com/anomalyco/models.dev/pull/18061)

### Anomaly Watch — Upstream for Our Lab

Blood itself published nothing today: [v0.0.23](https://github.com/anomalyco/blood/releases/tag/v0.0.23) was released at 08:48 UTC on December 25, before this window began, and no tag followed inside it. What the window did give our stack: the plugin-loading and symlink-reload fixes in opencode that our plugins ride on, four repositories' worth of Windows x64 builds (thermite, psychoscript [#522](https://github.com/anomalyco/psychoscript/pull/522), thorn, blood-watch) that widen where Blood tooling runs, and models.dev's continued cataloging — the open [GLM-5.4 PR](https://github.com/anomalyco/models.dev/pull/18061) would put our gateway's model into one more public catalog.

### Anomaly Watch — What to Watch

- Rune's 141-issue, 56-PR validation sweep has not merged; watch for the release that absorbs it.
- blood-watch's Windows x64 CLI fix ([#10](https://github.com/anomalyco/blood-watch/pull/10)) and its Linux and Windows x64 CI workflow ([#11](https://github.com/anomalyco/blood-watch/pull/11)) merged minutes after the window closed; its star ladder and velocity feature ([#9](https://github.com/anomalyco/blood-watch/pull/9)) closed unmerged.
- radiant and wrath were pushed since the window began but show no default-branch activity inside it; their pushes landed on other branches.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 248 public repos scanned · 11 pushed in the window · 0 new
- 105 commits on default branches
- 148 PRs opened · 108 merged
- 9 issues opened · 5 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [turborepo](https://github.com/vercel/turborepo) | 82 | 73 | 82 | 0 | 1 |
| [eve](https://github.com/vercel/eve) | 11 | 28 | 11 | 0 | 3 |
| [ai](https://github.com/vercel/ai) | 1 | 17 | 3 | 3 | 0 |
| [chat](https://github.com/vercel/chat) | 6 | 5 | 6 | 2 | 0 |
| [next.js](https://github.com/vercel/next.js) | 4 | 9 | 3 | 1 | 1 |
| [flags](https://github.com/vercel/flags) | 0 | 2 | 2 | 0 | 0 |
| [sandbox](https://github.com/vercel/sandbox) | 1 | 1 | 1 | 0 | 0 |
| [workflow](https://github.com/vercel/workflow) | 0 | 2 | 0 | 1 | 0 |
| [board](https://github.com/vercel/board) | 0 | 1 | 0 | 2 | 0 |
| [otel](https://github.com/vercel/otel) | 0 | 1 | 0 | 0 | 0 |
| [sdk](https://github.com/vercel/sdk) | 0 | 1 | 0 | 0 | 0 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- Next.js stabilizes agentFeedback — Canary [v16.6.0-canary.36](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.36) ships "Stabilize the agentFeedback config option" ([#102960](https://github.com/vercel/next.js/pull/102960), merged yesterday morning): a top-level next.config key, no longer experimental. An open PR would "remove dead weight from published next package (-28.5 MiB)" ([#103904](https://github.com/vercel/next.js/pull/103904)). — next.js · [release](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.36) — Why it matters: agent feedback is becoming a framework-native surface, the same direction our paper's agent-facing files take.
- Turborepo kept the refactor pace — 82 commits, 82 merges: seven commands converted to CliCommand, from the binary itself ([#15748](https://github.com/vercel/turborepo/pull/15748), 16:09 UTC) through trace (#15788) and the daemon (#15803) to the docs ([#15824](https://github.com/vercel/turborepo/pull/15824), 22:55 UTC). Canary [v2.11.18-canary.5](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.5) packaged it. — turborepo · [release](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.5)
- AI SDK: code-mode limits, quadratic streaming — An open PR wants code mode to "include input schema limits in tool signatures" — minimum, maximum, maxLength, maxItems and pattern are enforced but never shown to the model ([#26814](https://github.com/vercel/ai/pull/26814)). An open issue reports "streaming a long tool input takes quadratic CPU time" ([#26817](https://github.com/vercel/ai/issues/26817)). Gateway model settings files v5 and v6 were merged ([#26802](https://github.com/vercel/ai/pull/26802)). — ai · [PR](https://github.com/vercel/ai/pull/26814) — Why it matters: our Code Mode use has the same shape: signatures the model sees, limits it doesn't.

### Vercel Watch — Releases & PRs

- eve shipped three releases — [eve@1.28.0](https://github.com/vercel/eve/releases/tag/eve%401.28.0) adds allowEmptyStop "so root sessions can opt into empty-stop recovery retries" plus session-key resolvers for its Telegram, Slack and Teams channels. [@eve/video@0.1.4](https://github.com/vercel/eve/releases/tag/%40eve%2Fvideo%400.1.4) and [@eve/self-improvement@0.9.1](https://github.com/vercel/eve/releases/tag/%40eve%2Fself-improvement%400.9.1) upgraded vendored runtimes (@vercel/sandbox 5.4.1, MCP server 2.6.0, ai 7.1.20). — eve · [eve@1.28.0](https://github.com/vercel/eve/releases/tag/eve%401.28.0)
- flags untied from Next.js internals — Merged: "Remove the Next.js implementation from @vercel/flags-core" ([#801](https://github.com/vercel/flags/pull/801)) and "Require a live Next.js request before flag evaluation" ([#800](https://github.com/vercel/flags/pull/800)). Open: @flags-sdk/precompute for static page variants ([#806](https://github.com/vercel/flags/pull/806)). — flags · [PR](https://github.com/vercel/flags/pull/801)
- chat gained a vendor-official Jira adapter — Merged: "add Atlassian's Jira adapter as vendor-official" ([#1400](https://github.com/vercel/chat/pull/1400)), with MarkdownV2 and link-rendering fixes across Telegram, Slack and WhatsApp. — chat · [PR](https://github.com/vercel/chat/pull/1400)

### Vercel Watch — Tools & Libraries

- eve's benchmark bench learned new models — Merged in-window: "fix(bench): supplement OpenCode config with missing AI Gateway models" ([#8358](https://github.com/vercel/eve/pull/8358)) — the pinned opencode@2.4.2 binary runs with OPENCODE_DISABLE_MODELS_FETCH=1, so gateway models absent from its compiled catalog "fail every trial"; the bench now fetches the catalog entry itself. The default Google benchmark model moved to google/gemini-helium ([#8355](https://github.com/vercel/eve/pull/8355), merged). — eve · [PR](https://github.com/vercel/eve/pull/8358)
- workflow's world-postgres gaps — Two open PRs: a polling fallback for live stream readers ([#6264](https://github.com/vercel/workflow/pull/6264)) and queueing runs whose first job was never queued ([#6263](https://github.com/vercel/workflow/pull/6263)), against an open issue on transaction-mode poolers. — workflow · [PR](https://github.com/vercel/workflow/pull/6264)
- sandbox refreshed its image, sdk generated — Merged: "refresh Ubuntu security snapshot and coding tools" ([#590](https://github.com/vercel/sandbox/pull/590)). The generated SDK updated to VERCEL 1.28.82 ([#482](https://github.com/vercel/sdk/pull/482), open). otel has an open PR skipping writes to spans that already ended ([#245](https://github.com/vercel/otel/pull/245)). — sandbox · [PR](https://github.com/vercel/sandbox/pull/590)

### Vercel Watch — Leading edge for us

The eve benchmark fix is the day's quiet confession: one of the largest agent platforms measures its models through OpenCode, pinned at 2.4.2, with a workaround to feed it AI Gateway models its compiled catalog lacks. Our plugins run in the same harness family — the plugin-path fixes in Anomaly's opencode today (skills before external plugins, symlink-target reloads) are the ones our surface depends on. The AI SDK's code-mode PR describes a limit our own Code Mode sessions share: a tool signature that cannot express its constraints. Next.js promoting agentFeedback to a stable top-level config option says where framework-native agent surfaces are going — our paper's agent files are a small version of the same bet.

### Vercel Watch — What to Watch

- @flags-sdk/precompute ([#806](https://github.com/vercel/flags/pull/806), open): static Next.js page variants chosen per request — re-check when it ships a version package.
- The AI SDK's schema-limits PR ([#26814](https://github.com/vercel/ai/pull/26814)) and its quadratic-streaming issue ([#26817](https://github.com/vercel/ai/issues/26817)): both open; either landing changes what our tool signatures can say.
- vercel-rs and vercel-py were pushed since the window began but show no default-branch activity inside it.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 176 public repos scanned · 25 pushed in the window · 0 new
- 57 commits on default branches
- 34 PRs opened · 35 merged
- 18 issues opened · 0 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [go-framework](https://github.com/laravel/go-framework) | 22 | 1 | 21 | 5 | 0 |
| [rust-framework](https://github.com/laravel/rust-framework) | 1 | 2 | 0 | 11 | 0 |
| [cloud-starter-kits](https://github.com/laravel/cloud-starter-kits) | 13 | 0 | 0 | 0 | 0 |
| [nova-devtool](https://github.com/laravel/nova-devtool) | 0 | 3 | 6 | 0 | 0 |
| [vonage-notification-channel](https://github.com/laravel/vonage-notification-channel) | 1 | 1 | 1 | 0 | 0 |
| [envoy](https://github.com/laravel/envoy) | 1 | 1 | 1 | 0 | 0 |
| [slack-notification-channel](https://github.com/laravel/slack-notification-channel) | 1 | 1 | 1 | 0 | 0 |
| [ui](https://github.com/laravel/ui) | 1 | 1 | 1 | 0 | 0 |
| [forge-sdk](https://github.com/laravel/forge-sdk) | 1 | 1 | 1 | 0 | 0 |
| [dusk](https://github.com/laravel/dusk) | 1 | 1 | 1 | 0 | 0 |
| [ai](https://github.com/laravel/ai) | 1 | 1 | 1 | 0 | 0 |
| [boost](https://github.com/laravel/boost) | 1 | 0 | 1 | 0 | 0 |
| [cloud-starter-laravel-rust](https://github.com/laravel/cloud-starter-laravel-rust) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-go](https://github.com/laravel/cloud-starter-laravel-go) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-svelte](https://github.com/laravel/cloud-starter-laravel-svelte) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-vue](https://github.com/laravel/cloud-starter-laravel-vue) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-livewire](https://github.com/laravel/cloud-starter-laravel-livewire) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-react](https://github.com/laravel/cloud-starter-laravel-react) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel](https://github.com/laravel/cloud-starter-laravel) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nextjs](https://github.com/laravel/cloud-starter-nextjs) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-astro](https://github.com/laravel/cloud-starter-astro) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nuxt](https://github.com/laravel/cloud-starter-nuxt) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-rails](https://github.com/laravel/cloud-starter-rails) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-express](https://github.com/laravel/cloud-starter-express) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-fastapi](https://github.com/laravel/cloud-starter-fastapi) | 1 | 0 | 0 | 0 | 0 |

### Laravel Watch — Framework & Core Packages

The framework repository itself was not pushed in the window, but thirteen pull requests were opened against it — from forks, so the repo's push time does not move. The standouts, all open at the window's close: "[14.x] Skip session writes when nothing changed" ([#63178](https://github.com/laravel/framework/pull/63178)), "Add a command to generate an OPcache preload file" ([#63170](https://github.com/laravel/framework/pull/63170)), "Fix slow Cache::many() on the database store" ([#63173](https://github.com/laravel/framework/pull/63173)), and "Stream Cartesian products in LazyCollection::crossJoin" ([#63169](https://github.com/laravel/framework/pull/63169)). boost merged "Preserve columns in EXTRACT, TRIM, and IS DISTINCT FROM when applying table prefixes" ([#1131](https://github.com/laravel/boost/pull/1131)), and laravel/ai merged "Fail when a stored attachment is missing from its disk" ([#1323](https://github.com/laravel/ai/pull/1323)).

### Laravel Watch — Releases & PRs

No releases in the window. Thirty-five pull requests merged across the org, led by go-framework's 21 and nova-devtool's 6; six repositories (dusk, forge-sdk, ui, envoy, slack-notification-channel, vonage-notification-channel) each merged a CI bump of shivammathur/setup-php.

### Laravel Watch — Tools & Libraries

- go-framework taught its AI agents manners — Twenty-one merges on Laravel Go: "Apply the timeout of AI prompts and agents" ([#933](https://github.com/laravel/go-framework/pull/933)), "Send Anthropic's web searches back with Claude's turn" ([#923](https://github.com/laravel/go-framework/pull/923)), "Don't run AI tool calls cut off by the token limit" ([#922](https://github.com/laravel/go-framework/pull/922)), and "Explain that tool approval is confirmation, not authorization" ([#919](https://github.com/laravel/go-framework/pull/919)). — go-framework · [PR](https://github.com/laravel/go-framework/pull/933)
- rust-framework collected eleven issues — No merges, but eleven new issues: "Read values encrypted by Laravel PHP's encrypt()" ([#1528](https://github.com/laravel/rust-framework/issues/1528), open), a workflow's unique key not held across retries ([#1534](https://github.com/laravel/rust-framework/issues/1534), open), and a MySQL cache lock that never releases past 255 characters. Two PRs remain open. — rust-framework · [issue](https://github.com/laravel/rust-framework/issues/1528)
- nova-devtool aligned with Nova 6 — Six merges: "Require Laravel Nova 6 and match the component stubs to its design" ([#129](https://github.com/laravel/nova-devtool/pull/129)) plus 2.x pins for Nova 5, and README commands that name the version. — nova-devtool · [PR](https://github.com/laravel/nova-devtool/pull/129)
- cloud-starter-kits synced thirteen starters — Thirteen commits: each starter "sync with upstream" — the Laravel ones now carry the rust and go framework starters — and dependency bumps for the nextjs, nuxt, rails, express, fastapi and astro starters. — cloud-starter-kits · [commits](https://github.com/laravel/cloud-starter-kits/commits/main)

### Laravel Watch — For our Laravel app

Three of the open framework PRs read like our wish list, as our inference from the PR bodies: skipping session writes when nothing changed ([#63178](https://github.com/laravel/framework/pull/63178)) would cut session-table chatter in any app with frequent requests; an OPcache preload generator ([#63170](https://github.com/laravel/framework/pull/63170)) targets the boot cost every deploy pays; and the Cache::many() database-store fix ([#63173](https://github.com/laravel/framework/pull/63173)) lands where batched reads hurt. boost's EXTRACT/TRIM prefix fix is worth a diff before our next query pass. None of these are merged yet — we read the PR texts, not a changelog — so the test, when we try one, is a worktree against 13.x/14.x branches, not a composer bump.

### Laravel Watch — What to Watch

- The framework PRs above are open; watch for the 14.x merges — the branch split (13.x and 14.x PRs in the same window) says a release line is being cut.
- rust-framework's eleven fresh issues without merges: re-check when the first of them closes.
- Outside the table, laravel/rust's "Add prunable models" issue ([#238](https://github.com/laravel/rust/issues/238), closed) and laravel/go's "when will the official version be released?" ([#120](https://github.com/laravel/go/issues/120), open) mark where the ports stand.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 118 public repositories in the listing; 20 forks, left out of every count
- 5 public repositories active in the window · 3 new (blood-gateway, opencode-free-models, opencode-model-failover)
- 14 commits on default branches · 2 pull requests opened and merged · 0 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [daily-paper](https://github.com/wink-/daily-paper) | 6 | 2 | 2 | 0 | 0 |
| [opencode-free-models · README](https://github.com/wink-/opencode-free-models) | 3 | 0 | 0 | 0 | 0 |
| [blood-gateway · README](https://github.com/wink-/blood-gateway) | 2 | 0 | 0 | 0 | 0 |
| [opencode-model-failover · README](https://github.com/wink-/opencode-model-failover) | 2 | 0 | 0 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- blood-gateway: v4 to v5 before breakfast — A new public repository created at 04:32 UTC: "Zero-import Blood wasm32 + WebGPU/WebGL2 hot-swappable cartridge engine". Two commits under Rob's own name, "Blood Gateway v4" at 03:30 and "Blood Gateway v5: ABI v4 indexed meshes & custom compute, Marble Arena, live Cloudflare DO relay" at 05:09. — blood-gateway · [v5 commit](https://github.com/wink-/blood-gateway/commit/b0505420355d8803f4a19a7ac53569e7964abfc2)
- Two OpenCode plugins, born in one hour — [opencode-free-models](https://github.com/wink-/opencode-free-models) ("rotates across free OpenCode models until one works") and [opencode-model-failover](https://github.com/wink-/opencode-model-failover) ("per-agent ordered model fallback chains for strong provider failures"), both committed by Oracle Lab between 04:13 and 04:39, the free-models agent made "subagent-capable (mode all)". — opencode-free-models · [commit](https://github.com/wink-/opencode-free-models/commit/808bb57a62c4c6ab4f3c851bffaaae655e29bda3)

### Rob's GitHub — Shipped & merged

- [#24](https://github.com/wink-/daily-paper/pull/24), "fix: five corrections to the 2026-12-25 edition", merged by Rob at 13:16 UTC on December 25; [#25](https://github.com/wink-/daily-paper/pull/25), the editor-prompt docs, merged at 13:19. Both branches authored by Oracle Lab.
- [One commit](https://github.com/wink-/Twitter-bookmarks/commit/1898802f4a08051ae24a74dc8e13cd1683772bd3) archived the bookmarks: "Bookmarks for 2026-12-25 (43 posts)" — the 43 cards this edition reads.
- github-actions[bot] rebuilt feed.xml and the files for agents after yesterday's push.

### Rob's GitHub — Open threads & next

Nothing he authored is open: the only two pull requests he opened in the window, both in daily-paper, are merged; no issue was opened in his five active repositories; and the search for his pull requests and issues in other people's public repositories returned nothing. The next moves are visible in the commits: the failover plugin's chains and the free-models agent's new subagent capability have not yet been exercised in public.

## From the Bookmarks

### Themes

1. Three browsers, one week, no Chromium. Hemoglobin, blood-browser and dormer rebuild the agent-browser layer from scratch in Blood — screenshots, Playwright and MCP included. ([11](https://wink-.github.io/daily-paper/2026-12-26.html#bm-11), [13](https://wink-.github.io/daily-paper/2026-12-26.html#bm-13), [16](https://wink-.github.io/daily-paper/2026-12-26.html#bm-16))
2. Adoption outruns the gatekeepers. nixpkgs merged Blood in a day and reverted it in twelve hours, while upstream shipped Windows builds and three more releases. ([39](https://wink-.github.io/daily-paper/2026-12-26.html#bm-39), [41](https://wink-.github.io/daily-paper/2026-12-26.html#bm-41))
3. Rewrites are learning to prove themselves. blood-anything records original behavior and verifies every ported function; FTLC publishes its benchmark method next to its 405× headline. ([17](https://wink-.github.io/daily-paper/2026-12-26.html#bm-17), [4](https://wink-.github.io/daily-paper/2026-12-26.html#bm-04), [34](https://wink-.github.io/daily-paper/2026-12-26.html#bm-34))
4. Agents are being graded on interfaces and bugs. A Rune-based runner validates ten thousand UI states for agent-built frontends; a planted-bug swarm run asks whether many agents beat one. ([2](https://wink-.github.io/daily-paper/2026-12-26.html#bm-02), [25](https://wink-.github.io/daily-paper/2026-12-26.html#bm-25))

### Every card

Verdicts: 2 Test · 18 Watch · 0 Adopt · 23 Park

Tags: blood web agents models 3d computer-use worktrees baku mobile rattle rune vercel

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #04 | [@Rysana](https://x.com/Rysana/status/2136552385015349402) | FTLC compiles C/C++ with lower latency than GCC and Clang, smaller binaries. | release | 🖼1 ▶ | Test | [claim] 405× faster builds, 1.21× faster runs. [ours] smoke FTLC in scratch. |
| #16 | [@mynameisyahia](https://x.com/mynameisyahia/status/2136600291478798415) | A 26 MB browser from scratch in Blood; Playwright, Puppeteer, Selenium support; 3.8× faster. | tool blood web computer-use | 🖼1 ▶ | Test | [claim] 3.8× faster, 34× less memory than headless Chromium. [ours] measure in scratch. |
| #02 | [@webmaster](https://x.com/webmaster/status/2136560077821677705) | A Rust/Rune Playwright-style runner validates 800 flows and 10k UI states in 15s. | tool agents rune web | 🖼1 ▶ | Watch | [claim] Rune-based runner guards agent-built UIs. [ours] re-check when the repo opens. |
| #03 | [@julionavrr](https://x.com/julionavrr/status/2136545249807729071) | bloodjs passes 91.2% of the test262 features it supports. | benchmark blood web | — | Watch | [claim] bloodjs: 91.2% of its test262 slice. [ours] re-check when the slice passes whole. |
| #06 | [@rtzll](https://x.com/rtzll/status/2136149521793216744) | sap: Blood git extension, worktrees on macOS: 1.29 GB to 2.15 MB. | tool worktrees blood | 🖼1 ▶ | Watch | [claim] 2.15 MB worktrees in 1.38s on APFS. [ours] re-check when sap ships Linux. |
| #09 | [@baronunread](https://x.com/baronunread/status/2136420709869990100) | Blood Oath: Better Auth in Blood; 18× faster on SQLite, 7× on Postgres. | release blood web | 🖼1 ▶ | Watch | [claim] auth in Blood, 18× faster on SQLite. [ours] re-check when crypto is audited. |
| #13 | [@dwhitedesign](https://x.com/dwhitedesign/status/2136059940510777375) | 452 KB background browser tabs for Mac apps and agents; 11.4× faster warm screenshots. | tool blood computer-use | 🖼1 ▶ | Watch | [claim] 452 KB browser tabs, faster warm screenshots. [ours] re-check when dormer ships Linux. |
| #17 | [@Ldataengineer](https://x.com/Ldataengineer/status/2136645027400962504) | Blood Anything: scan, migrate, verify — records original behavior so rewrites stay honest. | tool blood agents | 🖼1 ▶ | Watch | [claim] records originals, verifies each Blood port. [ours] proofkit's pattern; re-check when docs ship. |
| #25 | [@PovilasKorop](https://x.com/PovilasKorop/status/2136389262740210151) | /swarm vs no-swarm on 21 planted bugs: 20 found; swarms went deeper. | benchmark agents models | 🖼1 ▶ | Watch | [claim] swarms dug deeper on planted bugs. [ours] re-check when someone reruns it. |
| #34 | [@waynesutton](https://x.com/waynesutton/status/2135927462148427938) | Blood, Ultra, zerolang, Mk, Truss — which is fastest on Convex? | benchmark blood models | 🖼1 ▶ | Watch | [claim] five new languages raced on Convex. [ours] re-check when its method is published. |
| #38 | [@thdxr](https://x.com/thdxr/status/2136237191781064844) | another immature project: thorn | tool blood | ▶ | Watch | [claim] thorn: another public Anomaly project. [ours] re-check when thorn tags its next release. |
| #42 | [@kitlangton](https://x.com/kitlangton/status/2136585468942893119) | BLOODSHOT. | release blood | 🖼1 ▶ | Watch | [claim] bloodshot announced. [ours] re-check when its next release lands. |
| #05 | [@rtzll](https://x.com/rtzll/status/2136149524720521356) | tell your agent to branch out: sap | how-to worktrees blood | ▶ | Watch | [claim] tell your agent to branch out. [ours] re-check when sap ships Linux. |
| #11 | [@promptsson](https://x.com/promptsson/status/2136504620117578214) | Hemoglobin: a ~15 MB browser from scratch in Blood, MCP automation, Linux. | showcase blood web computer-use | — | Watch | [claim] 15 MB Linux browser with MCP automation. [ours] re-check when TLS is audited. |
| #21 | [@Gsimone](https://x.com/Gsimone/status/2136440427679011302) | New Blender short: Baku + bloodshot, ElevenLabs sounds. | showcase baku blood 3d | 🖼1 ▶ | Watch | [claim] Blender short made with Baku and bloodshot. [ours] re-check when a film ships. |
| #31 | [@kitlangton](https://x.com/kitlangton/status/2136585473699258802) | 🔗 github.com/anomalyco/bloodshot | news blood | 🖼1 ▶ | Watch | [claim] bloodshot's repo, linked whole. [ours] re-check when its next release lands. |
| #33 | [@LH](https://x.com/LH/status/2136360744627401103) | Zed bootstrapped in Zed: 35× faster builds, 28× smaller binaries, Rust exorcized. | news | — | Watch | [claim] Zed builds 35× faster in Zed. [ours] re-check when ZedLang ships its release. |
| #39 | [@grisetio](https://x.com/grisetio/status/2136152427468636315) | blood hit nixpkgs in a day; reverted in 12 hours as immature. | news blood | — | Watch | [claim] nixpkgs reverted blood as immature. [ours] re-check when nixpkgs re-merges it. |
| #43 | [@excalidraw](https://x.com/excalidraw/status/2136152338976891243) | We're cooking something up with Blood. | news blood | 🖼1 ▶ | Watch | [claim] Excalidraw is building on Blood. [ours] re-check when it ships. |
| #36 | [@garrytan](https://x.com/garrytan/status/2136209675297366298) | Code for free with particle-1 at Capy; no ads, no restrictions. | pricing models | 🖼1 ▶ | Watch | [claim] particle-1 coding is free at Capy. [ours] re-check when caps appear. |
| #14 | [@erkamyaman_ng](https://x.com/erkamyaman_ng/status/2135994546345374146) | Blood Native: truly native mobile apps with Blood, built with Expo. | tool blood mobile | 🖼1 ▶ | Park | — mobile is not ours |
| #37 | [@galfrevn](https://x.com/galfrevn/status/2136077429651468421) | typ0 (blood type 0): fx rewritten; the numbers are wild. | tool blood | 🖼1 ▶ | Park | — |
| #41 | [@kitlangton](https://x.com/kitlangton/status/2136254084927906127) | we fixed our CI; blood Windows builds are available now. | release blood | 🖼1 ▶ | Park | — our fleet is Linux |
| #01 | [@ctatedev](https://x.com/ctatedev/status/2136636164924912125) | A 211 KiB zero-compiler 3D engine in raw AArch64 machine code, CPU-only. | showcase 3d vercel | — | Park | — |
| #07 | [@jrysana](https://x.com/jrysana/status/2136659044505116839) | Thirteen release-day FTLC films, all real results. | showcase | 🖼1 | Park | — |
| #12 | [@0x_tino](https://x.com/0x_tino/status/2135621672841433426) | A browser mini-game written entirely in Blood. | showcase blood | 🖼1 ▶ | Park | — |
| #18 | [@i2cjak](https://x.com/i2cjak/status/2136608231178821972) | KiCad ported to Blood: same file format, way faster. | showcase blood | 🖼2 ▶ | Park | — |
| #22 | [@kevinrose](https://x.com/kevinrose/status/2136199711463977022) | Obsidian engine rewrite in Blood: 9–12× became 50×+. | showcase blood | — | Park | — |
| #23 | [@max_kelly](https://x.com/max_kelly/status/2135881534389510453) | Firecrawl Local, rebuilt in Blood. | showcase blood | 🖼1 ▶ | Park | — |
| #26 | [@ryanvogel](https://x.com/ryanvogel/status/2136228852661633161) | Gemini Neon designed, fabricated and ordered new hats via JLCPCB. | showcase agents models | 🖼1 ▶ | Park | — |
| #27 | [@theo](https://x.com/theo/status/2136193752117252340) | Claude reset expires in 12 hours; use it; prompts below. | how-to agents | — | Park | — |
| #28 | [@0xfflock](https://x.com/0xfflock/status/2136620558204997741) | iMac-intro-style 3D remodeling holiday video from fframes. | showcase 3d | — | Park | — |
| #30 | [@AaronCQL](https://x.com/AaronCQL/status/2136367719591346535) | bjq design stolen and rewritten: 3.5× faster, 112× faster compiles. | showcase blood | 🖼1 ▶ | Park | — |
| #08 | [@mvanhorn](https://x.com/mvanhorn/status/2136657236105826697) | We are so early; ask your agent to rewrite your app in Blood. | opinion blood | — | Park | — |
| #10 | [@prasad_pilla](https://x.com/prasad_pilla/status/2135804702155759880) | Day-one Blood builds: editors, compilers, games, bpip, computer-use — sizes and speeds. | list blood | 🖼4 | Park | — |
| #15 | [@mynameisyahia](https://x.com/mynameisyahia/status/2136600493916889221) | it's open source too: star blood-browser. | news blood web | ▶ | Park | — |
| #19 | [@LukeParkerDev](https://x.com/LukeParkerDev/status/2136594408296661197) | Beating Rust at runtime is cool; compile time is the real bottleneck. | opinion | 🖼1 | Park | — |
| #20 | [@LukeParkerDev](https://x.com/LukeParkerDev/status/2136598045534093412) | A compile-cost table; signal for agent concurrency on the same hardware. | opinion | 🖼1 | Park | — |
| #24 | [@RattleClient](https://x.com/RattleClient/status/2136217791439245810) | Rattle-coded: agents rewriting all software needs new languages, testing, verification. | opinion rattle | — | Park | — |
| #29 | [@elonmusk](https://x.com/elonmusk/status/2136508265571721228) | SpaceX trains a 3.6T model in ~20 days on 220k GB300s, custom C/C++ stack. | news | ▶ | Park | — their stack, their numbers |
| #40 | [@kitlangton](https://x.com/kitlangton/status/2136252948208619898) | Kit talks Blood with friends; video. | news blood | 🖼1 | Park | — |
| #32 | [@Mike_kim714](https://x.com/Mike_kim714/status/2136154067449581757) | Putting-gate drills at three levels; the pelz travels well. | off-topic | — | Park | — |
| #35 | [@Makera_Inc](https://x.com/Makera_Inc/status/2135367090148413556) | Makera Z1: compact desktop CNC, quick tool changes, wide materials. | hardware | — | Park | — |

### Threads to Watch

- Blood Browser and Hemoglobin both ship pre-audit — each author says don't trust the crypto yet; re-check when either posts an audit ([card 16](https://wink-.github.io/daily-paper/2026-12-26.html#bm-16), [card 11](https://wink-.github.io/daily-paper/2026-12-26.html#bm-11)).
- sap wants our worktrees but speaks Apple Silicon only; re-check when its README leaves macOS-only ([card 6](https://wink-.github.io/daily-paper/2026-12-26.html#bm-06)).
- bloodjs claims 91.2% of its test262 slice; re-check when the slice passes whole ([card 3](https://wink-.github.io/daily-paper/2026-12-26.html#bm-03)).
- FTLC's 405× is its own RocksDB replay against GCC 16 at -O3; our test calibrates it this week, and re-check when a third party reproduces it ([card 4](https://wink-.github.io/daily-paper/2026-12-26.html#bm-04)).
- The native-kit card said "we killed Chromium"; the repository is now dormer, "a deterministic rendering engine in Rust, with WebKit views" — re-check when dormer's README explains the rename ([card 13](https://wink-.github.io/daily-paper/2026-12-26.html#bm-13)).

## Lab angles: try next

1. Smoke FTLC (Rysana) on our worker and time one C probe — Hypothesis FTLC, the compiler Rysana released on Christmas Day (card 4), installs on our Linux arm64 worker from its installer and compiles a small C probe into a binary that runs and prints what it should. Its 405× headline is a geometric mean over its own corpus — a RocksDB build replayed against GCC 16 at -O3 on one thread — and our box has no GCC installed, so this test cannot decide that claim; it is a calibration of install-and-run here, with one absolute wall-clock datapoint recorded. — Passes when the installer completes in scratch, the probe compiles, the binary runs with the expected output, and the compile-plus-run wall-clock is recorded in the result log. Fails when the installer refuses, the probe fails to build, the binary misbehaves — or the probe passes before any edit, which voids the test (checked first: ftlc is absent on this machine today). — From [card 4](https://wink-.github.io/daily-paper/2026-12-26.html#bm-04) — S · about one hour Test
2. Drive Blood Browser (Context.dev) on our worker: HTML, screenshot, one MCP call — Hypothesis blood-browser, the 26 MB headless browser Context.dev wrote in Blood and released in our window (card 16), installs on Linux arm64 from its install script, which covers x64 and Arm64, and returns the post-JavaScript HTML and a screenshot of a local test page, and its built-in MCP server answers one tool call — the capability a computer-use plugin of ours would ride. Its published multipliers (3.8× faster crawl, 34× less memory versus chrome-headless-shell 151) are not re-measured here: no Chromium baseline is installed on this box, so the test is a calibration of install-and-drive, not of the numbers. — Passes when blood-browser html returns the rendered HTML of a local page, blood-browser screenshot writes a PNG, and blood-browser mcp answers one tool call, all within the box. Fails when the installer fails, any step errors, or the MCP server does not respond — or any step succeeds before the tool is installed, which voids the test (checked first: blood-browser is absent on this machine today). — From [card 16](https://wink-.github.io/daily-paper/2026-12-26.html#bm-16) — M · about two hours Test

## Editor's Note

The meter caught its quarry: bloodshot went from repository creation to a signed Linux release in one hour and forty-five minutes, and the corpus around it grew a browser layer in the same window. We proposed two cheap calibrations — a compiler and a browser — because both now install with one command and both publish their numbers.

Method: gathered from the GitHub API with read-only GET requests in the window Dec 25, 12:00:04 → Dec 26, 12:00:04 UTC. Every count came from per-repository listings; commits are those on each default branch with committer dates inside the window. The organization totals for pull requests opened (Anomaly 1726, Vercel 148, Laravel 34) and issues opened (1146, 9, 18) are the search API's counts for the window; the search exceeds its 1,000-item cap only for Anomaly, where blood was set aside with -repo: and counted separately (1203 PRs, 651 issues). What the search counts beyond the tables: Anomaly — 6 PRs (opentui 2, blood-benchmarks 2, astro-sst 1, terminal-control 1) and 2 issues (crypt 1, deadbolt 1); Vercel — 8 PRs (vercel 4, streamdown 3, ncc 1) and 0 issues; Laravel — 21 PRs (framework 13, docs 2, passkeys-server 2, passkeys 1, horizon 1, surveyor 1, vs-code-extension 1) and 2 issues (laravel/rust 1, laravel/go 1). Commit, merge and release figures are sums of the tables' per-repository counts, added twice; blood's PR and issue cells come from its own repo-scoped searches, whose totals its 24-hour listing cannot carry. radiant and wrath (Anomaly), vercel-rs and vercel-py (Vercel) were pushed since the window began but idle inside it, so they have no rows. Rob's half covers public repositories only — 118 counted to the window's end, 20 forks excluded; every named repository was checked private=false; the search for his pull requests and issues elsewhere returned only his own daily-paper pull requests, so nothing outside his repositories carries his name this window. Bookmarks were read with scripts/parse_cards.py from the 2026-12-25 archive, the latest available at press time: 43 cards, one ledger row each, its own link and media mark on every row. Every issue and pull request named open, closed or merged was asked of the API again before this commit, as were blood-watch's three pull requests, two of which merged minutes after the window closed and are counted as opened inside it. FTLC's 405×, bloodjs's 91.2% and blood-browser's multipliers are the authors' own figures; the repositories behind them were read today. The page was checked with scripts/check_edition.py --check --skip-feed.
