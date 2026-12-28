# The Daily Paper — December 28, 2026

**OpenCode merged five model-switch fixes — and reverted them three minutes later**

*A five-pull-request stack for switching between AI providers merged at 11:35 UTC and was undone at 11:38, its issues open again; fresh versions followed at 11:47 — the same window Vercel's eve asked to plug OpenCode in as a swappable agent harness.*

_The runtime the lab runs all day_

Edition: https://wink-.github.io/daily-paper/2026-12-28.html · Data: https://wink-.github.io/daily-paper/data/2026-12-28.json

Window: Dec 27, 12:00:03 UTC → Dec 28, 12:00:03 UTC

At 11:35:01–11:35:05 UTC, OpenCode merged five fixes for moving between providers — stop sending thinkingBudget to Gemini models that reject it ([#76708](https://github.com/anomalyco/opencode/pulls/76708)), omit system and tools when Gemini cachedContent is set ([#76705](https://github.com/anomalyco/opencode/pulls/76705)), continue on Claude after another provider's tool results ([#76709](https://github.com/anomalyco/opencode/pulls/76709)), shorten long tool-call IDs when switching models ([#76710](https://github.com/anomalyco/opencode/pulls/76710)), and retry Vertex ADC token refresh ([#71993](https://github.com/anomalyco/opencode/pulls/71993)). At 11:37:09 a revert was opened; it merged at 11:37:56 — [#76861](https://github.com/anomalyco/opencode/pulls/76861), whose body says the stack's work "merged together as stack #76838" and that "the issues they fixed are open problems again". At 11:47 the fixes came back as five fresh pull requests ([#76863](https://github.com/anomalyco/opencode/pulls/76863)–[#76867](https://github.com/anomalyco/opencode/pulls/76867)), open at this reading.

The seam those fixes straddle is where this paper's own machinery lives: [issue #76837](https://github.com/anomalyco/opencode/issues/76837), still open, reports that "subsequent requests are still processed by the previous model, despite the newly selected model being displayed in the UI". The lab's free-model rotation and per-agent failover plugin switch models mid-session by design, so upstream's churn here is our dependency churning.

The same window, in Vercel's [eve issue #8373](https://github.com/vercel/eve/issues/8373): ChatJS asks eve to support AI SDK HarnessV2 adapters, "letting developers choose which harness drives the agent, whether that's Eve's native loop, Pi, Codex, Claude Code or OpenCode". The agent being plugged in is the one this newsroom runs on. OpenCode is becoming an interchangeable runtime, and the lab's plugins should assume nothing about which harness hosts them.

## Signals for us

- Convergence [claim] ChatJS asks eve to support AI SDK HarnessV2 adapters so OpenCode, Codex or Claude Code can drive the agent while eve orchestrates. [ours] OpenCode is turning into a swappable runtime; keep the lab's plugins harness-portable. [eve #8373](https://github.com/vercel/eve/issues/8373)
- Motion [claim] OpenCode merged five provider-switch fixes at 11:35 UTC, reverted them at 11:38, re-proposed at 11:47. [ours] our failover plugin rides these semantics — re-check when the re-proposed stack merges. [#76861](https://github.com/anomalyco/opencode/pulls/76861)
- Number [claim] a framework PR claims new Model drops 2.3µs to 1.3µs and suite CPU by 3.8 percent, the author's figures. [ours] if 13.x takes it, our Laravel app inherits it at upgrade. [#63218](https://github.com/laravel/framework/pulls/63218)
- Use [claim] boost merged using the running PHP binary for MCP tool calls on the CLI, after a container-path issue. [ours] the lab's MCP-in-container failure mode, fixed upstream — a pattern to copy. [boost #1135](https://github.com/laravel/boost/pulls/1135)
- Convergence [claim] a bookmarked Blood compiler bake-off lands outside the lab while baku opens pure-Blood packages, ba.csg among them. [ours] blood-forge's WASM CSG kernel gains in-family competition. [card 03](https://x.com/LukeParkerDev/status/2136971299205591238)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 117 public repos scanned · 19 pushed in the window · 1 new
- 1330 commits on default branches
- 1454 pull requests opened · 1354 merged
- 1601 issues opened · 11 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood · README](https://github.com/anomalyco/blood) | 746 | 646 | 753 | 1174 | 0 |
| [rune](https://github.com/anomalyco/rune) | 189 | 218 | 189 | 177 | 0 |
| [bloodshot · README](https://github.com/anomalyco/bloodshot) | 138 | 144 | 138 | 45 | 0 |
| [opencode](https://github.com/anomalyco/opencode) | 66 | 153 | 66 | 88 | 0 |
| [models.dev](https://github.com/anomalyco/models.dev) | 48 | 76 | 47 | 2 | 0 |
| [browse](https://github.com/anomalyco/browse) | 31 | 24 | 31 | 3 | 0 |
| [darkline](https://github.com/anomalyco/darkline) | 29 | 56 | 35 | 21 | 8 |
| [tear](https://github.com/anomalyco/tear) | 29 | 29 | 29 | 3 | 0 |
| [baku](https://github.com/anomalyco/baku) | 20 | 28 | 20 | 0 | 0 |
| [hex](https://github.com/anomalyco/hex) | 12 | 40 | 40 | 55 | 0 |
| [blood-web · README](https://github.com/anomalyco/blood-web) | 11 | 7 | 0 | 4 | 0 |
| [crypt](https://github.com/anomalyco/crypt) | 2 | 2 | 2 | 1 | 1 |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | 0 | 0 | 0 | 0 |
| [blood-discord-bot · README](https://github.com/anomalyco/blood-discord-bot) | 2 | 0 | 0 | 0 | 0 |
| [opencode-mobile](https://github.com/anomalyco/opencode-mobile) | 1 | 8 | 1 | 6 | 1 |
| [isocast](https://github.com/anomalyco/isocast) | 1 | 8 | 0 | 1 | 0 |
| [psychoscript · README](https://github.com/anomalyco/psychoscript) | 1 | 4 | 1 | 7 | 1 |
| [nightmail](https://github.com/anomalyco/nightmail) | 1 | 1 | 1 | 5 | 0 |
| [spaceman](https://github.com/anomalyco/spaceman) | 1 | 1 | 1 | 2 | 0 |

### Anomaly Watch — OpenCode & Rune

- OpenCode's other fixes: MCP pools and AGENTS.md — Away from the provider churn, two merged fixes touch the lab daily: [refresh pooled MCP catalogs on reconnect](https://github.com/anomalyco/opencode/pulls/76647) (merged 11:07 UTC — a reconnect previously rejoined the pooled slot without re-listing tools), and [walk the lexical read path for nearby AGENTS.md](https://github.com/anomalyco/opencode/pulls/76815) (merged 08:22 UTC, closing #64799 — reading through a symlinked skills directory bypassed the project tree). One open PR points hex-client dictation through [Hex global processing](https://github.com/anomalyco/opencode/pulls/76868). — opencode · [PR](https://github.com/anomalyco/opencode/pulls/76647) — Why it matters: the lab runs pooled MCP servers and symlinked agent files every day; both failure modes were ours.
- Rune: 218 PRs, macOS windows and WCAG contrast — 189 commits, 218 opened, 189 merged, 177 issues. Merged: macOS [transient_for, place_in_parent, sync hide_now](https://github.com/anomalyco/rune/pulls/13135) (10:27 UTC), [public Color::contrast for WCAG 2 contrast ratio](https://github.com/anomalyco/rune/pulls/13132), [watch_when_present for missing paths in rune-fs-watch](https://github.com/anomalyco/rune/pulls/13133), [faster Paeth RGBA8 unfiltering and DEFLATE inflate](https://github.com/anomalyco/rune/pulls/13131), and [lazy, bounded custom MIME drag_out producers on Wayland and X11](https://github.com/anomalyco/rune/pulls/13116). — rune · [PR](https://github.com/anomalyco/rune/pulls/13135) — Why it matters: rune-factory rides Rune; window management and fs-watch land where the lab's UI experiments live.

### Anomaly Watch — Releases & PRs

- Darkline: eight releases in one window — 1.7.4 at 12:03 UTC through 1.7.9 at 05:53, plus two iOS betas. 1.7.8 is the perf one: it "rendered normal-blend batched draws straight onto page targets" and sped up text extraction, search and parallel export; 1.7.5 accepted BER indefinite-length CMS envelopes for signature verification. — darkline · [v1.7.8](https://github.com/anomalyco/darkline/releases/tag/v1.7.8) · [v1.7.9](https://github.com/anomalyco/darkline/releases/tag/v1.7.9) — Why it matters: a free native PDF editor at eight-releases-a-day cadence is a candidate to replace paid tools in the lab.
- opencode-mobile iOS v0.576.0 — One release: "overhaul inline media, add inline video, and unify viewers" ([#447](https://github.com/anomalyco/opencode-mobile/pulls/447), merged). Around it, eight PRs opened and six issues — including [an Android input-dispatch freeze](https://github.com/anomalyco/opencode-mobile/issues/448) and [a request for UnifiedPush support](https://github.com/anomalyco/opencode-mobile/issues/438). — opencode-mobile · [release](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.576.0)
- psychoscript v0.22.0: the Blood runtime hardens — The confined JavaScript runtime shipped fixes with Blood's author among the committers: root non-interned wide strings in GC, report un-awaited rejections, don't charge host-call waits against timeout_ms, UTF-16LE/BE in TextDecoder, and keep a session dead after a fatal limit. — psychoscript · [release](https://github.com/anomalyco/psychoscript/releases/tag/v0.22.0) — Why it matters: psychoscript is where Blood programs run confined; these are sandbox-correctness fixes.
- Crypt 0.3.3 tells agents about mail — The local-first mail client's release leads with it: "Agents can be told about new mail as it arrives instead of checking for it." The same release repairs replies to Gmail conversations migrated from Crypt 0.1 and adds port-587 STARTTLS sending. — crypt · [release](https://github.com/anomalyco/crypt/releases/tag/v0.3.3) — Why it matters: event-driven agent mail is the same bet as nightmail's; two Anomaly mail clients now push instead of poll.

### Anomaly Watch — Tools & Libraries

- Baku opens a pure-Blood package family — ba.csg among them — Merged: [pure-Blood ABI v3 extension loader](https://github.com/anomalyco/baku/pulls/683) (00:52 UTC), [--cloud-only ba run in-DC with pod-to-pod bake sharing](https://github.com/anomalyco/baku/pulls/684) (02:44), and [a production-scale smoke gate built on tear](https://github.com/anomalyco/baku/pulls/677). Open: five PRs extracting standalone packages — [ba.csg, a "clean-room, pure-Blood watertight manifold 3D boolean CSG package"](https://github.com/anomalyco/baku/pulls/679), plus ba.exr, ba.fbx, ba.mikktspace and ba.mux. — baku · [PR](https://github.com/anomalyco/baku/pulls/679) — Why it matters: blood-forge's kernel is Manifold compiled to WASM; ba.csg would be a pure-Blood rival in the same family.
- Tear merges all 29 of its PRs — Recorded replies flow through system tests unchanged ([#447](https://github.com/anomalyco/tear/pulls/447)), malformed service replies are refused like fetch does (#448, #449), and a client WebSocket is [instanceof the global WebSocket](https://github.com/anomalyco/tear/pulls/438) — the day's one issue from jlongster, [#437](https://github.com/anomalyco/tear/issues/437), closed by it. — tear · [PR](https://github.com/anomalyco/tear/pulls/447) — Why it matters: deterministic replay of recorded services is the evidence pattern proofkit-style verification wants.
- Browse: a security fix in the install script — 31 commits, 24 PRs opened, 31 merged. The notable one closes a reported hole: [the install script extracted into a PID-predictable /tmp directory](https://github.com/anomalyco/browse/issues/990), fixed by [unpacking into a private mktemp directory and rejecting non-regular binaries](https://github.com/anomalyco/browse/pulls/991) (merged 11:44 UTC). The relay got steadier too: [never re-lend a tab taken back while offline](https://github.com/anomalyco/browse/pulls/970). An open issue asks for a [visible agent cursor](https://github.com/anomalyco/browse/issues/989) when an agent drives a tab. — browse · [PR](https://github.com/anomalyco/browse/pulls/991)
- Hex ships its 22-model speech catalog — "All 22 pinned Hex 3 speech models are now downloadable in Settings, with a Language picker and per-model runtime language hints" — [#4639](https://github.com/anomalyco/hex/pulls/4639), merged 08:42 UTC. The 4.0.0-beta.11 site update (#4640), Voxtral file import (#4643) and a Spotlight name fix (#4646) followed. Among 55 issues: [offline Chinese dictation cleanup with local MLX](https://github.com/anomalyco/hex/issues/4576) and [Qwen3-ASR rolling previews](https://github.com/anomalyco/hex/issues/4575), both open. — hex · [PR](https://github.com/anomalyco/hex/pulls/4639) — Why it matters: pinned, downloadable local models are exactly how the lab likes its dependencies.
- models.dev syncs the Vercel AI Gateway catalog — The sync bot merged catalog updates across providers, including [the Vercel AI Gateway catalog](https://github.com/anomalyco/models.dev/pulls/18190) — the same window vercel-plugin documented gateway Auto Routing. Open PRs add Router.dog (#18206), kosareva.cloud (#18202) and [Kimi K3.2 Flash metadata](https://github.com/anomalyco/models.dev/pulls/18201). — models.dev · [PR](https://github.com/anomalyco/models.dev/pulls/18190)

### Anomaly Watch — Upstream for Our Lab

- Nightmail's nightly measures its own regressions — The nightly bot opened three issues with numbers in the titles: [GET /v1/rules/version p95 rose from 300 ms to 863 ms](https://github.com/anomalyco/nightmail/issues/1498), [POST /v1/rules/test from 507 ms to 913 ms](https://github.com/anomalyco/nightmail/issues/1499), [GET /v1/campaigns/:id from 288 ms to 556 ms](https://github.com/anomalyco/nightmail/issues/1500). One merged fix: a sender-caused campaign failure now logs as a warning ([#1501](https://github.com/anomalyco/nightmail/pulls/1501)). — nightmail · [issue](https://github.com/anomalyco/nightmail/issues/1498) — Why it matters: regressions that file their own issues are the sentinel pattern the lab's automation-aspiration copies.
- blood-web grows up in public — Dax Raad pushed 11 commits: templates, opaque hooks and ports, a trap decoder, UTF-16 offsets with an LIS diff, View.memo. The README — changed four times — gained a warning by commit subject: "docs: add early experimental warning to README" ([commit](https://github.com/anomalyco/blood-web/commit/47e0104b56)). Seven open PRs wait; so does [an open issue reporting that CMD_PORT drops messages sent before a hook module finishes loading](https://github.com/anomalyco/blood-web/issues/13). — blood-web · [README](https://github.com/anomalyco/blood-web/commit/0cad9e7755)

### Anomaly Watch — What to Watch

New this window: [blood-discord-bot](https://github.com/anomalyco/blood-discord-bot), created 21:43 UTC — "zero-dependency Discord REST API v10 MCP server written in Blood", two commits by Luke Parker, the second adding per-guild access tiers and a stateless HTTP mode. Quiet in the table but counted in the totals: [strobe](https://github.com/anomalyco/strobe) took one PR ([preserve whole milliseconds in decimal durations](https://github.com/anomalyco/strobe/pulls/39), open) without a push since Dec 11; [opentui](https://github.com/anomalyco/opentui) took [a TUI crash — "Native scene Yoga node is freed (OpenCode)"](https://github.com/anomalyco/opentui/issues/2338), an [SSH clipboard request over OSC 5522](https://github.com/anomalyco/opentui/issues/2337), and PR [#2339](https://github.com/anomalyco/opentui/pulls/2339); bpack took two PRs and two issues around AppArmor-refused user namespaces; deadbolt three docs PRs; thorn three issues; terminal-control one PR on Screen.waitUntil state.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 248 public repos scanned · 10 pushed in the window · 0 new
- 91 commits on default branches
- 150 pull requests opened · 90 merged
- 15 issues opened · 6 releases published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [turborepo](https://github.com/vercel/turborepo) | 70 | 75 | 70 | 0 | 3 |
| [next.js](https://github.com/vercel/next.js) | 12 | 17 | 11 | 5 | 1 |
| [ai](https://github.com/vercel/ai) | 3 | 23 | 3 | 2 | 0 |
| [eve](https://github.com/vercel/eve) | 2 | 6 | 2 | 2 | 1 |
| [board](https://github.com/vercel/board) | 2 | 3 | 2 | 1 | 0 |
| [vercel-plugin](https://github.com/vercel/vercel-plugin) | 1 | 6 | 1 | 0 | 0 |
| [sdk · README](https://github.com/vercel/sdk) | 1 | 1 | 1 | 0 | 1 |
| [sandbox](https://github.com/vercel/sandbox) | 0 | 2 | 0 | 0 | 0 |
| [chat](https://github.com/vercel/chat) | 0 | 1 | 0 | 0 | 0 |
| [workflow](https://github.com/vercel/workflow) | 0 | 1 | 0 | 2 | 0 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- next.js: an upgrade-tooling batch and canary.38 — 12 commits on canary, 11 PRs merged, five issues. Tim Neutkens merged a batch for the upgrade path: extra [ApiRouteConfig options incl. supportsResponseStreaming](https://github.com/vercel/next.js/pulls/103883), a [Turbopack warning when root app/not-found lacks a root layout](https://github.com/vercel/next.js/pulls/103886), codemod fixes for Yarn resolutions (#103891) and npm:-aliased react (#103890), and [safe cwd/NODE_ENV fallbacks when next upgrade loads next.config](https://github.com/vercel/next.js/pulls/103888). v16.6.0-canary.38 published 23:53 UTC. Issues: [TRACE through a proxy answers 500](https://github.com/vercel/next.js/issues/103961) (closed), [a cancelled navigation poisons later ones in Pages Router](https://github.com/vercel/next.js/issues/103952) (open). — next.js · [release](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.38)
- Turborepo locks down its writers — 70 commits, 75 PRs opened, 70 merged, three canaries. The security-adjacent merge: [lock setup writers on a private per-repository directory](https://github.com/vercel/turborepo/pulls/15963). Canary .11's notes carry [escaping terminal controls in turbo ls output](https://github.com/vercel/turborepo/pulls/15965); canary .10 carried [tracking Go workspace imports in module relationships](https://github.com/vercel/turborepo/pulls/15927). Much of Anthony Shew's day was redundant-comment removal across crates. — turborepo · [PR](https://github.com/vercel/turborepo/pulls/15963) — Why it matters: private per-repo lockfiles and escaped terminal output are guardrails the lab's own CLI tooling should mirror.
- AI SDK fixes its harnesses; code mode names collide — Three merged: forward [Claude Code's rate_limit_event as a raw stream part](https://github.com/vercel/ai/pulls/26845), [adopt fresher external login credentials over stale store tokens](https://github.com/vercel/ai/pulls/26855), and [preserve prompt context across steering-only turns](https://github.com/vercel/ai/pulls/26848). Open: [avoid variable name collisions in code-mode tool examples](https://github.com/vercel/ai/pulls/26864) against [issue #26863 — tools named delete and list generate invalid destructuring examples](https://github.com/vercel/ai/issues/26863). Also open: [Smart Context middleware, a retrieval-based take on #14017](https://github.com/vercel/ai/issues/26853). — ai · [issue](https://github.com/vercel/ai/issues/26863) — Why it matters: the lab names tools after shell verbs; reserved-word collisions in generated code are our bug class.

### Vercel Watch — Releases & PRs

- Three turborepo canaries in six hours — v2.11.18-canary.9 at 01:05 UTC, canary.10 at 06:22, canary.11 at 07:15 — the Go-workspace and terminal-escape fixes above rode them, plus canary.9's inferred-command work. — turborepo · [canary.11](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.11) · [canary.10](https://github.com/vercel/turborepo/releases/tag/v2.11.18-canary.10)
- sdk 1.28.82 ships breaking changes to user events — The Speakeasy-generated SDK published at 04:09 UTC: "vercel.user.listUserEvents(): response.events[] Changed (Breaking ⚠️)" and the same for listEventTypes. The generated-update PR #484 merged and doubled as the README change. — sdk · [release](https://github.com/vercel/sdk/releases/tag/v1.28.82)

### Vercel Watch — Tools & Libraries

- eve 1.29.0 and a goals benchmark suite — eve@1.29.0 (13:37 UTC Dec 27) adds scheduleOccurrenceId on instrumentation turn.settled events so providers can match dynamic-schedule fires. Open: [a goals-eval dataset with six benchmarks](https://github.com/vercel/eve/pulls/8374), [a slimmed @eve/goals package](https://github.com/vercel/eve/pulls/8375), and a bot PR to [reject defineWorkflowTool in embedded server createAgent()](https://github.com/vercel/eve/pulls/8372) against [a misleading durable-driver error](https://github.com/vercel/eve/issues/8370). — eve · [release](https://github.com/vercel/eve/releases/tag/eve@1.29.0)
- board, workflow, chat, sandbox — board merged [moving a channel's schedules when renamed](https://github.com/vercel/board/pulls/1171) and a CLI read hint (#1168); its open issue [proseOnly takes quadratic time on many json# blocks](https://github.com/vercel/board/issues/1172). workflow's open PR [reduces QuickJS handle retention in step input serialization](https://github.com/vercel/workflow/pulls/6269); open issues on [run-ahead logs reporting possibleLogCorruption past the inline step limit](https://github.com/vercel/workflow/issues/6270) and a data-only cross-deployment start ticket (#6268). chat's window took one opened PR, [a TikTok Business comments adapter](https://github.com/vercel/chat/pulls/1408); two more — Astro as a framework option and an email/WhatsApp adapter — were opened minutes after it closed (12:02 and 12:03 UTC), and the email/WhatsApp one has since merged (12:13 UTC). sandbox's open [replace existing symlinks during recursive copies](https://github.com/vercel/sandbox/pulls/594). — board · [issue](https://github.com/vercel/board/issues/1172)

### Vercel Watch — Leading edge for us

The interchange story is the day's edge: eve's HarnessV2 proposal (the lead) plus vercel-plugin's merged [[skills] ai-gateway: document Auto Routing (vercel/auto)](https://github.com/vercel/vercel-plugin/pulls/578) and an open [admin-agent skill for internal project agents](https://github.com/vercel/vercel-plugin/pulls/579). Vercel is standardizing three agent rails — skills as files, gateway catalogs as model truth, harnesses as swappable runtimes. As our inference, checked against the PR text: the lab already consumes two of the three (models.dev catalogs feed free-models; the daily-paper reads OpenCode's skills). The third rail, harness interchange, is the one that would make lab plugins portable beyond OpenCode — worth keeping plugins' server contracts harness-agnostic from the start.

### Vercel Watch — What to Watch

[vercel-rs](https://github.com/vercel/vercel-rs) was pushed at 06:51 UTC but shows nothing inside the window on main — no commits, PRs, issues or releases — so it takes no row. Outside the table, inside the totals: [nft](https://github.com/vercel/nft) five PRs removing dependencies (graceful-fs #665, async-sema #668, resolve-from #667) and tracing symlinked binaries (#666); [swr](https://github.com/vercel/swr) two PRs and [an issue on deduplicated subscription writes](https://github.com/vercel/swr/issues/4418); [streamdown](https://github.com/vercel/streamdown) three remend fixes (indented code blocks #884, bracketed markers #885, body overflow #886); [acp-handler cloning the request before parsing its body](https://github.com/vercel/acp-handler/pulls/20); serve-handler dark-mode error pages (PR #260, issue [#259](https://github.com/vercel/serve-handler/issues/259)); academy-starters on [Ignored Build Step skipping a multi-commit push](https://github.com/vercel/academy-starters/issues/55); examples and vercel one docs PR each.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 176 public repos scanned · 30 pushed in the window · 0 new
- 50 commits on default branches
- 62 pull requests opened · 22 merged
- 50 issues opened · 1 release published

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [cloud-starter-kits](https://github.com/laravel/cloud-starter-kits) | 12 | 0 | 0 | 0 | 0 |
| [go-framework](https://github.com/laravel/go-framework) | 8 | 7 | 7 | 23 | 0 |
| [rust-framework](https://github.com/laravel/rust-framework) | 6 | 11 | 4 | 25 | 0 |
| [ai](https://github.com/laravel/ai) | 2 | 1 | 2 | 0 | 0 |
| [terraform-provider-laravel](https://github.com/laravel/terraform-provider-laravel) | 2 | 1 | 1 | 0 | 0 |
| [cloud-starter-fastapi](https://github.com/laravel/cloud-starter-fastapi) | 2 | 0 | 0 | 0 | 0 |
| [framework](https://github.com/laravel/framework) | 1 | 23 | 1 | 0 | 0 |
| [echo](https://github.com/laravel/echo) | 1 | 4 | 1 | 0 | 0 |
| [nova-devtool](https://github.com/laravel/nova-devtool) | 1 | 3 | 3 | 0 | 0 |
| [boost](https://github.com/laravel/boost) | 1 | 2 | 1 | 1 | 0 |
| [horizon](https://github.com/laravel/horizon) | 1 | 1 | 1 | 0 | 0 |
| [surveyor](https://github.com/laravel/surveyor) | 1 | 1 | 1 | 0 | 0 |
| [rust](https://github.com/laravel/rust) | 1 | 1 | 0 | 1 | 0 |
| [cloud-starter-laravel-rust](https://github.com/laravel/cloud-starter-laravel-rust) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-go](https://github.com/laravel/cloud-starter-laravel-go) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-vue](https://github.com/laravel/cloud-starter-laravel-vue) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-svelte](https://github.com/laravel/cloud-starter-laravel-svelte) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-react](https://github.com/laravel/cloud-starter-laravel-react) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-rails](https://github.com/laravel/cloud-starter-rails) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel-livewire](https://github.com/laravel/cloud-starter-laravel-livewire) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-laravel](https://github.com/laravel/cloud-starter-laravel) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-nuxt](https://github.com/laravel/cloud-starter-nuxt) | 1 | 0 | 0 | 0 | 0 |
| [cloud-starter-astro](https://github.com/laravel/cloud-starter-astro) | 1 | 0 | 0 | 0 | 0 |
| [passport](https://github.com/laravel/passport) | 1 | 0 | 0 | 0 | 1 |
| [package-skeleton](https://github.com/laravel/package-skeleton) | 0 | 2 | 0 | 0 | 0 |
| [cloud-cli](https://github.com/laravel/cloud-cli) | 0 | 1 | 0 | 0 | 0 |
| [baton](https://github.com/laravel/baton) | 0 | 1 | 0 | 0 | 0 |
| [vapor-core](https://github.com/laravel/vapor-core) | 0 | 1 | 0 | 0 | 0 |
| [bootcamp.laravel.com](https://github.com/laravel/bootcamp.laravel.com) | 0 | 1 | 0 | 0 | 0 |
| [spark-legacy](https://github.com/laravel/spark-legacy) | 0 | 1 | 0 | 0 | 0 |

### Laravel Watch — Framework & Core Packages

- framework: 23 perf proposals, one dependabot merge — No feature merged, but a queue built up: [resolve model class attributes once per class](https://github.com/laravel/framework/pulls/63218) — its author reports new Model dropping from ~2.3µs to ~1.3µs and a 3.8% suite CPU cut, the author's figures, unchecked by us — plus [return resolved services directly](https://github.com/laravel/framework/pulls/63217), [resolve dependencies with less reflection](https://github.com/laravel/framework/pulls/63215), [read attributes directly when checking dirty](https://github.com/laravel/framework/pulls/63214), a recursion guard (#63213), [JSON objects and arrays from MariaDB generated columns](https://github.com/laravel/framework/pulls/63216), and an HTML-escaping fix for mail notification subcopy translations (#63208). — framework · [PR](https://github.com/laravel/framework/pulls/63218) — Why it matters: our Laravel app runs on 13.x; these are hot-path proposals aimed exactly at model-heavy request cycles.
- Taylor Otwell lands the same features in both ports — Custom storage drivers ([rust #1515](https://github.com/laravel/rust-framework/pulls/1515), [go #1032](https://github.com/laravel/go-framework/pulls/1032)), the final AI stream event typed as stream_end (rust [#1617](https://github.com/laravel/rust-framework/pulls/1617)), schema checks for unique indexes with expressions (#1615 / #1027), SES region override (#1616 / #1028); go also kept AI replies in conversation history ([#1031](https://github.com/laravel/go-framework/pulls/1031)) and fixed model.Update column writes ([#946](https://github.com/laravel/go-framework/pulls/946)). Open on rust-framework: [nunomaduro adds browser testing](https://github.com/laravel/rust-framework/pulls/1624) and [preserving model refusals in Chat Completions replies and streams](https://github.com/laravel/rust-framework/pulls/1621). Fifty issues moved across the two trackers, among them [JSON path comparisons matching no rows on MySQL and MariaDB](https://github.com/laravel/rust-framework/issues/1643) and [model.Destroy rolling back when another request deletes the same rows](https://github.com/laravel/go-framework/issues/1054). — rust-framework · [PR](https://github.com/laravel/rust-framework/pulls/1515) · go-framework · [PR](https://github.com/laravel/go-framework/pulls/1032) — Why it matters: one maintainer keeping two language ports feature-identical in the same window is the drift-proofing pattern to copy in the lab.
- ai fails the sub-agent call that pauses; boost fixes container MCP — The AI SDK merged [[1.x] Fail the tool call of a sub-agent that pauses for approval](https://github.com/laravel/ai/pulls/1294) — approval gates now fail closed. Boost merged [using the running PHP binary for MCP tool calls on the CLI](https://github.com/laravel/boost/pulls/1135), closing [an issue where executable_paths.php broke MCP tool calls when it contained a container command](https://github.com/laravel/boost/issues/1134); a follow-up for a separate PHP path in the MCP start command is open ([#1136](https://github.com/laravel/boost/pulls/1136)). — ai · [PR](https://github.com/laravel/ai/pulls/1294) · boost · [PR](https://github.com/laravel/boost/pulls/1135)

### Laravel Watch — Releases & PRs

- passport v13.15.0 — The day's only Laravel release, published 07:22 UTC: [v13.15.0](https://github.com/laravel/passport/releases/tag/v13.15.0) resolves "the resource server only when a bearer token is validated" and fixes the package name in the Boost skill's search-docs example — note that a Laravel package ships its own Boost skill file, and the fix is to that skill. — passport · [release](https://github.com/laravel/passport/releases/tag/v13.15.0)
- Housekeeping merges across the periphery — nova-devtool merged Nova 6 follow-ups ([#149](https://github.com/laravel/nova-devtool/pulls/149)) and applying generated filter values (#147, #148); echo and horizon merged dependabot groups; surveyor merged its setup-php bump; terraform-provider-laravel merged a golang.org/x/crypto bump. — nova-devtool · [PR](https://github.com/laravel/nova-devtool/pulls/149)

### Laravel Watch — Tools & Libraries

The twelve cloud-starter-kits commits are an agent's work: each one is an "Amp" sync of a starter with its upstream — laravel-vue, laravel-svelte, laravel-rust, laravel-react, laravel-livewire, laravel-go among them ([example commit](https://github.com/laravel/cloud-starter-kits/commit/23240c59ae)). Elsewhere, open PRs wait in the periphery: [vapor-core keeps commas in API Gateway v2 query strings](https://github.com/laravel/vapor-core/pulls/227), [rust serves the docs for the Laravel version the app depends on](https://github.com/laravel/rust/pulls/243), axios bumps on bootcamp (#108) and spark-legacy (#1002), npm bumps on cloud-cli (#134) and baton (#32), and a Code of Conduct proposal on package-skeleton (#46 closed, #47 open).

### Laravel Watch — For our Laravel app

As our inference, checked against the PRs' own text: the framework's 23-PR perf queue is the next 13.x point release's free speed for our work app — but every number in it is its author's, so we would re-measure one hot endpoint against our own suite before believing it. The ai SDK's fail-closed approval semantics (#1294) match the gate the lab's guard plugin already enforces; if the app grows agent features, the framework's answer now matches ours. Boost's container fix (#1135) is the pattern our MCP-in-container setups need — the tool call should run under the same PHP that hosts the server. Passport 13.15.0's lazy resource-server resolution touches token validation; it goes in the app's next composer update, not today's. None of this is a same-day action; the app's dependency pins decide.

### Laravel Watch — What to Watch

[mcp](https://github.com/laravel/mcp) was pushed at 07:38 UTC but shows nothing inside the window on main — no commits, PRs, issues or releases — so it takes no row. Quiet by last push, outside the window: octane at 11:15 UTC on Dec 27, about 45 minutes before it opened; telescope 02:17 and reverb 02:15 the same morning; pulse, cashier-stripe and docs on Dec 23; nightwatch and sanctum on Dec 22. The port trains keep their cadence: after yesterday's double v0.7.0 releases, today moved eleven merged PRs across rust-framework and go-framework and shipped no release.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 123 public repositories in the listing; 20 forks, left out of every count
- 7 public repositories active in the window
- 39 commits on default branches · 1 new public repository
- 2 pull requests opened and merged · 0 issues opened · 1 release

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood-forge · README](https://github.com/wink-/blood-forge) | 22 | 0 | 0 | 0 | 1 |
| [daily-paper](https://github.com/wink-/daily-paper) | 8 | 2 | 2 | 0 | 0 |
| [opencode-free-models · README](https://github.com/wink-/opencode-free-models) | 5 | 0 | 0 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |
| [opencode-plugin-list · README](https://github.com/wink-/opencode-plugin-list) | 1 | 0 | 0 | 0 | 0 |
| [opencode-model-failover](https://github.com/wink-/opencode-model-failover) | 1 | 0 | 0 | 0 | 0 |
| [opencode-lab-guard · README](https://github.com/wink-/opencode-lab-guard) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- blood-forge: v0.11.2 and three rounds of dogfood fixes — 22 commits by Rob Winkky, all fix-and-harden: Round 2 and Round 3 dogfood P0–P2 patches, assembly hex colors, polyNest waste/SVG fixes, 3D camera fit, and a version unification across "package.json, SDK, CLI, MCP, Studio, 3MF WASM, tests, and docs" ([e330845e23](https://github.com/wink-/blood-forge/commit/e330845e23)). [v0.11.2](https://github.com/wink-/blood-forge/releases/tag/v0.11.2) published 21:03 UTC. — blood-forge · [release](https://github.com/wink-/blood-forge/releases/tag/v0.11.2) — Why it matters: the window that carried baku's ba.csg proposal is the same one blood-forge spent hardening its own CSG-adjacent kernel.
- New: opencode-plugin-list — Created 02:16 UTC and released in the same minute: "Initial public release: opencode-plugin-list v0.2.2" ([commit](https://github.com/wink-/opencode-plugin-list/commit/9007e18dfe)) — a plugins dialog for OpenCode Desktop whose /plugins command lists installed server plugins. — opencode-plugin-list · [repo](https://github.com/wink-/opencode-plugin-list)
- opencode-free-models: rotation telemetry lands — Five Oracle Lab commits: the feature ("feat: rotation telemetry for opencode-free-models", [e80c88a592](https://github.com/wink-/opencode-free-models/commit/e80c88a592)), status/tool event wiring with tests, extraAgents routed through the free-model rotation, and a PASS eval recorded for the whole stack. — opencode-free-models · [commit](https://github.com/wink-/opencode-free-models/commit/e80c88a592)

### Rob's GitHub — Shipped & merged

daily-paper merged both of its pull requests in the window: [#28, seven corrections to the 2026-12-27 edition](https://github.com/wink-/daily-paper/pulls/28) (opened 13:20 UTC, merged 13:30:03) and [#29, the prompt's figure-and-source pairing rules](https://github.com/wink-/daily-paper/pulls/29) (opened 13:24, merged 13:30:09) — opened by wink-, carrying Oracle Lab's commits. Around them, Oracle Newsroom restyled the brief in the Common Ledger design system ([df33a5f839](https://github.com/wink-/daily-paper/commit/df33a5f839)) and held the style test to the new accent token ([1b1469a215](https://github.com/wink-/daily-paper/commit/1b1469a215)), while github-actions[bot] rebuilt feed.xml and the files for agents ([dda889139c](https://github.com/wink-/daily-paper/commit/dda889139c)). opencode-model-failover recorded its eval pass and reconciled its stage with the homepc deployment ([c89be9b956](https://github.com/wink-/opencode-model-failover/commit/c89be9b956)); opencode-lab-guard recorded Windows path support and a PASS eval ([c9b7004aa5](https://github.com/wink-/opencode-lab-guard/commit/c9b7004aa5)).

### Rob's GitHub — Open threads & next

No issues were opened on any of the account's public repositories in the window. Elsewhere, the account opened one issue in another organization's public repository: [a feature request to expose the installed GUI plugin inventory to plugins](https://github.com/anomalyco/opencode/issues/76665) (anomalyco/opencode #76665, opened 2026-12-27 at 17:30 UTC, open); no pull request was opened outside the account's own repositories. Attribution across the 39 commits: Rob Winkky 24, Oracle Lab 10, Oracle Newsroom 3, wink- 1, github-actions[bot] 1. One archive commit by wink-: "Bookmarks for 2026-12-27 (5 posts)" ([0382061e7a](https://github.com/wink-/Twitter-bookmarks/commit/0382061e7a)) — the archive this edition's bookmarks half reads. The plugins' eval logs say PASS; the lab's own gates, not this paper, decide what promotion looks like next.

## From the Bookmarks

### Themes

1. Speedup claims outrun their artifacts — 495×, 978× and a screenshot bake-off arrive in one archive, and not one card links a thing a worktree can run. ([1](https://wink-.github.io/daily-paper/2026-12-28.html#bm-01), [2](https://wink-.github.io/daily-paper/2026-12-28.html#bm-02), [3](https://wink-.github.io/daily-paper/2026-12-28.html#bm-03))
2. FTLC advances by drip-feed — a tease, an amplification, then a versioned release with a Windows build; still no repository to clone. ([1](https://wink-.github.io/daily-paper/2026-12-28.html#bm-01), [2](https://wink-.github.io/daily-paper/2026-12-28.html#bm-02), [4](https://wink-.github.io/daily-paper/2026-12-28.html#bm-04))
3. Bench over belief — from a Blood compiler comparison to a $6 ESP32 pulling checksum-verified satellite tables, the feed's instinct is to measure, not market. ([3](https://wink-.github.io/daily-paper/2026-12-28.html#bm-03), [5](https://wink-.github.io/daily-paper/2026-12-28.html#bm-05))

### Every card

Verdicts: 0 Test · 4 Watch · 0 Adopt · 1 Park

Tags: blood

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #04 | [@RysanaFTLC](https://x.com/RysanaFTLC/status/2137114352473833608) | FTLC 0.4.27 is out now, with a Windows build | release | — | Watch | [claim] FTLC 0.4.27 ships a Windows build [ours] re-check when the release is downloadable |
| #03 | [@LukeParkerDev](https://x.com/LukeParkerDev/status/2136971299205591238) | Massive Blood project sent in; pulse vs the stock compiler, substance in the image | showcase blood | 🖼1 | Watch | [claim] community Blood beats the stock compiler [ours] re-check when numbers land as text |
| #01 | [@jrysana](https://x.com/jrysana/status/2137224166537642322) | Teases a 495× faster Rust compiler, asks if promoting it is ethical | opinion | — | Watch | [claim] 495× compiler teased, no artifact [ours] re-check when FTLC publishes a repository |
| #02 | [@jrysana](https://x.com/jrysana/status/2136969374892179501) | Quote: a Rust-to-FTLC rewrite took 45 minutes and claims a 978× speedup | opinion | — | Watch | [claim] 978× rewrite by a third party [ours] re-check when FTLC publishes rerunnable benchmarks |
| #05 | [@keven_ink](https://x.com/keven_ink/status/2136511232135815276) | A $6 ESP32 and an old tablet become a wideband radio receiver | hardware | 🖼2 | Park | — |

### Threads to Watch

- FTLC (cards [01](https://wink-.github.io/daily-paper/2026-12-28.html#bm-01), [02](https://wink-.github.io/daily-paper/2026-12-28.html#bm-02), [04](https://wink-.github.io/daily-paper/2026-12-28.html#bm-04)): a tease on Dec 27, an amplified third-party claim the night before, and a versioned release the same morning — re-check when FTLC publishes a repository or a downloadable 0.4.27 build.
- Blood outside the lab (card [03](https://wink-.github.io/daily-paper/2026-12-28.html#bm-03)): the poster comparing pulse to the stock compiler shares a name, and a Blood-tooling habit, with the Luke Parker who created anomalyco's blood-discord-bot inside this window — re-check when the comparison lands as text and gives blood-forge a community number to race.
- The screenshot economy (cards [01](https://wink-.github.io/daily-paper/2026-12-28.html#bm-01), [02](https://wink-.github.io/daily-paper/2026-12-28.html#bm-02), [03](https://wink-.github.io/daily-paper/2026-12-28.html#bm-03)): three speed claims, zero rerunnable links — re-check when any of the three posters publishes a benchmark a worktree can run.

## Lab angles: try next


No test today: the archive's three speed claims — 495×, 978× and a compiler bake-off — name no artifact a worktree can run, and the watch rows above say what to wait for.

## Editor's Note

The day's lesson is reversibility. OpenCode merged five model-switch fixes and undid them within three minutes rather than letting them ride overnight — that is what treating a rolling dependency with respect looks like, and the lab's failover plugin lives downstream of exactly that seam. Laravel's maintainer landed the same features in two language ports inside one window so neither drifts. And the bookmark feed spent another morning shipping speed claims as screenshots; believe none of them until a worktree can run one.

Method: one window, 2026-12-27T12:00:03Z to 2026-12-28T12:00:03Z UTC. Every organization listing paginated to exhaustion (anomalyco 117, vercel 248, laravel 176, wink- 123 public repositories); every candidate repository scanned per endpoint with the window's ends applied — commits on the default branch, pull requests by created_at and merged_at, issues by created_at, releases by published_at; commits, merged and releases are sums of the table columns, counted once. Pull-requests-opened and issues-opened lines are the search API's org totals: the org-qualified search with a full-timestamp range returned broken totals today (org:anomalyco is:pr gave 1), so the totals come from user:-qualified searches cross-checked against repo-scoped searches that matched the per-repository counts exactly (tear 29, darkline 56, blood 646). What those totals count beyond the tables: anomalyco — blood-benchmarks 1 PR, bpack 2 PRs and 2 issues, deadbolt 3 PRs, opentui 1 PR and 2 issues, strobe 1 PR, terminal-control 1 PR, thorn 3 issues; vercel — academy-starters 1 PR and 1 issue, acp-handler 1, examples 1, nft 5, serve-handler 1 PR and 1 issue, streamdown 3, swr 2 PRs and 1 issue, vercel 1; laravel — none, the search totals equal the table sums. Laravel's and Vercel's pushed-in-the-window figures count repositories with in-window activity: mcp and vercel-rs were pushed in the window but idle on their default branches, so they take no row and are named in What to Watch. Rob's half covers his public repositories only: 123 in the listing, 20 forks excluded, and one issue opened elsewhere, named under open threads. Bookmarks read with scripts/parse_cards.py from the 2026-12-27 archive — the edition date's archive was not yet posted — 5 cards, every card read including quotes, no media loaded or described beyond what the archive says. Every issue and pull request called open, closed or merged above was re-read for its state at publication time. No figure is a partial count.
