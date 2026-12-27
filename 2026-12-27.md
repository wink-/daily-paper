# The Daily Paper — December 27, 2026

**One day, three bets that agents want Blender gone — and one honest benchmark to argue with**

*Baku published a 13.6× cold-start benchmark in an issue, a Rust rival went viral in Rob's bookmarks, and Rob's own Blood CAD kernel reached v0.7 — all inside the same window.*

_Agent-native 3D_

Edition: https://wink-.github.io/daily-paper/2026-12-27.html · Data: https://wink-.github.io/daily-paper/data/2026-12-27.json

Window: Dec 26, 12:00:04 UTC → Dec 27, 12:00:04 UTC

Baku, anomalyco's agent-first headless Blender, opened [issue #620](https://github.com/anomalyco/baku/issues/620) with a measurement instead of a claim: one scripted change to a scene of 400 spheres — move one, make it larger, save — timed as the median of 20 runs. Starting Blender 5.2.5 for the change took 720 ms; Baku, with the scene already open, took 53 ms, 13.6× as fast. Every run and every script is published at [fasteralternatives.com](https://fasteralternatives.com/runs/blender-baku), and the issue states its own caveats: the gain is not re-starting Blender, and renders were not timed.

The same window put two more bets on the same thesis. Rob's bookmarks carry [Forma](https://x.com/Villageliar2/status/2136575869296546151), a Rust Blender alternative built for agents and quoted at 30,000 stars — the quoter's number, unchecked by us. The npm registry confirms the tool is real: forma-3d 0.4.6, zero dependencies, an MCP server included, and a deprecation warning renaming it to sculta-3d that we read running it on the lab's arm64 worker. Its package description says "~0.8 MB WASM library", the author's figure; the published 0.4.6 carries a 1.28 MB WASM file in a 0.63 MB download. And Rob's public GitHub shipped [blood-forge](https://github.com/wink-/blood-forge), a new repository that went v0.1 → v0.7.0 in the window, ending at a [3D solid boolean CSG kernel in blood_poly.wasm](https://github.com/wink-/blood-forge/commit/aec89e11f7d65b6cc23f880aca07d80096b3e2e1). The test below calibrates forma-3d against baku so the claims meet a measurement we control.

## Signals for us

