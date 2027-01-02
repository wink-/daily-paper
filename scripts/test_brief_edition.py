#!/usr/bin/env python3
"""Tests for the brief, the layout of every edition from 2026-12-21 on. Offline.

Most tests build a small repository in a temporary directory (an edition in the brief's shape, an index that
lists it, the feed the builder makes of it, and the edition's own files for agents as empty stand-ins), then
break one thing and check what the checker says about it: one problem, naming the thing broken. A few read
this repository: its style sheet and its template.

Run from the repository:  python3 -m unittest discover -s scripts -p "test_*.py" -v
"""

from __future__ import annotations

import contextlib
import datetime as dt
import io
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # for a direct run; discovery adds it anyway
import build_feed  # noqa: E402
import check_edition as checker  # noqa: E402
from test_check_edition import DEK, HEADLINE, LINK, REPOSITORY, changed, entry, index, line_in  # noqa: E402

DAY = dt.date(2026, 12, 21)
LARAVEL_DAY = dt.date(2026, 12, 22)  # the first brief with Laravel Watch
NIGHTLY_DAY = dt.date(2026, 12, 29)  # the first brief with the Nightly Blood card
PROMPT_DAY = dt.date(2026, 12, 30)  # the first brief whose Test badge copies an editor-authored prompt
CSS = (REPOSITORY / "templates" / "edition-brief.css").read_text(encoding="utf-8")
JS = (REPOSITORY / "templates" / "edition-brief.js").read_text(encoding="utf-8")
DASH = "\N{EM DASH}"
QUIET = '<p class="quiet">Nothing to report in this group today.</p>'
CARD = ('<li class="card"><h4>An item</h4><p>What changed, in a sentence.</p>'
        '<p class="src">repo · <a href="https://github.com/anomalyco/rune/pull/1">PR</a></p></li>')
PROMPT = ("You are testing a claim the paper's edition cites. Objective: measure the thing the card says, on the "
          "project's own public pages, in a fresh scratch directory of your own. First find and verify the official "
          "project and its docs, then run the smallest check that can decide the claim, and record the versions, "
          "commands and outputs you saw. Passes when the check says the claim holds inside the time box; fails when "
          "it does not, or when the artifact you need is missing. Constraints: public sources only, read-only, "
          "nothing installed on a system, no root, no configuration changed, no deploy or push, no secret. Report a "
          "verdict (PASS, FAIL or BLOCKED), the commands with their outputs, what worked and what failed, and the "
          "follow-ups you would run next.")


def card(n: int, handle: str, verdict: str, kind: str, gist: str, media: str, angle: str, tags: str = "") -> str:
    return (f'        <tr id="bm-{n:02d}" data-verdict="{verdict}" data-kind="{kind}">\n'
            f'          <td class="n">#{n:02d}</td>\n'
            f'          <td class="who"><a class="handle" href="https://x.com/{handle}/status/{1000 + n}">@{handle}</a></td>\n'
            f'          <td class="what">{gist}</td>\n'
            f'          <td class="kind">{kind}{tags}</td>\n'
            f'          <td class="media">{media}</td>\n'
            f'          <td class="verdict"><b class="angle {verdict}">{checker.VERDICT_WORDS[verdict]}</b></td>\n'
            f'          <td class="angle-text">{angle}</td>\n'
            f'        </tr>\n')


PARKED = card(3, "thejasonarchive", "park", "off-topic", "An Antigravity team member introduces himself.",
              "\N{FRAME WITH PICTURE}1", f"{DASH}")
WATCHED = card(1, "theo", "watch", "hardware", 'a $100ish USB-C KVM so agents "get full control" of a computer',
               DASH, "[claim] the pop-ups are the blocker. [ours] nothing to test without the device")
TESTED = card(2, "rauchg", "test", "pricing", '"$5 Vercel plan of the prophecy": Token Pass, $100 in tokens for $5/month',
              DASH, "[claim] zero data retention, any coding agent. [ours] could fund the night editor",
              ' <span class="tag">vercel</span>')
ROWS = {"test": TESTED, "watch": WATCHED, "park": PARKED}
LEDGER = TESTED + WATCHED + PARKED
COUNTS = ('    <p class="verdicts">Verdicts: <span class="verdict-count" data-verdict="test">1</span> Test · '
          '<span class="verdict-count" data-verdict="watch">1</span> Watch · <span class="verdict-count" data-verdict="adopt">0</span> Adopt · '
          '<span class="verdict-count" data-verdict="park">1</span> Park</p>\n')
TAG_INDEX = '    <p class="tag-index">Tags: <span class="tag" data-count="1">vercel</span></p>\n'


def theme(name: str, cites: tuple[int, ...]) -> str:
    links = ", ".join(f'<a href="#bm-{n:02d}">{n}</a>' for n in cites)
    return f'      <li><b>{name}</b> What the cards together say. ({links})</li>\n'


THEMES = theme("Agents get a computer", (1, 2)) + theme("Prices move", (2, 3)) + theme("Anomaly's tools, in use", (1, 3))

# A day whose bookmarks archive holds just one card: the same brief with a one-row ledger.
ONE_TESTED = card(1, "rauchg", "test", "pricing", '"$5 Vercel plan of the prophecy": Token Pass, $100 in tokens for $5/month',
                  DASH, "[claim] zero data retention, any coding agent. [ours] could fund the night editor",
                  ' <span class="tag">vercel</span>')
ONE_COUNTS = ('    <p class="verdicts">Verdicts: <span class="verdict-count" data-verdict="test">1</span> Test · '
              '<span class="verdict-count" data-verdict="watch">0</span> Watch · <span class="verdict-count" data-verdict="adopt">0</span> Adopt · '
              '<span class="verdict-count" data-verdict="park">0</span> Park</p>\n')
ONE_THEMES = (theme("A price worth watching", (1,)) + theme("A plan that funds a night editor", (1,))
              + theme("One card, three angles", (1,)))


def signal(kind: str, text: str, link: str) -> str:
    return f'      <li data-signal="{kind}"><span class="kind">{kind}</span> {text} <a href="{link}">link</a></li>\n'


SIGNALS = (signal("price", "[claim] up to $100 in tokens for $5 a month. [ours] count one edition's tokens first.", "#bm-02")
           + signal("motion", "[claim] OpenCode pinned twelve Rune revisions. [ours] a scripted re-pin is our answer.", "#anomaly")
           + signal("number", "[claim] 65x smaller programs. [ours] a number we could re-measure.", "#bm-01"))
TRY = ('      <li class="try" data-angle="test">\n'
       '        <h4>Count the night editor\'s tokens</h4>\n'
       '        <p class="hypothesis"><strong>Hypothesis</strong> One edition fits the $5 allowance.</p>\n'
       '        <p class="pass-fail"><strong>Passes when</strong> one edition\'s tokens are under the allowance. <strong>Fails when</strong> they are over it.</p>\n'
       '        <p class="from">From <a href="#bm-02">card 2</a></p>\n'
       '        <p class="effort-line"><span class="effort" data-size="S">S · about thirty minutes</span> <b class="angle test">Test</b></p>\n'
       '      </li>\n')


def try_item(day: dt.date) -> str:
    """A try item as its date holds it: from TEST_PROMPT_SINCE on, the Test badge is the button that copies the
    item's editor-authored test prompt out of the hidden pre, with the status span beside it; the editions before
    keep the plain badge."""
    if day < checker.TEST_PROMPT_SINCE:
        return TRY
    return TRY.replace(
        '        <p class="effort-line"><span class="effort" data-size="S">S · about thirty minutes</span> '
        '<b class="angle test">Test</b></p>\n',
        '        <p class="effort-line"><span class="effort" data-size="S">S · about thirty minutes</span> '
        '<button type="button" class="angle test copy-test" data-copy-target="try-1-prompt" '
        'aria-label="Copy the test prompt for the token count">Test</button> '
        '<span class="copy-status" aria-live="polite"></span></p>\n'
        f'        <pre class="test-prompt" id="try-1-prompt" hidden>{PROMPT}</pre>\n')


def table(org: str, names: tuple[str, ...], commits: tuple[int, ...]) -> str:
    head = ('    <table class="grid activity">\n      <thead><tr><th>Repository</th><th class="num">Commits</th>'
            '<th class="num">PRs opened</th><th class="num">PRs merged</th><th class="num">Issues opened</th><th class="num">Releases</th></tr></thead>\n      <tbody>\n')
    body = "".join(f'        <tr><td><a href="https://github.com/{org}/{name}">{name}</a></td><td class="num">{n}</td>'
                   f'<td class="num">1</td><td class="num">1</td><td class="num">0</td><td class="num">{DASH}</td></tr>\n'
                   for name, n in zip(names, commits))
    return head + body + "      </tbody>\n    </table>\n"


def box(title: str, lines: tuple[str, ...]) -> str:
    return f'    <div class="numbers">\n      <h3>{title}</h3>\n      <ul>\n' + "".join(f"        <li>{line}</li>\n" for line in lines) + "      </ul>\n    </div>\n"


def groups(prefix: str, names: tuple[str, ...], first_with: str = "") -> str:
    return "".join(f'    <h3>{prefix} — {name}</h3>\n{first_with if index == 0 else QUIET}\n' for index, name in enumerate(names))


def laravel_section() -> str:
    """Laravel Watch as every brief from 2026-12-22 holds it: its numbers box, its table and its five groups."""
    return (f'  <section id="laravel">\n    <h2>Laravel Watch <small>175 public repositories · 2 pushed in the window</small></h2>\n'
            + box("The Laravel window in numbers (verified via the GitHub API)",
                  ("<strong>175</strong> public repos scanned · <strong>2</strong> pushed in the window · <strong>1</strong> new",
                   "<strong>17</strong> commits on default branches"))
            + table("laravel", ("framework", "framework-ai"), (12, 5))
            + groups("Laravel Watch", checker.LARAVEL, '<ul class="cards">' + CARD + "</ul>\n") + "  </section>\n")


