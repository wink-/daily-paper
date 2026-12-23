# The Daily Paper — December 23, 2026

**Anomaly Ships Blood 0.0.19, the First Public Pre-Alpha of Its Native-Compiling Language**

*The release landed mid-window with a public benchmarks repository, a Baku binding and a Psychoscript upgrade in the same 24 hours — built through 1,210 opened pull requests — while Rune's tracker asks what happens to Rune next.*

_Blood goes public_

Edition: https://wink-.github.io/daily-paper/2026-12-23.html · Data: https://wink-.github.io/daily-paper/data/2026-12-23.json

Window: Dec 22, 12:00:05 UTC → Dec 23, 12:00:05 UTC

Anomaly published [Blood 0.0.19](https://github.com/anomalyco/blood/releases/tag/v0.0.19) at 20:38 UTC and calls it "its first public pre-alpha release": a native-compiling, self-hosting systems language with explicit effects (needs {}, fails {}), no GC and no lifetime annotations — sold with its own warning label. The cryptography and TLS packages are unaudited, the archives come from private CI and are not reproducible, and the notes name a known ordering bug in f(p, g(mut p)).

The window's numbers say how it was built: 1,210 pull requests opened and 906 merged, 910 commits on dev — the bulk of the organization's 1,965 opened pull requests — from a handful of authors shipping with agents. The ecosystem moved in lock-step: a new [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) repository ("reproducible, zero-unsafe Blood benchmarks against Rust, C, C++, Go, Zig, and Rattle"), [Baku #486](https://github.com/anomalyco/baku/pull/486) adding a "raw zero-cap Farm C ABI and Blood 0.0.19 binding", and [Psychoscript #447](https://github.com/anomalyco/psychoscript/pull/447) upgrading to Blood 0.0.19 alongside its own [v0.21.0](https://github.com/anomalyco/psychoscript/releases/tag/v0.21.0).

For the lab, Blood is now testable in a worktree, with checksums and a warning label, and proofkit's bench layer has a public yardstick to borrow. One flag from Rune's tracker: a [now-closed issue](https://github.com/anomalyco/rune/issues/11876) asks "Now that Blood programming language is out, what will happen to Rune?" — the question rune-factory's weekly upstream check exists to answer.

## Signals for us

- Convergence [claim] OpenCode Go took Kimi K3.2 Flash at a $15 limit, and models.dev still lists moonshotai/kimi-k3.2-flash as missing. [ours] the catalog entry, not the tweet, is what our CLI reads; watch for it. [models.dev #17684](https://github.com/anomalyco/models.dev/issues/17684)
- Motion [claim] The AI SDK published @ai-sdk/harness-opencode@2.0.12 among a dozen harness packages, with custom agents and managed settings for Claude Code. [ours] agent harnesses are becoming packages; our OpenCode plugins could target the same seam. [@ai-sdk/harness-opencode@2.0.12](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.12)
- Number [claim] Anomaly opened blood-benchmarks: zero-unsafe Blood measured against Rust, C, C++, Go, Zig and Rattle. [ours] a public baseline we can re-measure against before trusting Blood in the lab. [anomalyco/blood-benchmarks](https://github.com/anomalyco/blood-benchmarks)
- Use [claim] Laravel's docs now cover CacheMessages and prompt-cache TTL ordering for its AI SDK. [ours] our work app's AI calls may be paying for cache misses the doc explains. [laravel/docs #11543](https://github.com/laravel/docs/pull/11543)
- Motion [claim] vercel-plugin re-synced its skills from vercel/workflow and vercel/ai commits, seven merges. [ours] docs-to-skills is a pipeline, not a habit; our OKF docs could feed plugins the same way. [vercel-plugin #565](https://github.com/vercel/vercel-plugin/pull/565)

## Anomaly Watch

**The Anomaly window in numbers (via the GitHub API)**

- 112 public repositories scanned · 23 pushed in the window · 1 new: blood-benchmarks
- 1571 commits on default branches · 21 releases published
- 1965 pull requests opened · 1524 pull requests merged — blood alone opened 1210 and merged 906
- 1215 issues opened, 873 of them blood's

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood · README](https://github.com/anomalyco/blood) | 910 | 1210 | 906 | 873 | 1 |
| [opencode](https://github.com/anomalyco/opencode) | 203 | 282 | 203 | 168 | 1 |
| [rune](https://github.com/anomalyco/rune) | 191 | 195 | 191 | 77 | 0 |
| [models.dev](https://github.com/anomalyco/models.dev) | 96 | 115 | 96 | 9 | 0 |
| [baku · README](https://github.com/anomalyco/baku) | 35 | 35 | 35 | 7 | 0 |
| [hex](https://github.com/anomalyco/hex) | 25 | 28 | 25 | 37 | 0 |
| [isocast · README](https://github.com/anomalyco/isocast) | 23 | 22 | 0 | 1 | 5 |
| [darkline](https://github.com/anomalyco/darkline) | 20 | 30 | 26 | 13 | 8 |
| [thorn · README](https://github.com/anomalyco/thorn) | 14 | 0 | 0 | 1 | 1 |
| [browse · README](https://github.com/anomalyco/browse) | 13 | 12 | 13 | 10 | 0 |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | 10 | 13 | 10 | 8 | 2 |
| [thorn-packages · README](https://github.com/anomalyco/thorn-packages) | 6 | 0 | 0 | 1 | 0 |
| [tear](https://github.com/anomalyco/tear) | 6 | 7 | 6 | 0 | 0 |
| [nightmail](https://github.com/anomalyco/nightmail) | 4 | 4 | 4 | 4 | 0 |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | 0 | 0 | 0 | 0 |
| [psychoscript · README](https://github.com/anomalyco/psychoscript) | 2 | 4 | 2 | 0 | 1 |
| [spaceman](https://github.com/anomalyco/spaceman) | 2 | 2 | 2 | 3 | 0 |
| [crypt](https://github.com/anomalyco/crypt) | 2 | 2 | 2 | 2 | 2 |
| [deadbolt](https://github.com/anomalyco/deadbolt) | 2 | 1 | 2 | 0 | 0 |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 2 | 0 | 0 | 0 | 0 |
| [blood-benchmarks · README](https://github.com/anomalyco/blood-benchmarks) | 1 | 2 | 0 | 1 | 0 |
| [opentui-index](https://github.com/anomalyco/opentui-index) | 1 | 0 | 0 | 0 | 0 |
| [wrath](https://github.com/anomalyco/wrath) | 1 | 1 | 1 | 0 | 0 |

### Anomaly Watch — OpenCode & Rune

- opencode-native reaches preview 8A new terminal client for OpenCode, written in Rust: it "looks and works like the opencode TUI and uses the same server, which is included in the download". New since preview 7: running Code Mode scripts appear inline under their owning session in Subagents, with a full execute code viewer on Enter; the bundled server is opencode 2.6.7.opencode · [release cli-rs-v0.1.0-preview.8](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.8)Why it matters the surface Rob runs all day is being rebuilt in Rust, and Code Mode visibility — our scripting contract — is being designed into it.
- The Rust client closes the gap fastMerged in the window: an in-TUI updater with unified upgrade delegation ([#75568](https://github.com/anomalyco/opencode/pull/75568)), a /restart slash command ([#75549](https://github.com/anomalyco/opencode/pull/75549)), an opencode-server companion with OPENCODE_TUI=ts ([#75547](https://github.com/anomalyco/opencode/pull/75547)), NODE_EXTRA_CA_CERTS loaded into the API TLS trust store ([#75550](https://github.com/anomalyco/opencode/pull/75550)), and linux-musl plus windows-arm64 release targets ([#75548](https://github.com/anomalyco/opencode/pull/75548)).opencode · 203 commits, 203 PRs mergedWhy it matters each of these is a feature the Node TUI already had; the Rust twin is weeks behind, not years.
- Rune perf sprint, and the community asks the hard question191 commits, 195 PRs opened, 191 merged — mostly performance: "make place_inner incremental on rebuilds and remove quadratic fast_clean_own cap" ([#11845](https://github.com/anomalyco/rune/pull/11845)), "register-resident VP8L multi-group tile decoding" ([#11838](https://github.com/anomalyco/rune/pull/11838)), SWAR TSV scanning ([#11839](https://github.com/anomalyco/rune/pull/11839)). And the tracker's most-consequential item: "Now that Blood programming language is out, what will happen to Rune?" — [#11876](https://github.com/anomalyco/rune/issues/11876), closed as a duplicate of [#11868](https://github.com/anomalyco/rune/issues/11868), which stays open for a maintainer's reply ("Will Rune in Rust continue to be maintained alongside Blood Rune?").rune · [issue #11868](https://github.com/anomalyco/rune/issues/11868)Why it matters rune-factory bet on Rune; the weekly upstream reminder it just shipped will carry the answer.

### Anomaly Watch — Releases & PRs

- Blood v0.0.19 — first public pre-alpha"Native-compiling systems language and self-hosting compiler." Highlights in its own words: fast incremental checks, explicit effects and "testing without mocks", no GC, bundled share/skill/ guide. Warnings: unaudited crypto, non-reproducible private-CI builds, terminate TLS in front.blood · [release v0.0.19](https://github.com/anomalyco/blood/releases/tag/v0.0.19)Why it matters the language ships with a SKILL.md — built to be driven by agents, like everything else in this organization.
- Darkline ships eight releases in a dayDesktop v1.5.2 through [v1.5.7](https://github.com/anomalyco/darkline/releases/tag/v1.5.7) plus two iOS betas, promoted through gated green builds. Notable merge: the updater "run[s] verified Windows setup directly without PowerShell" ([#696](https://github.com/anomalyco/darkline/pull/696)).darkline · 30 PRs opened, 26 mergedWhy it matters a PDF reader with train-schedule releases; the gated-promotion flow is the same shape our lab's promote gate uses.
- Isocast: five alphas, agents can run a showv0.0.12 through [v0.0.16](https://github.com/anomalyco/isocast/releases/tag/v0.0.16) in the window; the commits that changed its README are titled "Isocast 0.0.12: agents can run a show, with history and undo" ([60d13ab9](https://github.com/anomalyco/isocast/commit/60d13ab971f6d2580c1b4883563867b1f676170e)) and "Isocast 0.0.14: a smooth window, Search and searchable Settings" ([45ae1443](https://github.com/anomalyco/isocast/commit/45ae1443b0796bd8464e69d1ec40438c2048cb48)).isocast · 23 commits, 5 releasesWhy it matters an OBS alternative with CLI and MCP control — the recording half of a headless media stack.
- Also releasedcrypt v0.3.0 and [v0.3.1](https://github.com/anomalyco/crypt/releases/tag/v0.3.1) (local-first mail), thorn [v0.3.10](https://github.com/anomalyco/thorn/releases/tag/v0.3.10), psychoscript [v0.21.0](https://github.com/anomalyco/psychoscript/releases/tag/v0.21.0), and opencode-mobile [iOS v0.575.11](https://github.com/anomalyco/opencode-mobile/releases/tag/ios/v0.575.11) plus [Android v0.9.15](https://github.com/anomalyco/opencode-mobile/releases/tag/android/v0.9.15).anomalyco · 21 releases across the org

### Anomaly Watch — Tools & Libraries

- models.dev: the catalog churns, twice over one model115 PRs opened, 96 merged — mostly provider catalog syncs. DeepSeek V4 Pro was deprecated ([#17749](https://github.com/anomalyco/models.dev/pull/17749), merged 07:02 UTC) and restored ([#17750](https://github.com/anomalyco/models.dev/pull/17750), 07:13 UTC) eleven minutes apart. Open issues flag MiniMax listing retired models ([#17752](https://github.com/anomalyco/models.dev/issues/17752)) and ask for moonshotai/kimi-k3.2-flash ([#17684](https://github.com/anomalyco/models.dev/issues/17684)).models.dev · 9 issues openedWhy it matters our model pins are only as fresh as this database; the kimi-k3.2-flash entry is the gate for the test below.
- browse: iframes and lent tabsAn iframe option for input tools behind a Labs toggle ([#699](https://github.com/anomalyco/browse/pull/699)), and tabs — lent tabs included — can now have narrower allowed-sites lists ([#694](https://github.com/anomalyco/browse/pull/694)). A Windows issue opened and closed as completed within 14 minutes: calls from elevated or ssh sessions were read as dead processes ([#705](https://github.com/anomalyco/browse/issues/705)).browse · 13 commits, 13 PRs mergedWhy it matters agent browser control is converging on the same scoping ideas as computer-use; the permission model is the part worth reading.
- hex: dictation polish and a Neural Engine wishiOS Labs switch "fix words as you type" ([#4351](https://github.com/anomalyco/hex/pull/4351)); meeting microphone mute and unmute from the CLI and /control ([#4360](https://github.com/anomalyco/hex/pull/4360)). Open issue: run Parakeet v3 on the Neural Engine through Core ML ([#4384](https://github.com/anomalyco/hex/issues/4384)).hex · 28 PRs opened, 25 merged, 37 issues
- tear: recordings grow a memorySystem recordings now record messages, timers and faults ([#352](https://github.com/anomalyco/tear/pull/352)) and show them in the player ([#353](https://github.com/anomalyco/tear/pull/353)); a cross-realm DST controller fix landed too ([#354](https://github.com/anomalyco/tear/pull/354)).tear · 6 commits, 6 PRs mergedWhy it matters proofkit's /proof runs the tear model tests — this is our proof pipeline getting a replayable record.
- nightmail: prices re-read, advisories patched"Price pages: every vendor price read again, and fixes from a page-by-page audit" ([#1476](https://github.com/anomalyco/nightmail/pull/1476)); dashboard bumps domutils 4.1.2 "for two new advisories" ([#1474](https://github.com/anomalyco/nightmail/pull/1474)).nightmail · 4 PRs merged

### Anomaly Watch — Upstream for Our Lab

- blood-benchmarks: a public yardstickNew repository: "reproducible, zero-unsafe Blood benchmarks against Rust, C, C++, Go, Zig, and Rattle"; its README commit is the "Initial public benchmarks snapshot (Blood v0.0.19)". Two open PRs bump the pinned toolchain to 0.0.19 ([#1](https://github.com/anomalyco/blood-benchmarks/pull/1), [#2](https://github.com/anomalyco/blood-benchmarks/pull/2)).blood-benchmarks · created 20:25 UTCWhy it matters Rattle is in our own tag list; these are numbers we can re-run against before trusting Blood anywhere near the lab.
- baku: Blender without Python, one C ABI at a time"Agent-first headless Blender" merged 35 PRs: bake to the active colour attribute ([#491](https://github.com/anomalyco/baku/pull/491)), "restore full Cycles shader graph parity for liquids and precipitation" ([#487](https://github.com/anomalyco/baku/pull/487)), and the Farm C ABI with a Blood 0.0.19 binding ([#486](https://github.com/anomalyco/baku/pull/486)).baku · 35 commits, 35 PRs mergedWhy it matters headless 3D with CLI and MCP control is the missing piece for any render-heavy plugin the lab sketches.
- psychoscript: abort semantics for confined JSstdlib gains AbortController, AbortSignal and DOMException ([#448](https://github.com/anomalyco/psychoscript/pull/448)), and the runtime upgrades to Blood 0.0.19 ([#447](https://github.com/anomalyco/psychoscript/pull/447)).psychoscript · [v0.21.0](https://github.com/anomalyco/psychoscript/releases/tag/v0.21.0)Why it matters a confined JS runtime with abort semantics is exactly what a plugin sandbox wants; our Code Mode work should watch its shape.

### Anomaly Watch — What to Watch

thorn is quietly becoming a package manager worth watching: "support platform restrictions in registry package metadata" ([README commit](https://github.com/anomalyco/thorn/commit/492364e50fab8461c1b83e08ac2bb3f4887436f4)), THORN_CORES replaces THORN_JOBS, staged installs. Quiet but pushed, counts in the table: spaceman (2 commits), deadbolt (2), crypt (2, plus 2 releases), homebrew-tap (2), anomaly-rune-ui (2), opentui-index (1), wrath (1 merged PR). Watch darkline's iOS beta line — two builds in one day suggests a TestFlight-style pipeline coming online.

## Vercel Watch

**The Vercel window in numbers (via the GitHub API)**

- 248 public repositories scanned · 21 pushed in the window · 0 new
- 102 commits on default branches · 43 issues opened
- 164 pull requests opened · 114 pull requests merged
- 89 releases published — 35 of them one changeset wave in vercel/ai

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [next.js](https://github.com/vercel/next.js) | 31 | 49 | 28 | 8 | 3 |
| [ai](https://github.com/vercel/ai) | 25 | 57 | 29 | 22 | 35 |
| [eve](https://github.com/vercel/eve) | 18 | 17 | 18 | 5 | 4 |
| [streamdown](https://github.com/vercel/streamdown) | 8 | 12 | 8 | 3 | 5 |
| [vercel-plugin](https://github.com/vercel/vercel-plugin) | 7 | 0 | 7 | 0 | 0 |
| [turborepo](https://github.com/vercel/turborepo) | 4 | 4 | 4 | 2 | 0 |
| [vercel-py](https://github.com/vercel/vercel-py) | 3 | 2 | 3 | 0 | 32 |
| [flags](https://github.com/vercel/flags) | 2 | 7 | 12 | 0 | 8 |
| [chat](https://github.com/vercel/chat) | 1 | 3 | 1 | 1 | 0 |
| [sdk · README](https://github.com/vercel/sdk) | 1 | 1 | 1 | 0 | 1 |
| [vercel-rs](https://github.com/vercel/vercel-rs) | 1 | 0 | 1 | 0 | 0 |
| [ncc](https://github.com/vercel/ncc) | 1 | 1 | 1 | 0 | 0 |
| [workflow](https://github.com/vercel/workflow) | 0 | 3 | 0 | 1 | 0 |
| [terraform-provider-vercel](https://github.com/vercel/terraform-provider-vercel) | 0 | 1 | 0 | 0 | 0 |
| [sandbox](https://github.com/vercel/sandbox) | 0 | 2 | 0 | 0 | 0 |
| [next-evals-oss](https://github.com/vercel/next-evals-oss) | 0 | 2 | 0 | 0 | 0 |
| [board](https://github.com/vercel/board) | 0 | 1 | 0 | 0 | 0 |
| [examples](https://github.com/vercel/examples) | 0 | 1 | 0 | 0 | 0 |
| [vercel](https://github.com/vercel/vercel) | 0 | 1 | 0 | 1 | 0 |
| [swr-site](https://github.com/vercel/swr-site) | 0 | 0 | 0 | 0 | 0 |
| [nomad](https://github.com/vercel/nomad) | 0 | 0 | 1 | 0 | 1 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- Next.js canaries court TypeScript 7Three canaries ([v16.6.0-canary.30–32](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.32)); merged: "stop inserting deprecated esModuleInterop on TypeScript 7+" ([#103761](https://github.com/vercel/next.js/pull/103761)) and "Don't claim fork-server worker kills when sending the signal failed" ([#103777](https://github.com/vercel/next.js/pull/103777)).next.js · 49 PRs opened, 28 mergedWhy it matters TS 7 is arriving in the patch notes of tools we pin before it arrives in ours; the flags repo is already patching for it.
- The AI SDK ships a harness for every agent — including oursOne changeset wave at 15:43 UTC published 35 releases: [ai@7.1.18](https://github.com/vercel/ai/releases/tag/ai%407.1.18), @ai-sdk/gateway@4.0.179, @ai-sdk/code-mode@2.0.18, and a harness family — [@ai-sdk/harness-opencode@2.0.12](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.12) alongside harness-claude-code, harness-codex, harness-cursor, harness-cline, harness-github-copilot, harness-grok-build, harness-deepagents, harness-acp, harness-fx and harness-pi. Merged: createClaudeCode({ agents }) ([#26662](https://github.com/vercel/ai/pull/26662)) and createClaudeCode({ managedSettings }) ([#26667](https://github.com/vercel/ai/pull/26667)), image results in OpenAI webSearch ([#26668](https://github.com/vercel/ai/pull/26668)), and code-mode schema-depth fixes ([#26675](https://github.com/vercel/ai/pull/26675), [#26676](https://github.com/vercel/ai/pull/26676)).ai · 57 PRs opened, 29 mergedWhy it matters agent interop is becoming a package interface, and OpenCode has a first-class slot in it.
- Turborepo: Yarn catalogs and patches"Resolve catalog: in Yarn packageExtensions when pruning" ([#15580](https://github.com/vercel/turborepo/pull/15580)) and keeping Berry patch descriptors for package-extension dependencies ([#15581](https://github.com/vercel/turborepo/pull/15581)). Its description still names the ambition: "The build system for coding agents."turborepo · 4 commits, 4 PRs merged

### Vercel Watch — Releases & PRs

- flags: 8 releases, TS 7.1 mappers"Support TypeScript 7.1 content mappers for .flags files" ([#795](https://github.com/vercel/flags/pull/795)), "Batch resolver provider reads with concurrent flags" ([#793](https://github.com/vercel/flags/pull/793)), "Isolate flag errors in bulk evaluation" ([#789](https://github.com/vercel/flags/pull/789)); releases flags@5.0.0-standard.10–11 across the SDK packages.flags · 7 PRs opened, 12 merged, 8 releases
- eve: the approval loop gets legible[eve@1.25.0](https://github.com/vercel/eve/releases/tag/eve%401.25.0), [@eve/agent-browser@0.5.0](https://github.com/vercel/eve/releases/tag/%40eve%2Fagent-browser%400.5.0), [@eve/self-improvement@0.9.0](https://github.com/vercel/eve/releases/tag/%40eve%2Fself-improvement%400.9.0). Merged: "remove default max-steps cap … allow experimental.harness on defineDynamic subagents" ([#8220](https://github.com/vercel/eve/pull/8220)), "resume code-mode program when its only approval is denied" ([#8212](https://github.com/vercel/eve/pull/8212)), "say a person declined the call when an approval is denied" ([#8218](https://github.com/vercel/eve/pull/8218)), "record cross-principal question responders in steeredBy" ([#8210](https://github.com/vercel/eve/pull/8210)).eve · 18 commits, 18 PRs mergedWhy it matters eve is polishing exactly where proof-by-approval lives: a denial must be legible to the agent, and one denied approval must not hang the program.
- streamdown and sdk releases[streamdown@2.8.4](https://github.com/vercel/streamdown/releases/tag/streamdown%402.8.4) with [@streamdown/mermaid@2.0.0](https://github.com/vercel/streamdown/releases/tag/%40streamdown%2Fmermaid%402.0.0) and remend@1.5.3; the generated [sdk v1.28.81](https://github.com/vercel/sdk/releases/tag/v1.28.81) ("Generate VERCEL 1.28.81") with its README noting the TypeScript SDK changes.streamdown · sdk · 5 + 1 releases

### Vercel Watch — Tools & Libraries

- vercel-plugin: docs that resync themselvesAll seven merges are skill syncs from upstream commits: "[skills] Resync workflow from vercel/workflow@37fd50d" ([#565](https://github.com/vercel/vercel-plugin/pull/565)), "[skills] Resync ai-sdk from vercel/ai@a6c12c7" ([#559](https://github.com/vercel/vercel-plugin/pull/559)), plus firewall, schedules, ci, create-a-backend and client-side-security.vercel-plugin · 7 PRs merged, 0 openedWhy it matters a knowledge plugin that rebuilds itself from upstream commits is the shape our lab plugins could copy — OKF bundles are already commit-shaped.
- vercel-rs, chat, board, nomadvercel-rs: "survive a lost keepalive probe on silent responses" ([#72](https://github.com/vercel/vercel-rs/pull/72)). chat: "preview AI tools and check thread subscriptions" ([#1379](https://github.com/vercel/chat/pull/1379)). board — "A message board for agents. Channels, threads, and tasks for your team and its coding agents" — took one dependency PR. nomad published [Nomad 2.0.5+vercel16](https://github.com/vercel/nomad/releases/tag/v2.0.5%2Bvercel16) and merged a perf PR ([#31](https://github.com/vercel/nomad/pull/31)).vercel-rs · chat · board · nomad

### Vercel Watch — Leading edge for us

The harness family is the headline for our stack: agents addressed as packages with options, and OpenCode holding a named slot (@ai-sdk/harness-opencode) in someone else's registry. Eve's direction matters too — it removed its default max-steps cap and leans on legible approvals instead, the same trade proofkit makes with proofs. The Python side caught up: vercel-py published 32 packages including [vercel-workflow-v0.13.6](https://github.com/vercel/vercel-py/releases/tag/vercel-workflow-v0.13.6) and [vercel-sandbox-v1.5.1](https://github.com/vercel/vercel-py/releases/tag/vercel-sandbox-v1.5.1), plus first-version vercel-context-v0.1.0 and vercel-platform-v0.1.1. The SDK's own repos were quiet — workflow had 3 PRs opened and none merged; sandbox had 2 open ([#589](https://github.com/vercel/sandbox/pull/589) pins dependency versions, [#590](https://github.com/vercel/sandbox/pull/590) refreshes the Ubuntu snapshot and coding tools).

### Vercel Watch — What to Watch

next-evals-oss — "Evals for Next.js up to 15.5.6 to test AI model competency at Next.js" — opened two PRs: framework-competency evals are becoming a genre, and one the lab could mirror for our Laravel app's templates. Watch the TypeScript 7 wave assemble across next.js ([#103761](https://github.com/vercel/next.js/pull/103761)) and flags ([#795](https://github.com/vercel/flags/pull/795)); our pinned toolchains will meet it soon.

## Laravel Watch

**The Laravel window in numbers (via the GitHub API)**

- 176 public repositories scanned · 60 pushed in the window · 1 new: managed-queues-rails
- 192 commits on default branches · 47 issues opened
- 152 pull requests opened · 137 pull requests merged
- 12 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [rust-framework](https://github.com/laravel/rust-framework) | 42 | 45 | 38 | 24 | 0 |
| [go-framework](https://github.com/laravel/go-framework) | 24 | 29 | 22 | 19 | 0 |
| [cloud-starter-kits](https://github.com/laravel/cloud-starter-kits) | 14 | 1 | 0 | 0 | 0 |
| [framework](https://github.com/laravel/framework) | 13 | 15 | 19 | 0 | 2 |
| [vite-plugin-wayfinder](https://github.com/laravel/vite-plugin-wayfinder) | 12 | 5 | 6 | 0 | 3 |
| [vite-plugin](https://github.com/laravel/vite-plugin) | 9 | 4 | 7 | 0 | 1 |
| [echo](https://github.com/laravel/echo) | 8 | 7 | 6 | 0 | 1 |
| [cloud-cli](https://github.com/laravel/cloud-cli) | 7 | 4 | 4 | 0 | 1 |
| [managed-queues-rails · README](https://github.com/laravel/managed-queues-rails) | 5 | 0 | 0 | 0 | 0 |
| [baton](https://github.com/laravel/baton) | 4 | 1 | 2 | 0 | 1 |
| [docs](https://github.com/laravel/docs) | 4 | 1 | 5 | 0 | 0 |
| [sentinel · README](https://github.com/laravel/sentinel) | 4 | 2 | 2 | 0 | 0 |
| [stream](https://github.com/laravel/stream) | 4 | 2 | 2 | 0 | 1 |
| [ai](https://github.com/laravel/ai) | 3 | 5 | 3 | 1 | 0 |
| [pulse](https://github.com/laravel/pulse) | 2 | 3 | 2 | 0 | 0 |
| [passport](https://github.com/laravel/passport) | 1 | 2 | 1 | 0 | 0 |
| [pennant](https://github.com/laravel/pennant) | 1 | 3 | 1 | 0 | 0 |
| [vs-code-extension](https://github.com/laravel/vs-code-extension) | 1 | 2 | 1 | 0 | 0 |
| [laravel](https://github.com/laravel/laravel) | 1 | 2 | 1 | 0 | 0 |
| [mcp](https://github.com/laravel/mcp) | 1 | 1 | 1 | 1 | 0 |
| [cashier-stripe](https://github.com/laravel/cashier-stripe) | 1 | 1 | 1 | 0 | 0 |
| [maestro](https://github.com/laravel/maestro) | 1 | 1 | 1 | 0 | 0 |
| [workos](https://github.com/laravel/workos) | 1 | 1 | 1 | 0 | 0 |
| [reverb](https://github.com/laravel/reverb) | 1 | 1 | 1 | 0 | 0 |
| [roster](https://github.com/laravel/roster) | 1 | 1 | 1 | 0 | 0 |
| [forge-cli](https://github.com/laravel/forge-cli) | 1 | 1 | 1 | 0 | 0 |
| [valet](https://github.com/laravel/valet) | 1 | 1 | 1 | 0 | 0 |
| [scout](https://github.com/laravel/scout) | 1 | 1 | 1 | 0 | 0 |
| [.github](https://github.com/laravel/.github) | 1 | 1 | 1 | 0 | 0 |
| [prompts](https://github.com/laravel/prompts) | 1 | 1 | 1 | 0 | 0 |
| [chisel](https://github.com/laravel/chisel) | 1 | 1 | 1 | 0 | 0 |
| [telescope](https://github.com/laravel/telescope) | 1 | 0 | 1 | 0 | 0 |
| [rust](https://github.com/laravel/rust) | 1 | 1 | 0 | 2 | 1 |
| [go](https://github.com/laravel/go) | 1 | 0 | 0 | 0 | 1 |
| [svelte-starter-kit](https://github.com/laravel/svelte-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [vue-starter-kit](https://github.com/laravel/vue-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [livewire-starter-kit](https://github.com/laravel/livewire-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [react-starter-kit](https://github.com/laravel/react-starter-kit) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-rust](https://github.com/laravel/cloud-starter-laravel-rust) | 1 | 1 | 0 | 0 | 0 |
| [cloud-starter-laravel-go](https://github.com/laravel/cloud-starter-laravel-go) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-svelte](https://github.com/laravel/cloud-starter-laravel-svelte) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-vue](https://github.com/laravel/cloud-starter-laravel-vue) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-react](https://github.com/laravel/cloud-starter-laravel-react) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-livewire](https://github.com/laravel/cloud-starter-laravel-livewire) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-rails](https://github.com/laravel/cloud-starter-rails) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nextjs](https://github.com/laravel/cloud-starter-nextjs) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nuxt](https://github.com/laravel/cloud-starter-nuxt) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel](https://github.com/laravel/cloud-starter-laravel) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-astro](https://github.com/laravel/cloud-starter-astro) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-express](https://github.com/laravel/cloud-starter-express) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-fastapi](https://github.com/laravel/cloud-starter-fastapi) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-django](https://github.com/laravel/cloud-starter-django) | 1 | 0 | 0 | 0 | 0 |
| [nova-devtool](https://github.com/laravel/nova-devtool) | 0 | 2 | 2 | 0 | 0 |
| [later](https://github.com/laravel/later) | 0 | 1 | 0 | 0 | 0 |
| [nightwatch](https://github.com/laravel/nightwatch) | 0 | 1 | 0 | 0 | 0 |
| [laravel-framework-benchmarking-2026](https://github.com/laravel/laravel-framework-benchmarking-2026) | 0 | 1 | 0 | 0 | 0 |
| [wayfinder](https://github.com/laravel/wayfinder) | 0 | 0 | 0 | 0 | 0 |
| [ranger](https://github.com/laravel/ranger) | 0 | 0 | 0 | 0 | 0 |
| [surveyor](https://github.com/laravel/surveyor) | 0 | 0 | 0 | 0 | 0 |
| [laravel-rust-flux-react](https://github.com/laravel/laravel-rust-flux-react) | 0 | 0 | 0 | 0 | 0 |

### Laravel Watch — Framework & Core Packages

- framework: an escape wave in two branchesv13.49.0 and v12.78.0 published within five minutes of each other. The pair to read: "[13.x] Escape @class, @style and @method attribute values" ([#63093](https://github.com/laravel/framework/pull/63093), backported as [#63092](https://github.com/laravel/framework/pull/63092)) and "Escape action text in notification mail subcopy" ([#63091](https://github.com/laravel/framework/pull/63091), backport [#63090](https://github.com/laravel/framework/pull/63090)). The docs now warn that @lang and @choice do not escape output ([#11551](https://github.com/laravel/docs/pull/11551), [#11552](https://github.com/laravel/docs/pull/11552)). The release also carries a file-validation bypass fix with non-empty input collisions ([#63011](https://github.com/laravel/framework/pull/63011), merged Dec 18).framework · [v13.49.0](https://github.com/laravel/framework/releases/tag/v13.49.0) · [v12.78.0](https://github.com/laravel/framework/releases/tag/v12.78.0)Why it matters our work app renders Blade components with @class and @style on user-controlled values every day; this is an audit list, not news.
- framework: a measurable perf wave in v13.49.0The release carries a wave of allocation and lookup cuts, each merged Dec 18 and shipped here: "Cache constructor reflection in Container" ([#62997](https://github.com/laravel/framework/pull/62997)), "Reduce per-iteration overhead in Blade loops" ([#63018](https://github.com/laravel/framework/pull/63018)), "Reduce overhead when resolving route dependencies" ([#63022](https://github.com/laravel/framework/pull/63022)), plus a dozen more across routing, validation and collections.framework · 13 commits, 19 PRs merged in the windowWhy it matters these land without API changes — a free speedup to re-bench our app against at the next upgrade.
- ai and mcp: small, pointedThe AI SDK repo now tests against PHP 8.6 ([#1314](https://github.com/laravel/ai/pull/1314)) and fixed Laravel 12 console commands with Rector ([#1317](https://github.com/laravel/ai/pull/1317)). mcp: "Fix 500 on authorization server metadata with an encoded trailing slash" ([#451](https://github.com/laravel/mcp/pull/451)).ai · mcp · 3 + 1 commits

### Laravel Watch — Releases & PRs

- cloud-cli v0.8.19 and baton v0.1.7cloud-cli: Baton bump ([#131](https://github.com/laravel/cloud-cli/pull/131)), "Fix live views repeating when text has a line break" ([#130](https://github.com/laravel/cloud-cli/pull/130)), "Sync spec: Resend delivery method gains smtp" ([#129](https://github.com/laravel/cloud-cli/pull/129)). baton — the shared terminal-UI layer — fixes the same redraw bug: "Count line breaks inside a line when redrawing" ([#31](https://github.com/laravel/baton/pull/31)).cloud-cli · baton · [v0.8.19](https://github.com/laravel/cloud-cli/releases/tag/v0.8.19) · [v0.1.7](https://github.com/laravel/baton/releases/tag/v0.1.7)
- Frontend plumbing: wayfinder, vite, echo, streamvite-plugin-wayfinder shipped three releases, [v0.1.13–15](https://github.com/laravel/vite-plugin-wayfinder/releases/tag/v0.1.15): "Stop the rebuild loop in vite build --watch" ([#48](https://github.com/laravel/vite-plugin-wayfinder/pull/48)) and "Show Artisan errors and lift the output limit" ([#47](https://github.com/laravel/vite-plugin-wayfinder/pull/47)). vite-plugin [v3.2.2](https://github.com/laravel/vite-plugin/releases/tag/v3.2.2); echo [v2.6.4](https://github.com/laravel/echo/releases/tag/v2.6.4) after a Dependabot wave; stream [v0.3.20](https://github.com/laravel/stream/releases/tag/v0.3.20) ("Fix flaky stream tests and audit failures in CI", [#76](https://github.com/laravel/stream/pull/76)).vite-plugin-wayfinder · vite-plugin · echo · stream

### Laravel Watch — Tools & Libraries

- The framework is being rebuilt twice, in the openrust-framework (42 commits, 38 PRs merged): "Create and read native inet columns on PostgreSQL" ([#1421](https://github.com/laravel/rust-framework/pull/1421)), "Read and create column types Laravel doesn't know" ([#1420](https://github.com/laravel/rust-framework/pull/1420)), "Let an app choose which forwarded headers it trusts" ([#1424](https://github.com/laravel/rust-framework/pull/1424)). go-framework (24 commits): "Report the client's thread and run IDs in AG-UI streams" ([#812](https://github.com/laravel/go-framework/pull/812)), "Redact API keys that AI providers quote in their errors" ([#811](https://github.com/laravel/go-framework/pull/811)). Both cut releases: [rust v0.5.0](https://github.com/laravel/rust/releases/tag/v0.5.0), [go v0.5.0](https://github.com/laravel/go/releases/tag/v0.5.0).rust-framework · go-framework · rust · goWhy it matters this is no longer an experiment on a branch: two parallel framework implementations are taking PRs at PHP's own pace.
- Agent Stack and the starter fleet[later](https://github.com/laravel/later) — "a demo of Laravel's Agent Stack" — pushed with one open PR; roster ("Detect packages & approaches in use within a Laravel project") merged a PR; maestro, the "Laravel Starter Kit Orchestrator", merged one. The fourteen cloud-starter-* repos each took one commit in the same 08:17–08:19 UTC push, with cloud-starter-kits taking 14; the new [managed-queues-rails](https://github.com/laravel/managed-queues-rails) prepared managed_queues 0.0.1, then 0.0.2, for RubyGems.later · roster · maestro · cloud-starter-*

### Laravel Watch — For our Laravel app

Three things move our app, in order. First, the escape fixes: before the next framework bump, grep our Blade components for @class, @style and @method on user-controlled values, and check notification mail subcopy — then take [v13.49.0](https://github.com/laravel/framework/releases/tag/v13.49.0) for the file-validation fix ([#63011](https://github.com/laravel/framework/pull/63011)) too. Second, the perf wave v13.49.0 carries ([#62997](https://github.com/laravel/framework/pull/62997), [#63018](https://github.com/laravel/framework/pull/63018), [#63022](https://github.com/laravel/framework/pull/63022)) lands without API changes; one endpoint bench before and after the upgrade would measure it. Third, the AI SDK cache docs ([#11543](https://github.com/laravel/docs/pull/11543): CacheMessages and prompt-cache TTL order) are a checklist for our app's AI calls, which may be paying for cache misses in the wrong order. The mcp fix ([#451](https://github.com/laravel/mcp/pull/451)) only matters if we ever expose MCP over paths with encoded trailing slashes — noted, parked.

### Laravel Watch — What to Watch

Watch the two framework ports before betting anything long-lived on PHP-only being forever: rust-framework and go-framework are taking real PRs and cutting real releases. And watch the starter fleet move as one — fourteen coordinated commits in a minute is the signature of Laravel Cloud's surface changing underneath the starter kits.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (via the GitHub API)**

- 114 public repositories in the listing · 20 forks, left out of every count; no fork pushed in the window
- 7 public repositories active in the window · 1 new: shop-catalog
- 66 commits on default branches — 27 named Rob Winkky or wink-, 39 named for the lab's agents and project identities (Oracle Lab, Oracle Newsroom, github-actions[bot], CAD Workshop)
- 11 pull requests opened · 11 pull requests merged · 0 issues opened · 0 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [cad-workshop · README](https://github.com/wink-/cad-workshop) | 33 | 3 | 3 | 0 | 0 |
| [rune-factory · README](https://github.com/wink-/rune-factory) | 11 | 4 | 4 | 0 | 0 |
| [opencode-proofkit · README](https://github.com/wink-/opencode-proofkit) | 9 | 1 | 1 | 0 | 0 |
| [daily-paper](https://github.com/wink-/daily-paper) | 8 | 3 | 3 | 0 | 0 |
| [shop-catalog · README](https://github.com/wink-/shop-catalog) | 2 | 0 | 0 | 0 | 0 |
| [engine-pattern](https://github.com/wink-/engine-pattern) | 2 | 0 | 0 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- shop-catalog: new and public"Standalone offline shop catalog and whole-pack price comparison" — created 16:13 UTC, two commits by Rob Winkky: "Initial Shop Catalog implementation" and "Match material requirements and audit catalog specifications before comparing offers".shop-catalog · [repo](https://github.com/wink-/shop-catalog)Why it matters offline-first and specification-driven — the homestead's price brain, built in the open.
- cad-workshop: multi-retailer listings and a hardened onboarding33 commits (16 Rob Winkky, 17 CAD Workshop). Three PRs merged: multiple retailer listings with dated availability per catalog item ([#10](https://github.com/wink-/cad-workshop/pull/10)), "consent guard, resumable installs, disk preflight, wiring detection" ([#12](https://github.com/wink-/cad-workshop/pull/12)), and a stale packet view test plus install-route docs ([#11](https://github.com/wink-/cad-workshop/pull/11)).cad-workshop · 33 commits, 3 PRs merged
- rune-factory: the upstream reminder shipsPR [#7](https://github.com/wink-/rune-factory/pull/7) — "a weekly reminder of how far upstream Rune has moved" — merged, along with retiring the app-webgl and suite-webgl builds ([#8](https://github.com/wink-/rune-factory/pull/8)), a TOML pin-check fix ([#6](https://github.com/wink-/rune-factory/pull/6)), and the lean-feature measurement doc ([#9](https://github.com/wink-/rune-factory/pull/9)). Seven of its eleven commits are Oracle Lab's.rune-factory · 11 commits, 4 PRs mergedWhy it matters with 191 Rune commits and a "what happens to Rune" issue upstream today, this reminder earns its keep this week.
- opencode-proofkit: review findings, each with a testPR [#37](https://github.com/wink-/opencode-proofkit/pull/37) "fix: the open review findings, each with a test" merged; six README commits document the proof contract as it changes. Eight of nine commits are Oracle Lab's.opencode-proofkit · 9 commits, 1 PR merged

### Rob's GitHub — Shipped & merged

Eleven pull requests opened, eleven merged, all inside the window: cad-workshop 3, rune-factory 4, opencode-proofkit 1, daily-paper 3. The daily-paper trio ([#14](https://github.com/wink-/daily-paper/pull/14) "four corrections to the 2026-12-22 edition", [#15](https://github.com/wink-/daily-paper/pull/15) on reading yesterday again and timing merges against the window, [#16](https://github.com/wink-/daily-paper/pull/16) on Try Next naming its source) wrote today's rules yesterday. Twitter-bookmarks took its one commit — the archive this edition's ledger reads. Commits named Rob Winkky or wink-: 27; commits named for the lab's agents and project identities: 39.

### Rob's GitHub — Open threads & next

No issue was opened in any of Rob's public repositories in the window, and every pull request opened in it merged. The open questions live upstream: what happens to Rune ([anomalyco/rune #11868](https://github.com/anomalyco/rune/issues/11868), open since 06:52 UTC, awaiting a maintainer), and whether kimi-k3.2-flash reaches [models.dev](https://github.com/anomalyco/models.dev/issues/17684) — both tracked in the sections above.

## From the Bookmarks

### Themes

1. Anomaly surfaces in the feed. Hours before its repos ship Blood 0.0.19, Rob's bookmarks carry a model note from blood contributor dax and a tour of the lab itself. ([3](https://wink-.github.io/daily-paper/2026-12-23.html#bm-03), [4](https://wink-.github.io/daily-paper/2026-12-23.html#bm-04))
2. Everything is pitched, nothing is shown. A trading plan gated behind "comment OPTIONS"; a lab tour that saves its "surprise" for the end of an unwatched video. ([1](https://wink-.github.io/daily-paper/2026-12-23.html#bm-01), [4](https://wink-.github.io/daily-paper/2026-12-23.html#bm-04))
3. The ads hold the floor. A self-closing jug and a leverage course: the archive's non-agent cards are still selling. ([1](https://wink-.github.io/daily-paper/2026-12-23.html#bm-01), [2](https://wink-.github.io/daily-paper/2026-12-23.html#bm-02))

### Every card

Verdicts: 1 Test · 0 Watch · 0 Adopt · 3 Park

Tags: opencode models trading

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #03 | [@thdxr](https://x.com/thdxr/status/2135401608481587523) | Kimi K3.2 Flash is now available in OpenCode Go; dax: limit is $15. | release opencode models | — | Test | [claim] Kimi K3.2 Flash in OpenCode Go, $15 cap. [ours] re-measure in models.dev today. |
| #04 | [@ryanvogel](https://x.com/ryanvogel/status/2135377512997822832) | A look inside Anomaly's AI lab; a surprise teases; substance in the video. | showcase | 🖼1 ▶ | Park | — unwatched video; the substance stays in it. |
| #01 | [@MarketMovesMatt](https://x.com/MarketMovesMatt/status/2135397455193625018) | A 19-step options plan from $10K to $100K; guide behind a comment. | off-topic trading | — | Park | — leverage-thread bait; no honest line to our stack. |
| #02 | [@tuffjug](https://x.com/tuffjug/status/2125708116255989816) | A self-closing fuel jug: no spill, no mess. | hardware | — | Park | — |

### Threads to Watch

Card 3's $15 limit is the author's number until OpenCode publishes it; the test below re-measures the part we can — the models.dev catalog — and its [open missing-model issue](https://github.com/anomalyco/models.dev/issues/17684) is the trigger to re-check. Card 4's video stays unwatched here; if its "surprise" matters, it will surface in Anomaly's repositories first, the way Blood did.

## Lab angles: try next

1. Check Kimi K3.2 Flash in OpenCode's own catalog (models.dev) Hypothesis The bookmark quotes OpenCode Go shipping Kimi K3.2 Flash at a $15 limit, while anomalyco/models.dev issue #17684 still asks for moonshotai/kimi-k3.2-flash. Our OpenCode CLI reads models.dev, not tweets — so we expect the catalog entry to land within days of the quote. Passes when models.dev lists kimi-k3.2-flash under moonshotai and one OpenCode session pinned to it completes a fixed proof prompt. Fails when the entry is still missing at the re-check, or the pinned session errors before the prompt answers. From [card 3](https://wink-.github.io/daily-paper/2026-12-23.html#bm-03) S · about 45 minutes Test

## Editor's Note

The day's one real story is pace with labels. Anomaly shipped an unaudited language pre-alpha and, in the same breath, a public benchmark to measure it with; Vercel turned agent harnesses into packages and gave OpenCode a named slot in the shelf; Laravel escaped its attribute syntax in two branches while rebuilding the framework twice over. Everything we run from these three got more measurable overnight — tomorrow's job is to measure it.

Method: gathered with read-only gh api GET requests inside the window Dec 22, 12:00:05 UTC → Dec 23, 12:00:05 UTC, from the organizations' pushed listings (Anomaly 112, Vercel 248, Laravel 176 public repositories) and Rob's public listing (114, 20 forks). Every figure is a per-repository API count summed once more before writing; states were re-asked per item, and every link was resolved against the GitHub API before this page was built. The bookmarks half comes from scripts/parse_cards.py on the 2026-12-22 archive (4 cards); no media was loaded. The page was checked with scripts/check_edition.py --check --skip-feed.
