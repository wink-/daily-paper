# The Daily Paper

A daily paper in three parts: what changed across [Anomaly](https://github.com/anomalyco) on GitHub in the last 24
hours, what happened on Rob's own GitHub in that time, and what Rob bookmarked on X, synthesized into one edition
each morning.

- **Read it:** https://wink-.github.io/daily-paper/
- **Subscribe:** [Atom feed](https://wink-.github.io/daily-paper/feed.xml), one entry per edition.
- **Schedule:** one edition at 7:00 AM America/New_York. It is dated for that morning and published as
  `YYYY-MM-DD.html` in this repository.

## What an edition covers

| Part | Window | Source |
|---|---|---|
| Anomaly Watch | The 24 hours ending when the edition is compiled, in UTC; the edition names both ends | `anomalyco` on GitHub, read through its API: commits, releases, pull requests, issues, new repositories and README changes |
| Rob's GitHub | The same 24 hours | The public repositories of the [`wink-`](https://github.com/wink-) account, read through its API: active and new repositories, commits, pull requests, issues and releases |
| From the Bookmarks | The latest bookmark archive on or before the edition date | The `YYYY-MM-DD.html` archive pages of [`wink-/Twitter-bookmarks`](https://github.com/wink-/Twitter-bookmarks) |

Each edition opens with a lead story and its deck, then runs, in this order:

- **Top Stories**
- **Anomaly Watch:** OpenCode & Rune · Releases & PRs · Tools & Libraries · Upstream for Our Lab · What to Watch
- **Rob's GitHub:** The window in numbers · What Rob is building · Shipped & merged · Open threads & next
- **From the Bookmarks:** the themes · Threads to Watch · One Thing to Try Tomorrow
- **Editor's Note**

A quiet day is reported as a quiet day. Every claim links to its source, on GitHub or on X, and nothing is
invented. The Rob's GitHub part covers public repositories only: a private repository is never read, named or
linked.

## How it is made

An automation plays the night editor: it gathers the three sources read-only, writes the edition and adds it to
[this archive](https://wink-.github.io/daily-paper/), then commits those two files. The instructions it follows,
in full, are [`editor-prompt.md`](editor-prompt.md).

`feed.xml` is built from the editions by `scripts/build_feed.py`, which needs only the Python standard
library, and a workflow rebuilds it after every push that touches an edition, the index, the builder or the
workflow itself. On the same runs it holds the editions, the index and the feed to the paper's shape.
Three commands check that all of it holds:

- `python3 scripts/build_feed.py --check` exits 0 when the committed feed is what the builder would write and
  `index.html` still links the feed, and 1 otherwise. Until the first edition exists the feed is a valid, empty
  document, so this passes from the start.
- `python3 scripts/check_edition.py --check` exits 0 when every edition has the shape the prompt asks for
  (one lead with its headline and dek, the sections in order and none of them empty, nothing that runs or
  loads from outside the page, every relative link resolving), when the index lists each edition once,
  newest first, with its date, headline and dek, and when the feed carries one entry per edition with the
  lead's title, summary and link. It exits 1 otherwise, naming each problem with its file and line. It reads
  nothing from the network and holds no view of the facts: whether an edition is true is the editor's own
  check, step 8 of the prompt. Before a push the workflow has not yet rebuilt the feed for the new edition,
  so the prompt runs it with `--skip-feed`, which leaves `feed.xml` out.
- `python3 -m unittest discover -s scripts -p "test_*.py"` runs the tests: the feed builder, the index's link,
  the edition checker, the agreement between the editor's prompt and the index, and the prompt's rule that
  Rob's GitHub covers public repositories only.

## Before The Daily Paper

Two papers came first. Both are kept as archives, frozen as of December 19, 2026:

- [The Anomaly Ledger](https://wink-.github.io/anomaly-ledger/) covered what changed across Anomaly on GitHub ·
  [its feed](https://wink-.github.io/anomaly-ledger/feed.xml)
- [The Bookmark Ledger](https://wink-.github.io/Twitter-bookmarks/newspaper/) was the nightly newspaper from
  Rob's bookmarks · [its feed](https://wink-.github.io/Twitter-bookmarks/newspaper/feed.xml)