NIGHTLY_CARD = ('      <li class="card"><h4>Blood, the free agent that never sleeps</h4>'
                '<p>What tonight\'s experiment is, in two sentences, as its docs tell it.</p>'
                '<p class="seed">The seed it ran on tonight, which the docs record.</p>'
                '<p class="use-case">Who it is for and why, which is our read of it.</p>'
                '<p class="pitch">Take it further: the vision and the next steps, honest about limits, our read too.</p>'
                '<p class="why"><strong>Why it\'s wild</strong> what makes it stand out.</p>'
                '<p class="src">Nightly free-agent experiment · 2026-12-29 · '
                '<a href="https://github.com/anomalyco/blood">Blood 0.0.22</a></p></li>\n')
QUIET_NIGHTLY = '    <p class="quiet">No nightly Blood experiment landed last night.</p>\n'


def nightly_section(card: str | None = NIGHTLY_CARD) -> str:
    """Nightly Blood, which every brief from 2026-12-29 holds: the experiment's one showcase card, or the quiet
    line a night without one says. `card=None` is the fallback."""
    head = ('  <section id="nightly">\n'
            "    <h2>Nightly Blood <small>last night's free-agent experiment</small></h2>\n")
    if card is None:
        return head + QUIET_NIGHTLY + "  </section>\n"
    return head + '    <ul class="cards">\n' + card + "    </ul>\n  </section>\n"


def nightly_brief(day: dt.date = NIGHTLY_DAY, headline: str = HEADLINE, dek: str = DEK,
                  nightly: str | None = NIGHTLY_CARD) -> str:
    """A brief of a day from 2026-12-29 on: `brief` with the Nightly Blood card, and with the "re-check when" the
    checker has asked of every Watch row since 2026-12-26."""
    return brief(day, headline, dek, nightly).replace("[ours] nothing to test without the device",
                                                      "[ours] re-check when the device ships")


WATCHLIST_DAY = dt.date(2026, 12, 30)  # the first brief that counts the curated watchlist


def watchlist_brief(day: dt.date = WATCHLIST_DAY) -> str:
    """A brief of a day from 2026-12-30 on: `nightly_brief` with the Vercel and Laravel numbers counted from the
    curated watchlist (`watchlist.json`), as the checker holds them from that day. The editions before keep the
    full-organization wording they were written with."""
    page = nightly_brief(day)
    page = changed(page, "<h2>Vercel Watch <small>248 public repositories · 1 pushed in the window</small></h2>",
                   "<h2>Vercel Watch <small>12 tracked repositories · 1 pushed in the window</small></h2>")
    page = changed(page, "<strong>248</strong> public repos scanned · <strong>1</strong> pushed in the window · <strong>0</strong> new",
                   "<strong>12</strong> curated repositories in the watchlist · <strong>2</strong> new since 2026-12-29 · "
                   "<strong>1</strong> pushed in the window")
    page = changed(page, "<h2>Laravel Watch <small>175 public repositories · 2 pushed in the window</small></h2>",
                   "<h2>Laravel Watch <small>18 tracked repositories · 2 pushed in the window</small></h2>")
    page = changed(page, "<strong>175</strong> public repos scanned · <strong>2</strong> pushed in the window · <strong>1</strong> new",
                   "<strong>18</strong> curated repositories in the watchlist · <strong>3</strong> new since 2026-12-29 · "
                   "<strong>2</strong> pushed in the window")
    return page


def brief(day: dt.date = DAY, headline: str = HEADLINE, dek: str = DEK, nightly: str | None = NIGHTLY_CARD) -> str:
    """An edition in the brief's shape, every part the prompt asks for, in order: with Laravel Watch from the
    day it joined the brief, with Nightly Blood from the day it joined, and without either before, as each edition
    is held to the shape of its date. For a Nightly day, `nightly` is the section's card, or None for the quiet
    fallback a night without an experiment says."""
    rob_names = ("one", "two", "three", "four", "five", "six", "seven")
    laravel = day >= checker.LARAVEL_SINCE
    has_nightly = day >= checker.NIGHTLY_SINCE
    script = f"<script>{JS}</script>\n" if day >= checker.TEST_PROMPT_SINCE else ""
    opened, closed = (f"{date:%b} {date.day}" for date in (day - dt.timedelta(days=1), day))
    archive = (day - dt.timedelta(days=1)).isoformat()
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Daily Paper — {checker.long_date(day)}</title>
<link rel="alternate" type="application/json" href="data/{day.isoformat()}.json">
<link rel="alternate" type="text/markdown" href="{day.isoformat()}.md">
<style>
{CSS.strip()}
</style>
</head>
<body>
<article class="paper" data-layout="brief">
  <header class="masthead">
    <h1>The Daily Paper</h1>
    <p class="tagline">Anomaly · Vercel · {'Laravel · ' if laravel else ''}Rob's GitHub · Rob's X bookmarks{' · Nightly Blood' if has_nightly else ''}</p>
    <p class="paper-links"><a href="index.html">Archive</a> · <a href="feed.xml">Feed</a></p>
    <p class="dateline"><b>{checker.full_date(day)}</b> · {'Anomaly, Vercel and Laravel' if laravel else 'Anomaly and Vercel'} window: {opened}, 12:00:10 UTC → {closed}, 12:00:10 UTC · Rob's GitHub: the same window, 7 of 112 public repositories active · bookmarks: the {archive} archive, <span class="bookmark-count">3</span> cards</p>
    <nav class="toc" aria-label="Sections">
      <a href="#signals">Signals</a><a href="#anomaly">Anomaly</a><a href="#vercel">Vercel</a>{'<a href="#laravel">Laravel</a>' if laravel else ''}<a href="#rob">Rob's GitHub</a>{'<a href="#nightly">Blood</a>' if has_nightly else ''}<a href="#bookmarks">Bookmarks</a><a href="#try-next">Try next</a><a href="#editors-note">Bottom line</a>
    </nav>
    <ul class="kpis">
      <li><b class="kpi-value">229</b><span class="kpi-label">Anomaly commits</span></li>
      <li><b class="kpi-value">35</b><span class="kpi-label">Vercel commits</span></li>
      <li><b class="kpi-value">89</b><span class="kpi-label">Rob's commits</span></li>
      <li><b class="kpi-value">3</b><span class="kpi-label">Bookmarks digested</span></li>
    </ul>
  </header>
  <article class="lead">
    <p class="kicker">One story, from any of the {'five' if laravel else 'four'} parts</p>
    <h2>{headline}</h2>
    <p class="dek">{dek}</p>
    <div class="body"><p>The lead, in two short paragraphs. <a href="https://github.com/anomalyco/opencode">A source</a></p></div>
  </article>
  <section id="signals">
    <h2>Signals for us</h2>
    <ul class="signals">
{SIGNALS}    </ul>
  </section>
  <section id="anomaly">
    <h2>Anomaly Watch <small>110 public repositories · 2 pushed in the window</small></h2>
{box("The Anomaly window in numbers (verified via the GitHub API)", ("<strong>110</strong> public repos scanned · <strong>2</strong> pushed in the window · <strong>0</strong> new", "<strong>229</strong> commits on default branches"))}{table("anomalyco", ("rune", "rune-ui"), (229, 2))}{groups("Anomaly Watch", checker.ANOMALY, '<ul class="cards">' + CARD + "</ul>\n")}  </section>
  <section id="vercel">
    <h2>Vercel Watch <small>248 public repositories · 1 pushed in the window</small></h2>
{box("The Vercel window in numbers (verified via the GitHub API)", ("<strong>248</strong> public repos scanned · <strong>1</strong> pushed in the window · <strong>0</strong> new", "<strong>35</strong> commits on default branches"))}{table("vercel", ("eve",), (35,))}{groups("Vercel Watch", checker.VERCEL, '<ul class="cards">' + CARD + "</ul>\n")}  </section>
{laravel_section() if laravel else ""}  <section id="rob">
    <h2>Rob's GitHub <small>7 active public repositories</small></h2>
    <h3>Rob's GitHub — The window in numbers</h3>
{box("Rob's public GitHub in the window (verified via the GitHub API)", ("<strong>112</strong> public repositories in the listing", "<strong>7</strong> public repositories active in the window", "<strong>89</strong> commits on default branches"))}{table("wink-", rob_names, (35, 14, 11, 10, 9, 8, 2))}    <h3>Rob's GitHub — What Rob is building</h3>
    <ul class="cards">{CARD}</ul>
    <h3>Rob's GitHub — Shipped &amp; merged</h3>
    <p>Nineteen pull requests opened and merged.</p>
    <h3>Rob's GitHub — Open threads &amp; next</h3>
    <p>One pull request elsewhere, still open.</p>
  </section>
{nightly_section(nightly) if has_nightly else ""}  <section id="bookmarks">
    <h2>From the Bookmarks <small>3 cards from the 2026-12-20 archive</small></h2>
    <h3>Themes</h3>
    <ol class="themes">
{THEMES}    </ol>
    <h3>Every card</h3>
{COUNTS}{TAG_INDEX}    <table class="grid ledger">
      <thead><tr><th>#</th><th>Who</th><th>What</th><th>Kind</th><th>Media</th><th>For us</th><th>Angle</th></tr></thead>
      <tbody>
{LEDGER}      </tbody>
    </table>
    <h3>Threads to Watch</h3>
    <p>The KVM, when it ships.</p>
  </section>
  <section id="try-next">
    <h2>Lab angles: try next</h2>
    <ol class="try-next">
{try_item(day)}    </ol>
  </section>
  <aside class="editor-note" id="editors-note">
    <h2>Editor's Note</h2>
    <p>What the day added up to.</p>
  </aside>
  <footer>
    <p><a href="index.html">Every edition</a> · Published each morning by the Oracle Newsroom</p>
  </footer>
