# The Daily Paper — December 21, 2026

**Anomaly Begins Building on Blood**

*Crypt published the pinned Blood 0.0.4 toolchain it builds with in CI and shipped four releases in twelve hours, while thermite 0.0.5 updated the library that embeds its plan-and-apply infrastructure code in a Blood workspace.*

_Upstream for the lab_

Edition: https://wink-.github.io/daily-paper/2026-12-21.html · Data: https://wink-.github.io/daily-paper/data/2026-12-21.json

Window: Dec 20, 12:00:03 UTC → Dec 21, 12:00:03 UTC

One Anomaly repository newly pinned the Blood ecosystem this window, and another kept building on it. [Crypt's release](https://github.com/anomalyco/crypt/releases/tag/toolchain-3e3a92ed-6ad85ad3a) pins "Blood 0.0.4" — bin/blood, a standard store, packages, and a SHA-256 manifest — as the exact toolchain that built Crypt 0.2.0 in CI, and crypt followed it with [v0.2.3](https://github.com/anomalyco/crypt/releases/tag/v0.2.3) at 03:04 UTC after v0.2.0 through v0.2.2 the day before. A project that publishes its build toolchain is a project that expects others to rebuild it.

[Thermite](https://github.com/anomalyco/thermite), "infrastructure as code for agents," has carried a blood/ library since its first commit on 13 December — a plan, a stage, an apply, and a journal, the vocabulary of a deploy tool, wired into a Blood workspace through provide blocks — and [v0.0.5](https://github.com/anomalyco/thermite/releases/tag/v0.0.5) changed 22 files under it. Describe infrastructure in JavaScript; thermite shows what will change before it touches anything.

For the lab this is the day's headline fact: the Blood ecosystem now has an upstream consumer that pins it, tests against it, and builds products on it. Our own Blood-adjacent work gains a reference implementation to read, and thermite's stage-plan-apply loop is a shape worth comparing against the lab's deploy manifests before anyone writes a line.

## Signals for us

- Convergence [claim] three unrelated builders shipped native UI kits for agent clients in one day: BetterUI's 75+ Rune components, Tern 1.0's no-Chromium toolkit, and card-based agent inboxes. [ours] our plugin UIs should assume components, not walls of text. [card 9](https://x.com/Anak1n_I/status/2134749227913826448)
- Use [claim] Vercel's AI SDK wave published @ai-sdk/harness-opencode 2.0.9, a maintained OpenCode harness. [ours] an official bridge from our agent to AI SDK 7 exists; track what it exposes. [the release](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.9)
- Motion [claim] crypt published a pinned Blood 0.0.4 toolchain and thermite 0.0.5 embeds infrastructure code in Blood. [ours] production use of the Blood ecosystem upstream; keep lab pins moving with it. [the toolchain release](https://github.com/anomalyco/crypt/releases/tag/toolchain-3e3a92ed-6ad85ad3a)
- Price [claim] Antigravity opened remote agents to free tiers the same day Grok advertised cloud Macs inside a $30 plan. [ours] remote agent compute is pricing toward zero; burst capacity for lab agents once APIs open. [card 11](https://x.com/_mohansolo/status/2134686491343569189)
- Number [claim] one Rune pin bump into OpenCode claims 16.6% faster first frame and 27.7 MiB less heap. [ours] a number we can re-measure when the lab next builds opencode from source. [the pin bump](https://github.com/anomalyco/opencode/pull/74158)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 110 public repos scanned · 18 pushed in the window · 0 new
- 834 commits on default branches
- 979 pull requests opened · 832 merged
- 410 issues opened · 14 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [rune](https://github.com/anomalyco/rune) | 392 | 415 | 392 | 84 | 0 |
| [opencode](https://github.com/anomalyco/opencode) | 258 | 356 | 258 | 199 | 0 |
| [models.dev](https://github.com/anomalyco/models.dev) | 59 | 76 | 59 | 44 | 0 |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | 28 | 15 | 28 | 11 | 4 |
| [baku](https://github.com/anomalyco/baku) | 26 | 28 | 26 | 1 | 0 |
| [darkline](https://github.com/anomalyco/darkline) | 21 | 30 | 24 | 22 | 4 |
| [wrath](https://github.com/anomalyco/wrath) | 16 | 17 | 16 | 0 | 0 |
| [hex](https://github.com/anomalyco/hex) | 14 | 15 | 14 | 15 | 0 |
| [crypt](https://github.com/anomalyco/crypt) | 4 | 7 | 4 | 14 | 5 |
| [psychoscript](https://github.com/anomalyco/psychoscript) | 4 | 9 | 4 | 0 | 0 |
| [browse](https://github.com/anomalyco/browse) | 3 | 4 | 3 | 4 | 0 |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | 0 | 0 | 0 | 0 |
| [tear](https://github.com/anomalyco/tear) | 2 | 3 | 2 | 1 | 0 |
| [thermite](https://github.com/anomalyco/thermite) | 2 | 0 | 0 | 0 | 1 |
| [nightmail](https://github.com/anomalyco/nightmail) | 1 | 1 | 1 | 5 | 0 |
| [opentui-index](https://github.com/anomalyco/opentui-index) | 1 | 0 | 0 | 0 | 0 |
| [spaceman](https://github.com/anomalyco/spaceman) | 1 | 1 | 1 | 10 | 0 |
| [deadbolt](https://github.com/anomalyco/deadbolt) | 0 | 2 | 0 | 0 | 0 |

### Anomaly Watch — OpenCode & Rune

- An Orchestrator Agent Moves Into OpenCode ItselfThree open PRs add a built-in Orchestrator: the agent in core, /orchestrator onboarding in the TUI, and settings and onboarding in the desktop app — orchestration becoming a shipped surface, not a plugin.opencode · [#74075](https://github.com/anomalyco/opencode/pull/74075), [#74076](https://github.com/anomalyco/opencode/pull/74076), [#74077](https://github.com/anomalyco/opencode/pull/74077)Why it matters the lab runs multi-step work through opencode today; a built-in orchestrator changes what our own glue needs to do.
- Remote GUI Plugins Get a Gate, One Day After 2.6.6Following yesterday's GUI-plugin release: an opt-in flag for remote GUI plugins with the trust popup removed ([#74017](https://github.com/anomalyco/opencode/pull/74017)), file delivery moved to experimental routes ([#74201](https://github.com/anomalyco/opencode/pull/74201)), and a fix for plugin ui.fileTree loading and session scoping ([#74000](https://github.com/anomalyco/opencode/pull/74000), merged).opencode · PRs #74017, #74201 open; #74000 mergedWhy it matters proofkit is exactly the kind of plugin this gate is for; the opt-in default decides whether our UI reaches other users.
- Rune Prints Numbers Into OpenCode All NightRune merged 392 PRs in the window; opencode bumped its Rune pin repeatedly with measurements attached: 16.6% faster first frame and 27.7 MiB less heap ([#74158](https://github.com/anomalyco/opencode/pull/74158)), 13.7% and 27.6 MiB ([#74123](https://github.com/anomalyco/opencode/pull/74123)), first frame down to 68.6 ms ([#74186](https://github.com/anomalyco/opencode/pull/74186)). Rune itself pipelined X11 startup ([#11101](https://github.com/anomalyco/rune/pull/11101)) and reused the fontconfig catalog ([#11102](https://github.com/anomalyco/rune/pull/11102)).opencode, rune · mergedWhy it matters every claim above is a lab re-measurement opportunity, and Rune is the toolkit under any UI work we do.
- Code Mode Changes Shape Under UsA proposal raises the Code Mode shell output cap to 4 MiB ([#74292](https://github.com/anomalyco/opencode/pull/74292), open), while the standalone webfetch tool was removed outright ([#74271](https://github.com/anomalyco/opencode/pull/74271), merged) — the tool surface the lab scripts against is being actively redrawn.opencode · #74292 open, #74271 mergedWhy it matters our automation reads webfetch and Code Mode output caps; both moved in one day.

### Anomaly Watch — Releases & PRs

- Crypt: Four Releases and a Pinned Toolchainv0.2.0 through [v0.2.3](https://github.com/anomalyco/crypt/releases/tag/v0.2.3) in twelve hours — drawer overlap, resize, Keychain unlock, sync and security fixes — plus the [Blood 0.0.4 build toolchain](https://github.com/anomalyco/crypt/releases/tag/toolchain-3e3a92ed-6ad85ad3a) published with hashes.crypt · 5 releases, 7 PRs opened, 4 merged, 14 issues
- Darkline Learns to Sign PDFs[1.4.0](https://github.com/anomalyco/darkline/releases/tag/v1.4.0) adds PAdES B-B/B-T/B-LT/B-LTA signing with PKCS#12, PEM, DER, macOS Keychain, Windows Personal and PKCS#11 certificates, verifying in a local browser worker with zero uploads; [1.3.1](https://github.com/anomalyco/darkline/releases/tag/v1.3.1) and [1.3.0](https://github.com/anomalyco/darkline/releases/tag/v1.3.0) landed the same evening, with an [iOS beta](https://github.com/anomalyco/darkline/releases/tag/ios-beta-b65bf3445481).darkline · 4 releases, 30 PRs opened, 24 merged
- OpenCode Mobile Ships Four Builds, Thermite OneiOS [v0.575.1](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.575.1) and [v0.573.2](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.573.2), Android [v0.9.13](https://github.com/anomalyco/opencode-mobile/releases/tag/android%2Fv0.9.13) and [v0.9.12](https://github.com/anomalyco/opencode-mobile/releases/tag/android%2Fv0.9.12). [Thermite v0.0.5](https://github.com/anomalyco/thermite/releases/tag/v0.0.5), its fourth release and its first in the window, changed 22 files under its Blood library. OpenCode itself published none today after yesterday's 2.6.6.opencode-mobile, thermite · 5 releases between them

### Anomaly Watch — Tools & Libraries

- Baku Rebuilds Blender From the Inside26 merged PRs: the native SDNA scene engine and Rust library linker ([#434](https://github.com/anomalyco/baku/pull/434)), native asset, texture and image commands ([#438](https://github.com/anomalyco/baku/pull/438)), a standalone baku-lib SDK ([#426](https://github.com/anomalyco/baku/pull/426)), a Cycles worker built without Blender ([#432](https://github.com/anomalyco/baku/pull/432)), and a farm guard verified in Tear ([#430](https://github.com/anomalyco/baku/pull/430)).baku · 28 PRs opened, 26 mergedWhy it matters the lab's CAD and 3D plans run through Baku; the SDK split and the Blender-free worker change how we would call it.
- models.dev Gets a Data-Quality Crowd59 commits, 76 PRs and 44 issues: readers audit prices and catalogs — five providers missing the required opencodeai field ([#17446](https://github.com/anomalyco/models.dev/issues/17446), open), cache-read prices exceeding input prices ([#17449](https://github.com/anomalyco/models.dev/issues/17449), open).models.dev · 44 issues openedWhy it matters opencode reads this catalog; its data quality is our model list's quality.
- The Long Tail Moved Toopsychoscript (the confined JS runtime) 4 commits; browse (the browser MCP) 3; hex (voice dictation) 14 commits and 15 fresh issues; wrath 16; tear 2; opentui-index 1; spaceman 1 commit and 10 issues; deadbolt two PRs opened ([#502](https://github.com/anomalyco/deadbolt/pull/502), [#503](https://github.com/anomalyco/deadbolt/pull/503)) with no default-branch commits.8 repositories · counts in the table above

### Anomaly Watch — Upstream for Our Lab

- What Thermite's Blood Library SaysThe embedding reference shows a host granting thermite filesystem, clock, network and process services through provide blocks, then driving stack.stage(name), plan(), apply(plan) and abort() as library calls. Our inference: the lab's deploy manifest ideas have an executable upstream shape now; worth reading before we build our own.thermite · [v0.0.5](https://github.com/anomalyco/thermite/releases/tag/v0.0.5)
- Plugin Machinery the Lab Depends On MovedPlugin-host startup got faster ([#74431](https://github.com/anomalyco/opencode/pull/74431), merged), but a reported leak remains open: plugin reloads leak Node resolve hooks and a failing watch can break a good load ([#74420](https://github.com/anomalyco/opencode/issues/74420), open). opencode also proposed enriching LiteLLM models from models.dev ([#74424](https://github.com/anomalyco/opencode/pull/74424), open) and bumping opentui to 0.9.19 ([#74297](https://github.com/anomalyco/opencode/pull/74297), open).opencode · 2 merged, 2 openWhy it matters proofkit loads and reloads through this exact path.

### Anomaly Watch — What to Watch

- The [license proposal](https://github.com/anomalyco/opencode/pull/74174) (open) would move opencode to MITNC-1.0, "MIT + No Claude". If it lands, redistribution terms for everything that embeds opencode change.
- Nightmail's Rust client merged its first window PR, a sign-in failure path ([#1458](https://github.com/anomalyco/nightmail/pull/1458)); deadbolt drew two PRs with no commits yet; hex's 15 new issues say dictation found users in a day.
- Re-check tomorrow: whether the Orchestrator trio and the GUI-plugin gate merge, and whether Rune's pin numbers keep falling — the 68.6 ms first frame is now a published target.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 248 public repos scanned · 11 pushed in the window · 0 new
- 39 commits on default branches
- 98 pull requests opened · 39 merged
- 14 issues opened · 102 releases published, 100 of them the AI SDK monorepo wave

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [ai](https://github.com/vercel/ai) | 32 | 46 | 33 | 3 | 100 |
| [next.js](https://github.com/vercel/next.js) | 3 | 14 | 2 | 1 | 1 |
| [workflow](https://github.com/vercel/workflow) | 2 | 3 | 2 | 0 | 1 |
| [eve](https://github.com/vercel/eve) | 1 | 22 | 1 | 5 | 0 |
| [chat](https://github.com/vercel/chat) | 1 | 1 | 1 | 4 | 0 |
| [board](https://github.com/vercel/board) | 0 | 3 | 0 | 1 | 0 |
| [vercel-plugin](https://github.com/vercel/vercel-plugin) | 0 | 7 | 0 | 0 | 0 |
| [sdk](https://github.com/vercel/sdk) | 0 | 1 | 0 | 0 | 0 |
| [sandbox](https://github.com/vercel/sandbox) | 0 | 1 | 0 | 0 | 0 |
| [vercel-py](https://github.com/vercel/vercel-py) | 0 | 0 | 0 | 0 | 0 |
| [vercel-rs](https://github.com/vercel/vercel-rs) | 0 | 0 | 0 | 0 | 0 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- The AI SDK Published 100 Packages in One WaveBetween 23:36 and 23:42 UTC the monorepo released [ai@7.1.16](https://github.com/vercel/ai/releases/tag/ai%407.1.16) on the 7 line and [ai@5.0.302](https://github.com/vercel/ai/releases/tag/ai%405.0.302) on the 5 line, plus ~98 package releases — gateway, sandbox, workflow, code-mode, and a full harness-* family ([harness-opencode@2.0.9](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.9)). Version Packages PRs [#26465](https://github.com/vercel/ai/pull/26465) and [#26489](https://github.com/vercel/ai/pull/26489) merged; [#26543](https://github.com/vercel/ai/pull/26543) is already open for the next wave.ai · 100 releases, 33 PRs merged
- Next.js Ships Compact Manifests; Turborepo Stays QuietCanary [v16.6.0-canary.28](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.28) carries compact production manifests ([#103667](https://github.com/vercel/next.js/pull/103667), merged) and a fix for per-request memory over-retention in ReplayableNodeStream ([#103642](https://github.com/vercel/next.js/pull/103642), merged). Open: Turbopack CSS Modules as mergeable ES modules ([#103662](https://github.com/vercel/next.js/pull/103662)) and replacing chunks that failed early ([#103669](https://github.com/vercel/next.js/pull/103669)). Turborepo did not push in the window.next.js · 14 PRs opened, 2 merged, 1 release
- Workflow Hardens Replay Across SDK Versions[workflow@5.13.2](https://github.com/vercel/workflow/releases/tag/workflow%405.13.2) shipped after a fix that serializes hook wakes from older SDKs before replay ([#6234](https://github.com/vercel/workflow/pull/6234), merged) — durability across version skew, exactly the property a long-running agent needs.workflow · 1 release, 2 merged

### Vercel Watch — Releases & PRs

- The wave's totals: 100 releases in [vercel/ai](https://github.com/vercel/ai) alone — every package on both maintained lines — against 39 merged PRs across all of Vercel's pushed repos.
- Generated SDK churn: [VERCEL 1.28.80](https://github.com/vercel/sdk/pull/477) (open) on the REST SDK; the sandbox image refresh (Ubuntu snapshot, Claude Code, fx, Vercel CLI) is PR [#586](https://github.com/vercel/sandbox/pull/586) (open).
- AI SDK fixes that landed: MCP tool calls are no longer re-sent when they may already have run ([#26533](https://github.com/vercel/ai/pull/26533)), harness declares out-of-band World writes ([#26511](https://github.com/vercel/ai/pull/26511)) and reconnects interrupted World streams ([#26512](https://github.com/vercel/ai/pull/26512)).

### Vercel Watch — Tools & Libraries

- Eve: 22 PRs in a Day Toward an Agent PlatformOpen PRs add dynamic webSearch with an Exa provider and a URL policy ([#8122](https://github.com/vercel/eve/pull/8122)), requester-only responders on ask ([#8130](https://github.com/vercel/eve/pull/8130)), workflow-returning defineDynamic() ([#8129](https://github.com/vercel/eve/pull/8129)), an actor differential-testing fuzzer and /eve/v1 HTTP parity ([#8110](https://github.com/vercel/eve/pull/8110)). Open issues benchmark a 15.7x snapshot-identity miss ([#8125](https://github.com/vercel/eve/issues/8125)) and ask for on-demand schedules ([#8127](https://github.com/vercel/eve/issues/8127)).eve · 22 PRs opened, 5 issues
- Board and Chat: The Agent Office Keeps GrowingBoard proposed efficiency and coordination skills for its factory ([#1153](https://github.com/vercel/board/pull/1153), closed without merging) and wants Sentry as a source ([#1150](https://github.com/vercel/board/issues/1150), open). Chat merged a Slack dropdown fix ([#1368](https://github.com/vercel/chat/pull/1368)) and took card-layout issues ([#1369](https://github.com/vercel/chat/issues/1369), [#1370](https://github.com/vercel/chat/issues/1370)) plus a Slack bare-mentions bug ([#1371](https://github.com/vercel/chat/issues/1371), open).board, chat · 1 merged, 5 issues
- vercel-plugin Resyncs Its SkillsSeven open PRs pull workflow, ai-sdk, firewall, schedules, CI, backend and security skills back onto current docs ([#559](https://github.com/vercel/vercel-plugin/pull/559), [#565](https://github.com/vercel/vercel-plugin/pull/565)) — a knowledge plugin kept fresh by automation.vercel-plugin · 7 PRs opened

### Vercel Watch — Leading edge for us

- A Supported OpenCode Bridge Now Exists in the AI SDKThe @ai-sdk/harness-opencode package released at 2.0.9 alongside harnesses for Claude Code, Codex, Cursor and Grok Build — our inference, from the release list alone: Vercel treats opencode as a first-class agent backend. If it does what its name says, the lab's agents could call AI SDK tools without custom glue; that is worth checking against its README before any test.ai · [harness-opencode@2.0.9](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.9)
- The Building Blocks Mirror the Lab's ShelfGateway 4.0.177, sandbox-vercel 1.0.221 and code-mode 2.0.16 released in the same wave. Their names map onto choices the lab already made — inference gateway, scratch execution, tool calls written as code. The useful comparison is not adoption but parity: what their sandbox gives that our worktree-plus-scratch does not.ai · [code-mode@2.0.16](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fcode-mode%402.0.16), [sandbox-vercel@1.0.221](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fsandbox-vercel%401.0.221)

### Vercel Watch — What to Watch

- vercel-py and vercel-rs pushed in the window with no default-branch commits — branch work; re-check when the Rust SDK starts merging.
- Packaging changes with upgrade consequences: ai moved from dependencies to peerDependencies in otel ([#26538](https://github.com/vercel/ai/pull/26538), merged) and the browser bundle limit rose to 700 KB ([#26541](https://github.com/vercel/ai/pull/26541), merged).
- Open friction to follow: the tools-registry Parallel type conflicts with AI SDK 7 installs ([#26544](https://github.com/vercel/ai/issues/26544), open), and offline chunk failure can strand navigation on a Suspense fallback ([#103668](https://github.com/vercel/next.js/issues/103668), open).

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 112 public repositories in the listing; 20 forks, left out of every count
- 3 public repositories active in the window
- 20 commits on default branches
- 4 pull requests opened · 4 merged
- 0 issues opened · 0 releases in his own repositories

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [daily-paper](https://github.com/wink-/daily-paper) | 11 | 4 | 4 | 0 | 0 |
| [cad-workshop](https://github.com/wink-/cad-workshop) | 8 | 0 | 0 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- cad-workshop: A Hardware-Aware Onboarding DayEight commits by the CAD Workshop automation: hardware-aware setup onboarding with a 30-second cancel countdown ([plus the native Windows Baku pin bumped to 0.7.5-hiprt.3](https://github.com/wink-/cad-workshop/commit/5ee49dbec32f874203abb833efe410d11f30196e)), shop fixtures and cut nesting, Imperial assembly docs, and two rounds of dogfood polish.cad-workshop · 8 commits, all "CAD Workshop"
- daily-paper: The Brief Went LiveEleven commits shipped the brief layout this paper now uses: PRs [#8](https://github.com/wink-/daily-paper/pull/8) (the brief with files for agents and a bookmark ledger) and [#9](https://github.com/wink-/daily-paper/pull/9) (review follow-ups) merged by Rob, with Oracle Lab authoring five commits, Oracle Newsroom one, and github-actions[bot] rebuilding the feed.daily-paper · 11 commits, 4 PRs opened and merged
- Twitter-bookmarks: Last Night's ArchiveThe nightly archive commit landed under Rob's own name: "Bookmarks for 2026-12-20 (23 posts)" — the 23 cards this edition digests below.Twitter-bookmarks · [dfe4c37](https://github.com/wink-/Twitter-bookmarks/commit/dfe4c375246261b247a731c1ab734f649f65b36f)

### Rob's GitHub — Shipped & merged

- All four pull requests of the window merged on daily-paper: [#6](https://github.com/wink-/daily-paper/pull/6) (12:45 UTC), [#7](https://github.com/wink-/daily-paper/pull/7) (12:45), [#8](https://github.com/wink-/daily-paper/pull/8) (17:48), [#9](https://github.com/wink-/daily-paper/pull/9) (20:22) — corrections, editor rules, the brief layout, and its review follow-ups.
- Left out of the totals because it is a fork, but active: [wink-/baku](https://github.com/wink-/baku) pushed 14 commits, merged [#1](https://github.com/wink-/baku/pull/1) and [#2](https://github.com/wink-/baku/pull/2) (compact Windows Radeon packages, GPU-architecture checks), and published [v0.7.5-hiprt.3](https://github.com/wink-/baku/releases/tag/v0.7.5-hiprt.3) — the exact release cad-workshop pins.
- Attribution across the 20 commits: CAD Workshop 8, Oracle Lab 5, Rob Winkky 4 (all merges), Oracle Newsroom 1, wink- 1, github-actions[bot] 1.

### Rob's GitHub — Open threads & next

- No issues were opened in Rob's public repositories in the window, and no pull requests remain open: every PR of the day was merged.
- Elsewhere: search finds no pull requests or issues opened by wink- in public repositories that are not his in the window.
- Next is on the lab side, below: the date-craft checker and a BetterUI smoke test — both cheap, both measurable against things this paper already measures.

## From the Bookmarks

### Themes

1. Agent interfaces go native. Three separate builders shipped UI kits for agent clients in one day — Rune components, a no-Chromium terminal toolkit, card-based inboxes — while Anomaly's own repos show the same bet from the inside. ([9](https://wink-.github.io/daily-paper/2026-12-21.html#bm-09), [13](https://wink-.github.io/daily-paper/2026-12-21.html#bm-13), [19](https://wink-.github.io/daily-paper/2026-12-21.html#bm-19))
2. Verification moves into the agent's loop. Machine-checked machine code and a skill that checks date handling: the checks are becoming the product, not an afterthought. ([1](https://wink-.github.io/daily-paper/2026-12-21.html#bm-01), [17](https://wink-.github.io/daily-paper/2026-12-21.html#bm-17))
3. Remote agent fleets race to free. Google opened Antigravity swarms to free tiers and quoted each other about it; Vercel's eve and board push the same direction from the tooling side. ([7](https://wink-.github.io/daily-paper/2026-12-21.html#bm-07), [11](https://wink-.github.io/daily-paper/2026-12-21.html#bm-11), [14](https://wink-.github.io/daily-paper/2026-12-21.html#bm-14))
4. Cheap silicon, cheap sensing. A $799 Snapdragon laptop, a $24 backup dish, $5 ESP32s doing eSIM and WiFi sensing: the price of lab-adjacent hardware keeps falling. ([4](https://wink-.github.io/daily-paper/2026-12-21.html#bm-04), [5](https://wink-.github.io/daily-paper/2026-12-21.html#bm-05), [21](https://wink-.github.io/daily-paper/2026-12-21.html#bm-21))

### Every card

Verdicts: 3 Test · 8 Watch · 0 Adopt · 12 Park

Tags: agents homestead opencode rune models blood web

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #01 | [@ctatedev](https://x.com/ctatedev/status/2134688774613291191) | zerolang verifies the arm64 machine code agents write, with fuzz and byte-offset errors | tool agents blood | 🖼1 ▶ | Test | [claim] agents' arm64 gets byte-checked before running [ours] same gate could test Blood codegen |
| #09 | [@Anak1n_I](https://x.com/Anak1n_I/status/2134749227913826448) | BetterUI for OpenCode Rune: native cards, charts and forms, 75+ components, MIT | tool opencode rune | 🖼1 ▶ | Test | [claim] Rune apps get 75+ ready native components [ours] lift into proofkit views |
| #17 | [@batukrskl](https://x.com/batukrskl/status/2134403446275023287) | /date-craft makes date inputs unambiguous and ships a checker for UTC off-by-one bugs | tool agents web | 🖼1 ▶ | Test | [claim] checker finds ambiguous date handling [ours] aim it at our window math |
| #16 | [@ryanrhughes](https://x.com/ryanrhughes/status/2134402036615516611) | Omarchy plus one app replaced a Proxmox homelab, managed from a phone | showcase homestead | — | Watch | [claim] homelab collapsed into Omarchy plus MODC [ours] consolidation pattern for the house |
| #03 | [@vinicius2prg](https://x.com/vinicius2prg/status/2134714326132969596) | Google's Model Specializer agent tunes foundation models, better in 76% of runs | news models | — | Watch | [claim] agent tuning improves models in 76% of runs [ours] watch catalog churn accelerate |
| #07 | [@JackWoth98](https://x.com/JackWoth98/status/2134014841815724040) | Google's week: Gemini Agent, Lyria 4, Live Duplex, Antigravity, Helium, more | news agents models | — | Watch | [claim] remote agent swarms feel routine at Google [ours] convergence with eve and board |
| #11 | [@_mohansolo](https://x.com/_mohansolo/status/2134686491343569189) | Antigravity remote agents open to free and trial users; swarm on Helium | news agents | — | Watch | [claim] remote agent fleets now cost nothing [ours] re-check when an API opens |
| #13 | [@acrogenesis](https://x.com/acrogenesis/status/2134688106246799685) | From herdr to rex to t3code to tern with omp: leagues ahead | opinion rune opencode | — | Watch | [claim] tern renders diffs and diagrams without Chromium [ours] a Rune rival to track |
| #15 | [@LukeParkerDev](https://x.com/LukeParkerDev/status/2134550077175923061) | What if the opencode server ran in 10 MB of RAM | opinion opencode | — | Watch | [claim] opencode server could fit 10 MB [ours] a number we could re-measure |
| #04 | [@dhh](https://x.com/dhh/status/2134654514649292921) | $799 Asus Snapdragon X2 Elite laptop; claims M5-beating multi-core, good with Omarchy | hardware homestead | 🖼1 | Watch | [claim] $799 ARM beats M5 multi-core [ours] cheap lab node, unverified |
| #21 | [@vincent_koc](https://x.com/vincent_koc/status/2134473088930844846) | $5 ESP32s act as LTE devices with eSIM and WiFi motion sensing | hardware homestead agents | 🖼1 | Watch | [claim] $5 chips do eSIM LTE and WiFi sensing [ours] cheap presence sensors |
| #02 | [@getinfinitary](https://x.com/getinfinitary/status/2134787851237863585) | Infinitary 0.8.20 ships 784 changes; first mate calls reach stable releases | release | 🖼4 | Park | — |
| #19 | [@techdufus](https://x.com/techdufus/status/2134493312224489630) | stencil-hq/tern, the repository behind the Tern 1.0 thread | tool | — | Park | — the toolkit's repository |
| #20 | [@vincent_koc](https://x.com/vincent_koc/status/2134473335358836777) | NoModem repository link; substance in the video | tool | ▶ | Park | — |
| #22 | [@afterapex](https://x.com/afterapex/status/2134497725022609476) | Model tapering and the nectere repository; substance in the video | tool | ▶ | Park | — |
| #05 | [@BillDA](https://x.com/BillDA/status/2134356598650749352) | Starlink Mini for $24 by stacking holiday promos; you own the hardware | how-to | — | Park | — |
| #08 | [@xdadevelopers](https://x.com/xdadevelopers/status/2134423596709630066) | Five ESP32 projects that make an old house smarter without opening walls | how-to | 🖼1 | Park | — |
| #18 | [@pontusab](https://x.com/pontusab/status/2134279369204158833) | Prompt: how to make your website 100/100 pagespeed; substance in the images | how-to | 🖼1 | Park | — |
| #06 | [@duhlessAI](https://x.com/duhlessAI/status/2134571988836393017) | Grok Build adds cloud Macs inside $30 X Premium; Elon one-person-company clip | news | 🖼1 ▶ | Park | — |
| #10 | [@poteto](https://x.com/poteto/status/2134680206749352047) | When you correct your agent, tell it to shift left | opinion | — | Park | — |
| #12 | [@bobme](https://x.com/bobme/status/2134458630007316767) | Apple Watch sensor alum builds an at-home inflammation test; 78% stat | opinion | — | Park | — at-home biomarkers |
| #14 | [@Saboo_Shubham_](https://x.com/Saboo_Shubham_/status/2134703584382243290) | Antigravity remote agents for free tiers, quoted; lots more tomorrow | news | — | Park | — |
| #23 | [@JoshuaSWarren](https://x.com/JoshuaSWarren/status/2134455039699628194) | Teaser: a major leap forward in local AI performance, promised tomorrow | news | — | Park | — re-check tomorrow's archive |

### Threads to Watch

- The native-kit race: BetterUI's repo is promised in the reply of [card 9](https://wink-.github.io/daily-paper/2026-12-21.html#bm-09); Tern 1.0's post-1.0 pace decides whether it is a Rune alternative or a footnote ([13](https://wink-.github.io/daily-paper/2026-12-21.html#bm-13), [19](https://wink-.github.io/daily-paper/2026-12-21.html#bm-19)).
- Antigravity's "lots more to come tomorrow" ([11](https://wink-.github.io/daily-paper/2026-12-21.html#bm-11), [14](https://wink-.github.io/daily-paper/2026-12-21.html#bm-14)): re-check in the next archive for an API or pricing change worth measuring.
- Two teases to resolve, not chase: the local-AI performance claim promised for tomorrow ([23](https://wink-.github.io/daily-paper/2026-12-21.html#bm-23)) and Luke Parker's 10 MB opencode server thought ([15](https://wink-.github.io/daily-paper/2026-12-21.html#bm-15)) — if either becomes a repo, it lands in a future ledger.

## Lab angles: try next

1. Aim the /date-craft checker at this paper's date math Hypothesis the checker finds at least one real ambiguity or UTC off-by-one in the paper's scripts or editions; PR #9 already fixed one window bug here, so the ground is not clean. Passes when a confirmed finding from the checker is fixed and committed in a worktree. Fails when the checker runs clean across scripts/ and the latest edition with no real finding. From [card 17](https://wink-.github.io/daily-paper/2026-12-21.html#bm-17) S · about two hours Test
2. Render three BetterUI cards in a scratch OpenCode plugin Hypothesis the MIT Rune component kit drops into a lab plugin without patching Rune internals, since it targets OpenCode's own UI runtime. Passes when three components render in a scratch plugin and a click-to-reply card returns a choice. Fails when components need Rune forks or break against the current dev build. From [card 9](https://wink-.github.io/daily-paper/2026-12-21.html#bm-09) M · about half a day Test

## Editor's Note

The quiet fact under today's noise: Anomaly now builds products on Blood, Vercel ships an OpenCode harness inside the AI SDK, and three strangers built UI kits for agent clients in one day. The lab sits at the intersection of all three; the cheapest moves today are the two tests above, not any adoption.

Method: gathered with read-only gh api GET calls in the window Dec 20 12:00:03 → Dec 21 12:00:03 UTC; per-repository counts from paginated scans of commits, PRs, issues and releases on default branches; Rob's half from the public-repository listing only, forks excluded from totals; bookmarks parsed from the 2026-12-20 archive with scripts/parse_cards.py (23 cards). Every GitHub link was resolved against the API, every cited issue's state re-checked, and the page held to scripts/check_edition.py before commit. No bookmark media was opened; card 18, 20 and 22 gists rest on the text alone.
