# The Daily Paper — January 1, 2027

**Blood shipped twice in one window and raised the floor under every checkout**

*v0.0.29 sealed types and moved the checkout floor to 0.0.29; v0.0.30 landed hours later — while baku, deadbolt and bloodshot re-pinned underneath, and the nightly experiments still record compiler 0.0.22.*

_The language the lab compiles against_

Edition: https://wink-.github.io/daily-paper/2027-01-01.html · Data: https://wink-.github.io/daily-paper/data/2027-01-01.json

Window: Dec 31, 12:00:14 UTC → Jan 1, 12:00:14 UTC

The two releases are the day's spine. [v0.0.29](https://github.com/anomalyco/blood/releases/tag/v0.0.29) (published 20:45 UTC) adds bare @sealed with stricter impl visibility, scopes blood check, test and build to per-package store heads, and ships std.Log.Sim plus three new first-party packages — s3.sigv4, epub and bibtex. Its notes also move OLDEST_CHECKOUT_PIN "from 0.0.26 to 0.0.29", with 365 migration rules behind blood rewrite — 103 automatic renames, 262 notes to read. [v0.0.30](https://github.com/anomalyco/blood/releases/tag/v0.0.30) followed at 02:42 UTC.

The ecosystem re-pinned inside the same window. Baku rewrote its remaining Rust control plane in pure Blood 0.0.28 ([#754](https://github.com/anomalyco/baku/pull/754)) and swapped its transport for the org's own blood-p2p ([#756](https://github.com/anomalyco/baku/pull/756)); deadbolt merged "Replace the Rust app with the Blood rewrite" ([#535](https://github.com/anomalyco/deadbolt/pull/535)); bloodshot's toolchain bump to 0.0.30 ([#1321](https://github.com/anomalyco/bloodshot/pull/1321)) merged at 03:37 UTC, under an hour after 0.0.30 published. A new sound engine, blood-sound, appeared and targeted 0.0.29 the morning it was born.

For us: the nightly experiments record compiler 0.0.22, now seven versions behind the train that raised the floor. The checkout-floor refusal is measurable cheaply — the test below calibrates it before anyone migrates in anger. Watch the pin gap widen or close: it is the single best number for how fast this language is moving under its own users.

## Signals for us

- Motion [claim] Blood published v0.0.29 and v0.0.30 in one window and raised OLDEST_CHECKOUT_PIN from 0.0.26 to 0.0.29. [ours] the compiler the nightlies pin, 0.0.22, sits below both floors; re-check when a Nightly Blood card names a newer pin. [v0.0.30](https://github.com/anomalyco/blood/releases/tag/v0.0.30)
- Convergence [claim] Blood's notes add s3.sigv4, epub and bibtex while two posters argue the stdlib should swallow the boring libraries. [ours] independent posts, same direction, same week: the moat widens by release. [card 3](https://x.com/kitlangton/status/2138741950073422185)
- Use [claim] eve merges parent-seen URL grants down to local subagents for web_fetch. [ours] the seen-URL dedup our browse flows glue by hand, shipped in a harness. [eve #8471](https://github.com/vercel/eve/pull/8471)
- Motion [claim] opencode refreshed its models.dev catalogs the morning models.dev merged 86 provider pulls, most of them the automated catalog syncs. [ours] model metadata reaches our tools in hours; re-check when the next launch's price row lands. [opencode #77697](https://github.com/anomalyco/opencode/pull/77697)
- Price [claim] a frontier lab's chief confirms one person reset rate limits by hand, then apologized. [ours] usage ceilings are policy, not physics; assume they move. [card 16](https://x.com/thsottiaux/status/2138488687654748540)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 123 public repositories · 29 pushed in the window · 1 new (blood-sound)
- 1641 commits on default branches · 1411 pull requests merged · 47 releases
- 1635 pull requests opened organization-wide · 1004 issues opened organization-wide

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood · README](https://github.com/anomalyco/blood) | 555 | 569 | 555 | 242 | 2 |
| [switchblade](https://github.com/anomalyco/switchblade) | 178 | 194 | 193 | 383 | 15 |
| [opencode](https://github.com/anomalyco/opencode) | 75 | 148 | 75 | 96 | 0 |
| [blood-sound · README](https://github.com/anomalyco/blood-sound) | 84 | 89 | 83 | 24 | 2 |
| [models.dev](https://github.com/anomalyco/models.dev) | 86 | 94 | 86 | 15 | 0 |
| [rune](https://github.com/anomalyco/rune) | 72 | 70 | 72 | 57 | 0 |
| [hex · README](https://github.com/anomalyco/hex) | 17 | 94 | 85 | 33 | 0 |
| [bloodshot · README](https://github.com/anomalyco/bloodshot) | 34 | 76 | 34 | 41 | 1 |
| [bleed · README](https://github.com/anomalyco/bleed) | 151 | 0 | 0 | 26 | 3 |
| [tear](https://github.com/anomalyco/tear) | 54 | 47 | 54 | 16 | 0 |
| [darkline](https://github.com/anomalyco/darkline) | 31 | 55 | 41 | 9 | 12 |
| [deadbolt · README](https://github.com/anomalyco/deadbolt) | 130 | 2 | 2 | 1 | 0 |
| [blood-web · README](https://github.com/anomalyco/blood-web) | 29 | 32 | 29 | 27 | 0 |
| [opencode-mobile · README](https://github.com/anomalyco/opencode-mobile) | 33 | 34 | 33 | 5 | 4 |
| [crypt](https://github.com/anomalyco/crypt) | 22 | 22 | 22 | 10 | 4 |
| [isocast](https://github.com/anomalyco/isocast) | 9 | 52 | 0 | 1 | 1 |
| [baku](https://github.com/anomalyco/baku) | 8 | 13 | 8 | 5 | 0 |
| [blood-p2p](https://github.com/anomalyco/blood-p2p) | 8 | 9 | 8 | 2 | 3 |
| [spaceman](https://github.com/anomalyco/spaceman) | 3 | 10 | 10 | 2 | 0 |
| [witness](https://github.com/anomalyco/witness) | 21 | 0 | 0 | 0 | 0 |
| [nightmail](https://github.com/anomalyco/nightmail) | 6 | 5 | 6 | 1 | 0 |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 18 | 1 | 0 | 0 | 0 |
| [browse](https://github.com/anomalyco/browse) | 5 | 5 | 5 | 3 | 0 |
| [blood-benchmarks · README](https://github.com/anomalyco/blood-benchmarks) | 5 | 2 | 5 | 1 | 0 |
| [psychoscript](https://github.com/anomalyco/psychoscript) | 3 | 4 | 3 | 3 | 0 |
| [wrath](https://github.com/anomalyco/wrath) | 1 | 3 | 1 | 0 | 0 |
| [thorn](https://github.com/anomalyco/thorn) | 1 | 1 | 1 | 0 | 0 |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | 0 | 0 | 0 | 0 |
| [blood-watch](https://github.com/anomalyco/blood-watch) | 0 | 1 | 0 | 0 | 0 |

### Anomaly Watch — OpenCode & Rune

- OpenCode Desktop opens a bridge to MCP Apps — Merged at 10:26 and 10:21 UTC: Desktop now accepts ui/message and ui/update-model-context from MCP Apps ([#77948](https://github.com/anomalyco/opencode/pull/77948)), and refreshes Claude Agent models when Claude Code is upgraded while running ([#77946](https://github.com/anomalyco/opencode/pull/77946)). Two open pulls extend the surfaces around it: a tool-dedup-guard plugin for within-turn call repetition ([#77935](https://github.com/anomalyco/opencode/pull/77935)) and a TUI command to open the current session in the web interface ([#77964](https://github.com/anomalyco/opencode/pull/77964)). — anomalyco/opencode · [PR](https://github.com/anomalyco/opencode/pull/77948) — Why it matters: MCP Apps reaching Desktop's UI is the agent-UI seam our console glue sits on, and the dedup-guard pull is a plugin pattern we could adopt wholesale.
- Rune feeds its popups, selection and text stacks — 72 commits, 72 merges: popups expose clock, memory clipboard and a11y JSON on PopupHost ([#13926](https://github.com/anomalyco/rune/pull/13926)), selection gains El::selection_drag_image for OS text drag-out ([#13928](https://github.com/anomalyco/rune/pull/13928)), and two render fixes land — sliver AAA masks skipped while a fill outline changes ([#13935](https://github.com/anomalyco/rune/pull/13935)) and unseen-layer cache eviction ([#13934](https://github.com/anomalyco/rune/pull/13934)). Two web-text issues opened and since closed in the window: kerning landing on the wrong glyph ([#13936](https://github.com/anomalyco/rune/issues/13936)) and macOS System font widths on 2x displays ([#13937](https://github.com/anomalyco/rune/issues/13937)). — anomalyco/rune · [PR](https://github.com/anomalyco/rune/pull/13926) — Why it matters: Rune is the UI layer Hex, Desktop and the blood-web siblings ride; the web-text issues are the portability bugs our own Rune experiments would hit first.

### Anomaly Watch — Releases & PRs

The window's 47 releases come from ten repositories: switchblade 15 (v0.1.25 through [v0.1.39](https://github.com/anomalyco/switchblade/releases/tag/v0.1.39)), darkline 12 ([v1.9.17](https://github.com/anomalyco/darkline/releases/tag/v1.9.17) through [v1.10.7](https://github.com/anomalyco/darkline/releases/tag/v1.10.7) plus two iOS betas), opencode-mobile 4 ([two iOS](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.600.0), [two Android](https://github.com/anomalyco/opencode-mobile/releases/tag/android%2Fv0.9.22)), crypt 4 ([v0.3.5](https://github.com/anomalyco/crypt/releases/tag/v0.3.5) through [v0.3.8](https://github.com/anomalyco/crypt/releases/tag/v0.3.8)), bleed 3 (desktop alphas through [alpha.14](https://github.com/anomalyco/bleed/releases/tag/v0.1.0-alpha.14)), blood-p2p 3 ([v0.3.0](https://github.com/anomalyco/blood-p2p/releases/tag/v0.3.0) through [v0.4.1](https://github.com/anomalyco/blood-p2p/releases/tag/v0.4.1), after a security-audit sweep), blood-sound 2 ([v0.1.1](https://github.com/anomalyco/blood-sound/releases/tag/v0.1.1) and [v0.2.0](https://github.com/anomalyco/blood-sound/releases/tag/v0.2.0), within hours of the repository's creation, v0.2.0 targeting Blood 0.0.29), blood 2 ([v0.0.29](https://github.com/anomalyco/blood/releases/tag/v0.0.29), [v0.0.30](https://github.com/anomalyco/blood/releases/tag/v0.0.30)), bloodshot 1 ([v0.1.2](https://github.com/anomalyco/bloodshot/releases/tag/v0.1.2)) and isocast 1 ([0.0.19 Alpha](https://github.com/anomalyco/isocast/releases/tag/v0.0.19)). Merges ran at blood's squash cadence: 1411 pull requests merged organization-wide, 555 of them in blood.

### Anomaly Watch — Tools & Libraries

- tear teaches its hosts Windows and Cloudflare manners — 54 commits, 54 merges: serve a WebSocket the Worker accepted itself under cloudflare() ([#619](https://github.com/anomalyco/tear/pull/619)), call onmessage and the other handler properties and close cleanly ([#623](https://github.com/anomalyco/tear/pull/623)), refuse statically linked programs the shim cannot load ([#617](https://github.com/anomalyco/tear/pull/617)), and print PowerShell-ready replay commands on Windows ([#611](https://github.com/anomalyco/tear/pull/611), [#613](https://github.com/anomalyco/tear/pull/613), [#612](https://github.com/anomalyco/tear/pull/612)). Open: esbuild dies with SIGSYS under the Linux shim ([#609](https://github.com/anomalyco/tear/issues/609)) and cloudflare() WebSockets ignore onmessage in three smaller ways ([#622](https://github.com/anomalyco/tear/issues/622)). — anomalyco/tear · [PR](https://github.com/anomalyco/tear/pull/619) — Why it matters: the js and pbt hosts baku's farm suites run on; its Windows and Cloudflare fixes are ours when we next replay there.
- models.dev: three new providers queue, the catalogs sync themselves — 94 provider pull requests opened, 86 merged, most of them the automated catalog syncs (OpenRouter, NanoGPT, Hugging Face and more) — while three new providers queue: Raconasu AI with a DeepSeek V4.1 Flash route ([#18599](https://github.com/anomalyco/models.dev/pull/18599)), Inferway with 29 Chat Completions models ([#18600](https://github.com/anomalyco/models.dev/pull/18600)) and abliterated coralbricks families ([#18598](https://github.com/anomalyco/models.dev/pull/18598)). Open issues: a missing Agnes 3.1 row ([#18601](https://github.com/anomalyco/models.dev/issues/18601)) and corrected reasoning and tool-choice values for six OpenAI, OpenCode and Codex models ([#18572](https://github.com/anomalyco/models.dev/issues/18572)). — anomalyco/models.dev · [PR](https://github.com/anomalyco/models.dev/pull/18600) — Why it matters: the catalog our model tests read before anything else; a new model's row now lands within hours, and this edition's Grok 5 watch below rides the same lane.

### Anomaly Watch — Upstream for Our Lab

- Baku rewrites its control plane and drops its last Rust transport — The remaining Rust control plane was rewritten in pure Blood 0.0.28 ([#754](https://github.com/anomalyco/baku/pull/754), merged 20:28 UTC) and ba-iroh-transport was replaced with the org's own pure-Blood blood-p2p ([#756](https://github.com/anomalyco/baku/pull/756)), while arbitrary timeouts, caps and silent clamps were removed across engine and control plane ([#761](https://github.com/anomalyco/baku/pull/761)) and the agents docs now forbid them ([#759](https://github.com/anomalyco/baku/pull/759)). Fluid v2 cache compression followed ([#764](https://github.com/anomalyco/baku/pull/764)). Open: the bundled Baku skill pins Blood 0.0.26 but ba run requires 0.0.28 ([#760](https://github.com/anomalyco/baku/issues/760)). — anomalyco/baku · [PR](https://github.com/anomalyco/baku/pull/754) — Why it matters: the agent-first 3D suite is the lab's upstream for Blood-on-metal apps, and its no-timeouts doctrine mirrors the lab's own agent rules.
- Deadbolt swaps its Rust app for a Blood rewrite — 130 commits and 12 README revisions in one window: "Replace the Rust app with the Blood rewrite" ([#535](https://github.com/anomalyco/deadbolt/pull/535)) and "Blood v0.0.28, fold Kit's open work, Windows CI" ([#536](https://github.com/anomalyco/deadbolt/pull/536)) merged, the README lists the macOS side as "[Touch ID helper (macos/enclave) and AutoFill provider (macos/autofill), both Blood](https://github.com/anomalyco/deadbolt/blob/b7ada0aa1627a4f2929872bca0194ab9f6ef04de/README.md)", and grew self-host docs ([c31b8724](https://github.com/anomalyco/deadbolt/commit/c31b872442d435b1cc42c41bb6fa7305131d25f1)) and crypto backend rules. Open issue: post-quantum SSH keys ([#537](https://github.com/anomalyco/deadbolt/issues/537)). — anomalyco/deadbolt · [PR](https://github.com/anomalyco/deadbolt/pull/535) — Why it matters: another production app crossing the same Rust-to-Blood line baku crossed; the pattern is now routine, and deadbolt's e2e cores (iOS and Android joining) show the rewrite keeping its surfaces.
- blood-web grows a CLI and a diagram engine — "add pure-Blood blood-web CLI (build, dev, new)" ([#183](https://github.com/anomalyco/blood-web/pull/183)), @derive(web.Route) with web.http.route ([#182](https://github.com/anomalyco/blood-web/pull/182)), auto_page and serve_assets ([#181](https://github.com/anomalyco/blood-web/pull/181)), and the shared animated diagram engine promoted to web.docs.diagram ([#191](https://github.com/anomalyco/blood-web/pull/191)). Eleven README revisions trace the pace. — anomalyco/blood-web · [PR](https://github.com/anomalyco/blood-web/pull/183) — Why it matters: this is the stack the nightly experiments compile against; a one-command new lowers the cost of the next scratch app.

### Anomaly Watch — What to Watch

- hex moves its speech stack: dictation text processing shared across platforms ([#5061](https://github.com/anomalyco/hex/pull/5061), merged) and completed speech windows decoded before stop on iOS ([#5086](https://github.com/anomalyco/hex/pull/5086), merged), with an open device-report gap in Speech engine Auto ([#5096](https://github.com/anomalyco/hex/issues/5096)) — re-check when the mobile dictation pull ([#5095](https://github.com/anomalyco/hex/pull/5095)) merges.
- witness pushed 21 commits straight to main with no pull requests — camera-state polish and truthful drawing; the direct-push train is its own process to watch.
- homebrew-tap bumped bottles 18 times — switchblade 0.1.25 through 0.1.39, blood 0.0.29 and 0.0.30, bloodshot 0.1.2 — and queued "allow brew readall on Intel macOS for thermite and switchblade" ([#51](https://github.com/anomalyco/homebrew-tap/pull/51), open); blood-watch queued "skip unloaded, padded, oversized, and excluded repos" ([#15](https://github.com/anomalyco/blood-watch/pull/15), open).
- Outside the table: tree-sitter-blood's grammar chases v0.0.29 (pull [#2](https://github.com/anomalyco/tree-sitter-blood/pull/2) and issue [#1](https://github.com/anomalyco/tree-sitter-blood/issues/1), both open), opentui took a Windows Terminal width fix for Indic text ([#2347](https://github.com/anomalyco/opentui/pull/2347), open), and thorn-packages queued a macOS rust-objcopy link fix ([#7](https://github.com/anomalyco/thorn-packages/pull/7), open).

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 12 curated repositories in the watchlist · 0 new since 2026-12-29 · 10 pushed in the window
- 56 commits on default branches · 89 pull requests opened · 58 merged · 20 issues opened · 7 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [eve](https://github.com/vercel/eve) | 17 | 16 | 18 | 11 | 2 |
| [chat](https://github.com/vercel/chat) | 19 | 22 | 19 | 0 | 0 |
| [ai](https://github.com/vercel/ai) | 2 | 21 | 4 | 7 | 3 |
| [next.js](https://github.com/vercel/next.js) | 4 | 18 | 3 | 2 | 1 |
| [vercel-plugin](https://github.com/vercel/vercel-plugin) | 7 | 1 | 7 | 0 | 0 |
| [board](https://github.com/vercel/board) | 1 | 8 | 1 | 0 | 0 |
| [workflow](https://github.com/vercel/workflow) | 3 | 2 | 3 | 0 | 1 |
| [turborepo](https://github.com/vercel/turborepo) | 2 | 0 | 2 | 0 | 0 |
| [sandbox](https://github.com/vercel/sandbox) | 1 | 0 | 1 | 0 | 0 |
| [sdk](https://github.com/vercel/sdk) | 0 | 1 | 0 | 0 | 0 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- Next.js cuts canary.42 with federation fixes — [canary.42](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.42) (23:44 UTC, a prerelease as the API lists it) carries the React 18 webpack federation fixture fix ([#103797](https://github.com/vercel/next.js/pull/103797)), classic Turbopack Module Federation compatibility ([#103814](https://github.com/vercel/next.js/pull/103814)) and parallel SST writes in turbo-persistence ([#104031](https://github.com/vercel/next.js/pull/104031)) — all read from the release's own notes. [#103932](https://github.com/vercel/next.js/pull/103932), a next-swc cold-crate size optimization, merged after that cut and is in no canary yet. Open: a build hang when a loader runs inside importModule ([#104060](https://github.com/vercel/next.js/issues/104060)); closed: Turbopack eating 20 GB of RAM ([#104062](https://github.com/vercel/next.js/issues/104062)). — vercel/next.js · [PR](https://github.com/vercel/next.js/pull/103814) — Why it matters: the module-federation work is the multiplayer-app lane; the loader hang is the kind of build bug that blocks an upgrade day.
- Turborepo replaces two parsers with one each — Both merges are parser work: the aqua registry stack replaced with a compact catalog parser ([#16044](https://github.com/vercel/turborepo/pull/16044)) and Yarn Berry lockfiles read with one parser ([#16051](https://github.com/vercel/turborepo/pull/16051)). — vercel/turborepo · [PR](https://github.com/vercel/turborepo/pull/16044) — Why it matters: registry and lockfile parsing is supply-chain surface; fewer parsers, fewer surprises.
- The AI SDK ships an OpenCode harness on its train — Two of the four merges are Deepgram voice-name work — accept full voice names and default an omitted voice ([#26970](https://github.com/vercel/ai/pull/26970)) with its backport ([#26971](https://github.com/vercel/ai/pull/26971)); the other two are Version Packages trains. Those trains published three packages, among them [@ai-sdk/harness-opencode@2.0.18](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.18) — an OpenCode harness riding the SDK's release train. Open issues that touch agent runs: generateVideo placing a second paid order when one status check fails ([#26987](https://github.com/vercel/ai/issues/26987)) and cosineSimilarity overflowing to NaN at large magnitudes ([#26988](https://github.com/vercel/ai/issues/26988)). — vercel/ai · [PR](https://github.com/vercel/ai/pull/26970) — Why it matters: the host our plugins run in, published as an SDK harness package; the double-order bug is the paid-API failure mode to design against.

### Vercel Watch — Releases & PRs

All 7 releases from the tracked set, named: eve two — [eve@1.33.0](https://github.com/vercel/eve/releases/tag/eve%401.33.0) (its notes lead with scheduleToolCalls in defineHarness(), the eve coding skill in the npm package, and createSlackThreadFacade) and [@eve/board@0.8.0](https://github.com/vercel/eve/releases/tag/%40eve%2Fboard%400.8.0), both published about two minutes after the Version Packages merge ([#8439](https://github.com/vercel/eve/pull/8439)); ai three — [@ai-sdk/deepgram@3.1.74](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fdeepgram%403.1.74), [@ai-sdk/deepgram@2.1.3](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fdeepgram%402.1.3) and [@ai-sdk/harness-opencode@2.0.18](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.18); next.js one — [v16.6.0-canary.42](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.42), a prerelease; workflow one — [workflow@5.13.3](https://github.com/vercel/workflow/releases/tag/workflow%405.13.3). The merged-pull count that goes with eve's release is the API's in-window count for that repository: 18.

### Vercel Watch — Tools & Libraries

- eve serializes its tool calls and closes AST blind spots — scheduleToolCalls became a defineHarness stage ([#8351](https://github.com/vercel/eve/pull/8351)); Rule 19 and Rule 94 AST blind spots closed ([#8308](https://github.com/vercel/eve/pull/8308)); the compilation/lowering phase DAG is enforced with SCCs shattered ([#8305](https://github.com/vercel/eve/pull/8305), [#8304](https://github.com/vercel/eve/pull/8304), [#8306](https://github.com/vercel/eve/pull/8306)); board gained a cancel_task tool with scope and idempotency handling ([#8360](https://github.com/vercel/eve/pull/8360)); and web_fetch parent-seen URL grants now transfer to local subagents ([#8471](https://github.com/vercel/eve/pull/8471), [#8470](https://github.com/vercel/eve/pull/8470)). Open: Code Mode bash throwing InvalidToolOutput when it runs past 120 seconds ([#8472](https://github.com/vercel/eve/issues/8472)). — vercel/eve · [PR](https://github.com/vercel/eve/pull/8351) — Why it matters: the harness seams — scheduling, approval, seen-URL state — are the same seams our plugins wrap by hand.
- chat SDK ships repository-scoped GitHub Tools for bots — 19 commits, 19 merges: create-chat-sdk offers repository-scoped GitHub Tools for AI bots ([#1454](https://github.com/vercel/chat/pull/1454), merged 08:17 UTC), GitHub threads now carry issue URL, labels and assignees in fetchThread metadata ([#1461](https://github.com/vercel/chat/pull/1461)), the homepage card shows npm i sandbox ([#1455](https://github.com/vercel/chat/pull/1455)), and a run of Slack fixes landed — emoji in input labels ([#1464](https://github.com/vercel/chat/pull/1464)), modal select limits ([#1463](https://github.com/vercel/chat/pull/1463)), disabled card buttons ([#1458](https://github.com/vercel/chat/pull/1458)). — vercel/chat · [PR](https://github.com/vercel/chat/pull/1454) — Why it matters: agents reading a repository through the chat SDK is the notification-relay pattern our opencode glue approximates.

vercel-plugin's seven skills-resync pulls merged within hours of upstream doc changes; board merged its pnpm 12.31.0 upgrade ([#1185](https://github.com/vercel/board/pull/1185)) and queued pulls for CLI answer-before-load ([#1188](https://github.com/vercel/board/pull/1188)), indexed channels ([#1191](https://github.com/vercel/board/pull/1191)), thread cursors ([#1192](https://github.com/vercel/board/pull/1192)), canonical events ([#1190](https://github.com/vercel/board/pull/1190)), noSync absorption ([#1193](https://github.com/vercel/board/pull/1193)) and memoized grants ([#1194](https://github.com/vercel/board/pull/1194), draft), all open; sandbox added an android-on-sandboxes skill ([#597](https://github.com/vercel/sandbox/pull/597), merged); workflow upgraded Nitro to 3.0.26123000 ([#6298](https://github.com/vercel/workflow/pull/6298)) and gave the sveltekit flow handler its own function and queue trigger ([#6296](https://github.com/vercel/workflow/pull/6296)); sdk's routine generated update queued ([#487](https://github.com/vercel/sdk/pull/487), open).

### Vercel Watch — Leading edge for us

The signal is packaging. The SDK's train carried [an OpenCode harness package](https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fharness-opencode%402.0.18); eve's notes lead with a scheduleToolCalls stage and its coding skill linked from the npm package; chat's SDK now hands bots repository-scoped GitHub Tools. If the harness package does what its name says, the host our plugins run in is becoming a first-class SDK target — our inference from the names and the release notes, not yet checked against docs beyond them. The lab's own skills-in-package pattern has two big precedents now; reading the harness package's README is the cheap next step before anyone proposes a test.

### Vercel Watch — What to Watch

- next.js's loader-hang issue ([#104060](https://github.com/vercel/next.js/issues/104060), open) — re-check when the fix merges into a canary.
- board's perf cluster ([#1188](https://github.com/vercel/board/pull/1188), [#1191](https://github.com/vercel/board/pull/1191), [#1192](https://github.com/vercel/board/pull/1192), [#1190](https://github.com/vercel/board/pull/1190), [#1193](https://github.com/vercel/board/pull/1193), [#1194](https://github.com/vercel/board/pull/1194), all open) — re-check when the batch merges.
- eve's drafts — build inlining ([#8477](https://github.com/vercel/eve/pull/8477)), onSettle delivery ([#8476](https://github.com/vercel/eve/pull/8476)), reopened child sessions ([#8469](https://github.com/vercel/eve/pull/8469)) — re-check when one leaves draft.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 18 curated repositories in the watchlist · 0 new since 2026-12-29 · 5 pushed in the window
- 1 commit on default branches · 5 pull requests opened · 1 merged · 0 issues opened · 0 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [ai](https://github.com/laravel/ai) | 1 | 1 | 1 | 0 | 0 |
| [baton](https://github.com/laravel/baton) | 0 | 1 | 0 | 0 | 0 |
| [boost](https://github.com/laravel/boost) | 0 | 1 | 0 | 0 | 0 |
| [cloud-cli](https://github.com/laravel/cloud-cli) | 0 | 1 | 0 | 0 | 0 |
| [mcp](https://github.com/laravel/mcp) | 0 | 1 | 0 | 0 | 0 |

### Laravel Watch — Framework & Core Packages

A quiet night for the core: framework, go-framework, cashier-stripe, docs, horizon, nightwatch, octane, passport, pulse, reverb, rust-framework, sanctum and telescope all had no push in the window — thirteen of the eighteen tracked repositories, an honest zero.

### Laravel Watch — Releases & PRs

No releases from the tracked set in the window. Five pull requests opened, one merged: laravel/ai's "Keep failed tool calls failed when hydrating Vercel UI messages" ([#1332](https://github.com/laravel/ai/pull/1332)) merged at 06:47 UTC — yesterday's edition found it open, today it is in.

### Laravel Watch — Tools & Libraries

Three repositories queued the same draft the same morning — "Move the review skill to review-pull-request": laravel/ai ([#1333](https://github.com/laravel/ai/pull/1333)), boost ([#1137](https://github.com/laravel/boost/pull/1137)) and mcp ([#456](https://github.com/laravel/mcp/pull/456)), all drafts by one author. cloud-cli took a display fix showing Laravel MySQL, RDS, Valkey and ElastiCache storage in GiB ([#142](https://github.com/laravel/cloud-cli/pull/142), open); baton a minimatch bump ([#35](https://github.com/laravel/baton/pull/35), open).

### Laravel Watch — For our Laravel app

One merge matters and it is small: laravel/ai now keeps failed tool calls failed when hydrating Vercel UI messages ([#1332](https://github.com/laravel/ai/pull/1332)) — exactly the class of state bug that surfaces as an agent confidently re-reading a failed call as if it had succeeded. The value lands at the next 1.x tag of the ai package; when we next touch our app's AI surface, the check is to hydrate a conversation holding a failed tool call and read what the model actually sees. The review-skill rename queued in three repositories will rename a skill our tooling might invoke by its old name — re-check when the first of the three merges.

### Laravel Watch — What to Watch

- framework had no push in the window; its seventeen-merge days of last week are the baseline — re-check when the next framework push lands.
- The review-skill rename queued in ai ([#1333](https://github.com/laravel/ai/pull/1333)), boost ([#1137](https://github.com/laravel/boost/pull/1137)) and mcp ([#456](https://github.com/laravel/mcp/pull/456)), all drafts — re-check when the first merges.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 126 public repositories in the listing; 21 forks, left out of every count
- 7 public repositories active in the window
- 22 commits on default branches · 8 pull requests opened, 2 merged · 0 issues opened · 4 releases
- Elsewhere: both searches answered, 0 pull requests or issues in public repositories that are not his

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood-forge · README](https://github.com/wink-/blood-forge) | 9 | 5 | 0 | 0 | 4 |
| [daily-paper](https://github.com/wink-/daily-paper) | 6 | 2 | 2 | 0 | 0 |
| [opencode-todos · README](https://github.com/wink-/opencode-todos) | 3 | 0 | 0 | 0 | 0 |
| [opencode-hardwire · README](https://github.com/wink-/opencode-hardwire) | 2 | 0 | 0 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |
| [opencode-worker-reporting · README](https://github.com/wink-/opencode-worker-reporting) | 1 | 0 | 0 | 0 | 0 |
| [opencode-session-handoff](https://github.com/wink-/opencode-session-handoff) | 0 | 1 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- blood-forge ships four times, topping out at v0.18.0 — [v0.17.1](https://github.com/wink-/blood-forge/releases/tag/v0.17.1), [v0.17.2](https://github.com/wink-/blood-forge/releases/tag/v0.17.2), [v0.17.3](https://github.com/wink-/blood-forge/releases/tag/v0.17.3) and [v0.18.0](https://github.com/wink-/blood-forge/releases/tag/v0.18.0) published between 14:49 UTC and 03:33; the v0.18.0 commit names "unified Build-It shopping lists, mechanical primitives, sliding/hold physics, Studio v2 Try-It & rack-and-pinion desk lift". Two pulls are open — weld-input rejection and joint safety checks ([#5](https://github.com/wink-/blood-forge/pull/5)), desk-lift clearances and Studio 3MF export ([#4](https://github.com/wink-/blood-forge/pull/4)) — while three earlier ones closed without merging ([#1](https://github.com/wink-/blood-forge/pull/1), [#2](https://github.com/wink-/blood-forge/pull/2), [#3](https://github.com/wink-/blood-forge/pull/3)). Eight of the nine commits carry Rob Winkky's name, one Antigravity's. — wink-/blood-forge · [v0.18.0](https://github.com/wink-/blood-forge/releases/tag/v0.18.0) — Why it matters: the forge is Rob's fastest-moving public project, and this window doubled its release cadence while closing out its verification-plan pulls.
- opencode-todos becomes the plugin's name, at 0.2.0 — Three Oracle Lab commits: the user-facing wording moved to "Todos" (0.1.8) and the plugin identity to opencode-todos (0.2.0), plus eval-log renames so log names with colons cannot break a Windows checkout of the repo. — wink-/opencode-todos · [0.2.0](https://github.com/wink-/opencode-todos/commit/050d8f9b76a94daff4bb1e14523cc4b8f4f5d697) — Why it matters: identity renames ripple through configs; anyone pinning the old plugin name should move with it.
- The plugin fleet: hardwire 0.2.1, worker reporting trusts successors — opencode-hardwire now opens its workbench tab only on /hardwire, never on its own (0.2.1), after pinning Hardwire 1.1.28 with a recorded upgrade check; opencode-worker-reporting learned to accept rotation successors of allowed coordinators behind an allowRotationSuccessors flag. — wink-/opencode-hardwire · [0.2.1](https://github.com/wink-/opencode-hardwire/commit/696845f8d75cf9106f6d091a385b267b548abc7e) — Why it matters: both are lab plumbing this paper's own nightly run depends on; rotation trust is the piece that survives a coordinator change.

### Rob's GitHub — Shipped & merged

- Both of the window's merged pulls are yesterday's paper: the six-fact correction to the 2026-12-31 edition ([#39](https://github.com/wink-/daily-paper/pull/39)) and the editor-prompt hardening on state verbs and release notes ([#40](https://github.com/wink-/daily-paper/pull/40)), merged at 13:34 UTC.
- Twitter-bookmarks posted the 2026-12-31 archive at 03:51 UTC under Rob's own name (wink-) — the 16 cards this edition reads below.
- Attribution across the 22 commits, by the name on each: Rob Winkky 10 (eight blood-forge, two daily-paper merges), Oracle Lab 6, Oracle Newsroom 3, Antigravity 1 (blood-forge), wink- 1 (the bookmarks archive), github-actions[bot] 1 (the feed rebuild).

### Rob's GitHub — Open threads & next

- Open: blood-forge [#5](https://github.com/wink-/blood-forge/pull/5) and [#4](https://github.com/wink-/blood-forge/pull/4); opencode-session-handoff [#3](https://github.com/wink-/opencode-session-handoff/pull/3) — "fix: keep the model variant, date the successor title, record the successor in the handoff (0.3.1)".
- Closed without merging: blood-forge [#1](https://github.com/wink-/blood-forge/pull/1), [#2](https://github.com/wink-/blood-forge/pull/2) and [#3](https://github.com/wink-/blood-forge/pull/3) — the planning and hardening pulls folded into the release commits instead.
- No issues were opened in Rob's public repositories in the window; both Elsewhere searches answered with zero hits outside his own account.
- The 2027-01-01 bookmarks archive was not posted at writing time; this edition reads the 2026-12-31 archive's 16 cards.

## Nightly Blood

- Trellis — Boolean algebra that proves every answer before printing it — A formula parses to postfix bytecode and a reduced ordered BDD; every command cross-checks its symbolic answer against an independent exhaustive truth-table evaluator on all 2^n rows before printing, verifies witnesses and counterexamples against both engines, and stamps results with an FNV-1a 64 checksum of the truth table. The evaluation records 10 Blood tests (5 VM unit, 2 VM property and 3 native, 32 seeds), 1,985 independent Python oracle checks with 0 failed, a 262,640-byte release binary from 2,115 lines of std-only Blood 0.0.22, and a 16-variable 4-queens solve at 0.09 s wall. — Tonight's seed: TERRITORY — constraint/lattice solvers and symbolic algebra; TWIST — every answer self-checks, proves or checksums itself. — For the lab's own logic: a zero-dependency CLI that proves two Boolean formulas equivalent — exit 0 or 1 with a concrete counterexample — the shape a flag-rule or permission-matrix check wants before an agent is allowed to believe it. — Take it past its docs' own limits — 16 variables, no dynamic reordering, queens only to n=4 — toward a small BDD package for Blood's ecosystem, with the semantic fingerprint as a checksum format for logic artifacts; the exhaustive self-check is the honest ceiling today, bounded at 65,536 rows by design. — Why it's wild: an answer is never printed on one engine's word: the postfix evaluator and the BDD must agree on every row, the independent Python oracle re-implements the whole thing and agreed on all 1,985 checks, and the negative pin control rejects a 0.0.19 toolchain. — Nightly free-agent experiment · 2027-01-01 · [Blood 0.0.22](https://github.com/anomalyco/blood)

## From the Bookmarks

### Themes

1. The stdlib swallows the stack Two posters argue the standard library should absorb the boring pieces the same week Blood's notes add s3.sigv4, epub and bibtex — while third parties build editors, simulators and audio engines on top. ([3](https://wink-.github.io/daily-paper/2027-01-01.html#bm-03), [6](https://wink-.github.io/daily-paper/2027-01-01.html#bm-06), [14](https://wink-.github.io/daily-paper/2027-01-01.html#bm-14))
2. Toolchains are the new headline An LLVM challenger is pitched the same week Blood ships twice; compiler claims are becoming marketing, so measure before repeating. ([2](https://wink-.github.io/daily-paper/2027-01-01.html#bm-02), [6](https://wink-.github.io/daily-paper/2027-01-01.html#bm-06))
3. Model loyalty dissolves A daily-driver switch to Grok 5 lands the same week a frontier lab apologizes for hand-reset rate limits; defaults are decisions now. ([15](https://wink-.github.io/daily-paper/2027-01-01.html#bm-15), [16](https://wink-.github.io/daily-paper/2027-01-01.html#bm-16))
4. Agents furnish their own rooms A factory swarm in sandboxes and bots coding their own dashboard cards: agent tooling built by agents, not shipped to them. ([4](https://wink-.github.io/daily-paper/2027-01-01.html#bm-04), [8](https://wink-.github.io/daily-paper/2027-01-01.html#bm-08))

### Every card

Verdicts: 1 Test · 9 Watch · 0 Adopt · 6 Park

Tags: agents blood mobile models opencode rune

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #06 | [@zbits33](https://x.com/zbits33/status/2138757510249279764) | BLOOD 0.0.29 IS LIVE: sealed types, per-package builds, 103 automatic renames | release blood agents | 🖼1 ▶ | Test | [claim] the floor moved to 0.0.29. [ours] our 0.0.22 pin should refuse; calibrate. |
| #07 | [@Wasitdreamtho](https://x.com/Wasitdreamtho/status/2138559003349422586) | Scarlet 1.5 editor built in Blood: 9.6 MB, AI review team, Claude Code inside | release blood agents | 🖼1 ▶ | Watch | [claim] 9.6 MB Blood editor. [ours] author's numbers; re-check when arm64 builds ship. |
| #09 | [@jeffreydsauer](https://x.com/jeffreydsauer/status/2138725349303410723) | blood-notebook: a browser notebook for learning Blood, via James Ward's thread | tool blood | ▶ | Watch | [claim] good for learning Blood. [ours] re-check when it pins a Blood version. |
| #04 | [@80sGeek](https://x.com/80sGeek/status/2138817682195481061) | factory rebuilt as a Hermes swarm in OpenShell sandboxes; substance in the video | showcase agents | ▶ | Watch | [claim] sandboxed swarm moves tickets. [ours] our pattern. Re-check when OpenShell publishes. |
| #08 | [@Anak1n_I](https://x.com/Anak1n_I/status/2138439509658456514) | OpenCode Rune Bots could code their own dashboard cards when none exists | showcase opencode rune | 🖼1 | Watch | [claim] bots will code dashboards. [ours] ours could. Re-check when Rune Bots ships. |
| #11 | [@thecsguy](https://x.com/thecsguy/status/2138677059081912547) | replacing the iOS Simulator with a Blood-built tool; coming soon; substance in the images | showcase blood mobile | 🖼1 ▶ | Watch | [claim] Blood can replace the Simulator. [ours] watch. Re-check when the project publishes. |
| #02 | [@jrysana](https://x.com/jrysana/status/2138734168234213453) | FTLC cast as the next LLVM; rdnk.dev shows it off; substance in the images | news | 🖼4 | Watch | [claim] FTLC aims at LLVM. [ours] another bet. Re-check when FTLC publishes docs. |
| #03 | [@kitlangton](https://x.com/kitlangton/status/2138741950073422185) | boring parsers belong in the stdlib, not a bazaar of abandoned libraries | opinion blood | — | Watch | [claim] the stdlib swallows parsers. [ours] Blood ships that. Re-check when formats land. |
| #14 | [@thdxr](https://x.com/thdxr/status/2138705344889069863) | game, audio, multiplayer, website, video: Blood's stdlib covers the whole stack, zero dependencies | opinion blood | — | Watch | [claim] stdlib covers it all. [ours] matches Kit. Re-check when a format package lands. |
| #15 | [@poteto](https://x.com/poteto/status/2138741377047372157) | switching her daily driver and swarms to Grok 5 after private evals | opinion models agents | — | Watch | [claim] Grok 5 is her driver. [ours] rotation candidate. Re-check when models.dev lists it. |
| #01 | [@Gsimone](https://x.com/Gsimone/status/2138791536590827599) | some Switchblade improvements, more to come as we polish it further | showcase | 🖼1 | Park | — launcher polish; the release train above already counts it |
| #05 | [@shengkunye](https://x.com/shengkunye/status/2136182342825963541) | three marketing-research APIs: TikTok, Reddit and YouTube data via freeapi.so | list | — | Park | — marketing research; nothing our stack reads |
| #10 | [@JamesWard](https://x.com/JamesWard/status/2138705374589116506) | thinkinginblood.com is the best way to learn Blood; web execution on blood-in-blood | opinion blood | — | Park | — a learning link, not a lever |
| #12 | [@waynesutton](https://x.com/waynesutton/status/2138540303191855539) | ok, Blood is out of control: bloodbath.sh | news blood | — | Park | — a named site, no substance to read |
| #13 | [@matthew_d_green](https://x.com/matthew_d_green/status/2138395206214971792) | the US government's follow-up joint statement on post-quantum cryptography is out | news | — | Park | — policy news; nothing we run decides on it |
| #16 | [@thsottiaux](https://x.com/thsottiaux/status/2138488687654748540) | an apology for December's shipping overload and a hand-reset rate limit | news models agents | — | Park | — their ceilings, not ours; we ride free tiers |

### Threads to Watch

- Blood's sealed direction (card [6](https://wink-.github.io/daily-paper/2027-01-01.html#bm-06)): the checkout floor means a below-0.0.29 checkout refuses the new compiler outright — this edition's test below measures that refusal on a 0.0.22-style pin, cheaply, before anyone migrates.
- The stdlib-swallowing debate (cards [3](https://wink-.github.io/daily-paper/2027-01-01.html#bm-03) and [14](https://wink-.github.io/daily-paper/2027-01-01.html#bm-14)): two independent posts, one argument, the same week Blood's release notes added s3.sigv4, epub and bibtex — convergence with a receipt.
- Grok 5 as daily driver (card [15](https://wink-.github.io/daily-paper/2027-01-01.html#bm-15)): the first claimed daily-driver switch to it, on private evals we cannot see — re-check when models.dev lists Grok 5 with pricing rows.
- Rune Bots coding their own dashboards (card [8](https://wink-.github.io/daily-paper/2027-01-01.html#bm-08)): a tease from an OpenCode-side developer, no ship yet — re-check when opencode ships the Rune Bots dashboard feature.

## Lab angles: try next

1. Blood 0.0.29's checkout floor: calibrate the below-floor refusal (anomalyco/blood) — Hypothesis Card 6 (Zee, on Blood 0.0.29) says the release "locks the doors", and the release notes record OLDEST_CHECKOUT_PIN moving from 0.0.26 to 0.0.29, with pre-bump commands inside a checkout pinned below 0.0.29 needing a BLOOD_TOOLCHAIN=local prefix. So a checkout pinned below 0.0.29 — the paper's nightly experiments record compiler 0.0.22 — should be refused by the 0.0.29 toolchain's own commands. This is a calibration: it measures where the floor sits, not a repair, and both outcomes are results the release notes can produce. — Passes when with the pin below 0.0.29 the command refuses with its own error naming the version floor (not a crash, hang or stack trace), and with the pin at 0.0.29 the same command proceeds past that floor check. Fails when the command accepts the below-floor package outright, or refuses both packages for unrelated reasons — record which you hit. — From [card 6](https://wink-.github.io/daily-paper/2027-01-01.html#bm-06) (Zee, @zbits33) — S · about 90 minutes Test

### Test prompt: Blood 0.0.29's checkout floor: calibrate the below-floor refusal (anomalyco/blood)

```text
You are testing the claim behind card 6 of The Daily Paper's edition of 2027-01-01 (https://wink-.github.io/daily-paper/2027-01-01.html#bm-06, from Zee's post https://x.com/zbits33/status/2138757510249279764). The card says Blood 0.0.29 locks the doors, and the release notes at https://github.com/anomalyco/blood/releases/tag/v0.0.29 record OLDEST_CHECKOUT_PIN moving from 0.0.26 to 0.0.29, with pre-bump commands inside a checkout pinned below 0.0.29 needing a BLOOD_TOOLCHAIN=local prefix. So a checkout pinned below 0.0.29 should be refused by the 0.0.29 toolchain. The machine you run on is Linux arm64; the release publishes blood-0.0.29-linux-arm64.tar.gz with a SHA256SUMS.txt.
Objective: calibrate where the floor actually sits - whether the 0.0.29 toolchain really refuses a checkout pinned below it, and accepts one pinned at it. This is a calibration, not a repair: both outcomes are results the release notes can produce; record which you hit.
First steps: (1) Download blood-0.0.29-linux-arm64.tar.gz and SHA256SUMS.txt from the v0.0.29 release page, verify the archive against SHA256SUMS.txt, and unpack it into one fresh empty scratch directory that holds everything you make. Nothing installed on a system, no root, no change to the host or agent configuration. (2) Read the release notes and the unpacked tool's help output enough to write a minimal Blood package whose manifest pins blood below 0.0.29 - pin 0.0.22, the compiler version the paper's nightly experiments record - using the manifest format the release's own examples or docs show. (3) Baseline: run the toolchain's check command on the untouched package and record the exact output, exit code, and whether the refusal names the pin or the floor. (4) Raise the pin to 0.0.29 and run the same command again; record the exact output and exit code.
Passes when: with the pin below 0.0.29 the command refuses with its own error naming the version floor (not a crash, hang or stack trace), and with the pin at 0.0.29 the same command proceeds past that floor check. Fails when: the command accepts the below-floor package outright, or refuses both packages for unrelated reasons - record which.
Time box: ninety minutes. If the box closes first, report BLOCKED with the steps you finished.
Constraints: public sources only, read read-only for everything you did not create; work only in your scratch directory; no installs on a system, no root, no deploys, no pushes, no secrets, no API keys. Stop and report honestly when blocked, and say what you could not verify.
Report back: the verdict (PASS, FAIL or BLOCKED); every command with its output; the archive's name, sha256 and size; the two manifest pins you used; the files kept; what worked and what failed; follow-ups; and a question if you were blocked.
```

## Editor's Note

The night belonged to Blood's floor. Two releases in one window, a checkout floor raised to 0.0.29, and an ecosystem re-pinning underneath — baku's control plane, deadbolt's whole app, bloodshot's toolchain, nightmail's UI cutover — while the nightly experiments record compiler 0.0.22 and the gap becomes the week's best tracer. Vercel put an OpenCode harness package on the AI SDK's own release train, which is either nothing or the beginning of our host being a distribution target; Laravel was almost silent, and its one merge was the exact failed-tool-call state bug our agents trip on. Rob's forge released four times in one window and folded its planning pulls into the tags. The bookmarks argued about stdlibs; the commits settled it.

Method: window 2026-12-31T12:00:14Z→2027-01-01T12:00:14Z UTC. Anomaly read organization-wide through the GitHub API (123 public repositories; 31 pushed at or after the window's start, 29 with activity inside it — radiant and thermite pushed without landing anything inside the window, so no row). Pull requests opened (1,635) and issues opened (1,004) are the search API's organization totals, with the largest repositories set aside until the remainder listed fewer than 1,000; the three pull requests and one issue beyond the activity table sit in anomalyco/tree-sitter-blood (one pull request, one issue), anomalyco/opentui (one pull request) and anomalyco/thorn-packages (one pull request) — repositories with no push in the window, so no row. Commits (1,641), merges (1,411) and releases (47) are sums of the table's columns, releases enumerated per repository by published_at. Vercel and Laravel count the watchlist's tracked set: 12 and 18 curated names, 0 repositories created since track_new_since 2026-12-29 (listings read back past that date). Of Vercel's 12, eleven were pushed at or after the start, ten with activity inside it — vercel-rs pushed without landing anything inside the window; every box column is its table's sum. Of Laravel's 18, the five pushed all had activity; the other thirteen were not pushed. Rob's half reads one listing of his 126 public repositories (21 forks, none active; both Elsewhere searches answered, zero hits outside his account); states re-read at writing time. Bookmarks: the 2027-01-01 archive was not posted at writing, so the 2026-12-31 archive (16 cards) stands in; every card read through the parser, media never loaded. Nightly Blood comes from the Trellis experiment's own docs and eval log. Every GitHub link was resolved against the API, and every state — open, closed, merged — re-read before writing.