</article>
{script}</body>
</html>
"""


def one_card_brief(day: dt.date = DAY) -> str:
    """The brief with a one-card bookmarks archive: one Test row, three themes citing card 1."""
    page = brief(day)
    page = page.replace('<span class="bookmark-count">3</span> cards', '<span class="bookmark-count">1</span> cards')
    page = page.replace('bookmarks: the 2026-12-20 archive, <span class="bookmark-count">3</span>', 'bookmarks: the 2026-12-20 archive, <span class="bookmark-count">1</span>')
    page = page.replace('<h2>From the Bookmarks <small>3 cards from the 2026-12-20 archive</small></h2>',
                        '<h2>From the Bookmarks <small>1 card from the 2026-12-20 archive</small></h2>')
    page = page.replace('<b class="kpi-value">3</b><span class="kpi-label">Bookmarks digested</span>',
                        '<b class="kpi-value">1</b><span class="kpi-label">Bookmarks digested</span>')
    page = page.replace(THEMES, ONE_THEMES)
    page = page.replace(COUNTS, ONE_COUNTS)
    page = page.replace(LEDGER, ONE_TESTED)
    page = page.replace('href="#bm-02"', 'href="#bm-01"').replace('href="#bm-03"', 'href="#bm-01"')
    page = page.replace("card 2</a>", "card 1</a>")
    return page


class Sandbox(unittest.TestCase):
    """A temporary directory holding a sound repository with one brief, and the ways to break it and to look."""

    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="daily-paper-brief-test-"))
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        self.leads: dict[dt.date, tuple[str, str]] = {}
        self.pages: dict[dt.date, str] = {}
        self.day = DAY  # the edition under test, when one is
        self.stubs = True

    def edition(self, day: dt.date = DAY, page: str | None = None) -> None:
        """Write the edition, its files for agents and its index, as a published edition; the feed with them, once
        the index is there."""
        self.day = day
        self.leads[day] = (HEADLINE, DEK)
        self.pages[day] = page or brief(day)
        (self.root / f"{day.isoformat()}.html").write_text(self.pages[day], encoding="utf-8")
        if self.stubs:  # the edition's files for agents, as the workflow will write them after the push
            (self.root / "data").mkdir(exist_ok=True)
            for name in (f"data/{day.isoformat()}.json", f"{day.isoformat()}.md"):
                (self.root / name).write_text("{}", encoding="utf-8")
        self.index()
        if not self.stubs:
            return
        editions, _ = build_feed.collect(self.root)
        (self.root / build_feed.FEED_FILE).write_text(build_feed.render_feed(editions), encoding="utf-8")

    def index(self) -> None:
        entries = "".join(entry(day, *self.leads[day]) for day in sorted(self.leads, reverse=True))
        (self.root / build_feed.INDEX_FILE).write_text(index(entries), encoding="utf-8")

    def feed(self) -> None:
        editions, _ = build_feed.collect(self.root)
        (self.root / build_feed.FEED_FILE).write_text(build_feed.render_feed(editions), encoding="utf-8")

    def publish(self, *days: dt.date) -> None:
        for day in days:
            self.edition(day)
        self.feed()

    def rewrite(self, day: dt.date, old: str, new: str) -> int:
        self.pages[day] = page = changed(self.pages[day], old, new)
        (self.root / f"{day.isoformat()}.html").write_text(page, encoding="utf-8")
        return line_in(page, new)

    def line_of(self, day: dt.date, needle: str) -> int:
        return line_in(self.pages[day], needle)

    def problems(self, skip_feed: bool = False) -> list[str]:
        report = checker.check(self.root, skip_feed=skip_feed)
        return [f"{file}: {item}" for file, found in report.findings.items() for item in found]

    def assertProblem(self, needle: str, line: int | None = None, skip_feed: bool = False) -> str:
        """A problem, on the day's edition, whose message holds `needle`; at `line`, when given. A page broken
        in one place often raises the problems that follow from it; this one must be among them."""
        for problem in self.problems(skip_feed):
            if needle in problem and (line is None or f"line {line}: " in problem):
                self.assertTrue(problem.startswith(f"{self.day.isoformat()}.html: "), problem)
                return problem
        self.fail(f"no problem holds {needle!r}" + (f" at line {line}" if line is not None else "") + f"; the checker says: {self.problems(skip_feed)}")

    def assertOne(self, needle: str, line: int | None = None, skip_feed: bool = False) -> None:
        """Exactly one problem, holding `needle`; at `line`, when given."""
        [problem] = self.problems(skip_feed)
        self.assertTrue(problem.startswith(f"{self.day.isoformat()}.html: "), problem)
        if line is not None:
            self.assertIn(f"line {line}: ", problem, problem)
        self.assertIn(needle, problem)


class SoundBriefTest(Sandbox):
    def test_one_brief_with_its_index_its_feed_and_its_files_passes(self):
        self.publish(DAY)
        self.assertEqual(self.problems(), [])
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check", "--root", str(self.root)])
        self.assertEqual(code, 0, err.getvalue())
        self.assertIn("OK: 1 edition", out.getvalue())

    def test_a_brief_passes_before_a_push_with_its_files_absent_and_the_feed_left_out(self):
        self.stubs = False
        self.edition(DAY)
        (self.root / build_feed.FEED_FILE).write_text("<feed/>", encoding="utf-8")  # the feed of the day before
        self.assertEqual(self.problems(skip_feed=True), [])
        self.problems()  # the full check names the two files that are not there yet
        self.assertEqual(len([p for p in self.problems() if "is not a file in the repository" in p]), 2)

    def test_the_earlier_layout_still_passes_beside_a_brief(self):
        earlier = dt.date(2026, 12, 20)
        old = build_feed.read_edition(REPOSITORY / "2026-12-19.html", dt.date(2026, 12, 19))
        self.pages[dt.date(2026, 12, 19)] = (REPOSITORY / "2026-12-19.html").read_text(encoding="utf-8")
        (self.root / "2026-12-19.html").write_text(self.pages[dt.date(2026, 12, 19)], encoding="utf-8")
        self.leads[dt.date(2026, 12, 19)] = (old.title, old.summary)
        self.edition(earlier, page=brief(earlier))
        self.publish(DAY)
        self.assertEqual(self.problems(), [])


class LayoutTest(Sandbox):
    def test_an_edition_from_the_change_on_in_the_earlier_layout_is_named(self):
        self.edition(DAY, page=brief().replace(' data-layout="brief"', ""))
        self.assertOne("an edition dated 2026-12-21 is a brief")

    def test_a_layout_no_edition_has_is_named(self):
        self.edition(DAY, page=brief().replace('data-layout="brief"', 'data-layout="compact"'))
        self.assertOne('data-layout="compact" names no layout')


class StyleTest(Sandbox):
    def test_the_style_sheet_is_the_repository_s_and_a_changed_one_is_named_at_its_line(self):
        self.edition(DAY)
        line = self.rewrite(DAY, "  --accent: #2055e1;", "  --accent: #c0392b;")
        self.assertOne("is not templates/edition-brief.css", line)

    def test_a_second_style_element_is_named(self):
        self.edition(DAY, page=brief().replace("</style>", "</style>\n<style>p{}</style>"))
        self.assertOne("holds exactly one <style>")


class LaravelWatchTest(Sandbox):
    """Laravel Watch, which every brief from the day it joined holds, after Vercel Watch and with the same parts."""

    def setUp(self) -> None:
        super().setUp()
        self.publish(LARAVEL_DAY)

    def test_a_brief_with_laravel_watch_passes(self):
        self.assertEqual(self.problems(), [])
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check", "--root", str(self.root)])
        self.assertEqual((code, err.getvalue()), (0, ""))
        self.assertIn(f"OK: 1 edition ({LARAVEL_DAY.isoformat()})", out.getvalue())

    def test_the_section_must_be_there(self):
        # The shape of the day before, on the day Laravel Watch joined: the section is gone, so its box is, and the
        # link to it leads nowhere; each is named.
        self.edition(LARAVEL_DAY, page=without(brief(LARAVEL_DAY), "laravel"))
        link = self.line_of(LARAVEL_DAY, '<a href="#laravel">')
        first = self.line_of(LARAVEL_DAY, '<div class="numbers">')  # the first box the brief still holds
        self.assertEqual(self.problems(), [
            f'{LARAVEL_DAY.isoformat()}.html: no section is headed "Laravel Watch"',
            f'{LARAVEL_DAY.isoformat()}.html: line {first}: a brief holds four <div class="numbers">, one for Anomaly, one for Vercel, '
            "one for Laravel and one for Rob's GitHub; it holds 3",
            f'{LARAVEL_DAY.isoformat()}.html: line {link}: <a href="#laravel"> does not resolve: no element has the id "laravel"',
        ])

    def test_its_numbers_box_must_be_there(self):
        # The problem is named at the first box the brief still holds.
        page, line = without_box(brief(LARAVEL_DAY), "The Laravel window")
        self.edition(LARAVEL_DAY, page=page)
        self.assertOne('a brief holds four <div class="numbers">, one for Anomaly, one for Vercel, one for Laravel and one for Rob\'s '
                       'GitHub; it holds 3', self.line_of(LARAVEL_DAY, '<div class="numbers">'))

    def test_its_activity_table_must_be_there(self):
        page = without_table(brief(LARAVEL_DAY), "https://github.com/laravel/framework")
        self.edition(LARAVEL_DAY, page=page)
        self.assertOne('"Laravel Watch" holds exactly one <table class="grid activity">', self.line_of(LARAVEL_DAY, '<section id="laravel">'))

    def test_each_of_its_five_groups_must_be_there(self):
        self.assertEqual(len(checker.LARAVEL), 5)
        for name in checker.LARAVEL:
            with self.subTest(group=name):
                self.edition(LARAVEL_DAY, page=brief(LARAVEL_DAY).replace(f"    <h3>Laravel Watch — {name}</h3>\n", ""))
                self.assertOne(f'has no group "Laravel Watch — {name}"', self.line_of(LARAVEL_DAY, '<section id="laravel">'))

    def test_the_contents_must_link_the_section(self):
        self.edition(LARAVEL_DAY, page=brief(LARAVEL_DAY).replace('<a href="#laravel">Laravel</a>', ""))
        self.assertOne("the table of contents does not link #laravel, Laravel Watch")

    def test_the_dateline_names_laravel(self):
        self.edition(LARAVEL_DAY, page=brief(LARAVEL_DAY).replace("Anomaly, Vercel and Laravel window", "Anomaly and Vercel window"))
        self.assertOne("the dateline does not name Laravel")

    def test_the_section_sits_after_vercel_watch_and_before_rob_s_github(self):
        page = brief(LARAVEL_DAY).replace(laravel_section(), "").replace('  <section id="bookmarks">', laravel_section() + '  <section id="bookmarks">')
        self.edition(LARAVEL_DAY, page=page)
        problem = self.problems()
        self.assertEqual(len(problem), 1, problem)
        self.assertIn("the sections are out of order; the brief runs: Signals for us; Anomaly Watch; Vercel Watch; Rob's GitHub; Laravel Watch;", problem[0])

    def test_the_box_counts_what_the_table_lists(self):
        page = brief(LARAVEL_DAY).replace("<strong>2</strong> pushed in the window · <strong>1</strong> new", "<strong>3</strong> pushed in the window · <strong>1</strong> new")
        self.edition(LARAVEL_DAY, page=page)
        self.assertOne("the numbers box counts 3 repositories and the table lists 2 rows")

    def test_a_row_names_a_repository_of_laravel(self):
        self.edition(LARAVEL_DAY, page=brief(LARAVEL_DAY).replace('https://github.com/laravel/framework">', 'https://github.com/vercel/framework">'))
        self.assertOne("names a repository of laravel")

    def test_the_box_is_titled_for_laravel(self):
        self.edition(LARAVEL_DAY, page=brief(LARAVEL_DAY).replace("<h3>The Laravel window in numbers", "<h3>The Vercel window in numbers"))
        self.assertProblem('a numbers box titled for Vercel sits in "Laravel Watch"')
        self.assertProblem("two numbers boxes carry the same title")

    def test_a_box_in_a_section_that_holds_none_is_named_not_crashed(self):
        # The checker once looked up the box's section in a table of the three that hold a box, and a box anywhere
        # else raised KeyError instead of being reported.
        stray = box("The Laravel window in numbers (verified via the GitHub API)", ("<strong>175</strong> public repos scanned",))
        page = without_box(brief(LARAVEL_DAY), "The Laravel window")[0]
        page = page.replace('  <section id="signals">', "  <section id=\"signals\">\n" + stray)
        self.edition(LARAVEL_DAY, page=page)
        self.assertOne('a numbers box titled for Laravel sits in "Signals for us"')


class BeforeLaravelWatchTest(Sandbox):
    """The brief of the day before Laravel Watch joined: still held to the shape it was written in."""

    def test_it_passes_without_laravel_watch_and_with_exactly_three_boxes(self):
        self.publish(DAY)
        self.assertEqual(self.problems(), [])
        self.assertEqual(brief(DAY).count('<div class="numbers">'), 3)
        page, _ = without_box(brief(DAY), "The Vercel window")
        self.edition(DAY, page=page)
        self.assertProblem('a brief holds three <div class="numbers">, one for Anomaly, one for Vercel and one for Rob\'s GitHub; it holds 2')
        extra = box("Anomaly once more (verified via the GitHub API)", ("<strong>1</strong> figure more",))
        self.edition(DAY, page=brief(DAY).replace('    <table class="grid activity">', extra + '    <table class="grid activity">', 1))
        self.assertOne("a brief holds three <div class=\"numbers\">, one for Anomaly, one for Vercel and one for Rob's GitHub; it holds 4")

    def test_a_laravel_section_in_that_brief_is_no_section_of_it(self):
        self.edition(DAY, page=brief(DAY).replace('  <section id="rob">', laravel_section() + '  <section id="rob">'))
        self.assertProblem('"Laravel Watch" is not a section of the brief')
        self.assertProblem("it holds 4")


class NightlyBloodTest(Sandbox):
    """Nightly Blood, which every brief from 2026-12-29 holds, after Rob's GitHub and before From the Bookmarks:
    the night's free-agent experiment as one showcase card, or the quiet line a night without one says."""

    def setUp(self) -> None:
        super().setUp()
        self.publish(NIGHTLY_DAY)
        self.edition(NIGHTLY_DAY, page=nightly_brief(NIGHTLY_DAY))

    def test_a_brief_with_the_card_passes(self):
        self.assertEqual(self.problems(), [])
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check", "--root", str(self.root)])
        self.assertEqual((code, err.getvalue()), (0, ""))
        self.assertIn(f"OK: 1 edition ({NIGHTLY_DAY.isoformat()})", out.getvalue())

    def test_the_section_must_be_there(self):
        # The shape of the day before, on the day Nightly Blood joined: the section is gone, and the contents
        # link to it leads nowhere; each is named.
        self.edition(NIGHTLY_DAY, page=without(nightly_brief(NIGHTLY_DAY), "nightly"))
        link = self.line_of(NIGHTLY_DAY, '<a href="#nightly">')
        self.assertEqual(self.problems(), [
            f'{NIGHTLY_DAY.isoformat()}.html: no section is headed "Nightly Blood"',
            f'{NIGHTLY_DAY.isoformat()}.html: line {link}: <a href="#nightly"> does not resolve: no element has the id "nightly"',
        ])

    def test_the_contents_must_link_the_section(self):
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY), '<a href="#nightly">Blood</a>', ""))
        self.assertOne("the table of contents does not link #nightly, Nightly Blood")

    def test_editions_before_the_change_are_not_held_to_it(self):
        # 2026-12-28 keeps the shape it was written in: no Nightly Blood section, no card.
        before = dt.date(2026, 12, 28)
        self.assertNotIn("Nightly Blood", brief(before))
        self.publish(before)
        self.edition(before, page=nightly_brief(before))
        self.assertEqual(self.problems(), [])

    def test_the_quiet_fallback_passes(self):
        self.edition(NIGHTLY_DAY, page=nightly_brief(NIGHTLY_DAY, nightly=None))
        self.assertEqual(self.problems(), [])

    def test_a_night_with_no_card_must_say_so_in_one_quiet_line(self):
        doubled = changed(nightly_brief(NIGHTLY_DAY, nightly=None), QUIET_NIGHTLY, QUIET_NIGHTLY + QUIET_NIGHTLY)
        self.edition(NIGHTLY_DAY, page=doubled)
        self.assertOne('holds 2 <p class="quiet">')
        neither = changed(nightly_brief(NIGHTLY_DAY),
                          '    <ul class="cards">\n' + NIGHTLY_CARD + "    </ul>\n",
                          "    <p>Nothing landed last night, but this line is not the quiet one.</p>\n")
        self.edition(NIGHTLY_DAY, page=neither)
        self.assertOne("holds neither a card nor the line a night with no experiment says")

    def test_an_empty_quiet_line_is_named(self):
        # With the line empty the section has nothing in it either: both are named.
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY, nightly=None),
                                               "No nightly Blood experiment landed last night.", "   "))
        self.assertProblem('the quiet line of "Nightly Blood" is empty')
        self.assertProblem('is empty: a section with nothing to say says so in a line')

    def test_a_quiet_line_beside_a_card_is_named(self):
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY),
                                               "experiment</small></h2>\n    <ul class=\"cards\">",
                                               "experiment</small></h2>\n" + QUIET_NIGHTLY + "    <ul class=\"cards\">"))
        self.assertOne("holds a card and a quiet line together")

    def test_two_cards_and_an_item_that_is_no_card_are_named(self):
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY), NIGHTLY_CARD, NIGHTLY_CARD + NIGHTLY_CARD))
        self.assertOne('holds exactly one direct <li class="card">; it holds 2 items, 2 of them cards')
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY), NIGHTLY_CARD,
                                               "      <li>Not a card.</li>\n" + NIGHTLY_CARD))
        self.assertOne("it holds 2 items, 1 of them cards")

    def test_the_card_must_have_its_parts(self):
        description = "<p>What tonight's experiment is, in two sentences, as its docs tell it.</p>"
        seed = '<p class="seed">The seed it ran on tonight, which the docs record.</p>'
        src = ('<p class="src">Nightly free-agent experiment · 2026-12-29 · '
               '<a href="https://github.com/anomalyco/blood">Blood 0.0.22</a></p>')
        for old, new, needle in (
            ("<h4>Blood, the free agent that never sleeps</h4>", "", "has no <h4> to title it"),
            ("<h4>Blood, the free agent that never sleeps</h4>", "<h4>  </h4>", "<h4> is empty"),
            (description + seed, "", "says what it is in a non-empty <p>"),
            ('<p class="use-case">Who it is for and why, which is our read of it.</p>', "", 'has no <p class="use-case">'),
            ('<p class="use-case">Who it is for and why, which is our read of it.</p>', '<p class="use-case">  </p>',
             '<p class="use-case"> of the Nightly Blood card is empty'),
            ('<p class="pitch">Take it further: the vision and the next steps, honest about limits, our read too.</p>', "",
             'has no <p class="pitch">'),
            ('<p class="pitch">Take it further: the vision and the next steps, honest about limits, our read too.</p>',
             '<p class="pitch">  </p>', '<p class="pitch"> of the Nightly Blood card is empty'),
            ('<p class="pitch">Take it further: the vision and the next steps, honest about limits, our read too.</p>',
             2 * '<p class="pitch">A second pitch of the same card.</p>', 'holds 2 <p class="pitch">'),
            (seed, 2 * seed, 'holds 2 <p class="seed">'),
        ):
            with self.subTest(needle=needle):
                self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY), old, new))
                self.assertOne(needle)
        # A card without the optional seed passes: the checker asks for it only when the docs record one.
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY), seed, ""))
        self.assertEqual(self.problems(), [])
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY),
                                               "<p class=\"why\"><strong>Why it's wild</strong> what makes it stand out.</p>",
                                               "<p class=\"why\">Why it's wild, but said plainly.</p>"))
        self.assertOne("after a <strong>")
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY),
                                               "<p class=\"why\"><strong>Why it's wild</strong> what makes it stand out.</p>",
                                               "<p class=\"why\"><strong>Why it's wild</strong></p>"))
        self.assertOne("nothing after it")
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY), src, ""))
        self.assertOne('has no <p class="src"> naming the experiment')
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY), src, '<p class="src">  </p>'))
        self.assertOne('of the Nightly Blood card is empty')

    def test_a_group_heading_in_the_section_is_no_group_of_it(self):
        self.edition(NIGHTLY_DAY, page=changed(nightly_brief(NIGHTLY_DAY),
                                               "experiment</small></h2>\n    <ul class=\"cards\">",
                                               "experiment</small></h2>\n    <h3>Nightly Blood — Tonight</h3>\n    <ul class=\"cards\">"))
        self.assertOne('"Nightly Blood — Tonight" is not a group of "Nightly Blood"')

    def test_the_section_sits_after_rob_s_github_and_before_the_bookmarks(self):
        page = without(nightly_brief(NIGHTLY_DAY), "nightly")
        page = changed(page, '  <section id="try-next">', nightly_section() + '  <section id="try-next">')
        self.edition(NIGHTLY_DAY, page=page)
        problem = self.problems()
        self.assertEqual(len(problem), 1, problem)
        self.assertIn("the sections are out of order; the brief runs: Signals for us; Anomaly Watch; Vercel Watch; "
                      "Laravel Watch; Rob's GitHub; From the Bookmarks;", problem[0])


