# The Daily Paper

A daily intelligence brief in five parts: what changed across [Anomaly](https://github.com/anomalyco),
[Vercel](https://github.com/vercel) and [Laravel](https://github.com/laravel) on GitHub in the last 24 hours, what happened
on Rob's own GitHub in that time, and what Rob bookmarked on X — one edition each morning, dense and written for use.
From 2026-12-29 on, every edition also carries **Nightly Blood**: one showcase card of the lab's nightly free-agent
experiment, vision included.

- **Read it:** https://wink-.github.io/daily-paper/
- **Subscribe:** [Atom feed](https://wink-.github.io/daily-paper/feed.xml), one entry per edition.
- **For agents:** [llms.txt](https://wink-.github.io/daily-paper/llms.txt) is the short guide; the latest edition as
  [JSON](https://wink-.github.io/daily-paper/latest.json) or [Markdown](https://wink-.github.io/daily-paper/latest.md);
  every edition as [data](https://wink-.github.io/daily-paper/index.json).
- **Schedule:** one edition at 7:00 AM America/New_York. It is dated for that morning and published as
  `YYYY-MM-DD.html` in this repository.

## What an edition covers

| Part | Window | Source |
|---|---|---|
| Anomaly Watch | The 24 hours ending when the edition is compiled, in UTC; the edition names both ends | `anomalyco` on GitHub, read through its API: commits, releases, pull requests, issues, new repositories |
| Vercel Watch | The same 24 hours | `vercel` on GitHub through the curated watchlist (`watchlist.json`): Next.js, Turborepo, the AI SDK and the rest of the watchlist, plus every new public organization repository since `track_new_since`, read the same way |
| Laravel Watch | The same 24 hours | `laravel` on GitHub through the curated watchlist (`watchlist.json`): the framework and the packages around it, which our Laravel app is built on, plus every new public organization repository since `track_new_since`, read the same way |
| Rob's GitHub | The same 24 hours | The public repositories of the [`wink-`](https://github.com/wink-) account, read through its API |
| Nightly Blood | The night before the edition | The lab's nightly free-agent experiment dated that night, read only from its own docs — its README, its project charter and the results its evaluation recorded — never run and never changed |
| From the Bookmarks | The latest bookmark archive on or before the edition date | The `YYYY-MM-DD.html` archive pages of [`wink-/Twitter-bookmarks`](https://github.com/wink-/Twitter-bookmarks) |

Every edition is a brief, from 2026-12-21 on, with Laravel Watch from 2026-12-22 and Nightly Blood from 2026-12-29:

- a header with the date, the window, the section links, and a ribbon of figures;
- the **lead**, then **Signals for us**: three to five worth tracking, each labelled `[claim]` (what a source
  says) and `[ours]` (what we read into it);
- **Anomaly Watch**, **Vercel Watch** and **Laravel Watch**, each with its numbers box, a table of its active repositories
  and five groups of items; **Rob's GitHub** with the same and four groups;
- **Nightly Blood** (from 2026-12-29): one showcase card of the night's free-agent experiment — what it is, from the
  experiment's own docs and eval results; who it is for and why, and a pitch for taking it further, both our
  inference, the pitch honest about limits; why it's wild; and the experiment, its date and the Blood version in
  its source line. A night with no experiment leaves a quiet line instead;
- **From the Bookmarks**: the themes, then a ledger with one row for every card of the day's archive — its
  handle and link, a gist in the author's terms, a kind, its media as text, and a verdict (**Test**, **Watch**,
  **Adopt**, **Park**) with an angle that keeps the claim apart from our read. Park is a fine answer;
- **Lab angles: try next**: at most two time-boxed tests, each from a Test row, with its pass or fail written
  first. From 2026-12-30 on, each test's **Test** badge is a button: clicking it copies that test's
  editor-authored prompt — a complete, standalone task brief ready to paste into an agent's composer — to the
  clipboard, with the prompt itself kept in a hidden block on the page and a status line announcing the copy.
  A failed copy reveals the prompt, so it can be selected and copied by hand; and the **Editor's Note**.

A quiet day is reported as a quiet day. Every claim links to its source, on GitHub or on X, and nothing is
invented: a number inside a bookmark is its author's. The Rob's GitHub part covers public repositories only: a
private repository is never read, named or linked. The two editions before 2026-12-21 keep the paper's earlier
layout and are still held to it.

## The watchlist

[`watchlist.json`](watchlist.json) curates which repositories of Vercel and Laravel the paper tracks. Anomaly
stays read organization-wide, and Rob's GitHub reads Rob's public repositories. Effective with the 2026-12-30
edition, the Vercel and Laravel halves cover the tracked set and nothing else: their activity tables hold one row
for each tracked repository pushed in the window, busiest first, and their numbers boxes sum the table's rows.

| Field | What it is |
|---|---|
| `schema_version` | `1` |
| `track_new_since` | The date from which every public repository the organization creates is tracked automatically |
| `organizations.vercel` | The Vercel repositories tracked: lowercase slugs, unique, sorted |
| `organizations.laravel` | The Laravel repositories tracked: lowercase slugs, unique, sorted |

A tracked repository is a name under the organization in the file, plus every public organization repository
created on or after `track_new_since` — a new repository joins the watch on its own, no edit needed. To curate by
hand, add a slug to the organization's list or remove one (lower case, keeping the list sorted); the next edition
follows the file. Anomaly's half is never curated: it scans the whole organization, with its own organization-wide
totals.

## Files for agents

Besides the HTML and the feed, every edition exists as data and as text, built from the editions by
`scripts/build_agent_files.py` (standard library only) and committed by the workflow after each push:

| File | What it holds |
|---|---|
| `data/YYYY-MM-DD.json` | The edition as data (`schema_version` 1): headline, dek, window, lead, sections as blocks, the ribbon, the signals, the bookmark ledger with `for_us` and `angle.claim` / `angle.ours`, the tests (from 2026-12-30 on each with its `prompt` when the edition holds one), and full addresses |
| `YYYY-MM-DD.md` | The edition as Markdown, each test prompt appended under `### Test prompt:` when the edition holds one |
| `latest.json`, `latest.md` | The newest edition's two files |
| `index.json` | Every edition, newest first: date, headline, dek and its addresses |
| `llms.txt` | A short guide to the site: where to start, the address patterns, the field notes, the schedule |
| `llms-full.txt` | Every edition's Markdown, oldest first, each under its date |
| `robots.txt`, `sitemap.xml` | For crawlers: everything may be fetched; every address is listed |

The same editions give the same files, byte for byte. Each edition's head links its own JSON and Markdown, and
[the archive index](index.html), which wears the brief's style sheet, links them where a reader sees them.

## How it is made

An automation plays the night editor: it gathers the five sources read-only, writes the edition and adds it to
[this archive](https://wink-.github.io/daily-paper/), then commits those two files. The instructions it follows,
in full, are [`editor-prompt.md`](editor-prompt.md). It starts each edition from
[`templates/edition-brief.html`](templates/edition-brief.html) and inlines
[`templates/edition-brief.css`](templates/edition-brief.css) and
[`templates/edition-brief.js`](templates/edition-brief.js) whole, so every edition looks and behaves the same; it
reads the bookmark archive with [`scripts/parse_cards.py`](scripts/parse_cards.py), so every card's number,
handle, link and media are the archive's own.

A workflow then rebuilds `feed.xml` (`scripts/build_feed.py`) and the files for agents, commits them, and holds
everything to the paper's shape. Four commands check that all of it holds:

- `python3 scripts/check_edition.py --check` exits 0 when every edition has the shape the prompt asks for — the
  brief's header, sections, groups, numbers boxes, activity tables, ledger, signals and tests, and its style sheet
  equal to the template's —, when the index lists each edition once, newest first, with its date, headline and
  dek, and when the feed carries one entry per edition with the lead's title, summary and link. From 2026-12-30 on
  it also holds a brief's one inline script to `templates/edition-brief.js`, byte for byte, its Test badges to the
  copy-button shape, and each test's hidden prompt to its length and its public wording; a brief from that day may
  carry the style sheet of an earlier revision of the file (named by its sha256 in the checker's history), and
  every other button and script stays forbidden. It exits 1 otherwise, naming each problem with its file and
  line. It reads nothing from the network and holds no view of the facts: whether an edition is true is the
  editor's own check, step 10 of the prompt. Before a push the workflow has not yet rebuilt the feed or written
  the new edition's files for agents, so the prompt runs it with `--skip-feed`.
- `python3 scripts/build_feed.py --check` exits 0 when the committed feed is what the builder would write and
  `index.html` still links the feed.
- `python3 scripts/build_agent_files.py --check` exits 0 when the files for agents are what the editions give.
- `python3 -m unittest discover -s scripts -p "test_*.py"` runs the tests: the feed builder, the edition checker
  in both layouts and in the brief's shapes, with and without Laravel Watch and with and without the Nightly Blood
  card, the files for agents, the bookmark parser, the agreement between the editor's prompt, the index and the
  workflow, the curated watchlist, and the prompt's rule that Rob's GitHub covers public repositories only.

## Before The Daily Paper

Two papers came first. Both are kept as archives, frozen as of December 19, 2026:

- [The Anomaly Ledger](https://wink-.github.io/anomaly-ledger/) covered what changed across Anomaly on GitHub ·
  [its feed](https://wink-.github.io/anomaly-ledger/feed.xml)
- [The Bookmark Ledger](https://wink-.github.io/Twitter-bookmarks/newspaper/) was the nightly newspaper from
  Rob's bookmarks · [its feed](https://wink-.github.io/Twitter-bookmarks/newspaper/feed.xml)