- Convergence [claim] Four bookmarked projects compile agent tooling to native or WASM for speed: Forma in Rust, two FTLC builds, a Blood UI kit. [ours] The lab already ships Blood WASM; native-compile is the same bet, one layer up. [card 03](https://x.com/Villageliar2/status/2136575869296546151)
- Use [claim] Forma's MCP server slots straight into a Claude config: four tools, npx, no install. [ours] Validates baku's MCP-first design; re-check when Forma publishes rerunnable benchmarks. [card 03](https://x.com/Villageliar2/status/2136575869296546151)
- Motion [claim] Kit Langton, Blood's author: "blood rune cometh". [ours] A Blood target for Rune would let lab tools ship native UI. [card 01](https://x.com/kitlangton/status/2136579365379183008)
- Number [claim] Forma's table: Blender 953 MB download, 223 MB RAM, 1,306 ms startup; Forma under 2 MB, 6–14 MB, ~15 ms. [ours] The quoter's numbers, unchecked — baku can be measured the same way today. [the quoted post](https://x.com/i/status/2136398115724747124)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 115 public repos scanned · 20 pushed in the window · 1 new
- 1692 commits on default branches
- 1609 pull requests opened · 1743 merged
- 986 issues opened · 14 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood · README](https://github.com/anomalyco/blood) | 841 | 753 | 871 | 650 | 2 |
| [rune · README](https://github.com/anomalyco/rune) | 516 | 412 | 516 | 118 | 0 |
| [opencode](https://github.com/anomalyco/opencode) | 109 | 143 | 109 | 98 | 1 |
| [bloodshot](https://github.com/anomalyco/bloodshot) | 63 | 66 | 63 | 62 | 0 |
| [models.dev](https://github.com/anomalyco/models.dev) | 52 | 60 | 52 | 2 | 0 |
| [darkline](https://github.com/anomalyco/darkline) | 44 | 61 | 52 | 10 | 9 |
| [baku](https://github.com/anomalyco/baku) | 34 | 38 | 34 | 1 | 0 |
| [hex](https://github.com/anomalyco/hex) | 11 | 32 | 29 | 28 | 0 |
| [wrath](https://github.com/anomalyco/wrath) | 5 | 10 | 5 | 0 | 0 |
| [tear](https://github.com/anomalyco/tear) | 5 | 6 | 5 | 1 | 0 |
| [crypt](https://github.com/anomalyco/crypt) | 2 | 2 | 2 | 2 | 0 |
| [isocast · README](https://github.com/anomalyco/isocast) | 2 | 4 | 0 | 0 | 1 |
| [blood-watch · README](https://github.com/anomalyco/blood-watch) | 2 | 2 | 2 | 0 | 0 |
| [casket · README](https://github.com/anomalyco/casket) | 2 | 2 | 2 | 0 | 0 |
| [browse](https://github.com/anomalyco/browse) | 1 | 2 | 1 | 3 | 0 |
| [blood-textmate · README](https://github.com/anomalyco/blood-textmate) | 1 | 0 | 0 | 0 | 0 |
| [flicks](https://github.com/anomalyco/flicks) | 1 | 0 | 0 | 0 | 0 |
| [opentui-index](https://github.com/anomalyco/opentui-index) | 1 | 0 | 0 | 0 | 0 |
| [psychoscript](https://github.com/anomalyco/psychoscript) | 0 | 5 | 0 | 3 | 0 |
| [transcribe.cpp](https://github.com/anomalyco/transcribe.cpp) | 0 | 3 | 0 | 0 | 1 |

### Anomaly Watch — OpenCode & Rune

- opencode-native 0.1.0-preview.10 — A new terminal client for OpenCode, written in Rust: "looks and works like the opencode TUI and uses the same server, which is included in the download." A preview — the release says it has been run interactively on Linux x64, while the macOS, Windows and Linux arm64/musl downloads are built and signed in CI but not interactively tested on every platform yet. — opencode · [release](https://github.com/anomalyco/opencode/releases/tags/cli-rs-v0.1.0-preview.10) — Why it matters: the lab's worker is Linux arm64: the client is built for this box and untested on it — the same-server download suits headless lab machines.
- Rune ships 412 PRs and rewrites its docs — 516 commits, 412 pull requests opened and 516 merged in the window, on top of 118 issues. Top of the stream: [word_break on Markdown, CodeView, and DiffView](https://github.com/anomalyco/rune/pulls/12747), window-placement fixes, Wayland drag handling. The README changed four times; one change adds a thin, source-first agent skill with a drift check, in the commit titled "docs(skills): add thin source-first agent skill and drift check". — rune · [the skill's commit](https://github.com/anomalyco/rune/commit/99005b483e0a2881f2c8d2211206770e5b71cc1c) — Why it matters: rune-factory rides Rune; word_break is typography the lab's UI would feel, and an agent skill in-repo is a pattern to copy.
- Plugin tool descriptions survive — OpenCode merged 109 PRs and opened 143; one to watch is [fix(core): preserve field descriptions from plugin Zod schemas](https://github.com/anomalyco/opencode/pulls/76621) — a fix for plugin tool descriptions being dropped. — opencode · [PR](https://github.com/anomalyco/opencode/pulls/76621) — Why it matters: the lab's plugins live and die by their tool descriptions reaching the model.

### Anomaly Watch — Releases & PRs

- Blood v0.0.24 then v0.0.25, same window — 841 commits, 753 PRs opened, 871 merged, 650 issues — and two releases. v0.0.25 is "cut directly from v0.0.24 fixing five regressions", with no breaking changes; both notes carry the pre-alpha warning that crypto and TLS are unaudited. — blood · [v0.0.24](https://github.com/anomalyco/blood/releases/tags/v0.0.24) · [v0.0.25](https://github.com/anomalyco/blood/releases/tags/v0.0.25) — Why it matters: blood-forge and blood-gateway build on Blood; five regressions fixed within hours of a release is the pace to track.
- Darkline: nine releases in a day — 1.6.1 → 1.7.3 plus two iOS betas. 1.7.0's notes: drag-to-resize sidebar, internal PDF link hover preview cards, smooth scrolling, quit-when-last-tab-closes. 1.7.3 fixes ruled-table exports keeping trailing columns in Markdown, Word, Excel and JSON. — darkline · [v1.7.0](https://github.com/anomalyco/darkline/releases/tags/v1.7.0) — Why it matters: a free native PDF editor shipping at this cadence is a candidate to replace paid tools in the lab.
- Prebuilt speech for Blood Hex — transcribe.cpp published hex-prebuilt-20261226: pinned prebuilt static libraries for Blood Hex — macOS arm64 and Windows x86_64 Vulkan, each with a sha256 in the notes. Hex itself spent the window on dictation fixes, 32 PRs opened. — transcribe.cpp · [release](https://github.com/anomalyco/transcribe.cpp/releases/tags/hex-prebuilt-20261226) — Why it matters: pinned, checksummed models are how the lab likes its dependencies — hex is local dictation without a cloud.
- Isocast 0.0.17 Alpha — The free OBS alternative for Mac published its alpha build; the window also touched its README. Two commits, four PRs opened. — isocast · [release](https://github.com/anomalyco/isocast/releases/tags/v0.0.17)

### Anomaly Watch — Tools & Libraries

- Baku: a benchmark and worker hardening — The [13.6× Blender benchmark](https://github.com/anomalyco/baku/issues/620) (open) sits next to worker fixes: [strict FIFO admission for pinned --worker orders](https://github.com/anomalyco/baku/pulls/658) (merged 11:14 UTC) and surviving transient worker disconnects (#655). Baku 0.7.5, Blender 5.2.5, median of 20 runs, scripts published. — baku · [issue](https://github.com/anomalyco/baku/issues/620) — Why it matters: Rob's fork rides these fixes, and the benchmark is the measurement pattern the lab should reuse.
- Tear makes recorded tests replayable — Six PRs harden local-test export: [replay database decisions in local tests and pins](https://github.com/anomalyco/tear/pulls/416), preserve recorded JSON bodies and repeated headers, refuse malformed service replies. — tear · [PR](https://github.com/anomalyco/tear/pulls/416) — Why it matters: deterministic replay of recorded services is the evidence pattern proofkit-style verification wants.
- Browse vs Chrome prerendering — Three issues filed around prerendered pages: a page swapped into a lent tab is not checked against its allowlist, a tab stops working after a prerendered link click, and a cancelled click still clicks where it was pressed. A fix for the last one is open as [PR #962](https://github.com/anomalyco/browse/pulls/962). — browse · [PR](https://github.com/anomalyco/browse/pulls/962) — Why it matters: computer-use agents inherit Chrome's prerender surprises; allowlist gaps are security bugs.
- Hex dictation fixes — 32 PRs opened, 29 merged: a model unloaded by Free-memory-when-idle reloads when a dictation starts (#4548), custom API requests stop waiting a fixed 100 ms for headers (#4549), and Microsoft Store apps appear in the Modes picker on Windows (#4552), that one still open. — hex · [PR](https://github.com/anomalyco/hex/pulls/4548)
- models.dev keeps onboarding providers — 60 PRs opened, 52 merged: InferDex (#18128), PopNow, BlazeInfer, an OpenAI-compatible catalog sync. The open-source model database is the intake valve for every new provider name in the window. — models.dev · [PR](https://github.com/anomalyco/models.dev/pulls/18128)

### Anomaly Watch — Upstream for Our Lab

- OpenCode's agent-file fixes, three still open — 109 pull requests merged in the window. Three fixes that matter to the lab are open, none merged: an agent's prompt survives when its Markdown file has no body ([#76615](https://github.com/anomalyco/opencode/pulls/76615)), ACP permission previews are guarded against escaping, special, and oversized files (#76622), and docs explain connected MCP servers that still need sign-in (#76628). — opencode · [PR](https://github.com/anomalyco/opencode/pulls/76615) — Why it matters: the lab runs OpenCode with Markdown agents and MCP servers every day; these are our failure modes, with their fixes now proposed upstream.
- Psychoscript's confined runtime, 5 PRs — No default-branch commits but 5 PRs opened and 3 issues filed in the window: the confined JavaScript runtime for schema-described tools is being worked through its tracker. — psychoscript · [repo](https://github.com/anomalyco/psychoscript)
- New: blood-textmate — A new repository for a source.blood TextMate grammar — editors get Blood highlighting the day after the language's v0.0.24/25 releases. Its one commit is the README. — blood-textmate · [commit](https://github.com/anomalyco/blood-textmate/commit/4db39e947ca0e6bdb40dd884ea913ded95aad127) — Why it matters: editor support is how a language stops being a lab curiosity.
- Casket and blood-watch READMEs — Casket (native build isolation, written in Blood) documented Blood 0.0.23 in its README; blood-watch, which tracks public Blood repositories, fixed Windows x64 paths in its CLI. — casket · [README](https://github.com/anomalyco/casket/commit/f661d57110ce93b44d76a4a59a62236e19d7de8c) · blood-watch · [README](https://github.com/anomalyco/blood-watch/commit/b9cfb25c11b85603b9c3e594d26b0c0f222351d6)

### Anomaly Watch — What to Watch

Quiet in the window, by pushed_at: [strobe](https://github.com/anomalyco/strobe) (agent-native perf CLI + MCP, last push Dec 11), [nightmail](https://github.com/anomalyco/nightmail) (pushed Dec 25, 16:59 UTC — hours before the window opened), thermite and thorn (both pushed the morning of Dec 26, before the window). Bpack, with no push in the window, opened 5 PRs hardening its RUN sandbox (drop root, mount /dev/shm, reset SIGPIPE); opencode-mobile filed 7 issues (an Android OOM crash, a permission card hiding its message, autocorrect sending typos) and 1 PR on Text-To-Speech settings; opentui opened 1 PR and 1 issue. All are counted in the org totals, not the table.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 248 public repos scanned · 7 pushed in the window · 0 new
- 92 commits on default branches
- 142 pull requests opened · 95 merged
- 13 issues opened · 106 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [turborepo](https://github.com/vercel/turborepo) | 76 | 81 | 77 | 0 | 3 |
| [next.js](https://github.com/vercel/next.js) | 7 | 28 | 6 | 0 | 1 |
| [eve](https://github.com/vercel/eve) | 5 | 5 | 5 | 3 | 0 |
| [ai](https://github.com/vercel/ai) | 3 | 17 | 6 | 6 | 102 |
| [sandbox](https://github.com/vercel/sandbox) | 1 | 0 | 1 | 1 | 0 |
| [workflow](https://github.com/vercel/workflow) | 0 | 2 | 0 | 1 | 0 |
| [sdk](https://github.com/vercel/sdk) | 0 | 1 | 0 | 0 | 0 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- next.js sheds 28.5 MiB of published weight — Seven commits on canary, six PRs merged. The one to note: [perf(next): remove dead weight from published next package (-28.5 MiB)](https://github.com/vercel/next.js/pulls/103904), merged 23:30 UTC. Around it, CI scaling PRs — Ubuntu Chromium shards up to 64×16 vCPUs with LPT scheduling — and [build(next-swc): deduplicate browserslist/wasmparser and size-optimize cold crates](https://github.com/vercel/next.js/pulls/103932). Canary v16.6.0-canary.37 published by next-js-bot. — next.js · [commit](https://github.com/vercel/next.js/commit/91ab2b2d0c2d05c833b7b26949bf76ca485bd90c) · [release](https://github.com/vercel/next.js/releases/tags/v16.6.0-canary.37) — Why it matters: a smaller install is faster agent cold-start too; the lab's Next.js surfaces pay that tax on every sandbox.
- Turborepo polices agent guidance in Git — 81 PRs opened, 77 merged, 76 commits — "the build system for coding agents", in its own description. [Refuse agent guidance writes into Git metadata](https://github.com/vercel/turborepo/pulls/15913) is open; [task inputs match through repository symlinks in affected checks](https://github.com/vercel/turborepo/pulls/15910); canary 2.11.18-canary.8 released via PR. — turborepo · [PR](https://github.com/vercel/turborepo/pulls/15913) — Why it matters: Git is the lab's memory; a build tool refusing to let agents write guidance into Git metadata is a guardrail worth copying.
- AI SDK's schema fixes, proposed and still open — Four pull requests were open at the edition's reading, none merged: two for tool-signature generation in the code-mode stream, [preserve parent enums in closed schema alternatives](https://github.com/vercel/ai/pulls/26841) and preserve required fields when properties sits next to a typed anyOf/oneOf/allOf (#26836); and two for MCP, [reconnect the inbound MCP SSE stream after the server ends it](https://github.com/vercel/ai/pulls/26842) and accept path-based OAuth issuers with a trailing slash (#26837). — ai · [PR](https://github.com/vercel/ai/pulls/26841) — Why it matters: the lab's MCP servers hand agents anyOf-heavy schemas; this is our bug class, with fixes proposed at the framework layer.

### Vercel Watch — Releases & PRs

- The AI SDK's 102-release sweep — 102 releases published in the window, all in one publishing sweep between 00:16 and 00:24 UTC: ai@7.1.21, ai@6.0.354 and ai@5.0.304 — three major lines in lockstep — plus every provider package from @ai-sdk/alibaba to @ai-sdk/zai. The SDK's 102 in the table's releases column above are this sweep; the column's other three are turborepo's canaries. — ai · [releases](https://github.com/vercel/ai/releases)
- next.js v16.6.0-canary.37 — Published 23:44 UTC by next-js-bot, on top of the -28.5 MiB perf commit. — next.js · [release](https://github.com/vercel/next.js/releases/tags/v16.6.0-canary.37)
- sdk generated update — The REST API SDK took its generated update: VERCEL 1.28.82, opened as [PR #483](https://github.com/vercel/sdk/pulls/483). — sdk · [PR](https://github.com/vercel/sdk/pulls/483)

### Vercel Watch — Tools & Libraries

- eve: tool-call governance, proposed — The Open Framework for Building Agents opened 5 PRs and merged 5; the merged include preserving usage and cost across mid-call timeouts (#8363), while a [board cancel_task tool with scope and idempotency handling](https://github.com/vercel/eve/pulls/8360) is still open. The issue to read: [extension/stet — daily limits, approvals and signed receipts for tool calls](https://github.com/vercel/eve/issues/8364) (open). A second issue reports eve 1.22.0+ bundles domutils 3.2.2 under two CVEs, failing container scans (#8366). — eve · [issue](https://github.com/vercel/eve/issues/8364) — Why it matters: signed receipts and daily limits for tool calls is what lab-guard does for the Oracle Lab, formalized.
- Sandbox: symlinks bite cp -r — One commit on main and one merged PR; the open issue: [sandbox cp -r a second time fails on symlinks, or leaves a stray link inside the linked directory](https://github.com/vercel/sandbox/issues/593). — sandbox · [issue](https://github.com/vercel/sandbox/issues/593)
- Workflow: hooks and Postgres — Two PRs opened: [fix waitForHook() timing out on runs with more than 20 open hooks](https://github.com/vercel/workflow/pulls/6267) and direct connection strings plus a shared LISTEN client for world-postgres (#6265). One issue filed, the hook timeout. — workflow · [PR](https://github.com/vercel/workflow/pulls/6267)

### Vercel Watch — Leading edge for us

The day's pattern, as our inference checked against the issues' own text: the framework layer is absorbing agent-runtime bugs before we hit them. The AI SDK's proposed code-mode fixes are the schema-generation class the lab's Zod-described MCP servers live with — worth reading the diffs before writing our own guards. Turborepo's refusal to let agents write guidance into Git metadata matches the lab's Git-is-memory doctrine and could be lifted into our repo hooks. And eve's stet proposal — daily limits, approvals, signed receipts — is a receipt pattern for tool calls that lab-guard could adopt in spirit if it lands. Nothing here is ours to act on today; all three are reads, not tests.

### Vercel Watch — What to Watch

vercel-rs was pushed at 06:38 UTC but shows nothing inside the window on its default branch — no commits, PRs, issues or releases — so it takes no row. Streamdown, the AI-streaming markdown renderer, opened 3 PRs (copy links as anchors in the HTML clipboard #883, keep list-item paragraphs on separate lines #881, reuse completed items in streaming lists #880) and an issue about copied table links pasting as buttons (#882); vercel-py filed a replay bug — a sleep woken slightly early loses its timer and the run stays running forever (#622); vercel-plugin opened a pull request documenting its working doctor command (#577) and speed-insights one that passes a sample rate of 0 to the script (#129); both are open. chat, flags and board pushed before the window opened: quiet.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 176 public repos scanned · 33 pushed in the window · 0 new
- 199 commits on default branches
- 168 pull requests opened · 171 merged
- 47 issues opened · 4 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [go-framework](https://github.com/laravel/go-framework) | 65 | 66 | 63 | 13 | 0 |
| [rust-framework](https://github.com/laravel/rust-framework) | 51 | 47 | 46 | 30 | 0 |
| [framework](https://github.com/laravel/framework) | 35 | 15 | 37 | 0 | 0 |
| [cloud-starter-kits](https://github.com/laravel/cloud-starter-kits) | 12 | 0 | 0 | 0 | 0 |
| [go](https://github.com/laravel/go) | 4 | 2 | 1 | 1 | 2 |
| [rust](https://github.com/laravel/rust) | 4 | 1 | 1 | 3 | 2 |
| [horizon](https://github.com/laravel/horizon) | 4 | 0 | 4 | 0 | 0 |
| [nova-devtool · README](https://github.com/laravel/nova-devtool) | 2 | 9 | 9 | 0 | 0 |
| [vapor-js](https://github.com/laravel/vapor-js) | 2 | 1 | 2 | 0 | 0 |
| [jetstream](https://github.com/laravel/jetstream) | 1 | 1 | 1 | 0 | 0 |
| [pao](https://github.com/laravel/pao) | 1 | 1 | 1 | 0 | 0 |
| [telescope](https://github.com/laravel/telescope) | 1 | 1 | 1 | 0 | 0 |
| [vat-calculator](https://github.com/laravel/vat-calculator) | 1 | 1 | 1 | 0 | 0 |
| [vite-rust](https://github.com/laravel/vite-rust) | 1 | 1 | 1 | 0 | 0 |
| [octane](https://github.com/laravel/octane) | 1 | 0 | 1 | 0 | 0 |
| [passport](https://github.com/laravel/passport) | 1 | 0 | 1 | 0 | 0 |
| [reverb](https://github.com/laravel/reverb) | 1 | 0 | 1 | 0 | 0 |
| [cloud-starter-astro](https://github.com/laravel/cloud-starter-astro) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-express](https://github.com/laravel/cloud-starter-express) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel](https://github.com/laravel/cloud-starter-laravel) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-go](https://github.com/laravel/cloud-starter-laravel-go) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-livewire](https://github.com/laravel/cloud-starter-laravel-livewire) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-react](https://github.com/laravel/cloud-starter-laravel-react) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-rust](https://github.com/laravel/cloud-starter-laravel-rust) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-svelte](https://github.com/laravel/cloud-starter-laravel-svelte) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-vue](https://github.com/laravel/cloud-starter-laravel-vue) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nextjs](https://github.com/laravel/cloud-starter-nextjs) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nuxt](https://github.com/laravel/cloud-starter-nuxt) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-rails](https://github.com/laravel/cloud-starter-rails) | 1 | 0 | 0 | 0 | 0 |
| [terraform-provider-laravel](https://github.com/laravel/terraform-provider-laravel) | 0 | 6 | 0 | 0 | 0 |
| [spark-legacy](https://github.com/laravel/spark-legacy) | 0 | 1 | 0 | 0 | 0 |
| [vs-code-extension](https://github.com/laravel/vs-code-extension) | 0 | 1 | 0 | 0 | 0 |
| [websockets-grid-demo](https://github.com/laravel/websockets-grid-demo) | 0 | 1 | 0 | 0 | 0 |

### Laravel Watch — Framework & Core Packages

- framework: a perf day on 13.x — 35 commits, 15 PRs opened, 37 merged, and not one new issue. Merged: Eloquent caches whether each model class has get and set mutator methods ([#63118](https://github.com/laravel/framework/pulls/63118)), fill() returns early when there are no attributes (#63121), uniqueStrict speeds up for collections of nullable IDs (#63190). Opened: [[14.x] inject Artisan command dependencies on handle methods](https://github.com/laravel/framework/pulls/63192) and a bootConsole() hook (#63191, merged 02:12 UTC). — framework · [#63193 merged](https://github.com/laravel/framework/pulls/63193) — Why it matters: our Laravel app runs on this stream; mutator caching and fill() short-circuits are hot-path wins.
- The Go and Rust ports race on — go-framework: 65 commits, 66 PRs opened, 63 merged, 13 issues. rust-framework: 51 commits, 47 PRs, 46 merged, 30 issues — including an [open issue asking whether the AI SDK's providers can be used without the agent loop](https://github.com/laravel/rust-framework/issues/1612). Argon2i/Argon2id password hashing landed in go-framework ([#1011](https://github.com/laravel/go-framework/pulls/1011)). — go-framework · [PR](https://github.com/laravel/go-framework/pulls/1011) · rust-framework · [issue](https://github.com/laravel/rust-framework/issues/1612)
- Horizon, Telescope, Reverb, Passport, Octane — A steady package day: horizon merged 4 PRs; telescope, reverb, passport and octane one each. Nova-devtool pointed Nova 6 users to Devtool 2.x in its README. — horizon · [repo](https://github.com/laravel/horizon) · nova-devtool · [README](https://github.com/laravel/nova-devtool/commit/85dbea2551308e7b09dac7056c7122bb0efbc3da)

### Laravel Watch — Releases & PRs

- go v0.6.0 → v0.7.0, rust v0.6.0 → v0.7.0 — Two releases each, inside one window. v0.7.0's notes, in full: "Requires go.laravel.com v0.7.0" / "Requires laravel-rust 0.7", with an upgrade guide that "also covers how to update your agent skills." The ports ship release trains the way the PHP framework does. — go · [v0.7.0](https://github.com/laravel/go/releases/tags/v0.7.0) · rust · [v0.7.0](https://github.com/laravel/rust/releases/tags/v0.7.0) — Why it matters: "update your agent skills" in a framework upgrade guide is Laravel building its agent surface in public.
- framework PRs to read — [Refresh Eloquent attributes after inserts using only database defaults](https://github.com/laravel/framework/pulls/63193) (merged 11:11 UTC), [speed up uniqueStrict for collections of nullable IDs](https://github.com/laravel/framework/pulls/63190), and the 14.x Artisan DI PR (#63192) marking where the next major is heading. — framework · [PR](https://github.com/laravel/framework/pulls/63193)

### Laravel Watch — Tools & Libraries

Thirteen pull requests proposing package fixes came from repositories with no push, so they sit outside the table but inside the counts; none was merged at the edition's reading. What each proposes: [cashier-stripe uses the invoice currency for zero unit amounts](https://github.com/laravel/cashier-stripe/pulls/1906) (#1906), keeps price options when calling quantity() (#1905), and fixes division by zero on zero-quantity invoice lines (#1904); scout supports backed enums in all Meilisearch filters ([#1037](https://github.com/laravel/scout/pulls/1037)) and fixes a soft-delete filter leaking across indexes ([#1038](https://github.com/laravel/scout/pulls/1038)); pulse keeps resolving lazy entries when one throws (#558) and fixes similar numeric-string keys being lost (#559); sanctum makes cant() work with Sanctum::actingAs ([#628](https://github.com/laravel/sanctum/pulls/628)); pennant fixes numeric string scopes (#200); lsp fixes a crash on static access inside binary expressions (#130); ai opens configuration for automatic Retry-After retries ([#1325](https://github.com/laravel/ai/pulls/1325)); laravel changes last_activity from integer to bigInteger for the 2038 problem (#6909); docs documents diffUsing and diffKeysUsing (#11558). Thirteen PRs, nine repositories, all counted in the box.

### Laravel Watch — For our Laravel app

As our inference, checked against the project's own PRs and notes: the 13.x perf stream — mutator caching, fill() early return, uniqueStrict — is the next upgrade's free speed for our work app, worth a note in its upgrade backlog. The cashier-stripe zero-quantity trio is the one to read before any billing change that touches free lines. The agent-skills line in the go/rust upgrade guides tells us Laravel's own tooling now expects agents in the upgrade path — our app's update runbooks could say the same. None of it is a same-day action: every item is a PR opened or a release note, and the app's dependency pins decide when.

### Laravel Watch — What to Watch

Quiet in the window, by push and by search: mcp, boost, nightwatch, cloud-cli and baton show nothing on their default branches and nothing in the org-wide searches. The two-releases-per-window cadence on the Go and Rust ports is the cadence to watch — if it holds, the first stable is close. terraform-provider-laravel opened 6 PRs with no commits: the Cloud IaC provider is being driven through review.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 122 public repositories in the listing; 20 forks, left out of every count
- 8 public repositories active in the window
- 64 commits on default branches · 4 new public repositories
- 2 pull requests opened and merged · 0 issues opened · 0 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [opencode-session-handoff](https://github.com/wink-/opencode-session-handoff) | 13 | 0 | 0 | 0 | 0 |
| [opencode-lab-guard](https://github.com/wink-/opencode-lab-guard) | 12 | 0 | 0 | 0 | 0 |
| [blood-forge](https://github.com/wink-/blood-forge) | 11 | 0 | 0 | 0 | 0 |
| [opencode-automation-sentinel](https://github.com/wink-/opencode-automation-sentinel) | 10 | 0 | 0 | 0 | 0 |
| [opencode-free-models](https://github.com/wink-/opencode-free-models) | 9 | 0 | 0 | 0 | 0 |
| [daily-paper](https://github.com/wink-/daily-paper) | 6 | 2 | 2 | 0 | 0 |
| [blood-gateway](https://github.com/wink-/blood-gateway) | 2 | 0 | 0 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- blood-forge: v0.1 → v0.7.0 in one window — A new public repository, 11 commits all authored by Rob Winkky: Earcut + Manifold + Pynite compiled to Blood WASM, Z-buffered blueprints, 2D sheet nesting, 3D BVH interference checks, and v0.7.0's "3D solid boolean CSG kernel in blood_poly.wasm (Item #2)". A ROADMAP and a five-test dogfood suite landed with it. — blood-forge · [v0.7.0 commit](https://github.com/wink-/blood-forge/commit/aec89e11f7d65b6cc23f880aca07d80096b3e2e1) — Why it matters: this is Rob's own answer to the agent-3D wave — the same window that carried Baku's benchmark and Forma's viral post.
- blood-gateway v5.1 hardening — Two commits: v5.1 hardening across shaders, perspective projection, CAD STL, draw-call batching and live rooms, then a WebGPU fix renaming a WGSL reserved keyword and smoothing the field ramp. — blood-gateway · [repo](https://github.com/wink-/blood-gateway)
- Twitter-bookmarks: the day's archive — One commit by wink-: "Bookmarks for 2026-12-26 (7 posts)" — the archive this edition's bookmarks half reads. — Twitter-bookmarks · [commit](https://github.com/wink-/Twitter-bookmarks/commit/e95aa901de)

### Rob's GitHub — Shipped & merged

daily-paper merged both of its pull requests in the window: [#26, four corrections to the 2026-12-26 edition](https://github.com/wink-/daily-paper/pulls/26), and [#27, the editor-prompt docs change](https://github.com/wink-/daily-paper/pulls/27) — opened by wink- at 13:04–13:05 UTC and merged 13:19, carrying Oracle Lab's commits. The four OpenCode plugin repositories — session-handoff, lab-guard, automation-sentinel and free-models — recorded PASS eval results ("stage evaluated"), public-release polish, and recheck follow-ups: 44 Oracle Lab commits across the four, three of them created inside the window.

### Rob's GitHub — Open threads & next

No issues were opened on any of the account's public repositories in the window, and no pull request or issue was opened in anyone else's public repositories — the account's two PRs were its own. Attribution across the 64 commits: Oracle Lab 46, Rob Winkky 15, wink- 1, Oracle Newsroom 1, github-actions[bot] 1. The plugins' eval logs say PASS; the lab's own gates, not this paper, decide what a promotion looks like next.

## From the Bookmarks

### Themes

1. Agent tools compile small and native — Forma in Rust, two FTLC builds and Unpipe make the same pitch from unrelated corners: strip the runtime, keep the tool. ([3](https://wink-.github.io/daily-paper/2026-12-27.html#bm-03), [4](https://wink-.github.io/daily-paper/2026-12-27.html#bm-04), [5](https://wink-.github.io/daily-paper/2026-12-27.html#bm-05))
2. Blood reaches past the lab — the language's author teases Rune, a stranger rebuilds Forma in Blood, a third ships Blood UI components: three outside signals in two days. ([1](https://wink-.github.io/daily-paper/2026-12-27.html#bm-01), [3](https://wink-.github.io/daily-paper/2026-12-27.html#bm-03), [6](https://wink-.github.io/daily-paper/2026-12-27.html#bm-06))
3. Claims arrive as tables — megabytes, RAM and milliseconds are the new demo; a number we can re-measure beats a number we must trust. ([3](https://wink-.github.io/daily-paper/2026-12-27.html#bm-03), [4](https://wink-.github.io/daily-paper/2026-12-27.html#bm-04), [5](https://wink-.github.io/daily-paper/2026-12-27.html#bm-05))

### Every card

Verdicts: 2 Test · 3 Watch · 0 Adopt · 2 Park

Tags: blood agents 3d rune web models

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #06 | [@withden_](https://x.com/withden_/status/2136803867409207534) | Open-sourcing a UI component built with Blood: surprisingly handy for AI agents | tool blood web | — | Test | [claim] BloodUI hands components to coding agents [ours] steal the registry pattern for rune-factory |
| #03 | [@Villageliar2](https://x.com/Villageliar2/status/2136575869296546151) | I built the same thing but in BLOOD — <1 MB, 10x faster | showcase 3d agents blood | 🖼1 ▶ | Test | [claim] Forma rebuilt in Blood, faster they say [ours] calibrate forma-3d against baku today |
| #05 | [@Rysana](https://x.com/Rysana/status/2136630198481092769) | Unpipe: same Unix pipelines, fused to native code in real time, >100x faster | tool | 🖼1 ▶ | Watch | [claim] pipelines fuse to native code, 100x claim [ours] re-check when Unpipe's source lands |
| #04 | [@jrysana](https://x.com/jrysana/status/2136629456894615718) | Python at the speed of C++/Rust, near-instantly — substance in the images | showcase | 🖼1 ▶ | Watch | [claim] Python at native speed via FTLC [ours] re-check when FTLC publishes a repo |
| #01 | [@kitlangton](https://x.com/kitlangton/status/2136579365379183008) | blood rune cometh — substance in the video | news blood rune | ▶ | Watch | [claim] blood rune cometh [ours] re-check when Blood ships a rune target |
| #02 | [@NewsFromGoogle](https://x.com/NewsFromGoogle/status/2135763894199050439) | Our most helpful Gemini tips and prompts from 2026, all in one place | list | — | Park | — |
| #07 | [@shmidtqq](https://x.com/shmidtqq/status/2136557388689817610) | claude ultra, chatgpt pro: 6 months free; google ai pro: 12; 27 more offers | pricing models | — | Park | — |

### Threads to Watch

- Blood × Rune (card [01](https://wink-.github.io/daily-paper/2026-12-27.html#bm-01)): when Blood's repository ships a rune target, rune-factory gains a native sibling — re-check at each Blood release.
- FTLC (cards [04](https://wink-.github.io/daily-paper/2026-12-27.html#bm-04), [05](https://wink-.github.io/daily-paper/2026-12-27.html#bm-05)): two showcases in two days name it, and neither links a source — re-check when an FTLC repository or paper lands.
- Forma, renamed sculta-3d (card [03](https://wink-.github.io/daily-paper/2026-12-27.html#bm-03)): the npm package we ran warns it renamed — re-check when the renamed package publishes benchmarks we can rerun.

## Lab angles: try next

1. forma-3d vs baku: one small part, three numbers — Hypothesis forma-3d 0.4.6 — a zero-dependency, WASM-backed CLI with a 1.28 MB WASM file (the "~0.8 MB" in its description is the author's figure) that the npm registry describes as built for AI agents — runs on this Linux arm64 worker (checked today: bunx forma-3d --version prints "forma 0.4.6"; the package warns it renamed to sculta-3d). We expect it to model and export one small parametric part next to baku, with startup and RSS in the same league as its viral numbers. This is a calibration: it cannot decide the quoted 30K stars or "10x faster" claims, only whether the tool works here and what it costs us. — Passes when a calibration row exists in the lab's eval results recording download size, peak RSS, wall time and a valid export for both forma-3d and baku on the same part — a row that does not exist today (checked: no forma-vs-baku measurement in the lab's eval results). Fails when either tool cannot complete the part, its export fails validation, or forma's startup lands more than 2× baku's on the same box. — From [card 03](https://wink-.github.io/daily-paper/2026-12-27.html#bm-03) (Forma / forma-3d on npm) — S · about two hours Test
2. BloodUI: copy one component into a scratch page — Hypothesis BloodUI's site — blood-ui.vercel.app, fetched today — says its components are "agent-first: copy a component into your project or hand the registry to a coding agent", MIT licensed. If the registry is fetchable, one component should render in a scratch page without a build step, and its markup pattern is what rune-factory would borrow. — Passes when one BloodUI component renders in a scratch page from its registry source and a note on the agent-readable markup pattern lands in rune-factory's docs — both absent today (checked: the site is live; rune-factory holds no BloodUI component or pattern note). Fails when the registry is not fetchable or the component needs tooling the lab does not run. — From [card 06](https://wink-.github.io/daily-paper/2026-12-27.html#bm-06) (BloodUI, blood-ui.vercel.app) — S · about one hour Test

## Editor's Note

No half was quiet today. The through-line is size: a language shipping two patch releases in a day, a benchmark that fits in one issue, an MCP server with zero dependencies, a CAD kernel that lives in one WASM file. Small is what agents can carry, and everyone this paper watches spent the window getting smaller and faster. Believe none of it until it is measured — baku's own issue shows the honest way: median of twenty runs, scripts published, caveats stated.

Method: counts from the GitHub API with the window's ends applied to listings and searches — commits, pull requests, issues and releases per repository, commits counted once per repository and summed; pull requests opened and issues opened cross-checked against the org-wide search API (anomalyco 1,609/986, vercel 142/13, laravel 168/47). The search surplus beyond the tables sits in repositories without a row: anomalyco — bpack 5 PRs, opencode-mobile 1 PR and 7 issues, opentui 1 PR and 1 issue, blood-benchmarks 1 PR; vercel — vercel 2, streamdown 3 PRs and 1 issue, vercel-py 1 PR and 1 issue, speed-insights 1, vercel-plugin 1; laravel — 13 PRs across ai, lsp, cashier-stripe, sanctum, pulse, scout, pennant, laravel and docs. Rob's half covers his public repositories only: 122 in the listing, 20 forks excluded, and no pull request or issue opened outside his own repositories in the window. Bookmarks read with scripts/parse_cards.py from the 2026-12-26 archive — today's archive was not yet posted — 7 cards, every card read, none of the media loaded or described beyond what the archive says. Every issue and pull request called open or merged above was re-read for its state at correction time. No figure is a partial count; vercel/ai's 102 releases is the complete window count.