class WatchlistBriefTest(Sandbox):
    """The curated watchlist, which the checker holds the Vercel and Laravel halves to from 2026-12-30 on: the
    box's first line counts curated repositories, new since and pushed, the heading's <small> counts tracked
    repositories, and both pushed counts are the table's rows. The editions before keep the shape they were
    written with; Anomaly's box is not held to it."""

    def setUp(self) -> None:
        super().setUp()
        self.assertEqual(checker.WATCHLIST_SINCE, WATCHLIST_DAY)
        self.publish(WATCHLIST_DAY)
        self.edition(WATCHLIST_DAY, page=watchlist_brief(WATCHLIST_DAY))

    def test_a_brief_that_counts_the_watchlist_passes(self):
        self.assertEqual(self.problems(), [])
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check", "--root", str(self.root)])
        self.assertEqual((code, err.getvalue()), (0, ""))
        self.assertIn(f"OK: 1 edition ({WATCHLIST_DAY.isoformat()})", out.getvalue())

    def test_editions_before_the_change_are_not_held_to_it(self):
        # 2026-12-29 keeps the shape it was written in: the full-organization wording passes there.
        self.edition(NIGHTLY_DAY, page=nightly_brief(NIGHTLY_DAY))
        self.assertEqual(self.problems(), [])

    def test_the_old_box_wording_is_named_on_the_day_of_the_change(self):
        self.edition(WATCHLIST_DAY, page=nightly_brief(WATCHLIST_DAY))
        self.assertProblem("curated repositories in the watchlist")
        self.assertProblem("tracked repositories")
        self.assertProblem('still says "public repos scanned"')

    def test_the_box_s_pushed_count_is_the_table_s_rows(self):
        page = changed(watchlist_brief(WATCHLIST_DAY),
                       "new since 2026-12-29 · <strong>1</strong> pushed in the window",
                       "new since 2026-12-29 · <strong>4</strong> pushed in the window")
        self.edition(WATCHLIST_DAY, page=page)
        self.assertProblem("the numbers box counts 4 repositories and the table lists 1 rows")

    def test_the_heading_counts_the_tracked_set_and_its_pushed_count_is_the_table_s_rows(self):
        page = changed(watchlist_brief(WATCHLIST_DAY),
                       "<h2>Vercel Watch <small>12 tracked repositories · 1 pushed in the window</small></h2>",
                       "<h2>Vercel Watch <small>the repositories we track</small></h2>")
        self.edition(WATCHLIST_DAY, page=page)
        self.assertProblem('counts the tracked set: "N tracked repositories · K pushed in the window"')
        page = changed(watchlist_brief(WATCHLIST_DAY),
                       "<h2>Laravel Watch <small>18 tracked repositories · 2 pushed in the window</small></h2>",
                       "<h2>Laravel Watch <small>18 tracked repositories · 7 pushed in the window</small></h2>")
        self.edition(WATCHLIST_DAY, page=page)
        self.assertProblem("the heading counts 7 repositories and the table lists 2 rows")

    def test_anomaly_s_box_is_not_held_to_the_watchlist_wording(self):
        page = changed(watchlist_brief(WATCHLIST_DAY),
                       "<strong>110</strong> public repos scanned · <strong>2</strong> pushed in the window · <strong>0</strong> new",
                       "<strong>110</strong> public repos scanned · <strong>2</strong> pushed in the window · <strong>0</strong> new, "
                       "the whole organization")
        self.edition(WATCHLIST_DAY, page=page)
        self.assertEqual(self.problems(), [])


