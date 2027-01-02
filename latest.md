# The Daily Paper — January 2, 2027

**Blood's P2P stack shipped five releases in one window and the fleet moved onto it**

*anomalyco/blood-p2p went v0.5.0 to v0.8.1 with a breaking v2 wire format and aws-lc crypto — and opencode, baku and deadbolt all adopted it inside the same 24 hours.*

_The wire protocol under the agent_

Edition: https://wink-.github.io/daily-paper/2027-01-02.html · Data: https://wink-.github.io/daily-paper/data/2027-01-02.json

Window: Jan 1, 12:00:08 UTC → Jan 2, 12:00:08 UTC

Five releases landed in the window: [v0.5.0](https://github.com/anomalyco/blood-p2p/releases/tag/v0.5.0), [v0.6.0](https://github.com/anomalyco/blood-p2p/releases/tag/v0.6.0), [v0.7.0](https://github.com/anomalyco/blood-p2p/releases/tag/v0.7.0), [v0.8.0](https://github.com/anomalyco/blood-p2p/releases/tag/v0.8.0) and [v0.8.1](https://github.com/anomalyco/blood-p2p/releases/tag/v0.8.1). The breaking one is [#51](https://github.com/anomalyco/blood-p2p/pull/51), merged 05:16 UTC — "algorithm-agile v2 wire formats, hashed peer_id, and opencode-pair-token/2". Hours earlier, [#49](https://github.com/anomalyco/blood-p2p/pull/49) moved all native crypto, DTLS and TLS onto aws-lc on a Blood 0.0.30 bump, and [#41](https://github.com/anomalyco/blood-p2p/pull/41) added RFC 9438 CUBIC, HyStart++ and pacing to the SCTP layer.

The adoption is the story. OpenCode merged the bump to blood-p2p 0.8.1 ([#78201](https://github.com/anomalyco/opencode/pull/78201)) at 09:49 UTC and a desktop fix for dropped half-closed P2P streams ([#78197](https://github.com/anomalyco/opencode/pull/78197)) at 09:19. Baku replaced its farm transport with blood-p2p v0.7.0 ([#783](https://github.com/anomalyco/baku/pull/783)) and shipped a pure-Blood runtime on Blood 0.0.30 under an MIT license ([#772](https://github.com/anomalyco/baku/pull/772)). Deadbolt's commits upgraded it to blood-p2p v2 and replaced four-word pairing codes with 22-character token pairing. A new repo joined the org inside the window: [blood-git](https://github.com/anomalyco/blood-git), whose README calls bgit "A fast, clean-room Git implementation written in Blood" covering 117 commands.

For us: this is the transport under the agent we run, moving fast and breaking wire formats on purpose. Tonight's Nightly Blood experiment pins Blood 0.0.30 — the same version blood-p2p just adopted — so the lab's toolchain and its transport are now on one train. The re-check to hold: the first OpenCode desktop build that ships the 0.8.1 bump, and card 4 below, where the language's own founder demos the stack in a video reply.

## Signals for us

- Motion [claim] blood-p2p published five releases and a breaking v2 wire format in one window. [ours] our agent's pairing transport sits downstream of this; re-check when a release notes the next wire bump. [v0.8.1](https://github.com/anomalyco/blood-p2p/releases/tag/v0.8.1)
- Use [claim] opencode merged the blood-p2p 0.8.1 bump and fixed half-closed desktop P2P streams the same morning. [ours] the transport under our daily agent moved twice before breakfast; re-check at the next desktop build. [opencode #78201](https://github.com/anomalyco/opencode/pull/78201)
- Convergence [claim] Vercel Labs ships zerolang, "No compiler, no build time", while a Blood-side thread argues every layer must speed up for LOC growth. [ours] both watched orgs picked the same fight: build time under agent-written code. [card 2](https://wink-.github.io/daily-paper/2027-01-02.html#bm-02)
- Price [claim] a $299 USB NPU took a DGX Spark's slow side jobs, author-measured at 2.09x on long prompts. [ours] the inputs of local inference keep getting cheaper; we cannot measure it on arm64; re-check at a reproduction. [card 1](https://wink-.github.io/daily-paper/2027-01-02.html#bm-01)
- Motion [claim] Laravel's Go framework opened typed JSON API resources with OpenAPI 3.1.2 support. [ours] a generated API contract is the direction our Laravel app's clients want; re-check when it tags a release. [go-framework #1105](https://github.com/laravel/go-framework/pull/1105)

## Anomaly Watch

**The Anomaly window in numbers (verified via the GitHub API)**

- 124 public repositories scanned · 29 pushed in the window · 1 new (blood-git)
- 1513 commits on default branches · 1426 pull requests merged · 52 releases
- 1828 pull requests opened organization-wide · 674 issues opened organization-wide

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood · README](https://github.com/anomalyco/blood) | 685 | 755 | 685 | 217 | 19 |
| [blood-sound · README](https://github.com/anomalyco/blood-sound) | 186 | 182 | 186 | 18 | 2 |
| [opencode](https://github.com/anomalyco/opencode) | 94 | 171 | 95 | 98 | 1 |
| [switchblade · README](https://github.com/anomalyco/switchblade) | 87 | 105 | 93 | 101 | 6 |
| [bleed · README](https://github.com/anomalyco/bleed) | 68 | 0 | 0 | 31 | 1 |
| [rune](https://github.com/anomalyco/rune) | 66 | 86 | 66 | 63 | 0 |
| [models.dev](https://github.com/anomalyco/models.dev) | 58 | 59 | 58 | 2 | 0 |
| [blood-web · README](https://github.com/anomalyco/blood-web) | 49 | 52 | 49 | 8 | 0 |
| [crypt](https://github.com/anomalyco/crypt) | 38 | 38 | 38 | 34 | 4 |
| [tear](https://github.com/anomalyco/tear) | 32 | 38 | 32 | 14 | 0 |
| [homebrew-tap](https://github.com/anomalyco/homebrew-tap) | 25 | 0 | 0 | 0 | 0 |
| [isocast](https://github.com/anomalyco/isocast) | 24 | 163 | 0 | 3 | 1 |
| [darkline](https://github.com/anomalyco/darkline) | 17 | 40 | 23 | 4 | 8 |
| [opencode-mobile · README](https://github.com/anomalyco/opencode-mobile) | 16 | 15 | 16 | 5 | 3 |
| [psychoscript · README](https://github.com/anomalyco/psychoscript) | 13 | 18 | 13 | 9 | 1 |
| [blood-p2p · README](https://github.com/anomalyco/blood-p2p) | 12 | 16 | 12 | 4 | 5 |
| [hex](https://github.com/anomalyco/hex) | 9 | 19 | 25 | 24 | 0 |
| [witness](https://github.com/anomalyco/witness) | 8 | 0 | 0 | 0 | 0 |
| [baku · README](https://github.com/anomalyco/baku) | 8 | 11 | 8 | 5 | 0 |
| [spaceman](https://github.com/anomalyco/spaceman) | 4 | 22 | 22 | 5 | 0 |
| [deadbolt · README](https://github.com/anomalyco/deadbolt) | 3 | 0 | 0 | 1 | 0 |
| [blood-git · README](https://github.com/anomalyco/blood-git) | 3 | 0 | 0 | 0 | 0 |
| [anomaly-rune-ui](https://github.com/anomalyco/anomaly-rune-ui) | 2 | 0 | 0 | 0 | 0 |
| [browse · README](https://github.com/anomalyco/browse) | 2 | 1 | 1 | 3 | 1 |
| [wrath](https://github.com/anomalyco/wrath) | 1 | 2 | 1 | 0 | 0 |
| [bloodshot](https://github.com/anomalyco/bloodshot) | 1 | 30 | 1 | 20 | 0 |
| [nightmail](https://github.com/anomalyco/nightmail) | 1 | 3 | 1 | 0 | 0 |
| [opencode-console-cli](https://github.com/anomalyco/opencode-console-cli) | 1 | 0 | 1 | 0 | 0 |
| [radiant](https://github.com/anomalyco/radiant) | 0 | 0 | 0 | 0 | 0 |

### Anomaly Watch — OpenCode & Rune

- opencode merged 95 pull requests and previewed its Rust CLI — The desktop grew terminal font size and line-height settings ([#78204](https://github.com/anomalyco/opencode/pull/78204)), core learned to branch Claude Agent sessions before mid-turn messages ([#78198](https://github.com/anomalyco/opencode/pull/78198)), and the P2P work landed: the blood-p2p 0.8.1 bump ([#78201](https://github.com/anomalyco/opencode/pull/78201)) and a fix for dropped half-closed streams ([#78197](https://github.com/anomalyco/opencode/pull/78197)). The org's bot accounts merged their share; the first [cli-rs v0.1.0-preview.12](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.12) prerelease of the window published at 19:21 UTC. — anomalyco/opencode · [#78201](https://github.com/anomalyco/opencode/pull/78201) — Why it matters: the agent this lab runs daily is shipping its own Rust CLI and tightening its P2P transport in the same window.
- rune fixed input, fonts and mobile plumbing across 66 commits — Opt-in read-only system calendar access on iOS and Android ([#14082](https://github.com/anomalyco/rune/pull/14082)), open-app-system-settings on both platforms ([#14081](https://github.com/anomalyco/rune/pull/14081)), a fix for the Linux stack overflow in primary_paste_pending ([#14074](https://github.com/anomalyco/rune/pull/14074)), and a Bengali mark-attachment font fix ([#14078](https://github.com/anomalyco/rune/pull/14078)) all merged. Shared popups still drop key releases ([#14089](https://github.com/anomalyco/rune/issues/14089)) — that one is open. — anomalyco/rune · [#14074](https://github.com/anomalyco/rune/pull/14074) — Why it matters: Rune is the UI framework under the lab's desktop work; the mobile permission features are the ones a phone-side agent client needs.
- opencode-mobile shipped three builds and remote dictation — [iOS v0.606.0](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.606.0), [iOS v0.603.2](https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.603.2) and [Android v0.9.23](https://github.com/anomalyco/opencode-mobile/releases/tag/android%2Fv0.9.23) published in the window. Opt-in remote dictation landed on iOS ([#581](https://github.com/anomalyco/opencode-mobile/pull/581)), session terminals opened on Android ([#184](https://github.com/anomalyco/opencode-mobile/pull/184)), and the OpenCode Link pairing PR ([#578](https://github.com/anomalyco/opencode-mobile/pull/578)) is open — the phone-to-desktop pairing that blood-p2p's token pairing serves. — anomalyco/opencode-mobile · [#581](https://github.com/anomalyco/opencode-mobile/pull/581) — Why it matters: the pairing flow is the same wire protocol the lead follows; a phone steering a desktop agent is the lab's own shape.

### Anomaly Watch — Releases & PRs

- Blood cut 19 releases in one day — every one a first-party tool — The wave, as the API lists it: [bbat 0.1.0](https://github.com/anomalyco/blood/releases/tag/bbat-v0.1.0), [bbench 0.1.0](https://github.com/anomalyco/blood/releases/tag/bbench-v0.1.0), [bsed 0.1.0](https://github.com/anomalyco/blood/releases/tag/bsed-v0.1.0), [bmd 0.1.0](https://github.com/anomalyco/blood/releases/tag/bmd-v0.1.0), [bfzf 0.1.0](https://github.com/anomalyco/blood/releases/tag/bfzf-v0.1.0), [blood-loc 0.1.0](https://github.com/anomalyco/blood/releases/tag/blood-loc-v0.1.0), [blood-sd 0.1.0](https://github.com/anomalyco/blood/releases/tag/blood-sd-v0.1.0), [bwc 0.1.0](https://github.com/anomalyco/blood/releases/tag/bwc-v0.1.0), [bawk 0.2.0](https://github.com/anomalyco/blood/releases/tag/bawk-v0.2.0), [bjq 0.1.3](https://github.com/anomalyco/blood/releases/tag/bjq-v0.1.3), [bpm 0.1.4](https://github.com/anomalyco/blood/releases/tag/bpm-v0.1.4), [bdu 0.1.4](https://github.com/anomalyco/blood/releases/tag/bdu-v0.1.4), [bfd 0.1.6](https://github.com/anomalyco/blood/releases/tag/bfd-v0.1.6), [bdiff 0.2.4](https://github.com/anomalyco/blood/releases/tag/bdiff-v0.2.4), [bcsv 0.1.4](https://github.com/anomalyco/blood/releases/tag/bcsv-v0.1.4), [bsort 0.1.2](https://github.com/anomalyco/blood/releases/tag/bsort-v0.1.2), [bgrep 0.1.10](https://github.com/anomalyco/blood/releases/tag/bgrep-v0.1.10), [btoml 0.2.1](https://github.com/anomalyco/blood/releases/tag/btoml-v0.2.1) and [blood-tools 0.3.0](https://github.com/anomalyco/blood/releases/tag/blood-tools-v0.3.0). 19 of the homebrew-tap's 25 commits match the Blood tools; the other six are Switchblade. — anomalyco/blood · [blood-tools 0.3.0](https://github.com/anomalyco/blood/releases/tag/blood-tools-v0.3.0) — Why it matters: a language shipping its own coreutils wave is a language whose package story is being filled in fast — the lab's Blood tooling rides this train.
- Darkline published 8 releases, topping out at v1.11.0 — Six version bumps — [v1.10.8](https://github.com/anomalyco/darkline/releases/tag/v1.10.8), [v1.10.9](https://github.com/anomalyco/darkline/releases/tag/v1.10.9), [v1.10.10](https://github.com/anomalyco/darkline/releases/tag/v1.10.10), [v1.10.11](https://github.com/anomalyco/darkline/releases/tag/v1.10.11), [v1.10.12](https://github.com/anomalyco/darkline/releases/tag/v1.10.12) and [v1.11.0](https://github.com/anomalyco/darkline/releases/tag/v1.11.0) — plus two iOS betas ([f208398d27b1](https://github.com/anomalyco/darkline/releases/tag/ios-beta-f208398d27b1), [014ff16f2791](https://github.com/anomalyco/darkline/releases/tag/ios-beta-014ff16f2791)). v1.11.0's headline merge: "find the blanks of a form with no fields and make them fields" ([#1271](https://github.com/anomalyco/darkline/pull/1271)). — anomalyco/darkline · [v1.11.0](https://github.com/anomalyco/darkline/releases/tag/v1.11.0)
- Switchblade cut 6 releases, v0.1.40 through v0.1.45 — [v0.1.40](https://github.com/anomalyco/switchblade/releases/tag/v0.1.40), [v0.1.41](https://github.com/anomalyco/switchblade/releases/tag/v0.1.41), [v0.1.42](https://github.com/anomalyco/switchblade/releases/tag/v0.1.42), [v0.1.43](https://github.com/anomalyco/switchblade/releases/tag/v0.1.43), [v0.1.44](https://github.com/anomalyco/switchblade/releases/tag/v0.1.44) and [v0.1.45](https://github.com/anomalyco/switchblade/releases/tag/v0.1.45) in one window, on top of 93 merged pull requests — Wayland screenshot portals, clipboard retry logic and an inline calculator fuzz suite among them. — anomalyco/switchblade · [v0.1.45](https://github.com/anomalyco/switchblade/releases/tag/v0.1.45)

### Anomaly Watch — Tools & Libraries

- blood-sound wired 15 more instruments and prepared v0.5.0 — The catalog grew from 245 to 260 instruments ([#307](https://github.com/anomalyco/blood-sound/pull/307)), procedural SFX from 316 to 337 ([#305](https://github.com/anomalyco/blood-sound/pull/305)) and DAW plugins from 196 to 217 ([#304](https://github.com/anomalyco/blood-sound/pull/304)) — the PR titles' own counts. [v0.3.0](https://github.com/anomalyco/blood-sound/releases/tag/v0.3.0) and [v0.4.0](https://github.com/anomalyco/blood-sound/releases/tag/v0.4.0) published in the window; the v0.5.0 release commit merged at 11:55 UTC without a release yet. — anomalyco/blood-sound · [#307](https://github.com/anomalyco/blood-sound/pull/307)
- tear's cloudflare() emulation aligned with workerd, fix by fix — Thirteen of its 32 commits are workerd-alignment fixes (fix(cloudflare): on main): Cache API URL keys ([#665](https://github.com/anomalyco/tear/pull/665)), timingSafeEqual ([#663](https://github.com/anomalyco/tear/pull/663)), WebSocket READY_STATE constants ([#657](https://github.com/anomalyco/tear/pull/657)) and lost-connection leftovers ([#671](https://github.com/anomalyco/tear/pull/671)). One feature: open a Worker with R2 buckets when env supplies stand-ins ([#669](https://github.com/anomalyco/tear/pull/669)). — anomalyco/tear · [#669](https://github.com/anomalyco/tear/pull/669) — Why it matters: tear is the deterministic simulation layer behind model-based testing; the closer it tracks workerd, the more of our Cloudflare-shaped code it can verify.
- psychoscript hardened its heap accounting and shipped v0.23.0 — [v0.23.0](https://github.com/anomalyco/psychoscript/releases/tag/v0.23.0) published at 17:28 UTC. The merged fixes charge dense array growth, Object.assign and pinned objects against max_heap_bytes, sweep unreachable BigInts, and add a cross-thread cooperative InterruptFlag ([#599](https://github.com/anomalyco/psychoscript/pull/599)) — the confined runtime baku's JavaScript bindings run on. — anomalyco/psychoscript · [v0.23.0](https://github.com/anomalyco/psychoscript/releases/tag/v0.23.0)
- models.dev synced 44 of its 58 commits by automation — The automation bot's catalog syncs — TrustedRouter, Hugging Face, NanoGPT, OpenRouter, Kilo, Eden AI, Abacus, Vercel AI Gateway, Requesty, SayGM among them — carried 44 of the 58 commits; humans added provider proposals, including TokenHey for DeepSeek V4 Pro ([#18661](https://github.com/anomalyco/models.dev/pull/18661), open) and a withdrawn one ([#18662](https://github.com/anomalyco/models.dev/pull/18662)). — anomalyco/models.dev · [#18661](https://github.com/anomalyco/models.dev/pull/18661)
- bleed fixed .fig import and cut alpha.15; hex tuned dictation — Bleed's [v0.1.0-alpha.15](https://github.com/anomalyco/bleed/releases/tag/v0.1.0-alpha.15) desktop alpha (prerelease) followed fixes for .fig archives with mismatched zip flags and dropped component properties ([#81](https://github.com/anomalyco/bleed/issues/81), [#82](https://github.com/anomalyco/bleed/issues/82), both closed). Hex merged perf work on its history search and a site update for 4.0.0-beta.45 ([#5134](https://github.com/anomalyco/hex/pull/5134)); its Mode-vocabulary PR ([#5132](https://github.com/anomalyco/hex/pull/5132)) is open. — anomalyco/bleed · [v0.1.0-alpha.15](https://github.com/anomalyco/bleed/releases/tag/v0.1.0-alpha.15)

### Anomaly Watch — Upstream for Our Lab

- baku went pure-Blood, MIT, and put its farm on blood-p2p — Three merges define the day: the pure-Blood runtime on Blood 0.0.30 with an MIT license and a p2p_endpoint farm ([#772](https://github.com/anomalyco/baku/pull/772)), the unified single ba binary that drops ba-daemon and libba_ffi ([#777](https://github.com/anomalyco/baku/pull/777)), and Farm v2 on blood-p2p v0.7.0 ([#783](https://github.com/anomalyco/baku/pull/783)). GPU shaders are now zstd-compressed and OS-gated ([#781](https://github.com/anomalyco/baku/pull/781)). — anomalyco/baku · [#783](https://github.com/anomalyco/baku/pull/783) — Why it matters: the lab mirrors baku upstream for its own builds; an MIT, pure-Blood, single-binary baku is a much simpler dependency to pin.
- deadbolt moved to blood-p2p v2 — with an open secret-key issue — Its commits upgraded to Blood v0.0.30, blood-p2p v2 and blood-web, and replaced four-word SPAKE2 codes with 22-character token pairing. Issue [#538](https://github.com/anomalyco/deadbolt/issues/538) — open — reports the desktop app "saves the 2SKD secret key in plaintext next to the vault (device.sk)". — anomalyco/deadbolt · [#538](https://github.com/anomalyco/deadbolt/issues/538) — Why it matters: deadbolt is the local-first password manager the lab's Nightmail-adjacent work watches; the open plaintext-key report is the one to track to a fix.
- nightmail graduated a screening class; browse shipped v0.5.5 — Nightmail merged "Screening: drop CONTENT_IMAGE_ONLY for graduated senders and improve diagnostics" ([#1541](https://github.com/anomalyco/nightmail/pull/1541)) and has two PRs open: runtime operator controls without a deploy ([#1542](https://github.com/anomalyco/nightmail/pull/1542)) and forward-without-mailbox fixes ([#1543](https://github.com/anomalyco/nightmail/pull/1543)). Browse's [v0.5.5](https://github.com/anomalyco/browse/releases/tag/v0.5.5) keeps a tab in its group when browse turns on ([#1060](https://github.com/anomalyco/browse/pull/1060)), fixing the reported tab-loss bug ([#1057](https://github.com/anomalyco/browse/issues/1057), closed). — anomalyco/browse · [v0.5.5](https://github.com/anomalyco/browse/releases/tag/v0.5.5)

### Anomaly Watch — What to Watch

- Isocast's 163 opened pull requests went in through 21 batch commits on main titled "Merge #…" and three single-pull-request commits (#649, #650 and #664), so the API counts 0 merged for it — the pull requests themselves are closed, not merged. Watch whether the batch style survives the [edge](https://github.com/anomalyco/isocast/releases/tag/edge) prerelease channel.
- Radiant shows a pushed row with zero cells: its 03:54 UTC push touched no default-branch commits, pull requests, issues or releases in the window. Its row stays as the honest zero.
- OpenCode issue [#78237](https://github.com/anomalyco/opencode/issues/78237) (open) asks to "Make every outbound data flow explicit in Settings, off by default" — the exact disclosure surface a lab of agents should watch.
- Bloodshot opened 30 refactor-and-harden PRs around one merge; the studio's hardening wave is queuing, not landed.

## Vercel Watch

**The Vercel window in numbers (verified via the GitHub API)**

- 12 curated repositories in the watchlist · 0 new since 2026-12-29 · 9 pushed in the window
- 105 commits · 164 pull requests opened, 107 merged · 5 issues opened · 7 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [turborepo](https://github.com/vercel/turborepo) | 79 | 90 | 79 | 0 | 1 |
| [chat](https://github.com/vercel/chat) | 13 | 10 | 13 | 0 | 0 |
| [eve](https://github.com/vercel/eve) | 7 | 11 | 7 | 2 | 5 |
| [ai](https://github.com/vercel/ai) | 2 | 18 | 5 | 2 | 0 |
| [workflow](https://github.com/vercel/workflow) | 2 | 10 | 2 | 0 | 0 |
| [next.js](https://github.com/vercel/next.js) | 1 | 18 | 0 | 1 | 1 |
| [board](https://github.com/vercel/board) | 1 | 6 | 1 | 0 | 0 |
| [sdk](https://github.com/vercel/sdk) | 0 | 1 | 0 | 0 | 0 |
| [vercel-rs](https://github.com/vercel/vercel-rs) | 0 | 0 | 0 | 0 | 0 |

### Vercel Watch — Next.js, Turborepo & AI SDK

- Turborepo rebuilt its test architecture: 66 of 79 commits start with "test:" — Seventy-eight of the 79 commits are Anthony Shew's, and 66 of them are test-architecture work — "Exercise mid-run watch edits and watcher invalidation sequences" ([#16101](https://github.com/vercel/turborepo/pull/16101)), "Prove testkit fixture and environment isolation across repeated runs" ([#16152](https://github.com/vercel/turborepo/pull/16152)), "Add repeatable Rust test selection history replay" ([#16130](https://github.com/vercel/turborepo/pull/16130)). All 79 merged; [v2.11.20-canary.1](https://github.com/vercel/turborepo/releases/tag/v2.11.20-canary.1) (prerelease) published at 17:57 UTC. — vercel/turborepo · [#16152](https://github.com/vercel/turborepo/pull/16152) — Why it matters: a monorepo tool investing a day in proving its own test isolation is a tool that expects agents to keep breaking its invariants — our worktrees live under the same pressure.
- Next.js cut canary.43 and opened 18 pull requests without merging one — [v16.6.0-canary.43](https://github.com/vercel/next.js/releases/tag/v16.6.0-canary.43) (prerelease) published at 23:43 UTC. The 18 opened pull requests are a Turbopack performance wave — "default release profile to opt-level s with opt-level 3 hot allowlist" ([#104088](https://github.com/vercel/next.js/pull/104088)), "move codegen-only work out of compute_binding_usage_info" ([#104074](https://github.com/vercel/next.js/pull/104074)) — plus issue [#104072](https://github.com/vercel/next.js/issues/104072) (open): next start crashes under --disallow-code-generation-from-strings because compiled send@0.18 calls new Function on load. — vercel/next.js · [#104072](https://github.com/vercel/next.js/issues/104072)
- AI SDK: Kimi K3.2 Flash proposed, tools-registry proposals queued — "feat(moonshotai): add Kimi K3.2 Flash and the medium and xhigh reasoning efforts" ([#26989](https://github.com/vercel/ai/pull/26989)) merged and was backported to the release-v6.x branch ([#26990](https://github.com/vercel/ai/pull/26990)). The gateway model-settings sync merged once ([#27012](https://github.com/vercel/ai/pull/27012)) with two backports ([#27010](https://github.com/vercel/ai/pull/27010) v5, [#27011](https://github.com/vercel/ai/pull/27011) v6). Open proposals add tools-registry entries — wayfern ([#27013](https://github.com/vercel/ai/pull/27013)), ChronoVM ([#27014](https://github.com/vercel/ai/pull/27014)), jevlin-supersearch ([#27001](https://github.com/vercel/ai/pull/27001)) — and [#27017](https://github.com/vercel/ai/pull/27017) proposes resolving default models through per-model-type Gateway fallbacks. — vercel/ai · [#26989](https://github.com/vercel/ai/pull/26989)

### Vercel Watch — Releases & PRs

- eve shipped five releases, eve 1.34.0 and 1.34.1 at the top — [eve@1.34.0](https://github.com/vercel/eve/releases/tag/eve%401.34.0), [eve@1.34.1](https://github.com/vercel/eve/releases/tag/eve%401.34.1), [@eve/video@0.1.5](https://github.com/vercel/eve/releases/tag/%40eve%2Fvideo%400.1.5), [@eve/recall@0.1.2](https://github.com/vercel/eve/releases/tag/%40eve%2Frecall%400.1.2) and [@eve/board@0.8.1](https://github.com/vercel/eve/releases/tag/%40eve%2Fboard%400.8.1) published between 17:28 and 19:38 UTC. All templates were bumped to eve 1.34.0 ([#8487](https://github.com/vercel/eve/pull/8487), merged) and runtime request, path and configuration validation tightened ([#8482](https://github.com/vercel/eve/pull/8482), merged). — vercel/eve · [eve@1.34.1](https://github.com/vercel/eve/releases/tag/eve%401.34.1)
- Board and workflow kept their heads down; sdk ran one automated PR — Board merged the vercel[bot] skill doc "keep agents on the team's default board" ([#1196](https://github.com/vercel/board/pull/1196)) and has four perf PRs open, including composite SQL indexes ([#1197](https://github.com/vercel/board/pull/1197)). Workflow merged opt-in 'follow' routing for queues ([#6271](https://github.com/vercel/workflow/pull/6271)) and replay === false support ([#6272](https://github.com/vercel/workflow/pull/6272)). The SDK's only PR is the automated "Generate VERCEL 1.28.83" ([#488](https://github.com/vercel/sdk/pull/488), open). — vercel/workflow · [#6271](https://github.com/vercel/workflow/pull/6271)

### Vercel Watch — Tools & Libraries

- Chat SDK: agent sessions gain files, reactions and cost footers — Three merges stand out for agent plumbing: "send and receive files in comments and agent sessions" ([#1475](https://github.com/vercel/chat/pull/1475)), "remove and receive reactions on comments" ([#1476](https://github.com/vercel/chat/pull/1476)), and "add optional reply footers with model and cost" ([#1472](https://github.com/vercel/chat/pull/1472)) — the reply itself declaring which model ran it and what it cost. — vercel/chat · [#1472](https://github.com/vercel/chat/pull/1472) — Why it matters: cost-and-model footers are the disclosure habit the lab's worker reporting already keeps; a SDK shipping it as an option is the same instinct going mainstream.

### Vercel Watch — Leading edge for us

- The compiled-code edge is showing: Next.js's own issue [#104072](https://github.com/vercel/next.js/issues/104072) is a crash caused by generated code assuming code generation is allowed — the same build-time-under-agents tension card 2's no-compiler pitch answers from the other side.
- Eve's open issue [#8491](https://github.com/vercel/eve/issues/8491) (open) reports step capabilities failing inside "use step" helpers — the capability-passing shape our worker-reporting glue cares about.
- Board's four open performance PRs read like a scaling diary for agent boards: SSE tailers, idle watcher snapshots, O(D³) task cascades.

### Vercel Watch — What to Watch

- Next.js's 18 opened, 0 merged: the Turbopack wave is queued behind canary.43 — watch which of the opt-level and codegen PRs merge first.
- Vercel-rs shows a pushed row with zero cells: its release-plz pushes at 18:34 UTC (and a pre-window push at 06:41 UTC; pushed_at 12:35 UTC) touched no default-branch activity in the window. The row stays as the honest zero.
- The AI SDK's per-model-type Gateway fallback proposal ([#27017](https://github.com/vercel/ai/pull/27017), open) would change what the default model means for every gateway caller — worth tracking before pinning anything on it.

## Laravel Watch

**The Laravel window in numbers (verified via the GitHub API)**

- 18 curated repositories in the watchlist · 0 new since 2026-12-29 · 9 pushed in the window
- 28 commits · 21 pull requests opened, 25 merged · 11 issues opened · 3 releases

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [framework](https://github.com/laravel/framework) | 18 | 13 | 17 | 0 | 0 |
| [boost](https://github.com/laravel/boost) | 3 | 1 | 2 | 0 | 1 |
| [horizon](https://github.com/laravel/horizon) | 2 | 2 | 2 | 0 | 1 |
| [telescope](https://github.com/laravel/telescope) | 2 | 1 | 1 | 0 | 1 |
| [mcp](https://github.com/laravel/mcp) | 2 | 2 | 2 | 0 | 0 |
| [ai](https://github.com/laravel/ai) | 1 | 0 | 1 | 0 | 0 |
| [rust-framework](https://github.com/laravel/rust-framework) | 0 | 0 | 0 | 8 | 0 |
| [go-framework](https://github.com/laravel/go-framework) | 0 | 1 | 0 | 3 | 0 |
| [docs](https://github.com/laravel/docs) | 0 | 1 | 0 | 0 | 0 |

### Laravel Watch — Framework & Core Packages

- Framework merged 17 pull requests around performance and resilience — The perf pair: guessed model table names are now cached ([#63284](https://github.com/laravel/framework/pull/63284), merged) and multi-key sortBy reads each sort value once ([#63287](https://github.com/laravel/framework/pull/63287), merged). The resilience set: the scheduler no longer stops when when() / skip() throws ([#63147](https://github.com/laravel/framework/pull/63147)), MySQL savepoint failures keep the original exception ([#63285](https://github.com/laravel/framework/pull/63285)), and the enum-guard docblocks for auth() and Request::user() were corrected ([#63286](https://github.com/laravel/framework/pull/63286)). — laravel/framework · [#63284](https://github.com/laravel/framework/pull/63284)
- Horizon and Telescope got the same cloud-inspired dashboard — Both shipped a release carrying Taylor Otwell's "[5.x] Cloud-inspired dashboard design with mobile support": Horizon [v5.53.0](https://github.com/laravel/horizon/releases/tag/v5.53.0) ([#1871](https://github.com/laravel/horizon/pull/1871), merged) and Telescope [v5.30.0](https://github.com/laravel/telescope/releases/tag/v5.30.0) ([#1800](https://github.com/laravel/telescope/pull/1800), merged). Horizon also fixed cluster tests hitting the memory limit ([#1872](https://github.com/laravel/horizon/pull/1872), merged). — laravel/horizon · [v5.53.0](https://github.com/laravel/horizon/releases/tag/v5.53.0)
- Boost shipped v2.11.3 with browser-log mapping — [v2.11.3](https://github.com/laravel/boost/releases/tag/v2.11.3) carries "Map unrecognized browser log types to info" ([#1138](https://github.com/laravel/boost/pull/1138), merged) and the review-skill rename to review-pull-request ([#1137](https://github.com/laravel/boost/pull/1137), merged). — laravel/boost · [v2.11.3](https://github.com/laravel/boost/releases/tag/v2.11.3)

### Laravel Watch — Releases & PRs

Three releases in the window — Horizon v5.53.0, Telescope v5.30.0 and Boost v2.11.3, each named above. The framework's 13 opened pull requests — three already merged (#63291, #63292, #63293) — are typed-docblock and DynamoDB-batch work awaiting review; none of today's merges is a release yet.

### Laravel Watch — Tools & Libraries

- MCP fixed a stdio framing bug; the OAuth scope question is open — The merged fix — "Fix stdio server splitting requests that arrive in more than one read" ([#458](https://github.com/laravel/mcp/pull/458)) — is the kind of transport bug that shows up as a mysterious parse error under load. Open: "Advertise the mcp:use scope in the OAuth challenge" ([#457](https://github.com/laravel/mcp/pull/457)) and its docs counterpart, "Document requiring the MCP scope" ([#11562](https://github.com/laravel/docs/pull/11562)). — laravel/mcp · [#458](https://github.com/laravel/mcp/pull/458)
- Laravel AI moved its review skill, one commit — The ai repository's only window activity is "[1.x] Move the review skill to review-pull-request" ([#1333](https://github.com/laravel/ai/pull/1333), merged) — the same rename boost made, keeping the two skill sets aligned. — laravel/ai · [#1333](https://github.com/laravel/ai/pull/1333)

### Laravel Watch — For our Laravel app

- The scheduler fix ([#63147](https://github.com/laravel/framework/pull/63147), merged) means a throwing when() closure no longer kills the whole schedule — for an app whose schedule gates background jobs, that is an upgrade to test at the next framework bump.
- Cached table-name guesses ([#63284](https://github.com/laravel/framework/pull/63284), merged) remove a repeated reflection cost per model — the kind of change we inherit for free at the next minor.
- The MCP scope PRs ([#457](https://github.com/laravel/mcp/pull/457), open) would put mcp:use into the OAuth challenge; if our app exposes an MCP server, authorization is the surface to re-check when it merges.
- Boost v2.11.3's browser-log mapping ([#1138](https://github.com/laravel/boost/pull/1138), merged) quiets the noisy log types agents see in browser tests — a cheap boost upgrade for our CI agents.

### Laravel Watch — What to Watch

- Go-framework: Taylor Otwell opened [#1105](https://github.com/laravel/go-framework/pull/1105) — "Add typed JSON API resources, querying, and OpenAPI 3.1.2 support" (open). A generated, typed API contract would change how the work app's clients are written; watch for the first tagged release.
- Rust-framework's day was issue triage — 8 opened, 0 commits — including workflow:recover queueing duplicate advances ([#1696](https://github.com/laravel/rust-framework/issues/1696)) and an approved tool able to run twice when a read replica lags ([#1693](https://github.com/laravel/rust-framework/issues/1693)). The latter is exactly the idempotency question our workers live with.

## Rob's GitHub

### Rob's GitHub — The window in numbers

**Rob's public GitHub in the window (verified via the GitHub API)**

- 126 public repositories in the listing; 21 forks, left out of every count
- 6 public repositories active in the window
- 17 commits on default branches · 3 pull requests opened, 6 merged · 0 issues opened · 0 releases
- Elsewhere: both searches answered, 0 pull requests or issues in public repositories that are not his

| Repository | Commits | PRs opened | PRs merged | Issues opened | Releases |
|---|---|---|---|---|---|
| [blood-forge · README](https://github.com/wink-/blood-forge) | 6 | 1 | 3 | 0 | 0 |
| [daily-paper](https://github.com/wink-/daily-paper) | 6 | 2 | 2 | 0 | 0 |
| [opencode-session-handoff](https://github.com/wink-/opencode-session-handoff) | 2 | 0 | 1 | 0 | 0 |
| [Twitter-bookmarks](https://github.com/wink-/Twitter-bookmarks) | 1 | 0 | 0 | 0 | 0 |
| [opencode-hardwire · README](https://github.com/wink-/opencode-hardwire) | 1 | 0 | 0 | 0 | 0 |
| [opencode-worker-reporting · README](https://github.com/wink-/opencode-worker-reporting) | 1 | 0 | 0 | 0 | 0 |

### Rob's GitHub — What Rob is building

- blood-forge moved to Blood 0.0.30 and merged three pull requests — Rob's six commits include the toolchain upgrade — "Upgrade Blood toolchain to v0.0.30 (182.4 KB gz9, 0 imports)" ([726ade0a](https://github.com/wink-/blood-forge/commit/726ade0a0ed44d6645555c9eb6e3c1050646e5df)) — and the merged pull requests [#4](https://github.com/wink-/blood-forge/pull/4) (desk lift clearances and Studio 3MF export), [#5](https://github.com/wink-/blood-forge/pull/5) (invalid weld inputs and trailer BOMs) and [#6](https://github.com/wink-/blood-forge/pull/6) (shop units and wood layout validator), all merged under the wink- account (only #6 opened in the window). — wink-/blood-forge · [#6](https://github.com/wink-/blood-forge/pull/6)
- Three lab plugins took maintenance fixes — opencode-hardwire patched the workbench injection and pinned Hardwire (0.2.2, [c2444098](https://github.com/wink-/opencode-hardwire/commit/c2444098026d54797a32e9d07109b041124f892f)), opencode-worker-reporting stopped nudging a worker whose subagents are still running (0.2.1, [d767de13](https://github.com/wink-/opencode-worker-reporting/commit/d767de1350bc904be8b661099398dc42c2cce348)), and opencode-session-handoff merged the rotate-variant-title-successor fix ([#3](https://github.com/wink-/opencode-session-handoff/pull/3), merged) and recorded its PASS evaluation. — wink-/opencode-session-handoff · [#3](https://github.com/wink-/opencode-session-handoff/pull/3)

### Rob's GitHub — Shipped & merged

- Six merged pull requests across three repositories, all opened by the wink- account: blood-forge [#4](https://github.com/wink-/blood-forge/pull/4), [#5](https://github.com/wink-/blood-forge/pull/5) and [#6](https://github.com/wink-/blood-forge/pull/6); daily-paper [#41](https://github.com/wink-/daily-paper/pull/41) and [#42](https://github.com/wink-/daily-paper/pull/42) (yesterday's edition corrections and the editor-prompt update, merged 13:39 UTC); opencode-session-handoff [#3](https://github.com/wink-/opencode-session-handoff/pull/3).
- The commits split by author as the API lists them: 10 under Rob's own name (six blood-forge, the session-handoff merge, two daily-paper merges, one bookmarks archive commit), 3 by Oracle Lab, 3 by Oracle Newsroom, 1 by github-actions[bot].

### Rob's GitHub — Open threads & next

- The Elsewhere searches answered with zero: no pull requests or issues by wink- in public repositories that are not his, inside the window.
- New public repositories in the window: none — the newest repository in the listing, opencode-hardwire, was created 2026-12-30. Opencode-todos was last pushed at 2026-12-31T20:13Z, before the window, so it takes no row.
- Next: blood-forge's v0.0.30 toolchain bump is the lab's own rehearsal of the Nightly Blood upgrade path the lead follows.

## Nightly Blood

- Shoebox — a tabletop TCP/IP stack in pure Blood, proven from the bytes — A matchbox internet inside a deterministic CLI: three hosts, two learning switches, two LANs and a router, where every packet is forged from raw bytes with no sockets and no OS networking. Each send runs a real ARP exchange, prints every Ethernet frame in hex, and ends in a self-check computed from the frames themselves; dissect re-verifies any frame layer by layer and rejects a flipped bit with a named verdict. The evaluation records RESULT: PASS with an independent Python oracle at 82 checks, 0 failed, VM unit tests 9 of 9, VM property tests 128 of 128 cases, native tests 2 of 2, and a 237,592-byte release binary from 2,248 lines of Blood 0.0.30. — Tonight's seed: network protocols and packet plumbing; TWIST — must include a self-check, proof, or checksum. — For the lab's proof habit: a dissector that answers any hex frame with a named verdict — bad-fcs, bad-ipv4-checksum, bad-udp-checksum — exit 0 or 1, is the shape proofkit-style checks want before an agent is allowed to trust a byte string. — Past its docs' own limits — IPv4 and UDP only, fixed two-LAN routing, fracture proofs exhaustive for the one sample frame — this could grow into a small wire-proof library for Blood's ecosystem; the natural next step, ours to propose, is generalizing the single-bit fracture harness beyond the one sample frame. — Why it's wild: every one of the sample frame's 512 Ethernet bits, 160 IPv4-header bits and 96 UDP bits is flipped and rejected — 768 of 768 — a tampered frame with a freshly forged valid FCS still dies on the UDP checksum, and an independent Python oracle re-implements the whole wire and agreed on all 82 checks. — Nightly free-agent experiment · 2027-01-02 · [Blood 0.0.30](https://github.com/anomalyco/blood)

## From the Bookmarks

### Themes

1. The substrate gets cheaper and stranger A $299 NPU takes a DGX Spark's slow jobs while a Vercel Labs runtime skips the compiler entirely: both make running agent-written code cheaper at the edges. ([1](https://wink-.github.io/daily-paper/2027-01-02.html#bm-01), [2](https://wink-.github.io/daily-paper/2027-01-02.html#bm-02))
2. Factories you can paste A default software factory shared as a prompt, and swarms that continue from phone to desktop: agent setups traveling between machines. ([3](https://wink-.github.io/daily-paper/2027-01-02.html#bm-03), [5](https://wink-.github.io/daily-paper/2027-01-02.html#bm-05))
3. The stack under agents is being rebuilt Five releases and a breaking wire format on Blood's P2P stack land the same week a no-compiler runtime pitches itself. ([2](https://wink-.github.io/daily-paper/2027-01-02.html#bm-02), [4](https://wink-.github.io/daily-paper/2027-01-02.html#bm-04))

### Every card

Verdicts: 2 Test · 3 Watch · 0 Adopt · 0 Park

Tags: agents blood models

| # | Who | What | Kind | Media | For us | Angle |
|---|---|---|---|---|---|---|
| #05 | [@garrytan](https://x.com/garrytan/status/2138825052661711159) | His factory: Capy, OpenClaw, GStack; paste to your agent. Substance in the video. | tool agents | ▶ | Test | [claim] his factory: Capy, OpenClaw, GStack, paste-ready. [ours] diff our worker roles. |
| #02 | [@ctatedev](https://x.com/ctatedev/status/2138899870018658438) | One answer is no compiler: agents write the machine code directly, zero compile time | opinion agents | — | Test | [claim] agents write machine code, zero compile. [ours] test what zerolang ships. |
| #03 | [@Saboo_Shubham_](https://x.com/Saboo_Shubham_/status/2139087920409850260) | Grok Bot spots things on X, fires Gemini 4 Neon agent swarms in Antigravity | showcase agents | — | Watch | [claim] swarms continue across devices. [ours] re-check when Antigravity ships an API. |
| #04 | [@thdxr](https://x.com/thdxr/status/2139050765020791095) | dax points @nstlopez at blood-p2p — substance in the video | showcase blood | ▶ | Watch | [claim] dax points @nstlopez at blood-p2p. [ours] re-check when it tags 1.0. |
| #01 | [@JoshuaSWarren](https://x.com/JoshuaSWarren/status/2138803216263332003) | A $299 USB NPU offloads his DGX Spark: prompts 2.09x, first token 13.82x faster | hardware models | — | Watch | [claim] $299 NPU offloads his Spark. [ours] re-check when arm64 reproductions land. |

### Threads to Watch

- Zerolang (card [2](https://wink-.github.io/daily-paper/2027-01-02.html#bm-02)): the project behind the no-compiler pitch shipped v0.21.2 and v0.21.3 inside this edition's window — re-check when its release assets add an arm64 guest-exec helper, and the test below calibrates the claim on a Linux arm64 box.
- Gstack (card [5](https://wink-.github.io/daily-paper/2027-01-02.html#bm-05)): its README publishes its own eval losses — /review called "A small lead over plain Opus 5.6, not a proven one" — re-check when the gstack-evals board posts results for a version after v1.117.0.0.
- The NPU writeup (card [1](https://wink-.github.io/daily-paper/2027-01-02.html#bm-01)): author-measured numbers with open code — re-check when a second reproduction lands on hardware this lab could rent.
- Blood-p2p (card [4](https://wink-.github.io/daily-paper/2027-01-02.html#bm-04)): five releases and a breaking v2 inside this window — re-check when the first OpenCode desktop build ships the 0.8.1 bump.

## Lab angles: try next

1. gstack's /review against a planted bug, outside Claude Code (garrytan/gstack) — Hypothesis Card 5 (Garry Tan) says his default software factory is Capy + OpenClaw plus GStack, which you can paste to your agent. The gstack README (read 2027-01-02) says the skills are for "Claude Code, Codex CLI or another coding agent" and describes /review as reading everything on your branch, fixing "the bugs it can prove" and asking when a fix is a design choice. So on a branch holding one planted, provable bug, the review skill should name that bug — file, line and reason — whether or not the host is Claude Code. — Passes when the review output names the planted bug — file and line and what breaks — or fixes it, on a branch whose only seeded defect is that bug. Fails when the review misses the planted bug, calls something else a provable fix that is not real, or the skill cannot run outside Claude Code without editing its files — record which you hit. — From [card 5](https://wink-.github.io/daily-paper/2027-01-02.html#bm-05) (Garry Tan, @garrytan) — S · about 90 minutes Test
2. zerolang's "No compiler, no build time" claim, calibrated on Linux arm64 (Vercel Labs) — Hypothesis Card 2 says one answer is no compiler: agents write the machine code directly, with zero compile time. The product is zerolang from Vercel Labs — zerolang.ai says "zerolang checks and runs the exact bytes your agent writes. No compiler, no build time." Its installer supports a scratch prefix without root. Release v0.21.3, published 2027-01-02, ships a zero-linux-arm64 binary while the only Linux guest-exec helper in its release assets is x64 — so on a Linux arm64 machine, installing may succeed and running an example may be blocked. This is a calibration: both outcomes are results the release can produce. — Passes when the install into a scratch prefix succeeds, zero --version runs, and one example from the repository's examples directory runs end to end with no compile step. Fails when the install fails, the checksums do not match, or the example is blocked on this architecture — record the exact error message. — From [card 2](https://wink-.github.io/daily-paper/2027-01-02.html#bm-02) (Chris Tate, @ctatedev) — S · about 60 minutes Test

### Test prompt: gstack's /review against a planted bug, outside Claude Code (garrytan/gstack)

```text
You are testing the claim behind card 5 of The Daily Paper's edition of 2027-01-02 (https://wink-.github.io/daily-paper/2027-01-02.html#bm-05, from Garry Tan's post https://x.com/garrytan/status/2138825052661711159). The card says his default software factory is Capy + OpenClaw plus GStack, which you can paste to your agent. The gstack README at https://github.com/garrytan/gstack says the skills are for Claude Code, Codex CLI or another coding agent (see docs/hosts.md), and describes /review as reading everything on your branch, fixing the bugs it can prove and asking you when a fix is a design choice. So the claim to test: gstack's /review skill, run by a coding agent that is not Claude Code, names a planted, provable bug on a branch.
Objective: seed exactly one provable bug, run the review skill on it in a fresh scratch setup, and record whether the review finds it. This is a calibration of one skill, not an endorsement of the whole factory: both outcomes are results the README can produce.
First steps: (1) Make one fresh empty scratch directory that holds everything you make; clone https://github.com/garrytan/gstack into it and read its README, docs/hosts.md and the review skill's own files to learn how a non-Claude host is meant to install and run it. Nothing installed on a system, no root, no change to the host or agent configuration. (2) In a second scratch directory, write a tiny program in the language of your choice with one seeded defect a review can prove from the code alone - for example an off-by-one loop bound or a pagination offset bug like the README's own example - and commit it on a branch. (3) Follow the repository's own instructions to run the review skill against that branch with your coding agent, exactly as its docs say. (4) Save the full review output.
Passes when: the review names the planted bug - file and line and what breaks - or fixes it, and names nothing else as a provable fix that is not real. Fails when: the review misses the planted bug, reports a bug you did not plant as provable, or the skill cannot run outside Claude Code without editing its files - record which.
Time box: ninety minutes. If the box closes first, report BLOCKED with the steps you finished.
Constraints: public sources only, read-only for everything you did not create; work only in your scratch directories; no installs on a system, no root, no deploys, no pushes, no secrets, no API keys. Stop and report honestly when blocked, and say what you could not verify.
Report back: the verdict (PASS, FAIL or BLOCKED); every command with its output; the seeded bug's file and line; the review's own words about it; the files kept; what worked and what failed; follow-ups; and a question if you were blocked.
```

### Test prompt: zerolang's "No compiler, no build time" claim, calibrated on Linux arm64 (Vercel Labs)

```text
You are testing the claim behind card 2 of The Daily Paper's edition of 2027-01-02 (https://wink-.github.io/daily-paper/2027-01-02.html#bm-02, from Chris Tate's post https://x.com/ctatedev/status/2138899870018658438). The card says one answer is no compiler: agents write the machine code directly, with zero compile time. The product is zerolang from Vercel Labs: its page https://zerolang.ai says "Write the intent in plain English, and let agents write the machine code. zerolang checks and runs the exact bytes your agent writes. No compiler, no build time." and its repository is https://github.com/vercel-labs/zerolang. Release v0.21.3 was published on 2027-01-02 and ships a zero-linux-arm64 binary, while the only Linux guest-exec helper in its release assets is guest-exec-linux-x64.
Objective: calibrate the no-compiler claim on a Linux arm64 machine - whether zerolang installs into a scratch prefix and runs one of its own examples end to end without a compile step, or whether the arm64 gap blocks it. This is a calibration: both outcomes are results the release can produce; record which you hit.
First steps: (1) Read https://zerolang.ai and the repository's README and docs enough to know what the zero command does. (2) Download the installer https://zerolang.ai/install.sh and read it before running anything; it supports ZEROLANG_PREFIX to install into a directory of its own without root. Create one fresh empty scratch directory that holds everything you make, install with ZEROLANG_PREFIX pointed inside it, and verify the downloaded release against the CHECKSUMS.txt published with v0.21.3. Nothing installed on a system, no root, no change to the host or agent configuration. (3) Run the installed zero --version and record the exact output. (4) Pick one example from the repository's examples directory, such as seq or pingpong, and run it the way the repository's own docs say, recording every command and its output.
Passes when: the install succeeds into the scratch prefix, zero --version runs, and one example runs end to end with no compile step. Fails when: the install fails, the checksums do not match, or the example is blocked on this architecture - record the exact error message.
Time box: sixty minutes. If the box closes first, report BLOCKED with the steps you finished.
Constraints: public sources only, read-only for everything you did not create; work only in your scratch directory; no installs on a system, no root, no deploys, no pushes, no secrets, no API keys. Stop and report honestly when blocked, and say what you could not verify.
Report back: the verdict (PASS, FAIL or BLOCKED); every command with its output; the release tag you installed and its checksum verification; the files kept; what worked and what failed; follow-ups; and a question if you were blocked.
```

## Editor's Note

The day belonged to blood-p2p: five releases, one breaking wire format, and three adopters before the window closed. When a dependency moves that fast under you, the honest posture is the one this paper keeps — pin, watch the train, and test the floor before you migrate. Tonight's Shoebox experiment already runs the compiler blood-p2p just adopted, which is the fastest the lab has followed this train yet.

Two accounting notes. Anomaly's two organization-wide figures are the search API's totals — 1828 pull requests opened and 674 issues opened — which count beyond the table's 29 rows: the pull requests lie one each in thorn-packages and transcribe.cpp, the issues one each in opentunnel, opentui and blood-watch and two in thorn. On the Vercel side, the tracked repositories flags, sandbox and vercel-plugin had no activity in the window; on the Laravel side, baton, cashier-stripe, cloud-cli, nightwatch, octane, passport, pulse, reverb and sanctum had none either. Every other figure in every box is the sum of its own table's rows.

Method: the three organization halves and Rob's GitHub were gathered from the GitHub API with GET requests only, against the window Jan 1, 12:00:08 UTC → Jan 2, 12:00:08 UTC — per-repository commits, pull requests, issues and releases for every active repository, with Anomaly's two organization-wide lines set against the search API's totals for the same window. Rob's half covers public repositories of the wink- account only, and its Elsewhere searches both answered. Every state named as open, closed or merged was read from the API again before this edition was committed. The bookmarks are the 2027-01-01 archive of wink-/Twitter-bookmarks, read with the repository's own parser: 5 cards, every card one row. The Nightly Blood card was gathered from the experiment's own docs and eval results, read-only. Links were resolved against the API before the commit.
