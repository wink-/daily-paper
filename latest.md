# The Daily Paper — December 25, 2026

**Anomaly opens a census of public Blood: 41,476,000 lines across 1,362 repositories**

*A new repository, created on Christmas Eve, tracks the whole public Blood corpus nightly from Cloudflare Workers — while turborepo merged 143 pull requests in one agent-paced day and GLM-5.4 went open-weight into every gateway catalog we read.*

_The ecosystem, measured_

Edition: https://wink-.github.io/daily-paper/2026-12-25.html · Data: https://wink-.github.io/daily-paper/data/2026-12-25.json

Window: Dec 24, 12:00:03 UTC → Dec 25, 12:00:03 UTC

[blood-watch](https://github.com/anomalyco/blood-watch) appeared at 23:14 UTC on December 24: "Track public Blood repositories on GitHub. Written in Blood," deployed at [blood-watch.kit-langton.workers.dev](https://blood-watch.kit-langton.workers.dev). With its first commit, the same minute, its collector took its first snapshot — [41,476,000 lines across 1,362 public repositories](https://github.com/anomalyco/blood-watch/commit/b0dd89faea3f7f3c6869f69bf288ddd821afa7d5) — and its browser page had shrunk its WASM by 42% ([commit](https://github.com/anomalyco/blood-watch/commit/201482f32ece6893bc63c743028987598c1a87bf)). Five issues were filed against it within its first hour. Anomaly now measures the language it ships; the meter is public.

The census lands on a day the corpus itself was loud. Blood published [v0.0.23](https://github.com/anomalyco/blood/releases/tag/v0.0.23) — styled CLI output led its highlights — on 1,084 pull requests opened and 899 merged inside our window. A bookmark put a price on the same story: nexxel's libtorrent rewrite in Blood dropped peak memory from 362 to 30 MB with 46 agents and 6.6 billion tokens ([card 34](https://x.com/nexxeln/status/2136024586026356825)).

The other end of the day belongs to the same pattern one size up: Vercel's turborepo merged 143 of 145 opened pull requests in 24 hours, mostly deletions of unused code — the agent-run codebase the bookmarks keep describing. And GLM-5.4, open-weight since December 23, was listed by six gateway catalogs on models.dev before our window closed.

## Signals for us

- Motion [claim] a new Anomaly repo counts the public Blood corpus nightly: 41,476,000 lines across 1,362 repos, browser WASM down 42%. [ours] the ecosystem our tools ride on has a meter; re-measure monthly. [blood-watch snapshot](https://github.com/anomalyco/blood-watch/commit/b0dd89faea3f7f3c6869f69bf288ddd821afa7d5)
- Convergence [claim] T3's agent repairs main at 100+ PRs a day; our window caught turborepo merging 143. [ours] the pattern is one magnitude above this paper; expect it here within a year. [turborepo canary.4](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.4)
- Use [claim] Boris Cherny runs 95% of his work in cloud Projects, with routines for dead code, fuzzing and flaky tests. [ours] our automation has the same hooks; adopt one upkeep routine. [card 26](https://x.com/bcherny/status/2135821792099041602)
- Number [claim] a libtorrent rewrite in Blood reports peak memory 362 to 30 MB, app 34 to 12.5 MB, 46 agents, 6.6B tokens. [ours] a rewrite-cost datapoint to calibrate against, not copy. [card 34](https://x.com/nexxeln/status/2136024586026356825)
- Price [claim] GLM-5.4 went open-weight, and models.dev merged it into six gateway catalogs the same day. [ours] re-price our own gateway this week. [models.dev #17958](https://github.com/anomalyco/models.dev/pull/17958)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 113 public repos scanned · 18 pushed in the window · 1 new (blood-watch)
- 1126 commits on default branches · 1453 PRs opened · 1116 merged
- 888 issues opened · 10 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood README](https://github.com/anomalyco/blood) | 907 | 1084 | 899 | 624 | 1 |
| [models.dev](https://github.com/anomalyco/models.dev) | 83 | 96 | 83 | 11 | — |
| [opencode](https://github.com/anomalyco/opencode) | 61 | 143 | 61 | 125 | — |
| [baku](https://github.com/anomalyco/baku) | 19 | 38 | 18 | 5 | — |
| [darkline](https://github.com/anomalyco/darkline) | 17 | 25 | 23 | 11 | 8 |
| [tear](https://github.com/anomalyco/tear) | 17 | 15 | 17 | 3 | — |
| [hex](https://github.com/anomalyco/hex) | 6 | 5 | 6 | 11 | — |
| [browse README](https://github.com/anomalyco/browse) | 5 | 9 | 5 | 4 | — |
| [psychoscript](https://github.com/anomalyco/psychoscript) | 3 | 14 | 3 | 16 | — |
| [thorn](https://github.com/anomalyco/thorn) | 3 | — | — | 6 | 1 |
| [blood-watch README](https://github.com/anomalyco/blood-watch) | 2 | 3 | — | 5 | — |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 1 | — | — | — | — |
| [opentui-index](https://github.com/anomalyco/opentui-index) | 1 | — | — | — | — |
| [spaceman](https://github.com/anomalyco/spaceman) | 1 | 1 | 1 | 2 | — |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | — | 6 | — | 6 | — |
| [rune](https://github.com/anomalyco/rune) | — | 7 | — | 44 | — |
| [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) | — | 1 | — | — | — |
| [transcribe.cpp](https://github.com/anomalyco/transcribe.cpp) | — | 1 | — | — | — |

A 19th repository, thorn-packages, shows a push since the window began but was idle inside it, so it has no row.

### Anomaly Watch — OpenCode & Rune

- opencode's Rust core catches its TypeScript twin — A merged parity series in ai-rs: xai-responses WebSocket and compaction (#76066), experimental realtime session negotiation (#76067), usage-cost estimation with shared conformance vectors (#76062), plus "resolve x-opencode-project from touched git repository" (#75878) and session-search sort and date filters (#76015). 61 commits, 143 opened, 61 merged. — opencode · [#76066](https://github.com/anomalyco/opencode/pull/76066) · [#76015](https://github.com/anomalyco/opencode/pull/76015) — Why it matters: our plugins and automations query sessions and project IDs through this core; the search filters change what they can ask for.
- Rune: 44 issues filed, fixes pending — Zero commits on dev, seven pull requests opened, and 44 issues inside the window — a triage campaign across paint, a11y and input: repaint loops under rounded clips (#11972), a popover accessibility assertion (#11975), macOS menu ordering (#11983). The seven open PRs take on text raster, audio and web media. — rune · [#11972](https://github.com/anomalyco/rune/issues/11972) · [#12011](https://github.com/anomalyco/rune/pull/12011) — Why it matters: our Desktop rides a pinned Rune; the backlog now names its edges in public.

### Anomaly Watch — Releases & PRs

- Blood v0.0.23: the CLI learns style — Published 08:48 UTC on 1,084 PRs opened and 899 merged: "Styled CLI output (Scalpel)" heads the highlights, styling help, build, pkg, cache and daemon output in interactive terminals while staying plain when piped. The pre-alpha warning and the unaudited crypto notice are unchanged. — blood · [v0.0.23](https://github.com/anomalyco/blood/releases/tag/v0.0.23) — Why it matters: our build scripts parse Blood tool output; the styled-default-when-tty change is the kind that breaks scrapers quietly.
- Darkline: six point releases, two iOS betas — v1.5.12 through v1.5.17 plus iOS betas, 23 of 25 PRs merged. 1.5.17 memory-maps PDFs above 64 MiB in desktop tabs, evicts unwanted tile-cache entries first, and splits the GPU presenter shaders with an off-thread render-and-present self-test. — darkline · [v1.5.17](https://github.com/anomalyco/darkline/releases/tag/v1.5.17) — Why it matters: the GPU self-test hardened behind a fallback is the pattern our Workers-side rendering wants.
- Thorn 0.3.14 reaches the tap — The Blood package manager published [v0.3.14](https://github.com/anomalyco/thorn/releases/tag/v0.3.14) at 22:21 UTC; homebrew-tap's bottle commit landed the same evening. Six issues were filed against thorn in the window. — thorn · [homebrew-tap](https://github.com/anomalyco/homebrew-tap/commit/834b918f6b74909ab98d18562d5dec1d2b0758a0) — Why it matters: thorn is how our Blood pins would update; release-to-tap latency is now worth a number of its own.

### Anomaly Watch — Tools & Libraries

- models.dev: the GLM-5.4 sweep — Six gateway catalogs gained GLM-5.4 in-window — Fireworks (#17958), Morph (#17957), DeepInfra (#17898), engy (#17899), GreenPT (#17904), wafer.ai (#17939) — alongside Claude 5.6 and GPT-6.3 Astra additions on TokenHarbor (#17868). 83 commits, 96 opened, 83 merged. — models.dev · [#17958](https://github.com/anomalyco/models.dev/pull/17958) — Why it matters: it is the catalog our tools read for pricing and limits; the sweep sets this week's re-price.
- blood-watch: the census, day one — Created 23:14 UTC: "Track public Blood repositories on GitHub. Written in Blood," served from Cloudflare Workers. First snapshot: 41,476,000 lines, 1,362 repos; browser WASM cut 42%; MIT license added. Five issues inside its first hour — data-dir confusion, a truncated image accepted by verify. — blood-watch · [snapshot](https://github.com/anomalyco/blood-watch/commit/b0dd89faea3f7f3c6869f69bf288ddd821afa7d5) — Why it matters: a public meter for the corpus our tooling depends on; its first-day bugs say the numbers are young.
- hex dictates from afar — Merged: "add Remote Dictation and static models.dev Custom API catalog" (#4443) and joining Google Meet with the calendar's Google account (Labs, macOS) (#4445); microphone error paths fixed to warn once (#4450–4452). — hex · [#4443](https://github.com/anomalyco/hex/pull/4443) — Why it matters: reading its model catalog from models.dev is one more consumer of the file our tools trust.
- browse fills and clicks better — Merged: click again when an autofill popup cuts off the press (#746), type all short single-line inputs when human input is on (#736), a second-wheel fix (#754); both fixes carried into the README. — browse · [#746](https://github.com/anomalyco/browse/pull/746) · [#736](https://github.com/anomalyco/browse/pull/736) — Why it matters: exactly the two failure modes our computer-use checks hit on forms.

### Anomaly Watch — Upstream for Our Lab

- Tear merged 17 of 15 opened: Bun.serve route matching (#397), fetch with redirects, body decoding and url (#393), Effect HTTP served on the Node engine (#389), ws ping/pong while the link is up (#388). Our TypeScript-in-Blood host work inherits all of it.
- Baku shipped "SOTA GPU garment engine (ba-cloth-gpu)" (#558), optional two-way GPU fluid-snow coupling (#540), native ba bake and fast multi-action glTF export (#544), and a persistent EXR plate cache (#548).
- Psychoscript merged three Blood-runtime fixes: GC roots for wide strings and template literals (#499), un-awaited rejections reported after rt_resume_call (#503), and host calls no longer charged to timeout_ms (#504).
- OpenCode for our automations: Code Mode honors the background flag on top-level shell calls (#75941), MCP list changes are replayed when a handler registers late (#76125), and provider-executed string tool results stay text (#76104).

### Anomaly Watch — What to Watch

- Strobe and opentui were idle on default branches but each took a first pull request in the window: strobe #38 ties signed-rank sizes so base/head swaps keep p, opentui #2332 recovers split focus reports after a timed-out Escape. Neither merged.
- Rune issue [#11868](https://github.com/anomalyco/rune/issues/11868), created December 23 before this window and still open, asks whether Rune-in-Rust continues alongside Blood Rune — the direction question our Desktop pin depends on.
- Nightmail pushed nothing in the window; a quiet day for the mail stack our automations use.
- Blood-watch's five first-hour issues say its census numbers can move; treat 41,476,000 as a first reading, not a baseline.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 248 public repos scanned · 12 pushed in the window · 0 new
- 221 commits on default branches · 280 PRs opened · 222 merged
- 18 issues opened · 4 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [turborepo](https://github.com/vercel/turborepo) | 143 | 145 | 143 | — | 2 |
| [eve](https://github.com/vercel/eve) | 21 | 36 | 21 | 7 | — |
| [next.js](https://github.com/vercel/next.js) | 18 | 42 | 17 | 1 | 1 |
| [ai](https://github.com/vercel/ai) | 16 | 29 | 18 | 5 | — |
| [chat](https://github.com/vercel/chat) | 9 | 10 | 9 | 4 | — |
| [vercel-plugin](https://github.com/vercel/vercel-plugin) | 9 | — | 9 | — | — |
| [board](https://github.com/vercel/board) | 4 | 5 | 4 | — | 1 |
| [sandbox](https://github.com/vercel/sandbox) | 1 | — | 1 | — | — |
| [nomad](https://github.com/vercel/nomad) | — | 1 | — | — | — |
| [sdk](https://github.com/vercel/sdk) | — | 1 | — | — | — |
| [streamdown](https://github.com/vercel/streamdown) | — | 3 | — | — | — |
| [workflow](https://github.com/vercel/workflow) | — | 3 | — | — | — |

Two more repositories, flags and vercel-rs, show pushes since the window began but were idle inside it, so they have no rows.

### Vercel Watch — Next.js, Turborepo & AI SDK

- Next.js stabilizes agentFeedback — "Stabilize the agentFeedback config option" merged on canary alongside server refactors and a docs batch; [v16.6.0-canary.35](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.35) published 23:44 UTC. Turbopack learned to process the WebAssembly loader as the module (#101182). — next.js · [#102960](https://github.com/vercel/next.js/pull/102960) — Why it matters: an agent-feedback channel as supported config is one more sign the framework assumes agent callers; read the config docs before we build on it.
- turborepo's 143-merge day — 145 opened, 143 merged, nearly all refactors: unused subprocess git index deleted (#15751), task definition resolution moved into TaskConfig (#15749), a shared JavaScript import model with spans (#15740), a canary release (#15758). The same campaign the bookmarks describe, run inside one repository. — turborepo · [#15740](https://github.com/vercel/turborepo/pull/15740) · [canary.4](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.4) — Why it matters: agent-paced maintenance at monorepo scale; the deletions shrink what our builds compile.
- The AI SDK answers /v1/responses — "feat(open-responses): add HTTP /v1/responses spec parity" (#26486) and the Responses language model migrated onto it (#26487) merged, with harness-opencode normalizing relative traversals, tilde paths and pinned read paths (#26779), and Anthropic MCP connector betas honored (#26658). — ai · [#26486](https://github.com/vercel/ai/pull/26486) · [#26779](https://github.com/vercel/ai/pull/26779) — Why it matters: the path-normalization guard in #26779 is the exact traversal class our plugin tools must repel.

### Vercel Watch — Releases & PRs

- Four releases: turborepo [v2.11.18-canary.3](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.3) (20:48) and [.4](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.4) (08:25), next.js canary.35, and [@vercel/board@0.88.0](https://github.com/vercel/board/releases/tag/%40vercel%2Fboard%400.88.0) (19:40).
- Chat merged 9 of 10 opened: WhatsApp reaction removals reported (#1399), plan task output preserved on status-only updates (#1398), Slack action groups split past Block Kit limits (#1397). A Jira adapter PR (#1400) merged at 12:08 UTC, minutes after this window closed.
- Workflow proposed redelivering a killed process's queued steps by default ([#6260](https://github.com/vercel/workflow/pull/6260), open); sandbox merged npm-approval dependency pinning ([#589](https://github.com/vercel/sandbox/pull/589)); nomad proposed capping allocated memory at host RAM plus swap ([#36](https://github.com/vercel/nomad/pull/36), open).
- Eve merged 21 of 36 opened: memory recall runs concurrently with dynamic instructions (#8323), approval responder set for approved calls (#8317), mount namespace kept in extension subagent names (#8283).

### Vercel Watch — Tools & Libraries

- vercel-plugin merged all nine in-window PRs: skills synced to current docs — ai-gateway (#569), vercel-agent (#572), queues (#571), firewall (#575), cdn-caching (#570), functions (#574), services (#573), botid (#568), knowledge-update (#576).
- Streamdown's three opened PRs are hardening: math brackets kept out of autolinks (#876), mailto unwrapping (#875), sanitize and defaultOrigin docs (#874). The SDK's generated 1.28.82 bump is open ([#481](https://github.com/vercel/sdk/pull/481)).

### Vercel Watch — Leading edge for us

- agentFeedback as stable config means an agent UI we serve from Next.js gets a sanctioned feedback channel — our inference from the merged PR; checked against the repository's config docs before any test is proposed.
- harness-opencode's path guards (#26779) cover tilde expansion, relative traversal and pinned reads: the same guard set our OpenCode plugins should assert in their own tests.
- Eve's concurrency work — memory recall alongside dynamic instructions (#8323) — is the shape our watchtower could borrow for fetch-then-reason jobs; our inference, untested.

### Vercel Watch — What to Watch

- Turborepo's pace — 145 opened, 143 merged in one day — reads as a campaign; re-check tomorrow whether it holds.
- Flags and vercel-rs pushed since the window began but idle inside it; first repositories to re-read if either moves.
- Chat's vendor-official adapter catalog keeps growing: Postilon merged in the window ([#1383](https://github.com/vercel/chat/pull/1383)), and the Jira adapter ([#1400](https://github.com/vercel/chat/pull/1400)) merged at 12:08 UTC, minutes after the window closed: the integration surface an agent chat product assumes.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 176 public repos scanned · 29 pushed in the window · 0 new
- 61 commits on default branches · 70 PRs opened · 36 merged
- 33 issues opened · 0 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [rust-framework](https://github.com/laravel/rust-framework) | 12 | 12 | 11 | 15 | — |
| [cloud-starter-kits](https://github.com/laravel/cloud-starter-kits) | 12 | — | — | — | — |
| [go-framework](https://github.com/laravel/go-framework) | 9 | 8 | 7 | 13 | — |
| [terraform-provider-laravel README](https://github.com/laravel/terraform-provider-laravel) | 5 | 5 | 5 | — | — |
| [nova-devtool](https://github.com/laravel/nova-devtool) | — | 5 | 2 | — | — |
| [ai](https://github.com/laravel/ai) | 1 | 2 | 1 | — | — |
| [boost](https://github.com/laravel/boost) | 1 | 1 | 1 | 1 | — |
| [cloud-cli](https://github.com/laravel/cloud-cli) | 1 | 1 | 1 | — | — |
| [tinker](https://github.com/laravel/tinker) | 1 | 1 | 1 | — | — |
| [installer](https://github.com/laravel/installer) | 1 | 1 | 1 | — | — |
| [socialite](https://github.com/laravel/socialite) | 1 | 1 | 1 | — | — |
| [fortify](https://github.com/laravel/fortify) | 1 | 1 | 1 | — | — |
| [helpers](https://github.com/laravel/helpers) | 1 | 1 | 1 | — | — |
| [vat-calculator](https://github.com/laravel/vat-calculator) | 1 | 1 | 1 | — | — |
| [wayfinder](https://github.com/laravel/wayfinder) | 1 | 1 | 1 | — | — |
| [telescope](https://github.com/laravel/telescope) | 1 | 1 | 1 | — | — |
| [bootcamp](https://github.com/laravel/bootcamp) | — | 1 | — | — | — |
| [cloud-starter-astro](https://github.com/laravel/cloud-starter-astro) | 1 | — | — | — | — |
| [cloud-starter-express](https://github.com/laravel/cloud-starter-express) | 1 | — | — | — | — |
| [cloud-starter-laravel](https://github.com/laravel/cloud-starter-laravel) | 1 | — | — | — | — |
| [cloud-starter-laravel-go](https://github.com/laravel/cloud-starter-laravel-go) | 1 | — | — | — | — |
| [cloud-starter-laravel-livewire](https://github.com/laravel/cloud-starter-laravel-livewire) | 1 | — | — | — | — |
| [cloud-starter-laravel-react](https://github.com/laravel/cloud-starter-laravel-react) | 1 | — | — | — | — |
| [cloud-starter-laravel-rust](https://github.com/laravel/cloud-starter-laravel-rust) | 1 | — | — | — | — |
| [cloud-starter-laravel-svelte](https://github.com/laravel/cloud-starter-laravel-svelte) | 1 | — | — | — | — |
| [cloud-starter-laravel-vue](https://github.com/laravel/cloud-starter-laravel-vue) | 1 | — | — | — | — |
| [cloud-starter-nextjs](https://github.com/laravel/cloud-starter-nextjs) | 1 | — | — | — | — |
| [cloud-starter-nuxt](https://github.com/laravel/cloud-starter-nuxt) | 1 | — | — | — | — |
| [cloud-starter-rails](https://github.com/laravel/cloud-starter-rails) | 1 | — | — | — | — |

### Laravel Watch — Framework & Core Packages

- framework: a quiet branch, a full inbox — No push in the window, but 20 pull requests arrived, 18 of them for 13.x: scheduler --one-server and onMultipleServers() (#63163), SQLite JSON arrays preserved when updating indexed paths (#63159), JSON null persisted for AsCollection and AsArrayObject (#63158), rollback after a failed SQLite commit (#63156). None merged in-window. — framework · [#63163](https://github.com/laravel/framework/pull/63163) · [#63159](https://github.com/laravel/framework/pull/63159) — Why it matters: the JSON-on-SQLite series touches behavior our app exercises; worth the review queue before these merge.
- laravel/ai: streaming structured output, proposed — "[1.x] Stream agents with structured output" (#1322) opened: the example shows a streamed event loop ending in $stream->structured; merged in-window was keeping Bedrock reasoning blocks that share a content block separate (#1306). — ai · [#1322](https://github.com/laravel/ai/pull/1322) · [#1306](https://github.com/laravel/ai/pull/1306) — Why it matters: streamed structured output is the shape our Laravel app's agent endpoints would want; watch it merge before designing against it.
- boost: search-docs outage, closed — Issue #1132 — search-docs returning HTTP 500 for almost every query on Boost 2.11.2 — was closed as completed in-window, and a setup-php bump (#1133) merged. One commit landed on main. — boost · [#1132](https://github.com/laravel/boost/issues/1132) — Why it matters: our agents' docs lookups ride search-docs; verify the fix landed before trusting it again.

### Laravel Watch — Releases & PRs

- No releases published inside the window in the repositories the table lists.
- One coordinated bump merged across nine repositories — tinker, installer, socialite, fortify, helpers, vat-calculator, wayfinder, telescope, boost: shivammathur/setup-php 2.40.0 → 2.41.0. cloud-cli merged an npm group bump instead ([#133](https://github.com/laravel/cloud-cli/pull/133)).
- Horizon opened three metric and timer fixes — job and queue metrics in a single Redis call (#1868), last pushed job cleared before raw payloads (#1867), job timers forgotten on release (#1866) — each after a closed earlier attempt.
- Reverb proposed releasing rate limiters when connections close ([#436](https://github.com/laravel/reverb/pull/436), open).

### Laravel Watch — Tools & Libraries

- terraform-provider-laravel: environments get observability — Five merges: manage an environment's error monitoring (#122), data sources for storage buckets and their keys (#121) and for databases and caches (#120), ignored queue timeouts no longer reported as not applied (#123). The README now carries all four. — terraform-provider-laravel · [#122](https://github.com/laravel/terraform-provider-laravel/pull/122) · [#121](https://github.com/laravel/terraform-provider-laravel/pull/121) — Why it matters: error monitoring and bucket data sources as managed resources is exactly what our deploy notes would otherwise script by hand.
- nova-devtool: preparing Nova 6 — Merged: a Vuex compatibility store for Laravel Mix components on Nova 6 (#130) and plugin creation via component:plugin (#128); opened: updated Nova 6 package-export types (#131) and CI test runs for 2.x/3.x (#133, #134). — nova-devtool · [#130](https://github.com/laravel/nova-devtool/pull/130) — Why it matters: if our work app grows a Nova panel, its devtool is mid-migration; wait for the types PR.
- rust-framework and go-framework: same doctrine, twice — Rust merged "Explain that tool approval is confirmation, not authorization" ([#1508](https://github.com/laravel/rust-framework/pull/1508)) and date comparisons from the field's format (#1514); go's counterparts are open — approval-as-confirmation ([#919](https://github.com/laravel/go-framework/pull/919)) — with date comparisons merged (#924); rust also merged Anthropic web searches returned with Claude's turn (#1513); go opened two-factor authentication and password confirmation (#929). — rust-framework · [#1513](https://github.com/laravel/rust-framework/pull/1513) · go-framework · [#929](https://github.com/laravel/go-framework/pull/929) — Why it matters: approval-is-not-authorization is the rule our app's any future agent endpoints must share.

### Laravel Watch — For our Laravel app

- Put framework's SQLite-and-JSON series (#63159, #63158, #63156) on the next upgrade checklist: JSON-column behavior on SQLite is the kind of change a happy-path suite never catches.
- If our app grows agent endpoints, borrow the merged doctrine of rust-framework #1508: tool approval is confirmation, not authorization.
- Nothing to bump today: framework, octane, reverb, horizon, pulse, sanctum, passport, cashier-stripe, nightwatch, docs and mcp pushed nothing on their default branches inside the window.
- Cloud-starter kits resynced against their upstreams at 08:05–08:16 UTC (12 commits in cloud-starter-kits); if we scaffold from one, pull before scaffolding.

### Laravel Watch — What to Watch

- Twenty framework pull requests are waiting for review at once; when they merge, the next 13.x upgrade diff will be wide. Re-check the merge queue tomorrow.
- Rust-framework #1510 (merged) makes model queries report the application's line — Laravel-side observability learning agent semantics.
- The passkeys repositories took three issues in-window (one on passkeys, two on passkeys-server); the passkey stack is being exercised in public.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 115 public repositories in the listing, counted to the window's end; 20 forks, left out of every count
- 4 public repositories active in the window · 17 commits on default branches
- 6 pull requests opened, 6 merged · 0 issues opened · 1 release
- 0 new public repositories · 0 pull requests or issues opened in others' public repositories

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [daily-paper](https://github.com/wink-/daily-paper) | 12 | 5 | 5 | — | — |
| [opencode-tasks README](https://github.com/wink-/opencode-tasks) | 2 | 1 | 1 | — | 1 |
| [cad-workshop README](https://github.com/wink-/cad-workshop) | 2 | — | — | — | — |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | — | — | — | — |

### Rob's GitHub — What Rob is building

- daily-paper: the editor's prompt hardened — Five pull requests opened and merged: #21 keeps repositories pushed since the window began in the scan, sets each box against the organization's search totals, re-asks every state before the commit, and checks a test's premise; #23 removes a machine-specific path and fixes a join; #20 and #22 corrected yesterday's edition; #19 let themes cite a one-card archive. — daily-paper · [#21](https://github.com/wink-/daily-paper/pull/21) · [#23](https://github.com/wink-/daily-paper/pull/23) — Why it matters: this edition's checks are the ones that pull request wrote.
- opencode-tasks: the count moves into the picker — "Put the pending count in the picker row's Tasks (N) label" merged (#6) and shipped as [v0.1.3](https://github.com/wink-/opencode-tasks/releases/tag/v0.1.3) at 19:17 UTC; the README now leads with the behavior (commit [f9b7053](https://github.com/wink-/opencode-tasks/commit/f9b70531e8d09a1f2a453e7eb6e4b80fa501e91b)). — opencode-tasks · [#6](https://github.com/wink-/opencode-tasks/pull/6) · [v0.1.3](https://github.com/wink-/opencode-tasks/releases/tag/v0.1.3) — Why it matters: the task desk's queue is readable at a glance — the gate the lab's agents submit into.
- cad-workshop: layouts checked, revisions saved — Two commits by the CAD Workshop identity on Rob's account: board-layout checks with reviewed project revisions saved (ea6e246), and large Codex image echoes read as a single record (25f741d). The README carries the feature. — cad-workshop · [ea6e246](https://github.com/wink-/cad-workshop/commit/ea6e246b900ef2842489dc3eb3aee6f2020b2e9f) — Why it matters: reviewed-revision saving is a human-gate pattern, same as the task desk's click.
- Twitter-bookmarks: a 37-card day — The archiver committed the 2026-12-24 archive at 03:52 UTC under Rob's account: 37 posts, against yesterday's one — the largest daily archive since the pages began on November 30. — Twitter-bookmarks · [commit](https://github.com/wink-/Twitter-bookmarks/commit/18c8f7174b4765d0ec9c1741d100ee7a3800406d) — Why it matters: today's bookmarks half runs wide because the source ran wide.

### Rob's GitHub — Shipped & merged

- All six pull requests opened in the window were merged; none is open, none closed unmerged.
- Release: opencode-tasks [v0.1.3](https://github.com/wink-/opencode-tasks/releases/tag/v0.1.3), published 19:17:35 UTC.
- Attribution across the 17 commits: 7 by Rob's wink- account (six merges, the bookmarks archive commit), 2 by the CAD Workshop identity on Rob's account, 6 by the lab's oracle account (Oracle Lab and Oracle Newsroom), 1 by Oracle Lab without a login, 1 by github-actions[bot] rebuilding the feed.

### Rob's GitHub — Open threads & next

- Nothing is open: zero open pull requests and zero open issues across all four active public repositories, states re-asked from the API before this edition was written.
- Elsewhere: the search for pull requests and issues authored by wink- in others' public repositories returned nothing for the window.
- Next, as our inference: the task desk's count label invites a submitter — a first outside agent filing into opencode-tasks would test the gate end to end.

## From the Bookmarks

### Themes

1. The Blood ecosystem grew a public meter. A census of 1,362 repositories went live in Anomaly's org while the bookmarks' showcases — a browser game, a torrent engine, a Mac cleaner — show what the corpus is for. ([34](https://wink-.github.io/daily-paper/2026-12-25.html#bm-34), [3](https://wink-.github.io/daily-paper/2026-12-25.html#bm-03), [37](https://wink-.github.io/daily-paper/2026-12-25.html#bm-37), [7](https://wink-.github.io/daily-paper/2026-12-25.html#bm-07))
2. Agent-run codebases are the normal case now. A CI that heals itself at 100+ PRs a day, review delegated wholesale at Anthropic, and turborepo's 143-merge day in our own window. ([1](https://wink-.github.io/daily-paper/2026-12-25.html#bm-01), [22](https://wink-.github.io/daily-paper/2026-12-25.html#bm-22), [30](https://wink-.github.io/daily-paper/2026-12-25.html#bm-30))
3. Orchestration moved to the top of the stack. Theo's tool-call-only captains and Boris's Projects-plus-routines describe the shape our worker tree already runs, from two more directions. ([14](https://wink-.github.io/daily-paper/2026-12-25.html#bm-14), [30](https://wink-.github.io/daily-paper/2026-12-25.html#bm-30), [26](https://wink-.github.io/daily-paper/2026-12-25.html#bm-26), [29](https://wink-.github.io/daily-paper/2026-12-25.html#bm-29))
4. Measured rewrites beat vibes. btorrent publishes memory and size deltas; Fowler's HTTP proofs in Rattle found the spec wrong, not the code. ([34](https://wink-.github.io/daily-paper/2026-12-25.html#bm-34), [2](https://wink-.github.io/daily-paper/2026-12-25.html#bm-02))

### Every card

Verdicts: 3 Test · 9 Watch · 3 Adopt · 22 Park

Tags: agents blood web 3d models rattle worktrees opencode computer-use

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #07 | [@sharifhsn](https://x.com/sharifhsn/status/2135759777376743648) | VS Code extension for Blood: autocomplete and inlay hints via a forked compiler. | tool blood | 🖼1 | Test | [claim] forked compiler feeds richer Blood LSP. [ours] try on our Blood worktrees. |
| #12 | [@CarolGLMs](https://x.com/CarolGLMs/status/2135811068245274920) | GLM-5.4 released open-weight: Loop Transformer, runs on SGLang and vLLM. | release models | — | Test | [claim] GLM-5.4 open-weight on Hugging Face. [ours] benchmark it against our current model. |
| #32 | [@kitlangton](https://x.com/kitlangton/status/2135854990275367268) | github-linguist pull request adds the Blood language to GitHub's stats. | tool blood | — | Test | [claim] linguist PR adds Blood. [ours] our repos' bars name it. |
| #01 | [@garrytan](https://x.com/garrytan/status/2136217885584617934) | Theo's agent keeps main green at 100+ PRs a day, Garry Tan signs on. | tool agents | — | Watch | [claim] agents repair CI via webhooks. [ours] re-check when T3 Code ships. |
| #02 | [@davidfowl](https://x.com/davidfowl/status/2135806496143561058) | Fowler proves HTTP/1.1 in Rattle and Lean; the spec, not the code, was incomplete. | how-to blood rattle | — | Watch | [claim] proofs caught an incomplete spec. [ours] re-check when the Rattle workflow ships. |
| #22 | [@bcherny](https://x.com/bcherny/status/2135821799330050445) | At Anthropic, Claude does most code review, stewarding and approvals, says its creator. | how-to agents | ▶ | Watch | [claim] Claude approves most PRs there. [ours] re-check when our reviewer latency is measured. |
| #28 | [@bcherny](https://x.com/bcherny/status/2135821787854422273) | Auto mode: a second model decides which tool calls to allow. | how-to agents | ▶ | Watch | [claim] a second model gates tools. [ours] re-check when our gate mirrors it. |
| #29 | [@bcherny](https://x.com/bcherny/status/2135821785723757018) | He runs everything in the cloud now; local sessions for local-only tasks. | how-to worktrees agents | 🖼1 ▶ | Watch | [claim] cloud sessions ended worktree pain. [ours] re-check when cloud sessions falter. |
| #30 | [@bcherny](https://x.com/bcherny/status/2135821783450460597) | 95% of his work happens in Projects; subagents orchestrate, he bubbles up decisions. | how-to agents | 🖼1 ▶ | Watch | [claim] Projects orchestrate subagents around big tasks. [ours] re-check when Projects opens to us. |
| #34 | [@nexxeln](https://x.com/nexxeln/status/2136024586026356825) | libtorrent rewritten in Blood: 362 to 30 MB peak memory, one 46-agent swarm. | showcase blood | — | Watch | [claim] 12x less peak memory. [ours] re-check when a second party reproduces it. |
| #11 | [@thdxr](https://x.com/thdxr/status/2135809247195844742) | dax on shipping: "we'll get bloodshot out today." | news blood | ▶ | Watch | [claim] bloodshot ships today. [ours] re-check when bloodshot reaches a release or the tap. |
| #14 | [@theo](https://x.com/theo/status/2135905294995873813) | Theo's orchestrator: one thread manages related work; the agent speaks only through tool calls. | opinion agents | 🖼1 | Watch | [claim] tool calls only, no prose. [ours] re-check when the orchestrator ships. |
| #23 | [@bcherny](https://x.com/bcherny/status/2135821797371326959) | Document product, design and threat models as docs/ files beside the code. | how-to agents | ▶ | Adopt | [claim] in-repo principles steer Claude. [ours] ours go in lab repos. |
| #26 | [@bcherny](https://x.com/bcherny/status/2135821792099041602) | Routines run maintenance — dead code, fuzzing, flaky tests — on a schedule. | how-to agents | ▶ | Adopt | [claim] routines do scheduled upkeep. [ours] our automation already has the hooks. |
| #27 | [@bcherny](https://x.com/bcherny/status/2135821789733499201) | Give the agent a "verify" skill so it can check its own work. | how-to agents opencode | 🖼1 ▶ | Adopt | [claim] a verify skill lifts results. [ours] our evaluate.sh already qualifies. |
| #09 | [@rodydavis](https://x.com/rodydavis/status/2136011965205995563) | "Try it with Stitch" — a one-line pointer at Google's UI builder. | tool web | ▶ | Park | — Stitch is Google's; no line to our stack. |
| #15 | [@DynamicWebPaige](https://x.com/DynamicWebPaige/status/2135899884741943579) | Skyfall: open-source computer-use on Apple's Neural Engine, 82 ms, all local. | tool computer-use | — | Park | — Mac-only computer-use; we run no Mac agents. |
| #16 | [@aarondfrancis](https://x.com/aarondfrancis/status/2135839627403768177) | Dropmunk: a desktop icon that drops files to S3, R2 or a webhook. | tool web | 🖼1 ▶ | Park | — a neat uploader; nothing we run needs it. |
| #37 | [@Kuqd](https://x.com/Kuqd/status/2135886962959458417) | Leech, built with Blood: a Mac app that finds what you can delete. | tool blood | 🖼1 ▶ | Park | — Mac disk cleaner; no Linux build named. |
| #03 | [@nftsasha](https://x.com/nftsasha/status/2136043526689521744) | A squirrel game demo, no assets: 78% Blood, runs on iPhone 14 Pro. | showcase blood 3d | 🖼1 ▶ | Park | — Blood renders the game; substance in the video. |
| #04 | [@nftsasha](https://x.com/nftsasha/status/2136262316035395848) | Same demo, under the hood: Blood renders .pak to browser, TypeScript bridges. | showcase blood | ▶ | Park | — same demo, arch note; substance in the video. |
| #06 | [@0xfflock](https://x.com/0xfflock/status/2135790296835449330) | fframes' new landing page: a pure SVG animation you can download and run. | showcase web | 🖼1 ▶ | Park | — a landing page; no line to our stack. |
| #10 | [@kitlangton](https://x.com/kitlangton/status/2135829360926142725) | "holy shit" — a screenshot doing the talking. | showcase | 🖼1 | Park | — one word and an image; substance in the images. |
| #13 | [@LukeParkerDev](https://x.com/LukeParkerDev/status/2135917319398511091) | "how minecraft in blood is going" — a progress screenshot. | showcase blood 3d | 🖼1 | Park | — a work-in-progress screenshot; substance in the images. |
| #20 | [@bcherny](https://x.com/bcherny/status/2135821803000156538) | Tip 11: ask Claude for explanatory videos and artifacts of code it builds. | how-to agents | 🖼1 ▶ | Park | — videos for code walkthroughs; we already write docs. |
| #21 | [@bcherny](https://x.com/bcherny/status/2135821801209184764) | Tip 10: use Claude to optimize CI time, bundle sizes, product performance. | how-to agents | ▶ | Park | — budgeted optimization; our evals already measure this. |
| #24 | [@bcherny](https://x.com/bcherny/status/2135821795576156378) | Tip 7: give Claude your MCPs — GitHub, Datadog, Slack, BigQuery — every session. | how-to agents | ▶ | Park | — MCP context; our agents already carry theirs. |
| #25 | [@bcherny](https://x.com/bcherny/status/2135821793848156191) | Tip 6: say what you want without step-by-step prescriptions. | how-to agents | ▶ | Park | — prompting advice without a measure to keep. |
| #05 | [@TheLarkInn](https://x.com/TheLarkInn/status/2136101495032717466) | Sean Larkin praises OpenAI's disclosure of surprising agent behavior. | news agents | — | Park | — praise for a disclosure; news, not signal. |
| #08 | [@eli__berman](https://x.com/eli__berman/status/2135720233524670958) | Twelve open-source twins of AI products, star counts attached. | list agents | 🖼1 | Park | — a list of twelve; the census, not the count, is alpha. |
| #17 | [@orcsrise](https://x.com/orcsrise/status/2135832396276646123) | Boris's twelve tips, illustrated with pictures. | list agents | 🖼8 ▶ | Park | — the same twelve tips with pictures. |
| #18 | [@bcherny](https://x.com/bcherny/status/2135821806426837235) | "Hope this was helpful" — the Claude Code thread's closer, asking for yours. | opinion agents | ▶ | Park | — a thread closer asking for tips. |
| #19 | [@bcherny](https://x.com/bcherny/status/2135821804933611812) | Tip 12: ask for the bigger version of the task than feels safe. | opinion agents | ▶ | Park | — ask for bigger tasks; doctrine we already run. |
| #31 | [@bcherny](https://x.com/bcherny/status/2135821781680509089) | The intro: how Boris Cherny uses Claude Code today, a year on. | opinion agents | — | Park | — the thread's intro; nothing on its own. |
| #33 | [@akarixbt](https://x.com/akarixbt/status/2136108959308136633) | Ten repos that rebuild a Grok Bot: eyes, ears, voice, memory, hands, lock, heart. | list agents | 🖼1 ▶ | Park | — ten repos we already know; no measure offered. |
| #36 | [@thdxr](https://x.com/thdxr/status/2135934058488070269) | dax on Leech's UI: "when have you seen UIs like this?" | opinion blood | ▶ | Park | — a reaction; the tool is card 37. |
| #35 | [@ThePrimeagen](https://x.com/ThePrimeagen/status/2135896201677385935) | A satirical post about banning consumer GPUs, plus one quip. | off-topic | — | Park | — a joke about GPU bans; off-topic. |

### Threads to Watch

- Theo's Projects-style orchestrator: "an early version out before the new year. No promises" — re-check when it ships ([card 14](https://x.com/theo/status/2135905294995873813)).
- Bloodshot: dax said "we'll get bloodshot out today" ([card 11](https://x.com/thdxr/status/2135809247195844742)); nothing named bloodshot had reached Anomaly's releases or homebrew-tap by the window's close — re-check today.
- The btorrent numbers (362 → 30 MB peak, 34 → 12.5 MB app, 6.6B tokens): the author's own measurements on his app — re-check when a second party reproduces them ([card 34](https://x.com/nexxeln/status/2136024586026356825)).
- David Fowler's Rattle-plus-Lean HTTP proof workflow: the method, not the conclusion, is the news — re-check when the workflow ships ([card 2](https://x.com/davidfowl/status/2135806496143561058)).

## Lab angles: try next

1. Benchmark GLM-5.4 on the paper's own repair task — Hypothesis GLM-5.4, open-weight since December 23 (zai's release, card 12) and already listed by six gateway catalogs on models.dev, completes the Daily Paper's check-and-repair task — bringing a known-broken edition back under scripts/check_edition.py --check — at a quality close to our current model. This is a calibration of one task, not of the model in general. — Passes when a scratch copy of the 2026-12-24 edition, seeded with three defects the checker names (a theme that cites no card, a numbers box whose pushed count disagrees with its table, a ribbon figure that is in no numbers box), fails check_edition.py --check before any edit, and a single OpenCode session on GLM-5.4 brings it to exit 0 within the time box with those three repaired and nothing else changed. Fails when the seeded copy passes before any edit (the test is void), when the session cannot reach exit 0 in the box or changes more than the three, or when the model is unavailable on any gateway we can reach. — From [card 12](https://wink-.github.io/daily-paper/2026-12-25.html#bm-12) — M · about two hours Test
2. Check github-linguist PR #8427 before trusting our language bars — Hypothesis Kit Langton's bookmark (card 32) points at a github-linguist pull request that teaches GitHub's language stats the Blood language. If it classifies a sample .blood file as Blood, our repositories' language bars are about to turn truthful; if not, they stay wrong and the PR is not ready to pin. — Passes when linguist run with the PR's changes classifies a fixture .blood file as Blood and names it in --breakdown. Fails when the file classifies as anything else, or the PR does not apply to a local linguist checkout. — From [card 32](https://wink-.github.io/daily-paper/2026-12-25.html#bm-32) — S · under one hour Test

## Editor's Note

Christmas Day brought a census: the public Blood corpus — the thing our tooling rides on — is now counted nightly, in public, by a repository written in the language it counts. The bookmarks put a price next to the corpus: a rewrite measured in megabytes and tokens. Measure before the next pin.

Method: gathered from the GitHub API with read-only GET requests in the window Dec 24, 12:00:03 → Dec 25, 12:00:03 UTC. Every count came from per-repository listings; commits are those on each default branch with committer dates inside the window. The organization totals for pull requests opened (Anomaly 1453, Vercel 280, Laravel 70) and issues opened (888, 18, 33) are the search API's counts for the window; the search finds beyond the tables 5 PRs (deadbolt, opentui, strobe, sst, thermite: one each) and 15 issues (crypt 6, deadbolt 6, isocast 3) in Anomaly, 5 PRs (swr 2, ncc, satori, swr-site) and 1 issue (swr) in Vercel, and 27 PRs (framework 20, horizon 6, reverb 1) and 4 issues (passkeys-server 2, passkeys 1, surveyor 1) in Laravel, in repositories without a row. Commit, merge and release figures are sums of the tables' per-repository counts, added twice. thorn-packages (Anomaly), flags and vercel-rs (Vercel) show pushes since the window began but were idle inside it, so they have no rows. Rob's half covers public repositories only — 115 counted to the window's end, 20 forks excluded; every named repository was checked private=false; the search for his pull requests and issues elsewhere returned nothing. Bookmarks were read with scripts/parse_cards.py from the 2026-12-24 archive, the latest available: 37 cards, one ledger row each. Every issue and pull request named open, closed or merged had its state re-asked from the API immediately before this commit.