class ShapeByDateTest(unittest.TestCase):
    def test_the_shape_of_a_brief_is_the_one_of_its_date(self):
        self.assertLess(checker.BRIEF_SINCE, checker.LARAVEL_SINCE)
        self.assertLess(checker.LARAVEL_SINCE, checker.NIGHTLY_SINCE)
        self.assertLess(checker.NIGHTLY_SINCE, checker.WATCHLIST_SINCE)
        self.assertEqual(list(checker.BRIEF_IDS), list(checker.BRIEF_SECTIONS))
        self.assertEqual(checker.brief_ids(DAY), checker.BRIEF_IDS)
        self.assertEqual(checker.brief_ids(LARAVEL_DAY - dt.timedelta(days=1)), checker.BRIEF_IDS)
        self.assertEqual(checker.brief_ids(LARAVEL_DAY), checker.LARAVEL_BRIEF_IDS)
        # Laravel Watch follows Vercel Watch; every other section keeps its place and its id.
        before, after = list(checker.BRIEF_IDS.items()), list(checker.LARAVEL_BRIEF_IDS.items())
        self.assertEqual([item for item in after if item[0] != "Laravel Watch"], before)
        self.assertEqual(after.index(("Laravel Watch", "laravel")), [title for title, _ in before].index("Vercel Watch") + 1)

    def test_nightly_blood_follows_rob_s_github_from_its_day_on(self):
        self.assertEqual(checker.NIGHTLY_SINCE, dt.date(2026, 12, 29))
        self.assertEqual(checker.brief_ids(NIGHTLY_DAY - dt.timedelta(days=1)), checker.LARAVEL_BRIEF_IDS)
        nightly = checker.brief_ids(NIGHTLY_DAY)
        self.assertEqual(nightly.get("Nightly Blood"), "nightly")
        # Nightly Blood follows Rob's GitHub; every other section keeps its place and its id.
        self.assertEqual([item for item in nightly.items() if item[0] != "Nightly Blood"], list(checker.LARAVEL_BRIEF_IDS.items()))
        self.assertEqual(list(nightly)[list(nightly).index("Rob's GitHub") + 1], "Nightly Blood")

    def test_the_third_organization_is_laravel(self):
        self.assertEqual(checker.organizations(DAY), checker.ORGANIZATIONS[:2])
        self.assertEqual(checker.organizations(LARAVEL_DAY), checker.ORGANIZATIONS)
        self.assertEqual(checker.ORGANIZATIONS[2][:3], ("Laravel Watch", "laravel", "Laravel"))
        self.assertEqual(checker.ORGANIZATIONS[2][3], tuple(f"Laravel Watch — {name}" for name in checker.LARAVEL))
        for org in checker.ORGANIZATIONS:
            self.assertEqual(len(org[3]), 5, org[0])


class HeadLinksTest(Sandbox):
    def test_the_head_links_the_edition_s_json_and_markdown(self):
        page = brief().replace(f'<link rel="alternate" type="application/json" href="data/{DAY.isoformat()}.json">\n', "")
        self.edition(DAY, page=page)
        self.assertOne('type="application/json"')

    def test_a_link_to_another_edition_s_file_does_not_resolve(self):
        page = brief().replace(f'href="data/{DAY.isoformat()}.json"', 'href="data/2026-12-20.json"')
        self.edition(DAY, page=page)
        self.assertProblem('"data/2026-12-20.json" is not a file in the repository')
        self.assertProblem("the head does not link this edition's application/json file")


class HeaderTest(Sandbox):
    def test_the_contents_must_reach_every_section(self):
        self.edition(DAY, page=brief().replace('<a href="#vercel">Vercel</a>', ""))
        self.assertOne("the table of contents does not link #vercel")

    def test_the_ribbon_holds_four_to_eight_figures(self):
        self.edition(DAY, page=brief().replace('<li><b class="kpi-value">3</b><span class="kpi-label">Bookmarks digested</span></li>\n', ""))
        self.assertOne("the ribbon holds 3 figures")

    def test_a_figure_of_the_ribbon_is_copied_from_a_numbers_box(self):
        self.edition(DAY, page=brief().replace('<b class="kpi-value">35</b>', '<b class="kpi-value">36</b>'))
        self.assertOne("the ribbon's figure 36 is in no numbers box")

    def test_the_masthead_links_the_feed(self):
        self.edition(DAY, page=brief().replace('<a href="feed.xml">Feed</a>', ""))
        self.assertOne("does not link feed.xml")

    def test_the_dateline_names_vercel_and_counts_the_bookmarks(self):
        page = brief().replace("Anomaly and Vercel window", "The window").replace('<span class="bookmark-count">3</span> cards', "3 cards")
        self.edition(DAY, page=page)
        self.assertProblem("does not name Vercel")
        self.assertProblem("gives no bookmark count")


class SectionsTest(Sandbox):
    def test_a_section_must_be_there(self):
        self.edition(DAY, page=without(brief(), "vercel"))
        self.assertProblem('no section is headed "Vercel Watch"')
        self.assertProblem('<a href="#vercel"> does not resolve: no element has the id "vercel"')

    def test_a_section_sits_in_its_own_element_with_its_id(self):
        self.edition(DAY, page=brief().replace('<section id="anomaly">', "<section>"))
        self.assertProblem('it belongs in <section id="anomaly">')

    def test_the_lead_holds_no_group_heading(self):
        self.edition(DAY, page=brief().replace('<div class="body">', "<h3>An aside</h3><div class=\"body\">"))
        self.assertProblem("the lead holds no <h3>")


