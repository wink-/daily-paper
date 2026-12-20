# The Daily Paper — December 20, 2026

**OpenCode Puts GUI Plugins on the Web, and the Lab Verified the Release Before Midnight**

*Two releases in ten hours: 2.6.5 rebinding the composer, 2.6.6 running GUI plugins in a browser tab and against remote servers — while on Rob's side of the paper, proofkit and sidebar-dividers were verified against 2.6.5 and merged by 23:51 UTC, two and a half hours after it shipped.*

_Both halves, one loop_

Edition: https://wink-.github.io/daily-paper/2026-12-20.html · Data: https://wink-.github.io/daily-paper/data/2026-12-20.json

Window: Dec 19, 12:00:10 UTC → Dec 20, 12:00:10 UTC

OpenCode shipped twice in this window. [v2.6.5](https://github.com/anomalyco/opencode/releases/tag/v2.6.5) landed at 21:22 UTC with configurable prompt shortcuts — all five send and newline actions rebindable ([#73023](https://github.com/anomalyco/opencode/pull/73023)). [v2.6.6](https://github.com/anomalyco/opencode/releases/tag/v2.6.6) followed at 07:28 with the change the lab has been waiting for: "GUI plugins on Web and remote servers" — experimental GUI plugins now run in OpenCode Web and against remote servers in Desktop, isolated per server, with bundles fetched once through a new include=files plugin API with extension, symlink, and size checks ([#73679](https://github.com/anomalyco/opencode/pull/73679), [#73713](https://github.com/anomalyco/opencode/pull/73713)).

On the other side of this paper, the loop had already closed once: at 23:41 UTC — two and a half hours after 2.6.5 shipped — proofkit's SDK was bumped and the released tag verified ([#36](https://github.com/wink-/opencode-proofkit/pull/36)), and sidebar-dividers' contract allowlist was refreshed the same minute ([#5](https://github.com/wink-/opencode-sidebar-dividers/pull/5)). Both merged at 23:51. 2.6.6 now moves the target again — the sidebar's headers and grouping were also reworked ([#73717](https://github.com/anomalyco/opencode/pull/73717)) — and the second verification pass is the lab's next move.

## Top Stories

### Darkline's Sixth Release in Two Days Adds Tabs — and the Crowd Keeps Testing

### Darkline's Sixth Release in Two Days Adds Tabs — and the Crowd Keeps Testing

Darkline · [v1.1.2](https://github.com/anomalyco/darkline/releases/tag/v1.1.2) · [v1.1.3](https://github.com/anomalyco/darkline/releases/tag/v1.1.3) · [v1.2.0](https://github.com/anomalyco/darkline/releases/tag/v1.2.0)

Three more releases landed within ten hours of the first three: [1.1.2](https://github.com/anomalyco/darkline/releases/tag/v1.1.2) shared ICC transforms across threads to cut memory on graphics-heavy PDFs; [1.1.3](https://github.com/anomalyco/darkline/releases/tag/v1.1.3) reused decoded soft masks for a "over 20x" speedup on high-resolution slides; and [1.2.0](https://github.com/anomalyco/darkline/releases/tag/v1.2.0) added horizontal-or-vertical tabs with a collapsible icon rail. Two more iOS TestFlight betas went up. That is six releases in about 28 hours since 1.0, and the users noticed — Rob's bookmarks carry kmdr celebrating "Darkline web mobile! PDFs for mobile browsers" ([the post](https://x.com/kmdrfx/status/2134412270595621198)) with a screen recording.

Why it matters

Six releases in two days with a public changelog this specific is a team converting launch attention into fixes before the attention fades — and 21 new issues in the window say the users are holding up their side.

### Nightmail's Rust Origin Starts Sending

### Nightmail's Rust Origin Starts Sending

Nightmail · [#1443](https://github.com/anomalyco/nightmail/pull/1443)

The cutover reached the hardest path: "enable NIGHTMAIL_ORIGIN_SENDS=on for direct/batch sends" ([#1443](https://github.com/anomalyco/nightmail/pull/1443)), the campaign send and schedule launch path ported ([#1436](https://github.com/anomalyco/nightmail/pull/1436)), shadow sends enabled behind a raised CPU cap ([#1440](https://github.com/anomalyco/nightmail/pull/1440)), and Rust dispatch partitions extended to us-east-2 ([#1446](https://github.com/anomalyco/nightmail/pull/1446)). Reads went to production Saturday; sends are the revenue path, and they are now routing. Off GitHub, Nightmail's own author posted "subtenants, now in nightmail.dev" ([vogel's post](https://x.com/ryanvogel/status/2134365938619388413)).

Why it matters

Reads are reversible; sends touch deliverability and money. Rolling them behind sample rates, shadow traffic, and partitions is the disciplined version of a scary migration.

### Wrath, the Home-Automation Research Platform, Grows a Plugin System

### Wrath, the Home-Automation Research Platform, Grows a Plugin System

Wrath · [#139](https://github.com/anomalyco/wrath/pull/139) · [#136](https://github.com/anomalyco/wrath/pull/136)

Wrath's 23 commits built the third leg of a plugin platform: scaffolding via wrath plugins new ([#139](https://github.com/anomalyco/wrath/pull/139)), "single-file index.js user plugins, receive-only MQTT, and shared DSMR helper" ([#136](https://github.com/anomalyco/wrath/pull/136)), an offline fixture runner for plugin tests ([#138](https://github.com/anomalyco/wrath/pull/138)), folder errors surfaced with catalog refresh ([#137](https://github.com/anomalyco/wrath/pull/137)), and authoritative cloud discovery that "fail[s] closed on malformed replies" ([#145](https://github.com/anomalyco/wrath/pull/145)). A honesty pass fixed "22 factual mismatches across README, docs, and integration catalog" ([#129](https://github.com/anomalyco/wrath/pull/129)).

Why it matters

Everything-for-a-plugin arrived in one day — scaffold, spec, offline test runner, failure surfacing — the same skeleton that makes OpenCode's plugin ecosystem trustworthy.

### Isocast 0.0.11 Gets Its Tagged Release — Mac, Linux, and a Windows Preview

### Isocast 0.0.11 Gets Its Tagged Release — Mac, Linux, and a Windows Preview

Isocast · [v0.0.11](https://github.com/anomalyco/isocast/releases/tag/v0.0.11)

Yesterday's release commit became a tagged GitHub release at 19:10 UTC: [v0.0.11 Alpha](https://github.com/anomalyco/isocast/releases/tag/v0.0.11) ships "for Apple silicon Macs (macOS 14 or later), Linux, and an unsigned Windows x64 preview installer" — the first Windows artifact, delivered through the Release workflow PR merged into the release. On a Mac it updates in-app; on Linux there are distribution packages.

Why it matters

A release commit without artifacts is a claim; tagged assets for three operating systems are a product. The lab's own releases should clear the same bar.

## Anomaly Watch — OpenCode & Rune

### After 2.6.6: Remote Plugin Hardening and a Web Bundle Diet

### After 2.6.6: Remote Plugin Hardening and a Web Bundle Diet

OpenCode · dev branch

The 183 post-release commits went straight at the new frontier: "harden remote plugin host and app-half scoping" ([#73886](https://github.com/anomalyco/opencode/pull/73886)) and "scope Workspace service calls to plugin origin server" ([#73856](https://github.com/anomalyco/opencode/pull/73856)) tighten exactly the per-server isolation 2.6.6 introduced. The web client is being split out of its initial wasm bundle piece by piece — find bar, transcript index, picker overlays, automations. Twelve Rune pins this window, including one labelled "Wave 14 perf bundle" ([#73866](https://github.com/anomalyco/opencode/pull/73866)).

Why it matters

Shipping a platform feature and hardening it the same day is the difference between a demo and a surface — and every hardening commit is a rule our lab's plugins will live under.

### Rune Grinds the Frame Budget: SWAR Strings and Fast Huffman

### Rune Grinds the Frame Budget: SWAR Strings and Fast Huffman

Rune · dev branch

Rune absorbed 229 commits, 147 of them performance: borrow-free SWAR string scanning with a two-digit integer LUT in rune-json ([#10597](https://github.com/anomalyco/rune/pull/10597)), a guarded 64-bit fast Huffman path in its zlib inflater ([#10604](https://github.com/anomalyco/rune/pull/10604)), and offscreen empty subtree reuse across spatial cull shifts ([#10600](https://github.com/anomalyco/rune/pull/10600)). Generic builders for drawers, navigation stacks, docks, and wheel pickers were outlined ([#10601](https://github.com/anomalyco/rune/pull/10601)). anomaly-rune-ui bumped its pin twice ([commits](https://github.com/anomalyco/anomaly-rune-ui)).

Why it matters

The perf work is now organized into numbered waves that downstream consumes on a clock — the mechanization our rune-factory standing rule anticipates.

## Anomaly Watch — Releases & PRs

- OpenCode Mobile — two App Store train releases: [v0.572.1](https://github.com/anomalyco/opencode-mobile/releases/tag/ios/v0.572.1) (perf-script fix) and [v0.573.0](https://github.com/anomalyco/opencode-mobile/releases/tag/ios/v0.573.0) (coalesced snapshot refreshes, project/model caching, home prefetch).
- Darkline — two more internal iOS TestFlight betas ([6ebcd4d6](https://github.com/anomalyco/darkline/releases/tag/ios-beta-6ebcd4d61fcd), [9709f6dc](https://github.com/anomalyco/darkline/releases/tag/ios-beta-9709f6dc7c79)); 29 PRs and 38 issues updated, and 21 issues opened, in the window.
- Spaceman, the macOS tiling WM — a focus fix ([#992](https://github.com/anomalyco/spaceman/pull/992)), a focus test with observations ([#996](https://github.com/anomalyco/spaceman/pull/996)), and a Rune bump with a codebase quality pass ([#997](https://github.com/anomalyco/spaceman/pull/997)).
- Browse — Firefox upload support documented with emulation and settings gaps listed ([#622](https://github.com/anomalyco/browse/pull/622), a README change).
- Quiet but moving: homebrew-[tap](https://github.com/anomalyco/homebrew-tap) pushed two commits (tap); tear one; psychoscript and deadbolt carried updated PRs without new commits; [opentui-index](https://github.com/anomalyco/opentui-index) refreshed package facts (opentui-index).

## Anomaly Watch — Tools & Libraries

### models.dev: Zen Adds Three, and GLM Gets an Ultra-Fast Route

### models.dev: Zen Adds Three, and GLM Gets an Ultra-Fast Route

models.dev · dev branch

The Zen catalog grew by Nemotron 3.5 Super VL ([#17351](https://github.com/anomalyco/models.dev/pull/17351)), Hy4 ([#17350](https://github.com/anomalyco/models.dev/pull/17350)), and MiniMax M3.1 Flash ([#17349](https://github.com/anomalyco/models.dev/pull/17349)). The GLM 5.3 Flash and Kimi K3.1 Pro Fast pair reached the opencode-go plan ([#17346](https://github.com/anomalyco/models.dev/pull/17346)) and Fireworks listed a "GLM 5.3 Flash Ultra-fast route" ([#17332](https://github.com/anomalyco/models.dev/pull/17332)); DeepInfra and Hugging Face picked up Muse-Glimmer-1.5-30B ([#17333](https://github.com/anomalyco/models.dev/pull/17333)). Eighty-six commits in all, mostly syncs.

Why it matters

The fast-model pair the lab runs on keeps widening its distribution — same models, more doors, which matters when a lab eval needs capacity in a specific region.

### Hex Turns Its Capture Work Into a Screenshots Suite

### Hex Turns Its Capture Work Into a Screenshots Suite

Hex · dev branch

The dictation app spent the window on its visual side: screenshots and saved recordings browsed "in one timeline" ([#4214](https://github.com/anomalyco/hex/pull/4214)), trimming and microphone-plus-system audio mixing in the native editor ([#4177](https://github.com/anomalyco/hex/pull/4177)), a Quick Access card redesign ([#4175](https://github.com/anomalyco/hex/pull/4175)), full-size Annotate keyframes decoded on the GPU on Windows ([#4217](https://github.com/anomalyco/hex/pull/4217)), and Chinese dictation on Android ([#4212](https://github.com/anomalyco/hex/pull/4212)).

Why it matters

Dictation plus capture plus annotation in one app is becoming an agent-observation toolkit — the recording side of what the lab does with screenshots today.

## Anomaly Watch — Upstream for Our Lab

### 2.6.6 Moves the Verification Target — Again, on Purpose

### 2.6.6 Moves the Verification Target — Again, on Purpose

OpenCode · watch items for proofkit and sidebar-dividers

The lab's Saturday-night verification of 2.6.5 ([proofkit#36](https://github.com/wink-/opencode-proofkit/pull/36), [sidebar-dividers#5](https://github.com/wink-/opencode-sidebar-dividers/pull/5)) was correct and already superseded: 2.6.6 changes where GUI plugins run (Web and remote servers, isolated per server, [#73679](https://github.com/anomalyco/opencode/pull/73679)) and reworks the sidebar's headers and grouping — collapsible Pinned and Projects headers, indented rows with a guide rail ([#73717](https://github.com/anomalyco/opencode/pull/73717)). The verification threads are in different states: [proofkit#6](https://github.com/wink-/opencode-proofkit/issues/6), the 2.6.4 verification issue, was closed as completed on December 19, while [sidebar-dividers#1](https://github.com/wink-/opencode-sidebar-dividers/issues/1) is still open. Both call for a second pass against 2.6.6.

Why it matters

Two releases in ten hours is the environment the lab planned for: verify against releases, expect the target to move, and keep the pass small enough to repeat.

### Rune's Waves Meet the Lab's Rule

### Rune's Waves Meet the Lab's Rule

Rune · dependency velocity

OpenCode Desktop pinned twelve Rune SHAs this window, one of them a numbered "Wave 14 perf bundle" ([#73866](https://github.com/anomalyco/opencode/pull/73866)) — Rune's perf work now ships in consumable batches. On Rob's side, rune-factory already re-pinned to d8452f85 with a GPU-verified Windows run and taught rf trial to carry a starter's changes across a pin ([#4](https://github.com/wink-/rune-factory/pull/4), [#5](https://github.com/wink-/rune-factory/pull/5)) — the standing rule's mechanics being built while the velocity continues.

Why it matters

Upstream organizes its churn into waves; the lab's answer is a scripted re-pin and re-eval. Both halves of that sentence now exist.

## Anomaly Watch — What to Watch

- OpenCode — the remote-plugin hardening commits landing on dev point to a 2.6.7 shaped by whatever 2.6.6's Web-plugin users find first.
- Nightmail — shadow sends and the us-east-2 partitions are staging for full send cutover; watch the sample-rate knobs.
- Darkline — 1.2.0's tabs-and-rail rework is the biggest interface change since 1.0; expect fast follow-ups.
- Isocast — the unsigned Windows installer's first user reports, and the [10-bit recording issue](https://github.com/anomalyco/isocast/issues/355) still waiting on a reply.
- Wrath — a plugin system this fresh will grow its first third-party plugins; the offline fixture runner is the tool to watch.

## Rob's GitHub — The window in numbers

**Rob's GitHub, Dec 19 12:00:10 UTC → Dec 20 12:00:10 UTC (public repositories only)**

- 112 public repositories in the listing; 20 are forks, left out of every count below
- 7 public repositories active in the window
- 1 new public repository (daily-paper); 2 more — baku and solidcraft — are new forks
- 89 commits on default branches
- 20 by Rob (wink- / Rob Winkky) · 32 Oracle Lab · 34 "CAD Workshop" (automation) · 2 Oracle Newsroom · 1 github-actions[bot]
- 19 pull requests opened, and the same 19 merged — every one authored by Rob's account
- 0 issues opened, 0 closed; rune-factory#2 stayed open and was executed
- 1 release: proofkit v0.1.8 — the baku fork shipped two more, inside a fork
- 1 pull request opened elsewhere: tangency-labs/solidcraft#35248, still open

## Rob's GitHub — What Rob is building

### cad-workshop's 35-Commit Day: Four Tracks, Three Sprints, One Merge by Rob

### cad-workshop's 35-Commit Day: Four Tracks, Three Sprints, One Merge by Rob

wink-/cad-workshop · [PR #4](https://github.com/wink-/cad-workshop/pull/4)

The workshop app took 35 commits from its automation (author name "CAD Workshop"): four refactor tracks merged at 23:31 UTC — shared infrastructure, intelligence-zen, studio backend, studio frontend — then three usability sprints covering viewer ergonomics and the Design editor, Studio dialogs and shortcuts, and grouped CLI help with project lifecycle APIs. Along the way it learned to inspect native SolidCraft assemblies and motion studies, author public scenes in Baku and verify Blender HIP renders, support mixed drawer slide lengths with accurate rail spans, and run opt-in Windows Baku HIP and HIP RT rendering. Rob's own merge closed PR #4, "Block stale wood shop packets and speed up repeat validation."

Why it matters

This is the workshop the papers describe elsewhere taking shape: SolidCraft geometry, Baku rendering, and wood-shop reality in one codebase — with its agent writing in tracked, reviewable merges.

### The Papers Got Their Infrastructure

### The Papers Got Their Infrastructure

wink-/daily-paper · [PR #4](https://github.com/wink-/daily-paper/pull/4) · [PR #5](https://github.com/wink-/daily-paper/pull/5)

The Daily Paper repository was created mid-window (14:31 UTC Saturday), published its first edition at 14:50, and absorbed five PRs by 17:51: three corrections to that edition, an editor's pre-commit checklist, the Rob's GitHub section this edition is the first to carry, an edition checker (scripts/check_edition.py), and a workflow change so the check runs before any commit. The predecessor papers were retired properly: anomaly-ledger and Twitter-bookmarks each gained an Atom feed and a notice pointing readers here ([#1](https://github.com/wink-/anomaly-ledger/pull/1)–[#3](https://github.com/wink-/anomaly-ledger/pull/3), [#1](https://github.com/wink-/Twitter-bookmarks/pull/1)–[#2](https://github.com/wink-/Twitter-bookmarks/pull/2)), and Twitter-bookmarks posted its 24-card archive for 2026-12-19.

Why it matters

The night editor's rules are now enforced by script, not memory — the same verify-before-promote discipline the lab applies to code, applied to prose.

### Two New Forks, and One Contribution Upstream

### Two New Forks, and One Contribution Upstream

wink-/baku · wink-/solidcraft · [tangency-labs#35248](https://github.com/tangency-labs/solidcraft/pull/35248)

Two of the three new repositories are forks, counted separately from the totals. The baku fork — "Baku for AMD Radeon on Windows x64… Community fork with portable releases and GPU checks" — was the window's busiest: Rob signed and timestamped the Windows binaries, added Radeon diagnostics, published verification instructions, and cut two releases, [v0.7.5-hiprt.1](https://github.com/wink-/baku/releases/tag/v0.7.5-hiprt.1) and [v0.7.5-hiprt.2](https://github.com/wink-/baku/releases/tag/v0.7.5-hiprt.2). The solidcraft fork tracks the tangency-labs CAD kernel, where a bot merged three upstream fixes; and Rob went upstream himself, opening [#35248](https://github.com/tangency-labs/solidcraft/pull/35248) — "Kernel: interference checks resolve small gaps between side-by-side cylinders" — in the 22,300-star parent, where it awaits review.

Why it matters

Forking for a hardware target (AMD on Windows) and contributing kernel fixes back upstream are the two halves of being a good citizen in someone else's ecosystem — Rob did both in one window.

## Rob's GitHub — Shipped & merged

Nineteen pull requests opened and merged, all authored by Rob's account, with the lab agents doing the commits behind most of them. The releases and verifications that matter:

- proofkit v0.1.8 ([release](https://github.com/wink-/opencode-proofkit/releases/tag/v0.1.8), 14:32 UTC) — the CLI now answers --help and --version before anything runs ([#33](https://github.com/wink-/opencode-proofkit/pull/33)); both the v0.1.7 and v0.1.8 tags were recorded installing and running in OpenCode ([#32](https://github.com/wink-/opencode-proofkit/pull/32), [#35](https://github.com/wink-/opencode-proofkit/pull/35)); then the SDK moved to 2.6.5 and the released tag was verified ([#36](https://github.com/wink-/opencode-proofkit/pull/36)).
- sidebar-dividers — contract allowlist refreshed at OpenCode 2.6.5 with the verification recorded ([#5](https://github.com/wink-/opencode-sidebar-dividers/pull/5)).
- rune-factory — Rune pinned to d8452f85, "verified on Windows with a GPU", golden images re-baselined ([#4](https://github.com/wink-/rune-factory/pull/4)); rf trial now carries a starter's own changes across a pin ([#5](https://github.com/wink-/rune-factory/pull/5)).
- The three papers' repos — Atom feeds added, archive notices posted, the edition checker landed, and Twitter-bookmarks' nightly archive ran on schedule (24 cards).

## Rob's GitHub — Open threads & next

- tangency-labs/solidcraft#35248 — Rob's interference-check kernel fix sits open upstream; a first external contribution to a 22,300-star project deserves a gentle nudge if it sits.
- rune-factory#2 — the standing-rule issue stays open by design; this window it was executed for the first time (pin d8452f85, GPU-verified). The remaining work is the pin-drift check that makes the next bump automatic.
- sidebar-dividers#1 — open: the 2.6.5 verification pass is done; the issue needs its 2.6.6 pass, since GUI plugins on Web and the sidebar header rework touch exactly what it covers. proofkit#6, the 2.6.4 verification issue, is closed as completed and so is not an open thread; proofkit's 2.6.6 pass starts with a new issue.
- The baku fork — signed Radeon builds and verification instructions are published; the next signal is the first outside user running them.
- cad-workshop — the CDP browser smoke test and JS integrity gate landed; the usability sprints leave CLI help, deep links, and lifecycle APIs to exercise.

## From the Bookmarks

24 cards from the [2026-12-19 archive](https://github.com/wink-/Twitter-bookmarks/blob/main/2026-12-19.html) — the latest available when this edition was written; the 20th's archive had not been posted yet. The loudest theme is not about agents in the abstract: it is Anomaly's tools turning up in strangers' toolboxes.

### Anomaly's Tools, in Other People's Stacks

### Anomaly's Tools, in Other People's Stacks

Five of 24 cards

BREAD listed a whole personal stack and Anomaly holds three slots: "Dictation: Hex by @anomalyco", "Headless Blender/3D: Baku (by @anomalyco)", and @opencode for models ([the post](https://x.com/bread_/status/2134111622126084199)). David Hill is "exploring app icons and character design — built with Baku, fully controlled by code" ([the post](https://x.com/iamdavidhill/status/2134046541732356313)). kmdr built a "Baku Render Farm UI — Agents do all the work so I need something to watch. Written in blood" ([the post](https://x.com/kmdrfx/status/2134144397058916495)) and celebrated Darkline's mobile web. vogel — Isocast's author — shipped "subtenants, now in nightmail.dev" ([the post](https://x.com/ryanvogel/status/2134365938619388413)) and is rewriting anoma.ly/crypt in Blood, "the app size is over 11x smaller." Even Aman's list of 50 open-source YC companies leads with anomalyco/opencode ([the post](https://x.com/amankumarhq/status/2134172783043363102)).

Why it matters

A stack list is the sincerest form of adoption data. Three Anomaly tools in one stranger's daily kit, plus a community member building a watch-UI for Baku — that is an ecosystem, not a changelog.

### Agents Get Their Own Computers

### Agents Get Their Own Computers

The window's running argument

Theo floated a "$100ish USB-C KVM that let your agents get 'full control' over a computer to unblock permission pop-ups in MacOS remotely" ([the post](https://x.com/theo/status/2134453103634337838)). X answered with Grok Build's cloud Mac — "Cloud Agents can now run in parallel across every OS… build iOS apps in Xcode, test them in the Simulator" — which Ryan yi greeted with a $30-Premium astonishment post ([the post](https://x.com/zsy041025/status/2134267732925587721)) and Adam Wathan with "Amp has had this for a couple months already" ([the post](https://x.com/adamwathan/status/2134355971636162651)). DHH praised the agy cli's "wonderful multi-agent view" and wished it understood worktrees without an AGENTS.md instruction ([the post](https://x.com/dhh/status/2133881390529663439)). rose catalogued 16 free Google repos that turn Antigravity from "one agent guessing" into "teammates, a design system, a real browser and a phone" ([the post](https://x.com/rosenacry/status/2134272609202127019)).

Why it matters

The constraint moved from model quality to machine access — keys, screens, pop-ups, worktrees. The lab's fleet already lives on a real machine; that is suddenly an advantage worth naming.

### Faster Everything, and a Blender Killer

### Faster Everything, and a Blender Killer

Bun, Vercel, Rattle, and markets

AI.Engineer passed along Jarred Sumner's Bun AOT talk — Bun v1.5 compiles JavaScript and TypeScript to machine code — with the line of the window: "When frontier code agents let you write PRs with +14.7M LOC, -10.2M LOC in 46 days, engineering becomes an elevated form of monitoring the situation" ([the post](https://x.com/aiDotEngineer/status/2134068151776395430)). Guillermo Rauch announced "the legendary $5 Vercel plan of the prophecy" ([the post](https://x.com/rauchg/status/2134063735912460781)). Andrew claimed "We just killed Blender. Meet Bob. A 1.35mb 3D engine for Agents" written in Anthropic's Rattle ([the post](https://x.com/bndrw88/status/2134160684900602063)) — a shot across Baku's bow — while Rattle's own benchmarks claimed 65× smaller programs ([the post](https://x.com/RattleClient/status/2134102728188272665)). Matt Giannino's "I Spent $300,000 Building A Trading Bot. Here's How You Can Do It For Free" covers the markets column ([the post](https://x.com/MarketMovesMatt/status/2134231703313060058)).

Why it matters

Two of these are direct competitors to tools the lab depends on — Bob against Baku, Rattle against Blood — and both deserve a benchmark run before anyone switches.

### Threads to Watch

### Threads to Watch

- [jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem) — the repo behind Vera's "this is insane" ([the post](https://x.com/RFreverea/status/2134022998617420223)).
- Bob versus Baku — Andrew's 1.35 MB scripted-modeling engine against the lab's render workhorse; the claim is testable.
- agy cli worktrees — DHH's one-remaining-complaint is the exact UX bar for multi-agent tools.
- Bun v1.5 AOT — [the release](https://bun.com/blog/bun-v1.5) matters to anything the lab ships as a CLI.

### One Thing to Try Tomorrow

### One Thing to Try Tomorrow

Write the lab's own stack list, BREAD-style: one line per layer — dictation, orchestration, memory, sandboxes, fleet, render — naming the tool that fills each slot today. BREAD needed five Anomaly tools to finish his; the lab already owns pieces of most layers. Where a line has no tool, kmdr's Baku watch-UI is the pattern to copy: "Agents do all the work so I need something to watch."

## Editor's Note

Today's edition is one loop, drawn three times. Upstream shipped a platform change (GUI plugins off the desktop) and the lab verified against the release the same night it landed — then upstream moved again, on purpose. Darkline answered its launch crowd with six releases in two days. Nightmail walked its cutover from reads to sends without breaking stride. And in the bookmarks, strangers listed Anomaly tools as load-bearing parts of their working stacks.

Rob's own side of the ledger held the same shape at smaller scale: a release tagged and verified, a fork maintained with signed binaries, a kernel fix contributed upstream, and the papers themselves gaining the scripts that check their editor's work. The through-line is that verification is becoming the unit of care here — nothing is declared done because it was written, only because someone re-ran it against the moving target.
