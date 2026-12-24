# The Daily Paper — December 24, 2026

**Rob ships a task desk where agents file the work and only a click approves it**

*A new public repository went from init to two releases in five hours overnight, while Anomaly pinned its Blood benchmarks and a bookmark claimed a compiler 1,500 times faster on a 4,000,000-SLOC Blood monorepo.*

_The desk itself_

Edition: https://wink-.github.io/daily-paper/2026-12-24.html · Data: https://wink-.github.io/daily-paper/data/2026-12-24.json

Window: Dec 23, 12:00:06 UTC → Dec 24, 12:00:06 UTC

At 20:19 UTC yesterday Rob's [opencode-tasks](https://github.com/wink-/opencode-tasks) was initialized; by 20:59 its first pull request was merged, and by 01:18 today it had shipped [v0.1.1](https://github.com/wink-/opencode-tasks/releases/tag/v0.1.1) and [v0.1.2](https://github.com/wink-/opencode-tasks/releases/tag/v0.1.2). The panel gives OpenCode Desktop a task list that agents submit and Rob accepts or rejects with a click — a queued decision message, a composer pill, a notification for anything pending, and a Windows installer. Fifteen commits: five merges by Rob, four by the lab's oracle account, six by Oracle Lab automation, all five pull requests merged.

The same loop is forming upstream. Anomaly's OpenCode merged 53 pull requests — a Home folder for Desktop, lazy Code Mode warm-up, MCP event poll delivery — and previewed [opencode-native](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.9), a Rust terminal client on the same server. Vercel's AI SDK published 137 releases, among them [@ai-sdk/harness-opencode@2.0.14](https://github.com/vercel/ai/releases/tag/%40ai-sdk/harness-opencode%402.0.14). Harnesses on both sides now agree on the shape: agents propose, software mediates, a person confirms.

And the day's one bookmark aims a large claim at our foundations: Luke Parker says his compiler cold-compiles a 4,000,000-SLOC Blood monorepo in 80 ms against 120 seconds today, fuzzed identical. We cannot test his compiler, and Anomaly's [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) is no stand-in for that monorepo: pinned to Blood 0.0.19 at 06:41 UTC, 68 minutes after Blood itself published [0.0.22](https://github.com/anomalyco/blood/releases/tag/v0.0.22), its corpus is 69 times smaller. What it can give is a reference point to scale from. That is today's test.

## Signals for us

- Motion [claim] Anomaly pinned blood-benchmarks to 0.0.19, 68 minutes after Blood itself published 0.0.22. [ours] the language moves nightly and its benchmarks trail it; pin our references and re-check next week. [Blood 0.0.22](https://github.com/anomalyco/blood/releases/tag/v0.0.22) · [blood-benchmarks #1](https://github.com/anomalyco/blood-benchmarks/commit/28710ec32bf008d244b4343d039a72301276cd74)
- Convergence [claim] Vercel publishes @ai-sdk/harness-opencode while OpenCode ships subagent_join by default and MCP event polling. [ours] harnesses are becoming the standard integration layer; our plugins should fit both doors. [harness-opencode 2.0.14](https://github.com/vercel/ai/releases/tag/%40ai-sdk/harness-opencode%402.0.14)
- Use [claim] models.dev auto-syncs the Vercel AI Gateway catalog, and OpenCode refreshes models.dev catalogs in turn. [ours] one catalog feeds both stacks; check model data there before any pricing test. [models.dev #17859](https://github.com/anomalyco/models.dev/pull/17859)
- Number [claim] A bookmark reports 80 ms cold compiles of the 4M-SLOC Blood monorepo against a 120 s baseline. [ours] blood-benchmarks, 69 times smaller, gives a reference point, not the baseline; the claim waits for its compiler. [the post](https://x.com/LukeParkerDev/status/2135596130901823762)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 112 public repos scanned · 25 pushed in the window · 0 new
- 1193 commits on default branches · 1377 PRs opened · 1115 merged
- 1250 issues opened · 17 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood README](https://github.com/anomalyco/blood) | 838 | 861 | 825 | 915 | 3 |
| [opencode](https://github.com/anomalyco/opencode) | 53 | 137 | 53 | 147 | 1 |
| [models.dev](https://github.com/anomalyco/models.dev) | 97 | 107 | 97 | 9 | — |
| [crypt](https://github.com/anomalyco/crypt) | 28 | 36 | 28 | 9 | 1 |
| [baku](https://github.com/anomalyco/baku) | 28 | 32 | 28 | 7 | — |
| [hex](https://github.com/anomalyco/hex) | 16 | 20 | 16 | 37 | — |
| [rune](https://github.com/anomalyco/rune) | 2 | 21 | 2 | 63 | — |
| [isocast README](https://github.com/anomalyco/isocast) | 19 | 65 | — | — | — |
| [darkline README](https://github.com/anomalyco/darkline) | 12 | 25 | 17 | 13 | 6 |
| [tear](https://github.com/anomalyco/tear) | 22 | 25 | 22 | 2 | — |
| [browse README](https://github.com/anomalyco/browse) | 14 | 19 | 13 | 15 | 1 |
| [nightmail](https://github.com/anomalyco/nightmail) | 9 | 9 | 9 | 6 | — |
| [thorn README](https://github.com/anomalyco/thorn) | 24 | 1 | — | 1 | 3 |
| [psychoscript](https://github.com/anomalyco/psychoscript) | — | 12 | — | 16 | — |
| [thermite](https://github.com/anomalyco/thermite) | 10 | 1 | 1 | 1 | 1 |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | 1 | 2 | 1 | 6 | 1 |
| [thorn-packages](https://github.com/anomalyco/thorn-packages) | 8 | — | — | — | — |
| [blood-benchmarks README](https://github.com/anomalyco/blood-benchmarks) | 2 | 2 | 2 | — | — |
| [spaceman](https://github.com/anomalyco/spaceman) | 1 | 1 | 1 | 2 | — |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 4 | — | — | — | — |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | — | — | 1 | — |
| [bpack README](https://github.com/anomalyco/bpack) | 2 | — | — | — | — |
| [opentui-index](https://github.com/anomalyco/opentui-index) | 1 | — | — | — | — |
| [wrath](https://github.com/anomalyco/wrath) | — | 1 | — | — | — |
| [transcribe.cpp](https://github.com/anomalyco/transcribe.cpp) | — | — | — | — | — |

### Anomaly Watch — OpenCode & Rune

- opencode-native: a Rust client, in preview — "A new terminal client for OpenCode, written in Rust… uses the same server, which is included in the download." Preview.9 ran its full suite on Linux and Windows in CI. — opencode · [release](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.9) — Why it matters: a second client on one server means our plugins and automations should behave the same — worth a worktree try before we rely on it.
- Desktop gets an experimental Home folder — Merged at 10:51 today: "replace No project with an experimental Home folder." Upstream keeps investing in the exact surface Rob's new Tasks panel lives on. — opencode · [#75716](https://github.com/anomalyco/opencode/pull/75716) — Why it matters: our Desktop-side work should track the switcher changes before they move again.
- Rune: two commits, one pinned pin — Rune itself landed prose wrapping (#11932) and a paint fix (#11914). In opencode, Desktop's rune pin was bumped to 60692252b9 at 17:41 (#75705) and reverted to the pre-EG2 pin at 18:19 (#75717) the same evening. — rune · [#11932](https://github.com/anomalyco/rune/pull/11932) · [#75717](https://github.com/anomalyco/opencode/pull/75717) — Why it matters: our Desktop rides a pinned Rune; the pin's churn says wait for the dust to settle before updating ours.

### Anomaly Watch — Releases & PRs

- Blood 0.0.20 to 0.0.22: three pre-alpha releases in one window — Anomaly's busiest repository in the window, with 861 pull requests opened and 825 merged, published v0.0.20 at 16:02 UTC yesterday, v0.0.21 at 22:05 and v0.0.22 at 05:33 today, each marked "early pre-alpha" with cryptography and TLS "unaudited". 0.0.20 fixes memory-safety bugs in the ownership checker; 0.0.21 adds Windows x86-64 archives built and verified by a three-stage bootstrap; 0.0.22 refuses private field reads across package boundaries and invalidates existing query caches. — blood · [0.0.20](https://github.com/anomalyco/blood/releases/tag/v0.0.20) · [0.0.21](https://github.com/anomalyco/blood/releases/tag/v0.0.21) · [0.0.22](https://github.com/anomalyco/blood/releases/tag/v0.0.22) — Why it matters: Blood changes nightly and without compatibility promises: a pin is a decision to revisit, and the benchmarks Anomaly pinned at 06:41 UTC already trail the language by three releases.
- Crypt 0.3.2: agents survive restarts — "Crypt opens again when an agent's helper is running, and agents stay connected when Crypt restarts." A mail client that treats agents as first-class residents. — crypt · [release](https://github.com/anomalyco/crypt/releases/tag/v0.3.2) — Why it matters: the lab's mail automations hit exactly this lock-and-restart shape.
- Browse 0.5.2: signed Windows binaries — "Windows binaries are now signed and timestamped, MCP instructions share one unified skill resource," plus iframe and snapshot fixes; the README now says so ([commit](https://github.com/anomalyco/browse/commit/0c1e7bc0440d1938e73a9fd43a32b3f502e88026)). — browse · [release](https://github.com/anomalyco/browse/releases/tag/v0.5.2) — Why it matters: computer-use from Windows workers gets installable without warnings.
- Darkline ships four point releases and two iOS betas — v1.5.8 through v1.5.11 in one day, plus iOS betas; the site grew task pages and an auto-versioned llms-full.txt (#721, #722). — darkline · [v1.5.11](https://github.com/anomalyco/darkline/releases/tag/v1.5.11) — Why it matters: llms-full.txt as a release artifact is a pattern our docs could copy.
- Thorn 0.3.11–0.3.13; Thermite 0.0.7; mobile iOS build — The Blood package manager shipped three releases; thermite gained "Automatic S3 state bucket bootstrap" for agents' infrastructure; opencode-mobile published iOS v0.575.12. — thorn · [release](https://github.com/anomalyco/thorn/releases/tag/v0.3.13) · [thermite](https://github.com/anomalyco/thermite/releases/tag/v0.0.7) — Why it matters: thermite's S3 bootstrap removes a credential-bearing step our deploy notes still do by hand.

### Anomaly Watch — Tools & Libraries

- blood-benchmarks: the yardstick arrives — Created December 22; today it pinned the Blood toolchain to 0.0.19 (#1) and added a 28-search bgrep vs ripgrep 16.0.0 suite (#5). Both landed in the README. — blood-benchmarks · [#5](https://github.com/anomalyco/blood-benchmarks/commit/0e90979cd3e180ba52350dc0aea21c9154237f90) — Why it matters: the compiler claim now has a public corpus to calibrate against — 69 times smaller than the claimed monorepo, a reference point and not the baseline.
- bpack splits into Blood libraries — "Split into Blood libraries, update to Blood 0.0.19, and add CI" — the OCI builder re-organizes around the language it is written in. — bpack · [commit](https://github.com/anomalyco/bpack/commit/a0e015de9ed3885f875ab02cae4004b647b81b49) — Why it matters: Blood's standard library is assembling in public; our builds can track it.
- models.dev: 97 merged, two by hand — Mostly automated catalog syncs; hand-landed were a vercel/auto router alias (#17862) and a fix syncing hand-authored router entries (#17864). Issue #17867 ([open](https://github.com/anomalyco/models.dev/issues/17867)): a provider limit overriding a base limit for gemini-4-carbon. — models.dev · [#17862](https://github.com/anomalyco/models.dev/pull/17862) — Why it matters: it is the model catalog our tools read; the gemini-4-carbon limit bug could bite any of our scripts.
- psychoscript: Blood's sharp edges, filed — Three open issues land on the Blood language: loops over built-ins running past timeout_ms (#476), strings silently cut at 2^24 characters (#475), and Date.parse returning NaN (#471). — psychoscript · [#475](https://github.com/anomalyco/psychoscript/issues/475) — Why it matters: if the lab writes Blood, these are the corners that bite first.

### Anomaly Watch — Upstream for Our Lab

- Code Mode: warm-up is now lazy on first execute ([#75836](https://github.com/anomalyco/opencode/pull/75836), merged 08:06); backgroundable execute with a cancel tool is proposed in [#75857](https://github.com/anomalyco/opencode/pull/75857) (open). Our scripts that wait on execute would run differently.
- subagent_join ships by default ([#75744](https://github.com/anomalyco/opencode/pull/75744)) and the standalone webfetch tool is removed ([#75741](https://github.com/anomalyco/opencode/pull/75741)): workers that joined on subagents now do so out of the box, and anything of ours calling webfetch as a tool must route elsewhere.
- MCP events can be delivered by polling ([#75813](https://github.com/anomalyco/opencode/pull/75813), merged 07:18); the companion automation PR [#75817](https://github.com/anomalyco/opencode/pull/75817) was closed without merging. The watchtower pattern may get an upstream door.
- Session search matches all words by default ([#75729](https://github.com/anomalyco/opencode/pull/75729)).
- Tear merged 22: exported distributed-test fixes across seeds, stand-ins and MessagePorts; issue [#382](https://github.com/anomalyco/tear/issues/382) (open) asks for "a Blood host helper for tear?" — a door between two things the lab watches.
- Nightmail merged 9: a spent download allowance is now a refusal, not a server error (#1495); its nightly checks filed five 5xx issues, of which [#1490](https://github.com/anomalyco/nightmail/issues/1490) closed as completed at 08:34 today.

### Anomaly Watch — What to Watch

- Baku's Blender 5.3.0 parity push: 28 merged, including a GPU snow solver that reaches through Blood's FFI ([#535](https://github.com/anomalyco/baku/pull/535)) and O(N²) material-bottleneck elimination ([#533](https://github.com/anomalyco/baku/pull/533)). Baku is ours to watch; it is also exercise for Blood.
- The Luke Parker compiler claim (80 ms vs 120 s cold, fuzzed identical): unverifiable until published — re-check when a compiler or benchmark appears; what is measurable now is a reference point on Anomaly's benchmark corpus, 69 times smaller than the claimed monorepo (see Lab angles).
- opencode #75816 (open) would enable full_codemode by default with a model allowlist — the shape of our Code Mode usage may change under our feet.
- Hex reverted the graduation of its new settings window from Labs ([#4422](https://github.com/anomalyco/hex/pull/4422)): Labs features can walk back; do not build on one.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 248 public repos scanned · 18 pushed in the window · 0 new
- 79 commits on default branches · 186 PRs opened · 83 merged
- 39 issues opened · 144 releases published, 137 of them in the ai repo

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [ai](https://github.com/vercel/ai) | 20 | 34 | 25 | 12 | 137 |
| [eve](https://github.com/vercel/eve) | 26 | 38 | 26 | 15 | 2 |
| [next.js](https://github.com/vercel/next.js) | 25 | 53 | 23 | 4 | 2 |
| [turborepo](https://github.com/vercel/turborepo) | 2 | 24 | 2 | 3 | 1 |
| [flags](https://github.com/vercel/flags) | 2 | 8 | 2 | — | — |
| [vercel-plugin](https://github.com/vercel/vercel-plugin) | — | 11 | — | — | — |
| [chat](https://github.com/vercel/chat) | 2 | 3 | 2 | 1 | — |
| [workflow](https://github.com/vercel/workflow) | — | 5 | — | 1 | — |
| [board](https://github.com/vercel/board) | 1 | 2 | 1 | 1 | — |
| [terraform-provider-vercel](https://github.com/vercel/terraform-provider-vercel) | 1 | — | 1 | 1 | 1 |
| [vercel-go](https://github.com/vercel/vercel-go) | — | 4 | — | — | — |
| [vercel](https://github.com/vercel/vercel) | — | 1 | — | 1 | — |
| [nomad](https://github.com/vercel/nomad) | — | — | 1 | — | 1 |
| [sandbox](https://github.com/vercel/sandbox) | — | 1 | — | — | — |
| [sdk](https://github.com/vercel/sdk) | — | 1 | — | — | — |
| [academy-starters](https://github.com/vercel/academy-starters) | — | 1 | — | — | — |
| [vercel-rs](https://github.com/vercel/vercel-rs) | — | — | — | — | — |
| [vercel-py](https://github.com/vercel/vercel-py) | — | — | — | — | — |

### Vercel Watch — Next.js, Turborepo & AI SDK

- Next.js: a server fast-path day — Merged on canary: lazy Web Response/Request fast paths with coalesced stream delivery (#103710), combined request stores and sync warm execution (#103711), pre-indexed .rsc and segment prefetches (#103795), memoized RouteModule.prepare (#103639). Turbopack gained Module Federation remote consumption (#97625). — next.js · [#103710](https://github.com/vercel/next.js/pull/103710) · [#97625](https://github.com/vercel/next.js/pull/97625) — Why it matters: the latency floor for any agent UI we might serve from Next.js keeps dropping, in the project's own words "perf(server)".
- The AI SDK's harness layer, tuned — 25 merged: sandbox bootstrap combined into one command (#26726), sandbox lookups cached during turn startup (#26727), Codex RPCs optimized (#26728, #26730), sandbox templates in the HarnessAgent examples (#26733). AGENTS.md now "distinguish[es] provider layer from harness layer" (#26721). 137 releases, including @ai-sdk/harness-opencode@2.0.13 and 2.0.14. — ai · [#26726](https://github.com/vercel/ai/pull/26726) · [#26721](https://github.com/vercel/ai/pull/26721) — Why it matters: Vercel builds agent harnesses — one of them for OpenCode — as products, not demos.
- Next.js writes rules for agents — Merged: "Add public repository publishing guidance for agents" (#103798) and a next-performance skill that documents --json for Request Insights (#103765); the MCP package quick start clarified localDev access (#103589). Turborepo released v2.11.18-canary.2 with 24 PRs opened. — next.js · [#103798](https://github.com/vercel/next.js/pull/103798) · [canary.34](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.34) — Why it matters: repositories are becoming agent-readable on purpose; our own AGENTS.md habits are the same move, smaller.

### Vercel Watch — Releases & PRs

- Flags merged 2 of 8 opened: skip package previews when a PR changes no packages ([#798](https://github.com/vercel/flags/pull/798)).
- Chat merged 2: WhatsApp cards render tables, charts and inline links ([#1385](https://github.com/vercel/chat/pull/1385)); StringifyOptions and chart/table prop types exported ([#1384](https://github.com/vercel/chat/pull/1384)).
- Board merged "feat(protocol): add atomic updateSchedule" ([#1158](https://github.com/vercel/board/pull/1158)) — the agent message board schedules atomically now.
- Terraform provider v5.34.0 adds auth_mode (OIDC) to vercel_blob_project_connection ([release](https://github.com/vercel/terraform-provider-vercel/releases/tag/v5.34.0)); Nomad (fork) published v2.0.5+vercel23.
- vercel-plugin: 11 PRs opened, none merged — skills synced against current docs (#576, #575, #574, #573).

### Vercel Watch — Tools & Libraries

- The agent toolbelt republished twice today: @ai-sdk/tool-bash, @ai-sdk/tool-web-fetch, @ai-sdk/tui, @ai-sdk/otel, @ai-sdk/sandbox-just-bash, @ai-sdk/workflow and workflow-harness — all in the ai repo's 137 releases.
- Idle on default branches but pushed: vercel-rs, sdk, sandbox, workflow, vercel-py (PRs only); vercel-go saw 4 PRs opened, none merged.

### Vercel Watch — Leading edge for us

- @ai-sdk/harness-opencode exists and moves twice a day: Vercel's AI SDK drives OpenCode as a harness. Our inference, untested: the lab's agents could be orchestrated through AI SDK tooling with OpenCode underneath — check Vercel's harness docs before proposing any test.
- models.dev's automated Vercel AI Gateway catalog sync (#17859 in Anomaly's org) means our model metadata and Vercel's gateway agree without us doing anything.
- Board's atomic updateSchedule and Rob's opencode-tasks are the same design — agents coordinate through a board, a human arbitrates — arriving from both directions on the same morning.

### Vercel Watch — What to Watch

- eve, "The Open Framework for Building Agents": 38 pull requests opened and 26 merged inside the window, and [eve@1.26.0](https://github.com/vercel/eve/releases/tag/eve%401.26.0) and [eve@1.27.0](https://github.com/vercel/eve/releases/tag/eve%401.27.0) published overnight; pushed again at 12:01 UTC, one minute after this window closed. First repository to read tomorrow.
- vercel-plugin's 11 open skill-sync PRs: a relational knowledge graph over the Vercel ecosystem; what its skills pin could matter to anything of ours that touches Vercel docs.
- next.js #103798 makes agent-publishing guidance a repository artifact — watch whether other Vercel repos copy it.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 176 public repos scanned · 49 pushed in the window · 0 new
- 156 commits on default branches · 150 PRs opened · 129 merged
- 112 issues opened · 14 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [surveyor README](https://github.com/laravel/surveyor) | 44 | 33 | 35 | — | 8 |
| [go-framework](https://github.com/laravel/go-framework) | 3 | 8 | 1 | 72 | — |
| [rust-framework](https://github.com/laravel/rust-framework) | 16 | 14 | 14 | 38 | — |
| [framework](https://github.com/laravel/framework) | 20 | 32 | 18 | — | — |
| [ranger](https://github.com/laravel/ranger) | 16 | 12 | 12 | — | 4 |
| [wayfinder](https://github.com/laravel/wayfinder) | 1 | 21 | 20 | — | — |
| [terraform-provider-laravel README](https://github.com/laravel/terraform-provider-laravel) | 8 | 8 | 8 | — | 1 |
| [cloud-starter-kits](https://github.com/laravel/cloud-starter-kits) | 12 | — | — | — | — |
| [echo](https://github.com/laravel/echo) | 4 | 1 | 2 | — | 1 |
| [ai](https://github.com/laravel/ai) | 2 | 1 | 2 | 2 | — |
| [octane](https://github.com/laravel/octane) | 3 | — | 3 | — | — |
| [mcp](https://github.com/laravel/mcp) | 2 | 1 | 2 | — | — |
| [vonage-notification-channel](https://github.com/laravel/vonage-notification-channel) | 2 | 1 | 1 | — | — |
| [pint](https://github.com/laravel/pint) | 1 | 2 | 1 | — | — |
| [passport](https://github.com/laravel/passport) | 1 | 1 | 1 | — | — |
| [sail](https://github.com/laravel/sail) | 1 | 1 | 1 | — | — |
| [passkeys-server](https://github.com/laravel/passkeys-server) | 1 | 1 | 1 | — | — |
| [prompts](https://github.com/laravel/prompts) | 1 | 1 | 1 | — | — |
| [sail-server](https://github.com/laravel/sail-server) | 1 | 1 | 1 | — | — |
| [agent-detector](https://github.com/laravel/agent-detector) | 1 | 1 | 1 | — | — |
| [serializable-closure](https://github.com/laravel/serializable-closure) | 1 | 1 | 1 | — | — |
| [maestro](https://github.com/laravel/maestro) | 1 | — | 1 | — | — |
| [pennant](https://github.com/laravel/pennant) | 1 | — | 1 | — | — |
| [pulse](https://github.com/laravel/pulse) | 1 | — | 1 | — | — |
| [nova-devtool](https://github.com/laravel/nova-devtool) | — | 2 | — | — | — |
| [cloud-starter-laravel-rust](https://github.com/laravel/cloud-starter-laravel-rust) | 1 | — | — | — | — |
| [cloud-starter-laravel-go](https://github.com/laravel/cloud-starter-laravel-go) | 1 | — | — | — | — |
| [cloud-starter-laravel-svelte](https://github.com/laravel/cloud-starter-laravel-svelte) | 1 | — | — | — | — |
| [cloud-starter-laravel-vue](https://github.com/laravel/cloud-starter-laravel-vue) | 1 | — | — | — | — |
| [cloud-starter-laravel-react](https://github.com/laravel/cloud-starter-laravel-react) | 1 | — | — | — | — |
| [cloud-starter-laravel-livewire](https://github.com/laravel/cloud-starter-laravel-livewire) | 1 | — | — | — | — |
| [cloud-starter-nextjs](https://github.com/laravel/cloud-starter-nextjs) | 1 | — | — | — | — |
| [cloud-starter-nuxt](https://github.com/laravel/cloud-starter-nuxt) | 1 | — | — | — | — |
| [cloud-starter-rails](https://github.com/laravel/cloud-starter-rails) | 1 | — | — | — | — |
| [cloud-starter-laravel](https://github.com/laravel/cloud-starter-laravel) | 1 | — | — | — | — |
| [cloud-starter-astro](https://github.com/laravel/cloud-starter-astro) | 1 | — | — | — | — |
| [cloud-starter-fastapi](https://github.com/laravel/cloud-starter-fastapi) | 1 | — | — | — | — |
| [cloud-reverb-emoji-grid](https://github.com/laravel/cloud-reverb-emoji-grid) | — | 1 | — | — | — |
| [vapor-js](https://github.com/laravel/vapor-js) | — | 1 | — | — | — |
| [telescope](https://github.com/laravel/telescope) | — | 1 | — | — | — |
| [horizon](https://github.com/laravel/horizon) | — | 1 | — | — | — |
| [lsp](https://github.com/laravel/lsp) | — | 1 | — | — | — |
| [bootcamp.laravel.com](https://github.com/laravel/bootcamp.laravel.com) | — | 1 | — | — | — |
| [docs](https://github.com/laravel/docs) | — | 1 | — | — | — |
| [svelte-starter-kit](https://github.com/laravel/svelte-starter-kit) | — | — | — | — | — |
| [react-starter-kit](https://github.com/laravel/react-starter-kit) | — | — | — | — | — |
| [vue-starter-kit](https://github.com/laravel/vue-starter-kit) | — | — | — | — | — |
| [livewire-starter-kit](https://github.com/laravel/livewire-starter-kit) | — | — | — | — | — |
| [rust](https://github.com/laravel/rust) | — | — | — | — | — |

### Laravel Watch — Framework & Core Packages

- framework 13.x: correctness and leaks — 18 merged, 32 opened. Cursor pagination no longer repeats rows when the query has an orWhere (#63096); queued broadcast notifications implementing ShouldBeEncrypted are encrypted (#63116); production 404s hide model and enum class names (#63108); PreventStaleDatabaseReads joins the middleware priority list (#63085); Vite's prefetch assets move to a route (#62973). — framework · [#63096](https://github.com/laravel/framework/pull/63096) · [#63108](https://github.com/laravel/framework/pull/63108) — Why it matters: two of these are correctness fixes our work app should inherit at its next framework upgrade; one is a leak we would rather never ship.
- octane, echo, passport — Octane gained WithApplicationSandbox to boot once for all tests (#1209) and a Swoole concurrently fix (#1208). Echo added acquire()/release() to share channels between listeners (#569) and released v2.6.5. Passport identifies resolved clients only by resolvable identifier (#1978, merged); a follow-up asks for re-approval on native-app redirects ([#1979](https://github.com/laravel/passport/pull/1979), open). — octane · [#1209](https://github.com/laravel/octane/pull/1209) · echo · [#569](https://github.com/laravel/echo/pull/569) — Why it matters: Octane's test boot alone would cut our worktree test times; the passport follow-up matters if the work app ever grows a native client.
- mcp and ai: protocol edges — MCP now answers header errors with a null id when the request id is neither string nor integer (#453, merged) — protocol correctness for any MCP server. The AI SDK loads skills saved with a UTF-8 BOM (#1310, merged); open issues ask for a transcription timeout that is not hard-wired to 30 ([#1319](https://github.com/laravel/ai/issues/1319)) and a detected-language field ([#1320](https://github.com/laravel/ai/issues/1320)). — mcp · [#453](https://github.com/laravel/mcp/pull/453) · ai · [#1310](https://github.com/laravel/ai/pull/1310) — Why it matters: if our Laravel app exposes MCP, #453 is a fix to mirror; #1319 is the transcription edge we would hit in production.

### Laravel Watch — Releases & PRs

- terraform-provider-laravel v1.16.0: "set an environment's primary domain" (#116, merged) with behaviour-change warnings in the notes; webhooks management proposed in [#118](https://github.com/laravel/terraform-provider-laravel/pull/118) (merged at 12:22 UTC, after the window closed).
- surveyor released eight times (v0.3.3 → v0.4.6) on 35 merged PRs; ranger released four (v0.6.0 → v0.6.3) on 12 merged; echo v2.6.5.
- Dependency day for the small packages: axios 1.22.0 bumps opened on horizon (#1862) and telescope (#1796); setup-php merges across sail, mcp, pint, prompts, agent-detector, serializable-closure, passkeys-server.
- Pennant added before hooks for closure-based features (#197, merged); docs PR [#11555](https://github.com/laravel/docs/pull/11555) (open) documents them for 13.x.

### Laravel Watch — Tools & Libraries

- surveyor: schema truth without a database — "Read a model's columns from the migrations without a database" (#153), squashed schemas and raw SQL read too (#157); 44 commits, 35 merged, 8 releases in a day. Its own description: "a powerful (mostly) static analysis tool" for PHP and Laravel. — surveyor · [#153](https://github.com/laravel/surveyor/pull/153) · [v0.4.6](https://github.com/laravel/surveyor/releases/tag/v0.4.6) — Why it matters: this is how an agent reads a Laravel app's schema without booting it — the exact capability our lab would want against a copy of our work app.
- ranger and wayfinder: the types around the app — Ranger collects Inertia props shared outside the middleware (#71) and JSON responses of any shape (#66). Wayfinder merged 20, mostly a [next] typing series, including "Add the upgrade guide and document the 1.0 promises" (#361) — it is walking toward 1.0. — ranger · [#71](https://github.com/laravel/ranger/pull/71) · wayfinder · [#361](https://github.com/laravel/wayfinder/pull/361) — Why it matters: together with surveyor, the trio gives tooling (and agents) a typed picture of a Laravel app end to end.
- rust-framework and go-framework gain real auth — Taylor merged "personal access tokens and session authentication for API routes" into both experimental stacks (rust [#1435](https://github.com/laravel/rust-framework/pull/1435), go [#867](https://github.com/laravel/go-framework/pull/867)); rust also isolates other tasks from an agent's spans while it waits (#1450). go-framework took 72 opened issues today; rust-framework 38. — rust-framework · [#1435](https://github.com/laravel/rust-framework/pull/1435) — Why it matters: the APIs we code against stay PHP; parity here matters only when one of these becomes the recommended path — worth watching, not adopting.

### Laravel Watch — For our Laravel app

- At the next framework upgrade, put #63096 (cursor pagination with orWhere) and #63108 (404 class-name leak) on the checklist; both change behavior we could be exercising without knowing.
- The surveyor/ranger/wayfinder trio is our inference, checked against the projects' own docs: a way to hand an agent typed, schema-true knowledge of a Laravel app without running it. A worktree test against a copy of our work app is the honest next step, before trusting any output.
- If our work app exposes MCP, mirror #453's null-id error replies; if it transcribes audio through laravel/ai, watch #1319's timeout behavior.
- Nothing to bump today: boost, reverb, sanctum, cashier-stripe, nightwatch, cloud-cli and baton did not push in the window; pulse merged one dependency bump.

### Laravel Watch — What to Watch

- go-framework's 72 issues in one day came mostly from three accounts hunting numeric.Decimal and AI-streaming bugs — among them #904 (open): non-streaming failed responses return a nil error. The same class of bug exists in any AI integration; our app is not immune.
- rust-framework #1450 keeps other tasks out of an agent's spans while it waits — Laravel-side tracing is learning agent semantics.
- Passport #1979 (open): asking for approval again when resolved clients redirect to a native app — track if the work app adds mobile clients.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 115 public repositories in the listing; 20 forks, left out of every count
- 3 public repositories active in the window · 22 commits on default branches
- 7 pull requests opened, 7 merged · 0 issues opened · 2 releases
- 1 new public repository: opencode-tasks

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [opencode-tasks README](https://github.com/wink-/opencode-tasks) | 15 | 5 | 5 | — | 2 |
| [daily-paper](https://github.com/wink-/daily-paper) | 6 | 2 | 2 | — | — |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | — | — | — | — |

### Rob's GitHub — What Rob is building

- opencode-tasks: a task desk for agents — Created 20:19 UTC, announced as "an agent-submitted task list that requires explicit click acceptance in the session side panel" for OpenCode Desktop. Five PRs merged, releases v0.1.1 and v0.1.2, a Windows installer for the junction path, a composer pill and a pending-tasks notification. — opencode-tasks · [#1](https://github.com/wink-/opencode-tasks/pull/1) · [v0.1.1](https://github.com/wink-/opencode-tasks/releases/tag/v0.1.1) — Why it matters: it is the human gate the lab's automations were missing: agents submit, Rob clicks.
- daily-paper: corrections and a sharper prompt — Yesterday's edition got five corrections (#17) and the editor's prompt was tightened to read issue states from the API, order items in time and quote the linked page (#18). Both merged by 13:27 UTC yesterday, inside the window. The feed and agent files were rebuilt by github-actions[bot]. — daily-paper · [#17](https://github.com/wink-/daily-paper/pull/17) · [#18](https://github.com/wink-/daily-paper/pull/18) — Why it matters: the paper checks itself harder today because of it.
- Twitter-bookmarks: a one-card day — The archiver wrote the 2026-12-23 archive at 03:52 UTC and committed it under Rob's own account: exactly one post, by @LukeParkerDev — the fourth one-card day since the daily pages began on November 30, after December 8, 12 and 14 (the last five days: 24, 23, 14, 4, one). — Twitter-bookmarks · [commit](https://github.com/wink-/Twitter-bookmarks/commit/e097bae63bbdb7cdd4f3328397682808631c50b6) — Why it matters: the bookmarks half runs thin because the source ran thin, not because the paper skipped it.

### Rob's GitHub — Shipped & merged

- opencode-tasks, all merged: #1 the Tasks panel (20:59), #2 first live Desktop verification (23:29), #3 composer pill and pending-tasks notification (00:16), #4 the Windows installer script (01:11), #5 the installer downloads the four gui files directly (01:18).
- Releases: [v0.1.1](https://github.com/wink-/opencode-tasks/releases/tag/v0.1.1) at 01:11, [v0.1.2](https://github.com/wink-/opencode-tasks/releases/tag/v0.1.2) at 01:18 — "fixed Windows installer".
- Attribution across the 22 commits: 8 by Rob (wink-, five merges in opencode-tasks, two in daily-paper, the bookmarks archive commit), 7 by the lab's oracle account, 6 by Oracle Lab automation, 1 by github-actions[bot].

### Rob's GitHub — Open threads & next

- Nothing is open: zero open pull requests and zero open issues across all three active public repositories, checked before this edition was written.
- Next, as our inference: the panel's click-acceptance is an API the lab's other agents could submit into — worth a design note before anyone codes it.

## From the Bookmarks

### Themes

1. Toolchain time is the metric now. The card's entire argument is time: 80 ms against 120 seconds, on a monorepo the size of Blood's. ([1](https://wink-.github.io/daily-paper/2026-12-24.html#bm-01))
2. Claims arrive with evidence. "Fuzzed and found 0 differences" — the verification standard ships with the speed claim, not after it. ([1](https://wink-.github.io/daily-paper/2026-12-24.html#bm-01))
3. Bundles are the second scoreboard. 6 kb against 350 kb: the same rewrite measured twice, once for speed and once for size. ([1](https://wink-.github.io/daily-paper/2026-12-24.html#bm-01))

### Every card

Verdicts: 1 Test · 0 Watch · 0 Adopt · 0 Park

Tags: blood

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #01 | [@LukeParkerDev](https://x.com/LukeParkerDev/status/2135596130901823762) | Claims an 80 ms cold compile of the 4,000,000-SLOC Blood monorepo, fuzzed identical. | benchmark blood | — | Test | [claim] 80 ms cold, fuzzed identical. [ours] measure the 120 s baseline first. |

### Threads to Watch

- The compiler claim: re-check when Luke Parker publishes the compiler or a benchmark suite. Its baseline — the 120-second cold compile of a 4,000,000-line monorepo — is beyond Anomaly's blood-benchmarks, 69 times smaller; they give a reference point to calibrate against (Lab angles, below).

## Lab angles: try next

1. Calibrate Blood's cold compile on Anomaly's blood-benchmarks: a reference point for the 120 s claim — Hypothesis LukeParkerDev's card (card 1) calls the current Blood compiler 120 seconds cold on a 4,000,000-SLOC monorepo. anomalyco/blood-benchmarks — created December 22, pinned to Blood 0.0.19 — holds 57,790 lines of Blood in 162 files, 69 times smaller: it cannot confirm or refute that baseline, but a cold build of it gives a reference point to scale from. — Passes when the corpus builds cold on the pinned 0.0.19 toolchain on one named machine, three runs land within half of their median, and the median time for the whole corpus is recorded under eval/results as a reference point, multiplied by 69 and set beside 120 s without deciding the claim. Fails when the corpus cannot be built on the pinned toolchain or the three runs disagree by more than half, in which case there is no public reference point today and the claim waits for its compiler. — From [card 1](https://wink-.github.io/daily-paper/2026-12-24.html#bm-01) — S · about one hour Test

## Editor's Note

The day's biggest number is aimed at us: 80 ms against a claimed 120 seconds, on a monorepo 69 times larger than Anomaly's public benchmark corpus. Calibrate against that corpus, ship the click-gate, and read what the harness builders ship next.

Method: gathered from the GitHub API with read-only GET requests in the window Dec 23, 12:00:06 → Dec 24, 12:00:06 UTC. Every count was summed from per-repository listings, commits being those on each default branch with committer dates inside the window; the busiest repositories' counts (blood's 838 commits, 861 PRs opened, 825 merged and 915 issues, opencode's 137 and 147, models.dev's 107/97/9, eve's 38/26/15, next.js's 53/23, vercel/ai's 12 issues) were cross-checked against the search API and matched exactly. The tables hold repositories with a push in the window; the search API also counts pull requests and issues opened in repositories with no push since the window began, 1 and 3 in Anomaly (terminal-control; opentui, opentunnel, strobe), 13 and 5 in Vercel (geist-font, next-learn, nft, react-tweet, resumable-stream, satori, serve-handler, streamdown, vercel-mcp-overview) and 3 and 1 in Laravel (boost, laravel, cli), which are not rows. vercel/ai's 137 releases were counted past the first page of 100. Every issue named as open was asked for its state; nightmail #1490 closed at 08:34 UTC and is named as closed. Rob's half covers public repositories only, counted to the window's end (115, of which 20 forks). Bookmarks were read with scripts/parse_cards.py from the 2026-12-23 archive, the latest available: one card.