class NumbersTest(Sandbox):
    def test_there_are_three_boxes(self):
        page = brief()
        start = page.index('    <div class="numbers">\n      <h3>The Vercel window')
        end = page.index("    </div>\n", start) + len("    </div>\n")
        self.edition(DAY, page=page[:start] + page[end:])
        self.assertProblem('a brief holds three <div class="numbers">, one for Anomaly, one for Vercel and one for Rob\'s GitHub; it holds 2')

    def test_every_figure_of_a_box_is_counted(self):
        self.edition(DAY, page=brief().replace("<strong>229</strong> commits on default branches", "229 commits on default branches"))
        self.assertProblem("counts with <strong> around each figure")
        self.assertProblem("the ribbon's figure 229 is in no numbers box")

    def test_a_box_is_titled_for_its_half(self):
        self.edition(DAY, page=brief().replace("<h3>The Vercel window in numbers", "<h3>The Anomaly window in numbers"))
        found = [p for p in self.problems() if "numbers" in p or "titled for" in p]
        self.assertTrue(found, self.problems())

    def test_rob_s_box_sits_under_his_numbers_heading(self):
        page = brief()
        start = page.index('    <div class="numbers">\n      <h3>Rob\'s public GitHub')
        end = page.index("    </div>\n", start) + len("    </div>\n")
        box = page[start:end]
        page = page[:start] + page[end:]
        at = page.index("    <h3>Rob's GitHub — What Rob is building</h3>")
        at = page.index("\n", at) + 1  # the line after the heading: the box now sits under it
        self.edition(DAY, page=page[:at] + box + page[at:])
        self.assertOne("sits above \"Rob's GitHub — What Rob is building\"")


class ActivityTest(Sandbox):
    def test_each_half_lists_its_repositories_in_one_table(self):
        page = brief()
        start = page.index('    <table class="grid activity">\n      <thead><tr><th>Repository</th><th class="num">Commits</th><th class="num">PRs opened</th><th class="num">PRs merged</th><th class="num">Issues opened</th><th class="num">Releases</th></tr></thead>\n      <tbody>\n        <tr><td><a href="https://github.com/vercel/eve">eve</a>')
        end = page.index("      </tbody>\n    </table>\n", start) + len("      </tbody>\n    </table>\n")
        self.edition(DAY, page=page[:start] + page[end:])
        self.assertOne('"Vercel Watch" holds exactly one <table class="grid activity">')

    def test_the_table_lists_as_many_rows_as_the_box_counts(self):
        page = brief().replace("<strong>2</strong> pushed in the window", "<strong>3</strong> pushed in the window")
        self.edition(DAY, page=page)
        self.assertOne("the numbers box counts 3 repositories and the table lists 2 rows")

    def test_a_row_starts_with_a_repository_of_the_half(self):
        self.edition(DAY, page=brief().replace('https://github.com/vercel/eve">', 'https://github.com/vercel-labs/eve">'))
        self.assertOne("names a repository of vercel")

    def test_a_cell_is_a_count(self):
        self.edition(DAY, page=brief().replace('<td class="num">229</td>', '<td class="num">many</td>'))
        self.assertOne('the cell "many" is not a count')


class GroupsTest(Sandbox):
    def test_every_group_is_there_and_none_is_empty(self):
        page = brief().replace('<h3>Anomaly Watch — What to Watch</h3>\n' + QUIET + "\n", "")
        self.edition(DAY, page=page)
        self.assertOne('has no group "Anomaly Watch — What to Watch"')

    def test_an_empty_group_is_named(self):
        page = brief().replace('<h3>Rob\'s GitHub — Shipped &amp; merged</h3>\n    <p>Nineteen pull requests opened and merged.</p>\n', "")
        page = page.replace("<h3>Rob's GitHub — Open threads", '<h3>Rob\'s GitHub — Shipped &amp; merged</h3>\n    <h3>Rob\'s GitHub — Open threads')
        self.edition(DAY, page=page)
        self.assertOne('"Rob\'s GitHub — Shipped & merged" is empty')

    def test_a_group_heading_outside_its_section_is_named(self):
        self.edition(DAY, page=brief().replace('  <section id="signals">', "  <h3>Nowhere</h3>\n  <section id=\"signals\">"))
        self.assertProblem("every <h3> of a brief is the title of a group inside a section")


class SignalsTest(Sandbox):
    def test_three_to_five(self):
        page = brief()
        start = page.index('      <li data-signal="number">')
        end = page.index("</li>\n", start) + len("</li>\n")
        self.edition(DAY, page=page[:start] + page[end:])
        self.assertOne("holds 2 signals")

    def test_each_is_labelled(self):
        self.edition(DAY, page=brief().replace("[ours] a number we could re-measure.", "a number we could re-measure."))
        self.assertOne("signal 3 labels what the source claims")

    def test_each_says_its_kind(self):
        self.edition(DAY, page=brief().replace('data-signal="price"', 'data-signal="hunch"'))
        self.assertOne('signal 1 says its kind in data-signal')

    def test_each_links_what_it_cites(self):
        self.edition(DAY, page=brief().replace('<a href="#bm-02">link</a>', "<span>link</span>"))
        self.assertOne("signal 1 links what it cites")


class LedgerTest(Sandbox):
    def test_a_watch_row_of_an_edition_from_december_26_on_says_its_re_check_when(self):
        # The rubric asks every Watch row for its shortest "re-check when"; the 2026-12-25 edition left it off six of
        # nine. From 2026-12-26 on the checker holds the rows to it; earlier editions keep the shape they passed with.
        day = dt.date(2026, 12, 26)
        self.edition(day, page=brief(day))
        self.assertOne('the angle of Watch row 2 says its "re-check when"')
        self.edition(day, page=brief(day).replace("[ours] nothing to test without the device", "[ours] re-check when the device ships"))
        self.assertEqual(self.problems(), [])

    def test_editions_before_december_26_are_not_held_to_the_re_check_when(self):
        for day in (DAY, dt.date(2026, 12, 25)):
            self.edition(day, page=brief(day))
            self.assertEqual(self.problems(), [], day)

    def test_every_card_is_a_row(self):
        page = brief()
        start, end = page.index('        <tr id="bm-03"'), page.index("        </tr>\n", page.index('        <tr id="bm-03"')) + len("        </tr>\n")
        self.edition(DAY, page=page[:start] + page[end:])
        self.assertProblem("the archive holds 3 cards and the ledger has 2 rows")
        self.assertProblem("the counts say 1 Park and the ledger holds 0")

    def test_a_row_keeps_its_archive_number(self):
        self.edition(DAY, page=brief().replace('<tr id="bm-03"', '<tr id="bm-04"'))
        self.assertProblem('the first cell of row 3 is the card\'s number in the archive, "#04"; it reads "#03"')
        self.assertProblem("the ledger's rows are numbered #01, #02, #04")

    def test_the_rows_run_most_useful_first(self):
        page = brief().replace(TESTED + WATCHED, WATCHED + TESTED)  # Watch above Test
        self.edition(DAY, page=page)
        self.assertOne("row 2 is out of order")

    def test_a_post_appears_once(self):
        self.edition(DAY, page=brief().replace("https://x.com/theo/status/1001", "https://x.com/rauchg/status/1002"))
        self.assertProblem("links a post an earlier row links")
        self.assertProblem("is the author's handle, linked to the post")

    def test_the_gist_is_short(self):
        self.edition(DAY, page=brief().replace('a $100ish USB-C KVM so agents "get full control" of a computer', "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen"))
        self.assertOne("the gist of row 2 holds 15 words")

    def test_the_kind_is_one_of_the_list(self):
        page = brief().replace('data-verdict="watch" data-kind="hardware"', 'data-verdict="watch" data-kind="gadget"').replace(
            '<td class="kind">hardware</td>', '<td class="kind">gadget</td>')
        self.edition(DAY, page=page)
        self.assertOne('says its kind in data-kind')

    def test_the_media_are_text(self):
        self.edition(DAY, page=brief().replace('<td class="media">\N{FRAME WITH PICTURE}1</td>', '<td class="media"><img src="https://pbs.twimg.com/a.jpg" alt=""></td>'))
        found = self.problems()
        self.assertTrue(any("shows the card's media as text" in p for p in found), found)

    def test_the_badge_agrees_with_the_verdict(self):
        self.edition(DAY, page=brief().replace('<b class="angle watch">Watch</b>', '<b class="angle watch">Test</b>'))
        self.assertOne('is "Watch" in data-verdict and "Test" in its badge')

    def test_the_angle_separates_the_claim_from_our_read(self):
        self.edition(DAY, page=brief().replace("[claim] the pop-ups are the blocker. [ours] nothing to test without the device", "The pop-ups are the blocker."))
        self.assertOne("row 2 labels what the author claims with [claim]")

    def test_the_angle_is_short(self):
        self.edition(DAY, page=brief().replace("[claim] zero data retention, any coding agent. [ours] could fund the night editor",
                                                "[claim] zero data retention. [ours] one two three four five six seven eight nine ten eleven twelve"))
        self.assertOne("the angle of row 1 holds 15 words")

    def test_a_park_row_says_so_after_a_dash(self):
        self.edition(DAY, page=brief().replace('<td class="angle-text">\N{EM DASH}</td>', "<td class=\"angle-text\">Off our path.</td>"))
        self.assertOne("a Park row says what little it has to say after a dash")

    def test_the_verdict_counts_are_the_rows(self):
        self.edition(DAY, page=brief().replace('<span class="verdict-count" data-verdict="park">1</span>', '<span class="verdict-count" data-verdict="park">2</span>'))
        self.assertOne("the counts say 2 Park and the ledger holds 1")

    def test_the_verdict_counts_are_there(self):
        page = brief()
        start, end = page.index('    <p class="verdicts">'), page.index("</p>\n", page.index('    <p class="verdicts">')) + len("</p>\n")
        self.edition(DAY, page=page[:start] + page[end:])
        self.assertOne('summed up in a <p class="verdicts">')


