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
CSS = (REPOSITORY / "templates" / "edition-brief.css").read_text(encoding="utf-8")
DASH = "\N{EM DASH}"
QUIET = '<p class="quiet">Nothing to report in this group today.</p>'
CARD = ('<li class="card"><h4>An item</h4><p>What changed, in a sentence.</p>'
        '<p class="src">repo · <a href="https://github.com/anomalyco/rune/pull/1">PR</a></p></li>')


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


def brief(day: dt.date = DAY, headline: str = HEADLINE, dek: str = DEK) -> str:
    """An edition in the brief's shape, every part the prompt asks for, in order."""
    rob_names = ("one", "two", "three", "four", "five", "six", "seven")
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
    <p class="tagline">Anomaly · Vercel · Rob's GitHub · Rob's X bookmarks</p>
    <p class="paper-links"><a href="index.html">Archive</a> · <a href="feed.xml">Feed</a></p>
    <p class="dateline"><b>{checker.full_date(day)}</b> · Anomaly and Vercel window: Dec 20, 12:00:10 UTC → Dec 21, 12:00:10 UTC · Rob's GitHub: the same window, 7 of 112 public repositories active · bookmarks: the 2026-12-20 archive, <span class="bookmark-count">3</span> cards</p>
    <nav class="toc" aria-label="Sections">
      <a href="#signals">Signals</a><a href="#anomaly">Anomaly</a><a href="#vercel">Vercel</a><a href="#rob">Rob's GitHub</a><a href="#bookmarks">Bookmarks</a><a href="#try-next">Try next</a><a href="#editors-note">Bottom line</a>
    </nav>
    <ul class="kpis">
      <li><b class="kpi-value">229</b><span class="kpi-label">Anomaly commits</span></li>
      <li><b class="kpi-value">35</b><span class="kpi-label">Vercel commits</span></li>
      <li><b class="kpi-value">89</b><span class="kpi-label">Rob's commits</span></li>
      <li><b class="kpi-value">3</b><span class="kpi-label">Bookmarks digested</span></li>
    </ul>
  </header>
  <article class="lead">
    <p class="kicker">One story, from any of the four parts</p>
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
  <section id="rob">
    <h2>Rob's GitHub <small>7 active public repositories</small></h2>
    <h3>Rob's GitHub — The window in numbers</h3>
{box("Rob's public GitHub in the window (verified via the GitHub API)", ("<strong>112</strong> public repositories in the listing", "<strong>7</strong> public repositories active in the window", "<strong>89</strong> commits on default branches"))}{table("wink-", rob_names, (35, 14, 11, 10, 9, 8, 2))}    <h3>Rob's GitHub — What Rob is building</h3>
    <ul class="cards">{CARD}</ul>
    <h3>Rob's GitHub — Shipped &amp; merged</h3>
    <p>Nineteen pull requests opened and merged.</p>
    <h3>Rob's GitHub — Open threads &amp; next</h3>
    <p>One pull request elsewhere, still open.</p>
  </section>
  <section id="bookmarks">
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
{TRY}    </ol>
  </section>
  <aside class="editor-note" id="editors-note">
    <h2>Editor's Note</h2>
    <p>What the day added up to.</p>
  </aside>
  <footer>
    <p><a href="index.html">Every edition</a> · Published each morning by the Oracle Newsroom</p>
  </footer>
</article>
</body>
</html>
"""


class Sandbox(unittest.TestCase):
    """A temporary directory holding a sound repository with one brief, and the ways to break it and to look."""

    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="daily-paper-brief-test-"))
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        self.leads: dict[dt.date, tuple[str, str]] = {}
        self.pages: dict[dt.date, str] = {}
        self.stubs = True

    def edition(self, day: dt.date = DAY, page: str | None = None) -> None:
        """Write the edition, its files for agents and its index, as a published edition; the feed with them, once
        the index is there."""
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

    def problems(self, skip_feed: bool = False) -> list[str]:
        report = checker.check(self.root, skip_feed=skip_feed)
        return [f"{file}: {item}" for file, found in report.findings.items() for item in found]

    def assertProblem(self, needle: str, line: int | None = None, skip_feed: bool = False) -> str:
        """A problem, on the day's edition, whose message holds `needle`; at `line`, when given. A page broken
        in one place often raises the problems that follow from it; this one must be among them."""
        for problem in self.problems(skip_feed):
            if needle in problem and (line is None or f"line {line}: " in problem):
                self.assertTrue(problem.startswith(f"{DAY.isoformat()}.html: "), problem)
                return problem
        self.fail(f"no problem holds {needle!r}" + (f" at line {line}" if line is not None else "") + f"; the checker says: {self.problems(skip_feed)}")

    def assertOne(self, needle: str, line: int | None = None, skip_feed: bool = False) -> None:
        """Exactly one problem, holding `needle`; at `line`, when given."""
        [problem] = self.problems(skip_feed)
        self.assertTrue(problem.startswith(f"{DAY.isoformat()}.html: "), problem)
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
        line = self.rewrite(DAY, "  --accent: #b3261e;", "  --accent: #c0392b;")
        self.assertOne("is not templates/edition-brief.css", line)

    def test_a_second_style_element_is_named(self):
        self.edition(DAY, page=brief().replace("</style>", "</style>\n<style>p{}</style>"))
        self.assertOne("holds exactly one <style>")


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
        self.assertProblem("it holds 2")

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


class RepositoryTest(unittest.TestCase):
    def test_the_template_carries_the_style_sheet_whole(self):
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        style = template.split("<style>\n", 1)[1].split("\n</style>", 1)[0]
        self.assertEqual(style.strip(), CSS.strip())

    def test_the_template_is_a_brief_with_its_parts(self):
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        self.assertIn('data-layout="brief"', template)
        for part in ('<ul class="kpis">', '<ul class="signals">', '<table class="grid activity">', '<table class="grid ledger">',
                     '<p class="verdicts">', '<ol class="themes">', '<ol class="try-next">', '<article class="lead">', 'class="bookmark-count"'):
            self.assertIn(part, template, part)

    def test_the_repository_s_two_earlier_editions_still_pass(self):
        self.assertEqual(len(checker.check(REPOSITORY)), 0)

    def test_the_archive_index_wears_the_brief_s_style_sheet(self):
        # The index inlines the same file the editions do, so the two cannot drift apart unnoticed.
        page = (REPOSITORY / build_feed.INDEX_FILE).read_text(encoding="utf-8")
        self.assertIn(CSS.strip(), page)

    def test_the_archive_index_shows_agents_their_way_in(self):
        page = (REPOSITORY / build_feed.INDEX_FILE).read_text(encoding="utf-8")
        for name in ("llms.txt", "index.json", "latest.json", "latest.md"):
            self.assertRegex(page, rf'<a href="{re.escape(name)}">[^<]*{re.escape(name)}', name)


def without(page: str, ident: str) -> str:
    """The page without the section of that id."""
    start = page.index(f'  <section id="{ident}">')
    end = page.index("  </section>\n", start) + len("  </section>\n")
    return page[:start] + page[end:]


if __name__ == "__main__":
    unittest.main()