class ThemesTest(Sandbox):
    def test_three_to_five_themes(self):
        page = brief()
        start = page.index('      <li><b>Prices move</b>')
        end = page.index("</li>\n", start) + len("</li>\n")
        self.edition(DAY, page=page[:start] + page[end:])
        self.assertOne("holds 2 themes")

    def test_a_theme_cites_cards_of_the_ledger(self):
        self.edition(DAY, page=brief().replace('<a href="#bm-03">3</a>', '<a href="#bm-09">9</a>'))
        self.assertProblem("theme 3 cites card 09, which is no row of the ledger")

    def test_a_one_card_archive_theme_cites_that_card(self):
        self.edition(DAY, page=one_card_brief())
        self.assertEqual(self.problems(), [])

    def test_a_one_card_archive_theme_still_cites_a_card(self):
        self.edition(DAY, page=one_card_brief().replace(theme("A price worth watching", (1,)), theme("A price worth watching", ())))
        self.assertOne("theme 1 names the card it draws on: one at least")

    def test_a_multi_card_archive_theme_still_cites_two_cards(self):
        self.edition(DAY, page=brief().replace(theme("Prices move", (2, 3)), theme("Prices move", (2,))))
        self.assertOne("theme 2 names the cards it draws on: two at least")

    def test_the_tag_index_counts_the_rows(self):
        self.edition(DAY, page=brief().replace('<span class="tag" data-count="1">vercel</span>', '<span class="tag" data-count="2">vercel</span>'))
        self.assertOne('the index counts 2 cards tagged "vercel"; the ledger holds 1')


class TryNextTest(Sandbox):
    def test_at_most_two(self):
        page = brief().replace("    </ol>\n  </section>\n  <aside", 2 * TRY + "    </ol>\n  </section>\n  <aside")
        self.edition(DAY, page=page)
        self.assertOne("holds at most 2 tests in an edition; it holds 3")

    def test_a_try_is_a_test(self):
        self.edition(DAY, page=brief().replace('<li class="try" data-angle="test">', '<li class="try" data-angle="watch">'))
        self.assertProblem("try 1 is a test")

    def test_a_try_has_its_hypothesis_and_its_pass_or_fail(self):
        page = brief()
        start = page.index('        <p class="hypothesis">')
        end = page.index("</p>\n", start) + len("</p>\n")
        page = page[:start] + page[end:]
        page = page.replace("<strong>Fails when</strong> they are over it.", "")
        self.edition(DAY, page=page)
        found = self.problems()
        self.assertEqual(len(found), 2, found)

    def test_a_try_comes_from_a_test_row(self):
        self.edition(DAY, page=brief().replace('<p class="from">From <a href="#bm-02">card 2</a></p>', '<p class="from">From <a href="#bm-01">card 1</a></p>'))
        self.assertOne("try 1 comes from a Test row of the ledger")

    def test_a_day_with_no_test_says_so(self):
        page = brief()
        start = page.index('    <ol class="try-next">')
        end = page.index("    </ol>\n", start) + len("    </ol>\n")
        self.edition(DAY, page=page[:start] + "    <p>No test today: nothing passed the rubric cheaply enough.</p>\n" + page[end:])
        self.assertEqual(self.problems(), [])


class TestPromptTest(Sandbox):
    """The copy-test badge a brief carries from 2026-12-30 on: the Test badge as the button that copies the item's
    editor-authored test prompt out of the hidden pre it names, the status span the copy announces in, and the
    page's one script, the repository's, inlined whole. The editions before keep the plain badge, and every other
    button and script stays forbidden."""

    def page(self) -> str:
        return watchlist_brief(PROMPT_DAY)

    def test_a_brief_from_the_day_on_passes_with_the_button_the_prompt_and_the_script(self):
        self.edition(PROMPT_DAY, page=self.page())
        self.assertEqual(self.problems(), [])

    def test_editions_before_the_day_are_not_held_to_it(self):
        self.edition(NIGHTLY_DAY, page=nightly_brief(NIGHTLY_DAY))
        self.assertEqual(self.problems(), [])

    def test_a_brief_from_the_day_on_still_wears_the_plain_badge_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace(try_item(PROMPT_DAY), TRY))
        self.assertProblem("holds exactly one copy-test button")

    def test_the_script_must_be_there(self):
        self.edition(PROMPT_DAY, page=self.page().replace(f"<script>{JS}</script>\n", ""))
        self.assertOne("holds exactly one inline <script>, templates/edition-brief.js inlined whole; it holds 0")

    def test_a_changed_script_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace("var COPIED", "var COPIED_"))
        self.assertProblem("the <script> is not templates/edition-brief.js as the repository holds it")

    def test_a_second_script_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace("</article>", "</article><script>added</script>", 1))
        self.assertProblem("it holds 2")

    def test_a_script_with_attributes_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace("<script>", '<script type="text/javascript">', 1))
        self.assertOne("the <script> carries the attributes")

    def test_the_prompt_must_be_there(self):
        page = self.page()
        start = page.index('        <pre class="test-prompt"')
        end = page.index("</pre>\n", start) + len("</pre>\n")
        self.edition(PROMPT_DAY, page=page[:start] + page[end:])
        self.assertProblem('holds exactly one <pre class="test-prompt" id="try-1-prompt" hidden> with its test prompt in it; it holds 0')

    def test_an_unhidden_prompt_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace(' id="try-1-prompt" hidden>', ' id="try-1-prompt">'))
        self.assertOne("is not hidden")

    def test_a_mismatched_prompt_id_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace('id="try-1-prompt"', 'id="try-9-prompt"'))
        self.assertOne('the shape names it "try-1-prompt"')

    def test_a_too_short_prompt_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace(PROMPT, PROMPT[:50]))
        self.assertOne("holds 50 characters; it holds 400 to 6000")

    def test_a_placeholder_in_the_prompt_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace("Objective:", "Objective {{now}}:"))
        self.assertProblem('holds "{{"')

    def test_a_private_path_in_the_prompt_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace("a fresh scratch directory", "a fresh scratch directory under /home/worker"))
        self.assertOne('holds "/home/"')

    def test_the_status_span_must_be_there(self):
        self.edition(PROMPT_DAY, page=self.page().replace(' <span class="copy-status" aria-live="polite"></span>', ""))
        self.assertOne("holds one <span class=\"copy-status\"")

    def test_a_button_in_another_shape_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace('class="angle test copy-test"', 'class="angle test copy"'))
        self.assertProblem("a button")

    def test_a_button_with_the_wrong_target_is_named(self):
        self.edition(PROMPT_DAY, page=self.page().replace('data-copy-target="try-1-prompt"', 'data-copy-target="try-7-prompt"'))
        self.assertProblem("this item's prompt is try-1-prompt")

    def test_any_other_button_stays_forbidden(self):
        self.edition(DAY, page=brief().replace("<p>What the day added up to.</p>", "<button>press</button><p>What the day added up to.</p>", 1))
        self.assertOne("holds <button>, a button")


class VersionReferenceTest(Sandbox):
    """A count of versions compared with a reference: five versions behind, seven releases since.

    The checker contacts nothing and reads no release list, so it holds the count to the shape the prompt
    prescribes: the reference version, major.minor.patch, named right after the comparative. A version elsewhere
    in the sentence — the pin the count starts from — does not name the reference.
    """

    DAY = dt.date(2027, 1, 2)  # the first brief the rule holds
    NOTE = "<p>What the day added up to.</p>"  # the Editor's Note sentence the sound brief carries

    def setUp(self) -> None:
        super().setUp()
        self.edition(self.DAY, page=watchlist_brief(self.DAY))

    def note(self, prose: str) -> None:
        """The sound brief with its Editor's Note sentence replaced by `prose`."""
        self.edition(self.DAY, page=watchlist_brief(self.DAY))
        self.rewrite(self.DAY, self.NOTE, f"<p>{prose}</p>")

    def test_a_comparative_without_its_reference_is_reported(self):
        # The audit of 2027-01-01 found a lead that counted five versions behind the train without naming the
        # version the five were counted against: its sentence held the pin, 0.0.22, and that named no reference.
        for prose in (
            "For us: the nightly experiments record compiler 0.0.22, now five versions behind the train that raised the floor.",
            "The pin sits five versions behind, and the release list shows the train.",
            "Seven releases since the train that raised the floor.",
        ):
            with self.subTest(prose=prose):
                self.note(prose)
                self.assertOne("without the version it is counted against")

    def test_the_reference_right_after_the_comparative_passes(self):
        for prose in (
            "The nightly experiments record compiler 0.0.22, now five versions behind 0.0.29.",
            "Seven releases since 0.0.22, the pin the experiments record.",
            "The compiler is five versions behind the 0.0.29 train.",
        ):
            with self.subTest(prose=prose):
                self.note(prose)
                self.assertEqual(self.problems(), [])

    def test_a_behind_or_an_ahead_that_counts_no_versions_is_not_a_version_count(self):
        for prose in (
            "Rolling them behind sample rates is the disciplined version of a scary migration.",
            "The Rust twin is weeks behind, not years.",
            "the busy family is one notch ahead of it",
        ):
            with self.subTest(prose=prose):
                self.note(prose)
                self.assertEqual(self.problems(), [])

    def test_a_brief_before_the_rule_is_not_held(self):
        before = dt.date(2026, 12, 30)
        self.edition(before, page=watchlist_brief(before))
        self.rewrite(before, self.NOTE, "<p>Five versions behind the train that raised the floor.</p>")
        self.assertEqual(self.problems(), [])


class NightlyInferenceTest(Sandbox):
    """Inference in the Nightly Blood card's pitch: wording that attributes a next step to the docs without
    marking the inference as ours. The checker reads only the edition, not the experiment's docs, so it holds
    the text to an explicit "ours" marker whenever the pitch attributes a proposal to the docs."""

    DAY = dt.date(2027, 1, 3)  # the first brief the rule holds (2027-01-02 is corrected in a separate branch)
    PITCH = ('<p class="pitch">Take it further: the vision and the next steps, honest about limits, our read too.</p>')

    def setUp(self) -> None:
        super().setUp()
        self.edition(self.DAY, page=watchlist_brief(self.DAY))

    def pitch(self, prose: str, day: dt.date | None = None) -> None:
        target = day or self.DAY
        self.edition(target, page=watchlist_brief(target))
        self.rewrite(target, self.PITCH, f'<p class="pitch">{prose}</p>')

    def test_docs_attribution_without_an_ours_marker_is_reported(self):
        for prose, phrase in (
            ("Past its docs' own limits, the next step the docs point at is generalizing the harness.", "the docs point at"),
            ("Beyond the sample frame, the docs propose adding multi-frame proofs.", "the docs propose"),
            ("For a follow-up, the README suggests wiring this into CI.", "the README suggests"),
            ("Next, the experiment proposes streaming frames over UDP.", "the experiment proposes"),
            ("The docs point to arbitrary frames as the next milestone.", "The docs point to"),
            ("The documentation suggests replacing the fixed routing table.", "The documentation suggests"),
            ("PROJECT.md proposes adding a CLI wrapper around the harness.", "PROJECT.md proposes"),
            ("The docs' next step is lifting the two-LAN restriction.", "The docs' next step"),
        ):
            with self.subTest(prose=prose):
                self.pitch(prose)
                self.assertOne(f'attributes "{phrase}" to the docs')

    def test_docs_attribution_with_an_ours_marker_passes(self):
        for prose in (
            "Past its docs' own limits, the next step the docs point at — our inference, not theirs — is generalizing the harness.",
            "Beyond the sample frame, the docs propose a start; we propose turning it into a wire-proof library.",
            "In our view, the README suggests a narrow limit that is ours to propose lifting next.",
            "The experiment proposes a single-frame baseline; our inference is to generalize it to arbitrary frames.",
            "The README suggests the input cap; [ours] lift the cap and stream frames.",
        ):
            with self.subTest(prose=prose):
                self.pitch(prose)
                self.assertEqual(self.problems(), [])

    def test_pitch_wording_without_docs_attribution_passes(self):
        for prose in (
            "Take it further as a lab utility: expose the drop schedule and grid as flags. Honest limits from the docs: output is batch-only after EOF.",
            "Take it toward a real sync engine. The docs' own limits are the roadmap: printable-token values only, no concurrency control.",
            "Take it past its docs' own limits — 16 variables, no dynamic reordering — toward a small BDD package for Blood's ecosystem.",
            "Past its docs' own limits — IPv4 and UDP only — this could grow into a small wire-proof library; the natural next step is generalizing the harness.",
        ):
            with self.subTest(prose=prose):
                self.pitch(prose)
                self.assertEqual(self.problems(), [])

    def test_a_brief_before_the_rule_is_not_held(self):
        before = dt.date(2027, 1, 2)
        self.pitch("The next step the docs point at is generalizing the harness.", day=before)
        self.assertEqual(self.problems(), [])


class RepositoryTest(unittest.TestCase):
    def test_the_template_carries_the_style_sheet_whole(self):
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        style = template.split("<style>\n", 1)[1].split("\n</style>", 1)[0]
        self.assertEqual(style.strip(), CSS.strip())

    def test_the_template_carries_the_script_whole(self):
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        self.assertEqual(template.count("<script>"), 1)
        self.assertEqual(template.count("</script>"), 1)
        self.assertEqual(template.split("<script>", 1)[1].split("</script>", 1)[0], JS)
        self.assertIn("</script>\n</body>", template)

    def test_the_template_shows_the_copy_test_example(self):
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        self.assertEqual(template.count('class="angle test copy-test"'), 1)
        self.assertEqual(template.count('<pre class="test-prompt" id="try-1-prompt" hidden>'), 1)
        self.assertEqual(template.count('<span class="copy-status" aria-live="polite"></span>'), 1)

    def test_the_style_sheet_uses_the_common_ledger_tokens(self):
        for wanted in ("  --bg: #edf0f4;", "  --ink: #0a0d13;", "  --accent: #2055e1;", "  --highlight: #f4b522;",
                       "@media (prefers-color-scheme: dark)"):
            self.assertIn(wanted, CSS, wanted)
        self.assertNotIn("  --bg: #f4f5f7;", CSS)

    def test_the_template_is_a_brief_with_its_parts(self):
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        self.assertIn('data-layout="brief"', template)
        for part in ('<ul class="kpis">', '<ul class="signals">', '<table class="grid activity">', '<table class="grid ledger">',
                     '<p class="verdicts">', '<ol class="themes">', '<ol class="try-next">', '<article class="lead">', 'class="bookmark-count"'):
            self.assertIn(part, template, part)

    def test_the_template_holds_laravel_watch_as_it_holds_the_other_two(self):
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        for part in ('<section id="laravel">', "<h2>Laravel Watch <small>", "<h3>The Laravel window in numbers (verified via the GitHub API)</h3>",
                     "https://github.com/laravel/{{repo}}", '<a href="#laravel">Laravel</a>', "Anomaly, Vercel and Laravel window:",
                     "Laravel · Rob's GitHub", "from any of the five parts",
                     *(f"Laravel Watch — {name}".replace("&", "&amp;") for name in checker.LARAVEL)):
            self.assertIn(part, template, part)
        self.assertLess(template.index('<section id="vercel">'), template.index('<section id="laravel">'))
        self.assertLess(template.index('<section id="laravel">'), template.index('<section id="rob">'))
        self.assertIn('<a href="#vercel">Vercel</a><a href="#laravel">Laravel</a><a href="#rob">', template)
        # One box and one activity table for each of the three organizations, and one for Rob's GitHub.
        self.assertEqual(template.count('<div class="numbers">'), 4)
        self.assertEqual(template.count('<table class="grid activity">'), 4)
        laravel = template[template.index('<section id="laravel">'):template.index('<section id="rob">')]
        self.assertEqual(laravel.count("<h3>"), 6, "a numbers box and five groups")
        self.assertIn('<p class="quiet">', laravel, "a group with nothing to say keeps its heading and says so")

    def test_the_template_holds_the_nightly_blood_section(self):
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        for part in ('<section id="nightly">', "<h2>Nightly Blood <small>last night's free-agent experiment</small></h2>",
                     '<a href="#nightly">Blood</a>', "Rob's X bookmarks · Nightly Blood",
                     '<p class="why"><strong>Why it\'s wild</strong>', "Nightly free-agent experiment ·",
                     'class="seed"', 'class="use-case"', 'class="pitch"', "{{Project — short tagline}}",
                     "No nightly Blood experiment landed last night."):
            self.assertIn(part, template, part)
        self.assertLess(template.index('<section id="rob">'), template.index('<section id="nightly">'))
        self.assertLess(template.index('<section id="nightly">'), template.index('<section id="bookmarks">'))
        self.assertIn('<a href="#rob">Rob\'s GitHub</a><a href="#nightly">Blood</a><a href="#bookmarks">', template)

    def test_the_template_counts_the_curated_watchlist_for_vercel_and_laravel(self):
        # From 2026-12-30 the Vercel and Laravel boxes count the curated watchlist: the heading's <small> says the
        # tracked repositories, the box's first line says curated, new since and pushed, and the table comment asks
        # for a row per tracked repository. Anomaly's section is not curated and keeps its wording.
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        for part in ("<small>{{12}} tracked repositories · {{6}} pushed in the window</small>",
                     "<strong>{{12}}</strong> curated repositories in the watchlist · <strong>{{2}}</strong> new since 2026-12-29 · "
                     "<strong>{{6}}</strong> pushed in the window",
                     "One row for each tracked repository pushed in the window"):
            self.assertEqual(template.count(part), 2, part)  # once for Vercel, once for Laravel
        anomaly = template[template.index('<section id="anomaly">'):template.index('<section id="vercel">')]
        self.assertIn("public repos scanned", anomaly)
        self.assertIn("One row for each repository pushed in the window", anomaly)
        self.assertNotIn("curated", anomaly)
        self.assertNotIn("tracked repositories", anomaly)

    def test_the_repository_s_two_earlier_editions_still_pass(self):
        self.assertEqual(len(checker.check(REPOSITORY)), 0)

    def test_the_index_style_is_the_paper_s(self):
        # The index inlines the same file the editions do, so the two cannot drift apart unnoticed. The index
        # carries its own rules after the sheet; a sheet an earlier revision of the file gave the editions
        # (checker.BRIEF_CSS_HISTORY) is still the paper's style.
        import hashlib
        page = (REPOSITORY / build_feed.INDEX_FILE).read_text(encoding="utf-8")
        style = re.search(r"<style>(.*?)</style>", page, re.S)
        self.assertIsNotNone(style)
        sheet = style.group(1).split("/* The archive index:", 1)[0].strip()
        digest = hashlib.sha256(sheet.encode("utf-8")).hexdigest()
        self.assertTrue(sheet == CSS.strip() or any(digest == held for _, _, held in checker.BRIEF_CSS_HISTORY),
                        "the archive index wears no style sheet of the paper")

    def test_the_archive_index_shows_agents_their_way_in(self):
        page = (REPOSITORY / build_feed.INDEX_FILE).read_text(encoding="utf-8")
        for name in ("llms.txt", "index.json", "latest.json", "latest.md"):
            self.assertRegex(page, rf'<a href="{re.escape(name)}">[^<]*{re.escape(name)}', name)


def without(page: str, ident: str) -> str:
    """The page without the section of that id."""
    start = page.index(f'  <section id="{ident}">')
    end = page.index("  </section>\n", start) + len("  </section>\n")
    return page[:start] + page[end:]


def without_box(page: str, titled: str) -> tuple[str, int]:
    """The page without the numbers box whose title begins `titled`, and the line that box began on."""
    start = page.index(f'    <div class="numbers">\n      <h3>{titled}')
    end = page.index("    </div>\n", start) + len("    </div>\n")
    return page[:start] + page[end:], page[:start].count("\n") + 1


def without_table(page: str, first_row_links: str) -> str:
    """The page without the activity table whose first row links `first_row_links`."""
    row = page.index(first_row_links)
    start = page.rindex('    <table class="grid activity">\n', 0, row)
    end = page.index("      </tbody>\n    </table>\n", row) + len("      </tbody>\n    </table>\n")
    return page[:start] + page[end:]


if __name__ == "__main__":
    unittest.main()
