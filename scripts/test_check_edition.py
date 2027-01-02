#!/usr/bin/env python3
"""Tests for check_edition.py. Offline.

Most tests build a small repository in a temporary directory (an edition in the shape the editor
writes, an index that lists it, and the feed the builder makes of it), then break one thing and
check what the checker says about it: which problem, and at which line. A few read this repository
itself: its edition, its index, its feed, the editor's prompt and the workflow.

Run from the repository:  python3 -m unittest discover -s scripts -p "test_*.py" -v
"""

from __future__ import annotations

import contextlib
import datetime as dt
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # for a direct run; discovery adds it anyway
import build_feed  # noqa: E402
import check_edition as checker  # noqa: E402
from test_build_feed import read_block_yaml  # noqa: E402  (the reader of the workflow file)

REPOSITORY = Path(__file__).resolve().parent.parent
D0, D1, D2, D3 = dt.date(2026, 12, 18), dt.date(2026, 12, 19), dt.date(2026, 12, 20), dt.date(2026, 12, 21)
LINK = '<link rel="alternate" type="application/atom+xml" title="The Daily Paper" href="feed.xml">'
HEADLINE, DEK = "A Headline for the Lead", "A dek that sums the lead up."
QUIET = "<p>Nothing to report in this section today.</p>"
SECTION = "<section>\n    <h2>{name}</h2>\n    <div class=\"stories\">" + QUIET + "</div>\n  </section>\n  "
STORY = ('<div class="stories"><article class="story"><h3>A story that is not the lead</h3>'
         "<p>The text of the story.</p></article></div>")
SOURCE = '<a href="https://github.com/anomalyco">A source</a>'


def section(name: str) -> str:
    return SECTION.format(name=name)


def edition(day: dt.date, headline: str = HEADLINE, dek: str = DEK) -> str:
    """An edition in the shape the editor writes it: every section the prompt asks for, in order."""
    anomaly = "".join(section(f"Anomaly Watch — {name}") for name in checker.ANOMALY)
    rob = "".join(section(f"Rob's GitHub — {name}") for name in checker.ROB[1:])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Daily Paper — {checker.long_date(day)}</title>
<style>
  body {{ font-family: Georgia, serif; }}
  .paper {{ background: #fff; }}
</style>
</head>
<body>
<article class="paper">
  <header class="masthead">
    <h1>The Daily Paper</h1>
    <div class="dateline">
      <span>{checker.full_date(day)}</span>
      <span>Anomaly window: Dec 18, 14:44 UTC → Dec 19, 14:44 UTC</span>
      <span>Rob's GitHub: 8 public repositories active in the same window</span>
      <span>Bookmarks: the 2026-12-18 archive — 3 cards</span>
    </div>
  </header>
  <article class="lead">
    <p class="kicker">One story, three parts</p>
    <h2>{headline}</h2>
    <p class="dek">{dek}</p>
    <div class="body"><p>The first paragraph of the lead. {SOURCE}</p></div>
  </article>
  <section>
    <h2>Top Stories</h2>
    {STORY}
  </section>
  {anomaly}<section>
    <h2>Rob's GitHub — The window in numbers</h2>
    <div class="numbers">
      <h3>Rob's public GitHub in the window (verified via the GitHub API)</h3>
      <ul><li><strong>110</strong> public repositories</li></ul>
    </div>
  </section>
  {rob}<section>
    <h2>From the Bookmarks</h2>
    <div class="stories">
      <article class="story"><h3>A bookmark</h3><p>The text of the bookmark.</p></article>
      <article class="story"><h3>Threads to Watch</h3><p>What to watch.</p></article>
      <article class="story"><h3>One Thing to Try Tomorrow</h3><p>What to try.</p></article>
    </div>
  </section>
  <aside class="editor-note">
    <h2>Editor's Note</h2>
    <p>What the day added up to.</p>
  </aside>
  <footer>
    <p><a href="index.html">Every edition</a> · Published each morning by the night editor.</p>
  </footer>
</article>
</body>
</html>
"""


def entry(day: dt.date, headline: str = HEADLINE, dek: str = DEK) -> str:
    """An edition's entry in the index, as the prompt tells the editor to write it."""
    return (f'      <li class="edition">\n        <p class="edition-date">{checker.full_date(day)}</p>\n'
            f'        <h3><a href="{day.isoformat()}.html">{headline}</a></h3>\n        <p class="dek">{dek}</p>\n'
            f'      </li>\n')


def index(entries: str, empty_state: str = "", link: str = LINK) -> str:
    """The archive index: the feed's link, the commented template, and the entries between the markers."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The Daily Paper — Archive</title>
{link}
<style>a {{ }}</style>
</head>
<body>
<h1 id="top">The Daily Paper</h1>
<section>
  <h2 id="editions">Editions</h2>
  <!--
    The night editor adds each new edition directly below the START line, newest first, as:
      <li class="edition">
        <p class="edition-date">Weekday, Month D, YYYY</p>
        <h3><a href="YYYY-MM-DD.html">The lead headline</a></h3>
        <p class="dek">The lead's dek.</p>
      </li>
    The first time, it also removes the "coming soon" item below.
  -->
  <ol class="editions">
    <!-- DAILY_PAPER_EDITIONS_START -->
{entries}    <!-- DAILY_PAPER_EDITIONS_END -->
  </ol>
</section>
{empty_state}<a href="#top">Back to the top</a> <a href="https://github.com/wink-/daily-paper">The repository</a>
</body>
</html>
"""


def changed(text: str, old: str, new: str) -> str:
    """`text` with one thing changed; the thing must be there, once, to change."""
    if text.count(old) != 1:
        raise AssertionError(f"{text.count(old)} occurrences of {old!r}, not one")
    return text.replace(old, new)


def line_in(text: str, needle: str, start: int = 0) -> int:
    """The line `needle` is on in `text`, the first one at or after `start`."""
    return text[: text.index(needle, start)].count("\n") + 1


def without_block(page: str, heading: str, container: str = "section") -> str:
    """The page without the `<container>` that holds the `<h2>` `heading`."""
    at = page.index(f"<h2>{heading}</h2>")
    start = page.rindex(f"<{container}", 0, at)
    end = page.index(f"</{container}>", at) + len(f"</{container}>") + 1
    return page[:start] + page[end:]


class Sandbox(unittest.TestCase):
    """A temporary directory holding a sound repository, and the ways to break it and to look."""

    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="daily-paper-check-test-"))
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        self.leads: dict[dt.date, tuple[str, str]] = {}  # each edition's headline and dek, for the index
        self.pages: dict[dt.date, str] = {}  # each edition as written, to change one thing in it

    def edition(self, day: dt.date) -> None:
        self.leads[day] = (HEADLINE, DEK)
        self.pages[day] = edition(day)
        self.write(day)

    def write(self, day: dt.date) -> None:
        (self.root / f"{day.isoformat()}.html").write_text(self.pages[day], encoding="utf-8")

    def rewrite(self, day: dt.date, old: str, new: str) -> int:
        """Change one thing in an edition already written; the line the change lands on."""
        self.pages[day] = page = changed(self.pages[day], old, new)
        self.write(day)
        return line_in(page, new)

    def whole_again(self, day: dt.date) -> None:
        self.pages[day] = edition(day)
        self.write(day)

    def line_of(self, day: dt.date, needle: str) -> int:
        return line_in(self.pages[day], needle)

    def index(self, entries: str | None = None, empty_state: str = "", link: str = LINK) -> str:
        if entries is None:
            entries = "".join(entry(day, *self.leads[day]) for day in sorted(self.leads, reverse=True))
        text = index(entries, empty_state, link)
        (self.root / build_feed.INDEX_FILE).write_text(text, encoding="utf-8")
        return text

    def feed(self) -> None:
        """The feed as the builder writes it from what is on disk."""
        editions, _ = build_feed.collect(self.root)
        (self.root / build_feed.FEED_FILE).write_text(build_feed.render_feed(editions), encoding="utf-8")

    def before_a_push(self, day: dt.date) -> None:
        """A new edition and its entry in the index, as the editor leaves them before committing: the feed is
        not rebuilt until the workflow runs after the push."""
        self.edition(day)
        self.index()

    def publish(self, *days: dt.date) -> None:
        for day in days:
            self.edition(day)
        self.index()
        self.feed()

    def problems(self) -> list[str]:
        """Every problem as `file: line N: message`, editions first, then the index, then the feed."""
        report = checker.check(self.root)
        return [f"{file}: {item}" for file, found in report.findings.items() for item in found]

    def run_check(self) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check", "--root", str(self.root)])
        return code, out.getvalue(), err.getvalue()

    def problem(self, line: int | None, message: str) -> str:
        return f"2026-12-19.html: line {line}: {message}" if line else f"2026-12-19.html: {message}"


class SoundRepositoryTest(Sandbox):
    def test_one_edition_with_its_index_and_feed_passes(self):
        self.publish(D1)
        self.assertEqual(self.problems(), [])
        code, out, err = self.run_check()
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(out, "OK: 1 edition (2026-12-19); the index lists each newest first with its headline and dek, "
                              "and feed.xml carries each\n")

    def test_editions_newest_first_pass(self):
        # Three editions in the paper's earlier layout, all before the brief; from 2026-12-21 an edition is a brief.
        self.publish(D2, D0, D1)
        self.assertEqual(self.problems(), [])
        code, out, _ = self.run_check()
        self.assertEqual(code, 0, out)
        self.assertIn("OK: 3 editions (2026-12-18 to 2026-12-20)", out)

    def test_no_edition_yet_passes_with_the_coming_soon_item(self):
        self.index(entries="", empty_state='  <li class="editions-empty">First edition coming soon.</li>\n')
        self.feed()
        self.assertEqual(self.problems(), [])
        code, out, _ = self.run_check()
        self.assertEqual(code, 0, out)
        self.assertIn("no edition yet", out)

    def test_a_missing_index_and_feed_are_named(self):
        self.edition(D1)
        self.assertEqual(self.problems(), [
            self.problem(self.line_of(D1, '<a href="index.html">'),
                         '<a href="index.html"> does not resolve: "index.html" is not a file in the repository'),
            "index.html: index.html is missing: the archive index lists every edition",
            "feed.xml: feed.xml is missing: run `python3 scripts/build_feed.py` and commit the result",
        ])

    def test_a_file_named_like_an_edition_but_not_a_date_is_a_problem(self):
        (self.root / "2026-13-45.html").write_text("<html></html>", encoding="utf-8")
        self.index(entries="")
        self.feed()
        self.assertEqual(self.problems(), ["2026-13-45.html: 2026-13-45.html is named like an edition but is not a calendar date; left out"])


class MastheadTest(Sandbox):
    def setUp(self) -> None:
        super().setUp()
        self.publish(D1)

    def test_the_title_names_the_editions_date(self):
        line = self.rewrite(D1, "<title>The Daily Paper — December 19, 2026</title>", "<title>The Daily Paper — December 20, 2026</title>")
        self.assertEqual(self.problems(), [self.problem(
            line, 'the <title> is "The Daily Paper — December 20, 2026"; it should be "The Daily Paper — December 19, 2026"')])

    def test_the_paper_is_one_article_with_a_masthead_that_names_it(self):
        self.rewrite(D1, '<article class="paper">', "<article>")
        self.assertEqual(self.problems(), [self.problem(None, 'the page must hold exactly one <article class="paper">; it holds 0')])
        self.rewrite(D1, "<article>\n", '<article class="paper">\n')
        line = self.rewrite(D1, "<h1>The Daily Paper</h1>", "<h1>The Paper</h1>")
        self.assertEqual(self.problems(), [self.problem(line, 'the masthead\'s <h1> is "The Paper"; it should be "The Daily Paper"')])
        self.rewrite(D1, "<h1>The Paper</h1>", "<h1>The Daily Paper</h1>")
        self.rewrite(D1, '<header class="masthead">', "<header>")
        self.assertEqual(self.problems(), [self.problem(None, 'the paper has no <header class="masthead">')])

    def test_the_dateline_gives_the_date_the_window_and_the_sources(self):
        line = self.line_of(D1, '<div class="dateline">')
        for old, new, message in (
            ("<span>Saturday, December 19, 2026</span>", "<span>December 20, 2026</span>",
             "the dateline does not name the edition's date, December 19, 2026"),
            ("<span>Saturday, December 19, 2026</span>", "<span>Sunday, December 19, 2026</span>",
             "the dateline names a weekday that does not go with the date; it should read Saturday, December 19, 2026"),
            ("Dec 18, 14:44 UTC → Dec 19, 14:44 UTC", "Dec 18, 14:44 → Dec 19, 14:44", "the dateline gives no window in UTC"),
            ("Rob's GitHub: 8 public repositories", "GitHub: 8 public repositories", "the dateline does not name Rob's GitHub"),
            ("Bookmarks: the 2026-12-18 archive", "Bookmarks: yesterday's archive", "the dateline gives no date for the bookmarks' source"),
        ):
            with self.subTest(message=message):
                self.rewrite(D1, old, new)
                self.assertEqual(self.problems(), [self.problem(line, message)])
                self.whole_again(D1)

    def test_a_typographic_apostrophe_names_robs_github_too(self):
        self.rewrite(D1, "<span>Rob's GitHub: 8 public repositories", "<span>Rob’s GitHub: 8 public repositories")
        self.assertEqual(self.problems(), [])

    def test_a_missing_dateline_is_named_at_the_masthead(self):
        page = self.pages[D1]
        start = page.index('    <div class="dateline">')
        end = page.index("    </div>", start) + len("    </div>\n")
        self.pages[D1] = page[:start] + page[end:]
        self.write(D1)
        self.assertEqual(self.problems(), [self.problem(
            self.line_of(D1, '<header class="masthead">'), 'the masthead has no dateline: an element of class "dateline"')])


class LeadTest(Sandbox):
    def setUp(self) -> None:
        super().setUp()
        self.publish(D1)
        self.lead = self.line_of(D1, '<article class="lead">')

    def test_the_lead_holds_exactly_one_headline_and_one_dek(self):
        line = self.rewrite(D1, f"<h2>{HEADLINE}</h2>", f"<h2>{HEADLINE}</h2><h2>Another heading</h2>")
        self.assertEqual(self.problems(), [self.problem(line, "the lead must hold exactly one <h2>, its headline; it holds 2")])
        self.whole_again(D1)
        self.rewrite(D1, f'<p class="dek">{DEK}</p>', f"<p>{DEK}</p>")
        self.assertEqual(self.problems(), [self.problem(self.lead, 'the lead must hold exactly one <p class="dek">; it holds 0')])

    def test_the_lead_holds_its_kicker_headline_and_dek_in_order(self):
        kicker, headline, dek = '    <p class="kicker">One story, three parts</p>\n', f"    <h2>{HEADLINE}</h2>\n", f'    <p class="dek">{DEK}</p>\n'
        self.rewrite(D1, kicker + headline + dek, headline + kicker + dek)
        self.assertEqual(self.problems(), [self.problem(self.lead, "the lead holds its kicker, headline and dek out of order")])
        self.whole_again(D1)
        self.rewrite(D1, kicker, "")
        self.assertEqual(self.problems(), [self.problem(self.lead, 'the lead has no <p class="kicker">')])

    def test_a_headline_wrapped_in_the_source_is_still_one_headline(self):
        # What the feed and the index read is the text, which is one line however the source wraps it.
        self.rewrite(D1, f"<h2>{HEADLINE}</h2>", "<h2>A Headline for\n      the Lead</h2>")
        self.assertEqual(self.problems(), [])

    def test_an_empty_dek_is_a_problem(self):
        line = self.rewrite(D1, f'<p class="dek">{DEK}</p>', '<p class="dek">  </p>')
        self.assertEqual(self.problems(), [self.problem(line, "the dek is empty")])

    def test_the_paper_holds_one_lead(self):
        self.rewrite(D1, "</article>\n  <section>", '</article>\n  <article class="lead"><p>Another lead.</p></article>\n  <section>')
        self.assertEqual(self.problems(), [self.problem(self.lead, 'the paper must hold exactly one <article class="lead">; it holds 2')])


class SectionsTest(Sandbox):
    def setUp(self) -> None:
        super().setUp()
        self.publish(D1)

    def only(self, message: str, line: int | None) -> None:
        self.assertEqual(self.problems(), [self.problem(line, message)])

    def test_every_section_the_prompt_asks_for_is_there(self):
        for name in ("Top Stories", "Anomaly Watch — OpenCode & Rune", "Anomaly Watch — Releases & PRs",
                     "Anomaly Watch — Tools & Libraries", "Anomaly Watch — Upstream for Our Lab", "Anomaly Watch — What to Watch",
                     "Rob's GitHub — The window in numbers", "Rob's GitHub — What Rob is building",
                     "Rob's GitHub — Shipped & merged", "Rob's GitHub — Open threads & next", "From the Bookmarks"):
            with self.subTest(section=name):
                self.pages[D1] = without_block(edition(D1), name)
                self.write(D1)
                self.only(f'no section is headed "{name}"', None)
        self.pages[D1] = without_block(edition(D1), "Editor's Note", "aside")
        self.write(D1)
        self.only('no section is headed "Editor\'s Note"', None)

    def test_the_sections_run_in_order(self):
        first, second = section("Anomaly Watch — Tools & Libraries"), section("Anomaly Watch — Upstream for Our Lab")
        self.rewrite(D1, first + second, second + first)
        problems = self.problems()
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("the sections are out of order; the paper runs: Top Stories; Anomaly Watch — OpenCode & Rune; Anomaly Watch — Releases & PRs; "
                      "Anomaly Watch — Upstream for Our Lab; Anomaly Watch — Tools & Libraries;", problems[0])

    def test_a_heading_that_is_no_section_is_named_with_its_line(self):
        line = self.rewrite(D1, "<h2>Top Stories</h2>", "<h2>Top Stories</h2>\n    <h2>Extra</h2>")
        self.only('"Extra" is not a section of the paper', line + 1)

    def test_a_section_with_nothing_in_it_is_a_problem(self):
        line = self.rewrite(D1, "<h2>Top Stories</h2>\n    " + STORY, "<h2>Top Stories</h2>")
        self.only('"Top Stories" is empty: a section with nothing to say says so in a line', line)

    def test_each_section_sits_in_its_own_element(self):
        line = self.rewrite(D1, "<section>\n    <h2>Top Stories</h2>\n    " + STORY + "\n  </section>",
                            "<div>\n    <h2>Top Stories</h2>\n    " + STORY + "\n  </div>")
        self.only('"Top Stories" sits in <div>; it belongs in a <section> or an <article class="story">', line + 1)
        self.whole_again(D1)
        self.rewrite(D1, '<aside class="editor-note">', "<aside>")
        self.only('"Editor\'s Note" sits in <aside>; it belongs in <aside class="editor-note">', self.line_of(D1, "<h2>Editor's Note</h2>"))

    def test_a_section_may_be_an_article_of_stories(self):
        # The prompt: "Every other section is a <section> or an <article class="story"> with its own heading."
        self.rewrite(D1, "<section>\n    <h2>Top Stories</h2>\n    " + STORY + "\n  </section>",
                     '<article class="story">\n    <h2>Top Stories</h2>\n    ' + STORY + "\n  </article>")
        self.assertEqual(self.problems(), [])

    def test_a_typographic_apostrophe_in_a_heading_is_the_plain_one(self):
        self.rewrite(D1, "<h2>Rob's GitHub — What Rob is building</h2>", "<h2>Rob’s GitHub — What Rob is building</h2>")
        self.assertEqual(self.problems(), [])

    def test_a_heading_that_comes_twice_is_named_with_both_its_lines(self):
        block = section("Anomaly Watch — What to Watch")
        self.rewrite(D1, block, block.replace("</section>", "</section>\n  <section>\n    <h2>Anomaly Watch — What to Watch</h2>\n    <p>Twice.</p>\n  </section>"))
        first = self.line_of(D1, "<h2>Anomaly Watch — What to Watch</h2>")
        self.only(f'"Anomaly Watch — What to Watch" is headed twice, at lines {first} and {first + 4}; a section is headed once', first + 4)

    def test_robs_numbers_box_is_a_box_with_a_title_and_figures(self):
        line = self.rewrite(D1, '<div class="numbers">', "<div>")
        self.only('"Rob\'s GitHub — The window in numbers" must hold exactly one <div class="numbers">; it holds 0', line - 1)
        self.rewrite(D1, "<div>\n      <h3>Rob", '<div class="numbers">\n      <h3>Rob')
        self.rewrite(D1, "<ul><li><strong>110</strong> public repositories</li></ul>", "<ul></ul>")
        self.only("the numbers box holds no list of figures", line)
        self.rewrite(D1, "<ul></ul>", "<ul><li><strong>110</strong> public repositories</li></ul>")
        self.rewrite(D1, "      <h3>Rob's public GitHub in the window (verified via the GitHub API)</h3>\n", "")
        self.only("the numbers box has no <h3> to title it", line)

    def test_the_bookmarks_carry_their_two_subsections(self):
        self.rewrite(D1, "<h3>Threads to Watch</h3>", "<h3>Loose ends</h3>")
        self.rewrite(D1, "<h3>One Thing to Try Tomorrow</h3>", "<h3>Tomorrow</h3>")
        line = self.line_of(D1, "<h2>From the Bookmarks</h2>")
        self.assertEqual(self.problems(), [self.problem(line, 'From the Bookmarks has no subsection "Threads to Watch"'),
                                           self.problem(line, 'From the Bookmarks has no subsection "One Thing to Try Tomorrow"')])

    def test_the_editors_note_has_something_in_it(self):
        self.rewrite(D1, "<p>What the day added up to.</p>", "")
        self.only('"Editor\'s Note" is empty: a section with nothing to say says so in a line', self.line_of(D1, "<h2>Editor's Note</h2>"))

    def test_the_footer_links_the_index(self):
        self.rewrite(D1, '<a href="index.html">Every edition</a>', '<a href="./index.html#top">Every edition</a>')
        self.assertEqual(self.problems(), [])  # the index with a fragment is still the index
        line = self.rewrite(D1, '<a href="./index.html#top">Every edition</a>', "<span>Every edition</span>")
        self.assertEqual(self.problems(), [self.problem(line - 1, "the footer does not link index.html")])
        self.whole_again(D1)
        self.rewrite(D1, "<footer>", "<footr>")
        self.rewrite(D1, "</footer>", "</footr>")
        self.only("the paper must hold exactly one <footer>; it holds 0", None)


class SelfContainedTest(Sandbox):
    def setUp(self) -> None:
        super().setUp()
        self.publish(D1)

    def only(self, message: str, line: int | None) -> None:
        self.assertEqual(self.problems(), [self.problem(line, message)])

    def test_nothing_that_runs_frames_or_takes_input(self):
        for element, what in (
            ("<script>alert(1)</script>", "a script"), ("<noscript>A beacon</noscript>", "a noscript block"),
            ("<iframe></iframe>", "a frame"), ("<object></object>", "an embedded object"), ("<embed>", "an embed"),
            ("<form></form>", "a form"), ("<input>", "an input"), ("<button>x</button>", "a button"),
            ("<select></select>", "a select"), ("<textarea></textarea>", "a text area"), ("<base>", "a base element"),
        ):
            with self.subTest(element=element):
                self.whole_again(D1)
                line = self.rewrite(D1, "</footer>", element + "</footer>")
                tag = element[1:element.index(">")]
                self.only(f"the page holds <{tag}>, {what}: the paper is a self-contained page of text", line)

    def test_no_meta_refresh_and_no_ping(self):
        line = self.rewrite(D1, "</footer>", '<meta http-equiv="refresh" content="0;url=https://x.example"></footer>')
        self.only('<meta http-equiv="refresh"> has no place in the paper', line)
        self.whole_again(D1)
        line = self.rewrite(D1, SOURCE, '<a href="https://github.com/anomalyco" ping="https://x.example">A source</a>')
        self.only("a ping attribute reports back where a link was followed", line)

    def test_release_links_are_web_addresses(self):
        # 2026-12-27 and 2026-12-28 linked their releases by the API path, /releases/tags/TAG, which answers 404 on the
        # web; the web address has `tag` singular, and a slash inside a tag is written %2F.
        tail = "; write /releases/tag/TAG, a slash in the tag as %2F"
        for wrong, why in (
            ("https://github.com/anomalyco/opencode/releases/tags/v1.0.0", "it names a release by the API path (/releases/tags/)"),
            ("https://github.com/anomalyco/opencode/releases/latest", "it is not a release's web address"),
        ):
            with self.subTest(href=wrong):
                self.whole_again(D1)
                line = self.rewrite(D1, SOURCE, f'<a href="{wrong}">A release</a>')
                self.only(f'<a href="{wrong}"> is not a web address for a release: {why}{tail}', line)
        for right in ("https://github.com/anomalyco/opencode/releases/tag/v1.0.0",
                      "https://github.com/anomalyco/opencode-mobile/releases/tag/ios%2Fv0.576.0",
                      "https://github.com/anomalyco/opencode-mobile/releases/tag/ios/v0.576.0",
                      "https://github.com/vercel/ai/releases"):
            with self.subTest(href=right):
                self.whole_again(D1)
                self.rewrite(D1, SOURCE, f'<a href="{right}">A release</a>')
                self.assertEqual(self.problems(), [])

    def test_no_style_sheet_font_or_image_from_outside(self):
        line = self.rewrite(D1, "</footer>", '<link rel="stylesheet" href="https://x.example/a.css"></footer>')
        self.only("<link rel=\"stylesheet\"> loads https://x.example/a.css; the paper's style is inline", line)
        self.whole_again(D1)
        for element, message in (
            ('<img src="https://x.example/a.png" alt="">', '<img src="https://x.example/a.png"> loads it from outside the paper'),
            ('<img srcset="https://x.example/a.png 2x" alt="">', '<img srcset="https://x.example/a.png 2x"> loads it from outside the paper'),
            ('<div style="background: url(https://x.example/a.png)">x</div>', "the style sheet loads https://x.example/a.png from outside the paper"),
            ('<div style="width: expression(alert(1))">x</div>', "the style sheet holds 'expression(', which runs or binds script"),
        ):
            with self.subTest(element=element):
                self.whole_again(D1)
                line = self.rewrite(D1, "</footer>", element + "</footer>")
                self.only(message, line)
        self.whole_again(D1)
        self.rewrite(D1, "  .paper { background: #fff; }", '  @import "a.css";\n  .paper { background: #fff; }')
        self.only("the style sheet imports another with @import; the paper's style is inline", self.line_of(D1, "<style>"))

    def test_the_style_sheet_loads_only_what_is_in_the_repository(self):
        self.rewrite(D1, "  .paper { background: #fff; }", '  .paper { background: #fff url("paper.png"); }')
        self.only('the style sheet\'s url(paper.png): "paper.png" is not a file in the repository', self.line_of(D1, "<style>"))
        (self.root / "paper.png").write_bytes(b"\x89PNG")
        self.assertEqual(self.problems(), [])
        self.rewrite(D1, 'url("paper.png")', 'url("data:image/png;base64,iVBORw0KGgo=")')
        self.assertEqual(self.problems(), [])

    def test_an_image_is_read_by_the_rules_of_its_attribute(self):
        # A `srcset` names several files, each followed by a descriptor; the other attributes name one. A data URL
        # holds commas of its own. Read as one comma-separated list, a good edition was failed for files
        # "1x", "2x" and "iVBORw0KGgo=".
        (self.root / "paper.png").write_bytes(b"\x89PNG")
        (self.root / "paper@2x.png").write_bytes(b"\x89PNG")
        for element in ('<img src="paper.png" srcset="paper.png 1x, paper@2x.png 2x" alt="">',
                        '<img src="data:image/png;base64,iVBORw0KGgo=" alt="">',
                        '<img srcset="data:image/png;base64,iVBORw0KGgo= 1x, data:image/png;base64,iVBORw0KGgQ= 2x" alt="">'):
            with self.subTest(element=element):
                self.whole_again(D1)
                self.rewrite(D1, "</footer>", element + "</footer>")
                self.assertEqual(self.problems(), [])
        for element, message in (
            ('<img src="missing.png" alt="">', '<img src="missing.png"> does not resolve: "missing.png" is not a file in the repository'),
            ('<img src="paper.png" srcset="paper.png 1x, missing.png 2x" alt="">',
             '<img srcset="paper.png 1x, missing.png 2x"> does not resolve: "missing.png" is not a file in the repository'),
        ):
            with self.subTest(element=element):
                self.whole_again(D1)
                line = self.rewrite(D1, "</footer>", element + "</footer>")
                self.only(message, line)

    def test_every_relative_link_resolves(self):
        for element, message in (
            ('<a href="missing.html">A source</a>', '<a href="missing.html"> does not resolve: "missing.html" is not a file in the repository'),
            ('<a href="#nowhere">A source</a>', '<a href="#nowhere"> does not resolve: no element has the id "nowhere"'),
            ('<a href="../elsewhere.html">A source</a>', '<a href="../elsewhere.html"> does not resolve: "../elsewhere.html" leaves the repository'),
            ('<a href="javascript:void(0)">A source</a>', '<a href="javascript:void(0)"> is a link the page cannot follow'),
        ):
            with self.subTest(element=element):
                self.whole_again(D1)
                line = self.rewrite(D1, SOURCE, element)
                self.only(message, line)

    def test_no_event_handler_runs_script(self):
        line = self.rewrite(D1, SOURCE, '<a href="https://github.com/anomalyco" onclick="track(this)">A source</a>')
        self.only("<a onclick> is an event handler: it runs script, and the paper is a self-contained page of text", line)

    def test_an_svg_use_may_not_load_from_outside(self):
        line = self.rewrite(D1, "</footer>", '<svg><use href="//x.example/sprite.svg#icon"></use></svg></footer>')
        self.only('<use href="//x.example/sprite.svg#icon"> loads it from outside the paper', line)

    def test_prose_that_says_something_is_coming_soon_is_not_a_placeholder(self):
        self.rewrite(D1, "<p>The text of the story.</p>", "<p>A follow-up release is coming soon, the maintainers said on Friday.</p>")
        self.assertEqual(self.problems(), [])

    def test_what_a_style_sheet_comments_out_is_not_style(self):
        self.rewrite(D1, "  .paper { background: #fff; }",
                     "  /* @import url(fallback.css); background: url(https://x.example/a.png) */\n  .paper { background: #fff; }")
        self.assertEqual(self.problems(), [])

    def test_a_link_that_loads_nothing_may_point_anywhere(self):
        self.rewrite(D1, "</footer>", '<link rel="canonical" href="https://wink-.github.io/daily-paper/2026-12-19.html"></footer>')
        self.assertEqual(self.problems(), [])
        self.rewrite(D1, "</footer>", '<link rel="alternate" type="application/atom+xml" href="feed.xml"></footer>')
        self.assertEqual(self.problems(), [])

    def test_a_fragment_in_the_style_sheet_names_an_element_of_the_page(self):
        self.rewrite(D1, "  .paper { background: #fff; }", "  .paper { clip-path: url(#column-clip); background: #fff; }")
        self.only("the style sheet's url(#column-clip): no element has the id \"column-clip\"", self.line_of(D1, "<style>"))
        self.rewrite(D1, '<div class="body">', '<div class="body" id="column-clip">')
        self.assertEqual(self.problems(), [])

    def test_a_link_to_the_top_of_the_page_is_a_link(self):
        self.rewrite(D1, SOURCE, '<a href="#">A source</a>')
        self.assertEqual(self.problems(), [])

    def test_placeholder_text_is_found_at_its_line(self):
        for text, placeholder in (("Lorem ipsum dolor sit amet", "lorem ipsum"), ("Coming soon.", "coming soon"),
                                  ("To be written", "to be written"), ("{{headline}}", "{{")):
            with self.subTest(text=text):
                self.whole_again(D1)
                line = self.rewrite(D1, "<p>The text of the story.</p>", f"<p>{text}</p>")
                self.only(f'the page still holds "{placeholder}": text that was meant to be replaced', line)

    def test_a_stray_end_tag_is_named_at_its_line(self):
        line = self.rewrite(D1, "<h2>Top Stories</h2>", "</div><h2>Top Stories</h2>")
        self.only("</div> closes nothing: no <div> is open", line)

    def test_a_page_that_ends_inside_its_paper_is_named_where_each_opened(self):
        self.rewrite(D1, "</footer>\n</article>\n</body>\n</html>", "</footer>")
        self.assertEqual(self.problems(), [
            self.problem(self.line_of(D1, "<html"), "<html> is still open at the end of the file"),
            self.problem(self.line_of(D1, "<body>"), "<body> is still open at the end of the file"),
            self.problem(self.line_of(D1, '<article class="paper">'), "<article> is still open at the end of the file"),
        ])


class StateVerbsTest(Sandbox):
    """A state verb set right beside a pull-request link: what the checker can hold to without the API.

    The checker contacts nothing, so a claim of state is held to the one word that says it was read:
    a sentence that sets "landed", "arrived" or "shipped" directly beside a /pull/ link must say "merged".
    """

    PULL = '<a href="https://github.com/anomalyco/hex/pull/4174">#4174</a>'
    RELEASE = '<a href="https://github.com/anomalyco/darkline/releases/tag/v1.0.0">v1.0.0</a>'

    def setUp(self) -> None:
        super().setUp()
        self.publish(D1)

    def message(self, verb: str) -> str:
        return (f'a pull request is called "{verb}" right beside its /pull/ link; the state is the API\'s to say: '
                '"merged" with `merged_at` inside the window, or the pull request is opened or proposed')

    def only(self, prose: str, verb: str | None) -> None:
        try:
            line = self.rewrite(D1, SOURCE, prose)
            self.assertEqual(self.problems(), [self.problem(line, self.message(verb))] if verb else [])
        finally:
            self.whole_again(D1)

    def test_a_state_verb_beside_a_pull_request_link_is_reported_unless_the_sentence_says_merged(self):
        # The audit of 2026-12-31 found open pull requests called "arrived". The checker has no API access; what it
        # can hold to is the text: a verb of state set directly beside a pull-request link, with no word of merge
        # in the sentence, is reported.
        for prose, verb in (
            (f'The queue fix {self.PULL} landed in the window.', "landed"),            # the link, then the verb
            (f'The queue fix landed {self.PULL} in the window.', "landed"),            # the verb, then the link
            (f'The queue fix <a href="https://github.com/anomalyco/hex/pull/4174">landed</a> in the window.',
             "landed"),                                                                # the verb is the link's own words
            (f'The routes {self.PULL} arrived for tokendance.', "arrived"),
            (f'The build {self.PULL} shipped in the window.', "shipped"),
            (f'The queue fix landed {self.PULL}, merged at 03:54 UTC.', None),         # the sentence says merged
            (f'The queue fix {self.PULL} landed at 20:13 UTC; the pull request is merged.', None),
        ):
            with self.subTest(verb=verb):
                self.only(prose, verb)

    def test_a_release_link_a_parenthesis_and_loose_prose_are_not_state_claims(self):
        # The rule holds a verb to a pull-request link set directly beside it. A release link is not a pull
        # request; a verb with other words, or a parenthesis, between it and the link is beyond a text rule and
        # stays with the prompt's own rules.
        for prose in (
            f'The release {self.RELEASE} landed at 20:13 UTC with the copy fix.',
            f'A fix landed ({self.PULL}) and more besides.',
            f'A fix landed for the queue {self.PULL} in the window.',
            f'{self.PULL} and the queue fix landed there.',
        ):
            with self.subTest(prose=prose):
                self.only(prose, None)


class IndexTest(Sandbox):
    def setUp(self) -> None:
        super().setUp()
        self.publish(D1, D2)

    @staticmethod
    def entry_line(text: str, which: int = 0) -> int:
        """The line the `which`-th entry starts on, counted from after the START marker."""
        at = text.index(checker.START)
        for _ in range(which + 1):
            at = text.index('<li class="edition">', at) + 1
        return text[: at - 1].count("\n") + 1

    def test_the_index_links_the_feed(self):
        self.index(link="")
        problems = self.problems()
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("index.html: index.html does not link the feed: its head needs <link rel=\"alternate\"", problems[0])
        self.assertNotIn(str(self.root), problems[0], "the report names the file, not its path on this machine")

    def test_the_markers_are_there_once(self):
        text = self.index(entries="").replace(checker.START + "\n", "")
        (self.root / build_feed.INDEX_FILE).write_text(text, encoding="utf-8")
        self.assertEqual(self.problems(), [
            "index.html: the index must hold the marker <!-- DAILY_PAPER_EDITIONS_START --> exactly once; it holds it 0 times",
            "index.html: the index does not list 2026-12-20.html",
            "index.html: the index does not list 2026-12-19.html",
        ])
        text = self.index().replace(checker.END, checker.START)
        (self.root / build_feed.INDEX_FILE).write_text(text, encoding="utf-8")
        self.assertEqual(self.problems(), [
            "index.html: the index must hold the marker <!-- DAILY_PAPER_EDITIONS_START --> exactly once; it holds it 2 times",
            "index.html: the index must hold the marker <!-- DAILY_PAPER_EDITIONS_END --> exactly once; it holds it 0 times",
            "index.html: the index does not list 2026-12-20.html",
            "index.html: the index does not list 2026-12-19.html",
        ])

    def test_an_entry_outside_the_markers_is_found_at_its_line(self):
        text = self.index(entries="").replace(checker.END, checker.END + "\n" + entry(D1).rstrip("\n"))
        (self.root / build_feed.INDEX_FILE).write_text(text, encoding="utf-8")
        self.assertEqual(self.problems(), [
            f"index.html: line {line_in(text, '<li class=\"edition\">', text.index(checker.END))}: this edition entry is outside "
            "the insertion markers; a new edition goes directly below the START marker",
            "index.html: the index does not list 2026-12-20.html",
            "index.html: the index does not list 2026-12-19.html",
        ])

    def test_every_edition_is_listed_once_newest_first(self):
        self.index(entries=entry(D1))
        self.assertEqual(self.problems(), ["index.html: the index does not list 2026-12-20.html"])
        text = self.index(entries=entry(D2) + entry(D2))
        self.assertEqual(self.problems(), [f"index.html: line {self.entry_line(text, 1)}: 2026-12-20.html is listed twice",
                                           "index.html: the index does not list 2026-12-19.html"])
        text = self.index(entries=entry(D1) + entry(D2))
        self.assertEqual(self.problems(), [f"index.html: line {self.entry_line(text, 1)}: 2026-12-20 is listed above 2026-12-19: editions are newest first"])

    def test_an_entry_for_an_edition_that_is_not_there_is_a_problem(self):
        text = self.index(entries=entry(D3) + entry(D2) + entry(D1))
        line = self.entry_line(text, 0)
        self.assertEqual(self.problems(), [
            f"index.html: line {line}: 2026-12-21.html is listed, but there is no such edition",
            f'index.html: line {line + 2}: <a href="2026-12-21.html"> does not resolve: "2026-12-21.html" is not a file in the repository',
        ])

    def test_an_entry_carries_the_editions_date_headline_and_dek(self):
        for wrong, message, offset in (
            (entry(D1, "Another headline", DEK),
             'the entry\'s headline is "Another headline"; the lead of 2026-12-19.html reads "A Headline for the Lead"', 2),
            (entry(D1, HEADLINE, "Another dek."), "the entry's dek differs from the dek of 2026-12-19.html", 3),
            (entry(D1).replace("Saturday, December 19, 2026", "December 19, 2026"),
             'the entry\'s date is "December 19, 2026"; it should be "Saturday, December 19, 2026"', 1),
            (entry(D1).replace(f"<h3><a href=\"{D1.isoformat()}.html\">{HEADLINE}</a></h3>", f"<a href=\"{D1.isoformat()}.html\">{HEADLINE}</a>"),
             "the entry for 2026-12-19 has no <h3> holding the headline's link", 0),
            (entry(D1).replace(f'        <p class="dek">{DEK}</p>\n', ""), 'the entry for 2026-12-19 has no <p class="dek">', 0),
            (entry(D1).replace(f'        <p class="edition-date">{checker.full_date(D1)}</p>\n', ""),
             'the entry for 2026-12-19 has no <p class="edition-date">', 0),
        ):
            with self.subTest(message=message):
                text = self.index(entries=entry(D2) + wrong)
                self.assertEqual(self.problems(), [f"index.html: line {self.entry_line(text, 1) + offset}: {message}"])

    def test_the_coming_soon_item_goes_with_the_first_edition(self):
        text = self.index(empty_state='  <li class="editions-empty">First edition coming soon.</li>\n')
        line = line_in(text, "editions-empty")
        self.assertEqual(self.problems(), [
            f"index.html: line {line}: the \"coming soon\" item is still here; the first edition removes it",
            f'index.html: line {line}: the page still holds "coming soon": text that was meant to be replaced'])

    def test_an_entrys_link_may_carry_a_dot_slash_and_a_fragment(self):
        self.index(entries=entry(D2) + entry(D1).replace(f'href="{D1.isoformat()}.html"', f'href="./{D1.isoformat()}.html#top"'))
        self.assertEqual(self.problems(), [])

    def test_an_entry_that_names_an_impossible_date_is_reported_not_crashed(self):
        text = self.index(entries=entry(D2) + entry(D1).replace(f'href="{D1.isoformat()}.html"', 'href="2026-02-30.html"'))
        line = self.entry_line(text, 1) + 2
        self.assertEqual(self.problems()[:2], [
            f"index.html: line {line}: the entry links 2026-02-30.html, which is not a calendar date",
            "index.html: the index does not list 2026-12-19.html"])
        self.assertIn(f'index.html: line {line}: <a href="2026-02-30.html"> does not resolve: "2026-02-30.html" is not a file in the repository',
                      self.problems())

    def test_placeholder_text_in_the_index_is_found_whatever_its_class(self):
        text = self.index(empty_state='  <li class="stale">First edition coming soon.</li>\n')
        self.assertEqual(self.problems(), [
            f'index.html: line {line_in(text, "First edition coming soon")}: the page still holds "coming soon": text that was meant to be replaced'])

    def test_the_indexs_own_links_resolve(self):
        text = self.index().replace('<a href="https://github.com/wink-/daily-paper">The repository</a>', '<a href="about.html">The repository</a>')
        (self.root / build_feed.INDEX_FILE).write_text(text, encoding="utf-8")
        self.assertEqual(self.problems(), [
            f'index.html: line {line_in(text, "<a href=\"about.html\">")}: <a href="about.html"> does not resolve: "about.html" is not a file in the repository'])


class FeedTest(Sandbox):
    def setUp(self) -> None:
        super().setUp()
        self.publish(D1, D2)

    def rewrite_feed(self, old: str, new: str) -> None:
        path = self.root / build_feed.FEED_FILE
        path.write_text(changed(path.read_text(encoding="utf-8"), old, new), encoding="utf-8")

    def test_the_feed_is_well_formed_atom(self):
        self.rewrite_feed("<feed xmlns=", "<feedl xmlns=")
        problems = self.problems()
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("feed.xml: the feed is not well-formed XML", problems[0])
        (self.root / build_feed.FEED_FILE).write_text('<feed xmlns="urn:x"><title>x</title></feed>', encoding="utf-8")
        self.assertEqual(self.problems(), ["feed.xml: the root element is <{urn:x}feed>; an Atom feed's is <feed> in the Atom namespace"])

    def test_the_feed_names_itself_and_where_it_is(self):
        (self.root / build_feed.FEED_FILE).write_text('<feed xmlns="http://www.w3.org/2005/Atom"><title>x</title></feed>', encoding="utf-8")
        self.assertEqual(self.problems(), [
            'feed.xml: the feed\'s <title> is "x"; it should be "The Daily Paper"',
            f'feed.xml: the feed has no <id>; it should be "{build_feed.SITE_URL}"',
            "feed.xml: the feed has no entry for 2026-12-20.html",
            "feed.xml: the feed has no entry for 2026-12-19.html",
        ])

    def test_each_entry_is_titled_and_summarised_as_its_lead(self):
        link = f'<link rel="alternate" type="text/html" href="{build_feed.edition_url(D2)}"/>'
        self.rewrite_feed(f"<title>{HEADLINE}</title>\n    {link}", f"<title>Another headline</title>\n    {link}")
        self.assertEqual(self.problems(), ['feed.xml: the entry for 2026-12-20 is titled "Another headline"; the lead reads "A Headline for the Lead"'])
        self.feed()
        self.rewrite_feed(f"<updated>{build_feed.stamp(D2)}</updated>\n    <summary>{DEK}</summary>",
                          f"<updated>{build_feed.stamp(D2)}</updated>\n    <summary>Another dek.</summary>")
        self.assertEqual(self.problems(), ["feed.xml: the summary of the entry for 2026-12-20 differs from the dek of its lead"])

    def test_an_entry_that_links_no_edition_and_a_missing_entry(self):
        self.rewrite_feed(f'<link rel="alternate" type="text/html" href="{build_feed.edition_url(D1)}"/>',
                          '<link rel="alternate" type="text/html" href="https://wink-.github.io/daily-paper/2026-12-18.html"/>')
        self.assertEqual(self.problems(), [
            f'feed.xml: the entry "{HEADLINE}" links to https://wink-.github.io/daily-paper/2026-12-18.html, which is no edition of this repository',
            "feed.xml: the feed has no entry for 2026-12-19.html",
        ])

    def test_an_edition_with_two_entries_and_entries_out_of_order(self):
        path = self.root / build_feed.FEED_FILE
        text = path.read_text(encoding="utf-8")
        newest = text[text.index("  <entry>"): text.index("  </entry>") + len("  </entry>\n")]
        path.write_text(text.replace("</feed>", newest + "</feed>"), encoding="utf-8")
        self.assertEqual(self.problems(), ["feed.xml: 2026-12-20 has 2 entries", "feed.xml: the entries are not newest first"])


class CommandLineTest(Sandbox):
    def test_check_is_the_only_mode(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as stopped:
            checker.main(["--root", str(self.root)])
        self.assertEqual(stopped.exception.code, 2)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(checker.main(["--check", "--root", str(self.root / "nowhere")]), 2)

    def test_before_a_push_the_full_check_names_the_feed_and_skip_feed_passes(self):
        self.publish(D1)
        self.before_a_push(D2)
        code, out, err = self.run_check()
        self.assertEqual((code, out), (1, ""))
        self.assertEqual(err, "feed.xml\n  feed\n    the feed has no entry for 2026-12-20.html\n"
                              f"1 problem(s) in 1 file(s) under {self.root}\n")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check", "--skip-feed", "--root", str(self.root)])
        self.assertEqual((code, err.getvalue()), (0, ""))
        self.assertEqual(out.getvalue(), "OK: 2 editions (2026-12-19 to 2026-12-20); the index lists each newest first "
                              "with its headline and dek; feed.xml was not checked\n")

    def test_skip_feed_still_reports_the_editions_and_the_index(self):
        self.publish(D1)
        self.before_a_push(D2)
        self.rewrite(D2, '<a href="index.html">Every edition</a>', "<span>Every edition</span>")
        footer = self.line_of(D2, "<footer>")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check", "--skip-feed", "--root", str(self.root)])
        self.assertEqual(code, 1)
        self.assertIn(f"line {footer}: the footer does not link index.html", err.getvalue())
        self.assertNotIn("feed.xml", err.getvalue())

    def test_skip_feed_does_not_read_the_feed(self):
        # A feed file that is not XML at all: nothing to the check before a push, everything to the full one.
        self.publish(D1)
        (self.root / build_feed.FEED_FILE).write_text("<html>", encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check", "--skip-feed", "--root", str(self.root)])
        self.assertEqual((code, err.getvalue()), (0, ""))
        self.assertIn("feed.xml was not checked", out.getvalue())
        self.assertIn("the feed is not well-formed XML", "\n".join(self.problems()))

    def test_problems_are_grouped_by_file_with_a_count_and_the_command_exits_one(self):
        self.publish(D1)
        empty = self.rewrite(D1, "<h2>Top Stories</h2>\n    " + STORY, "<h2>Top Stories</h2>")
        self.rewrite(D1, '<a href="index.html">Every edition</a>', "<span>Every edition</span>")
        footer = self.line_of(D1, "<footer>")
        (self.root / build_feed.FEED_FILE).unlink()
        code, out, err = self.run_check()
        self.assertEqual((code, out), (1, ""))
        self.assertEqual(err, "\n".join([
            "2026-12-19.html",
            "  sections",
            f'    line {empty}: "Top Stories" is empty: a section with nothing to say says so in a line',
            "  footer",
            f"    line {footer}: the footer does not link index.html",
            "index.html",
            "  links",
            f'    line {line_in(index(entry(D1)), "feed.xml")}: <link href="feed.xml"> does not resolve: "feed.xml" is not a file in the repository',
            "feed.xml",
            "  feed",
            "    feed.xml is missing: run `python3 scripts/build_feed.py` and commit the result",
            f"4 problem(s) in 3 file(s) under {self.root}",
        ]) + "\n")


class RepositoryTest(unittest.TestCase):
    """This repository: its edition, its index, its feed, the editor's prompt and the workflow."""

    def test_the_repository_passes(self):
        report = checker.check(REPOSITORY)
        self.assertEqual(len(report), 0, report.render(REPOSITORY))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check"])
        self.assertEqual(code, 0, err.getvalue())
        self.assertIn("OK: ", out.getvalue())

    def test_every_edition_of_the_repository_is_an_edition(self):
        days, warnings = build_feed.edition_days(REPOSITORY)
        self.assertEqual(warnings, [])
        self.assertGreaterEqual(len(days), 1, "the first edition is published; none until then")

    def test_the_checker_and_the_prompt_ask_for_the_same_paper(self):
        # The checker holds a brief to the prompt's shape. If the prompt changes a heading, this fails until
        # the checker follows; if the checker changes one, it fails until the prompt does.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for name in (*checker.ANOMALY, *checker.VERCEL, *checker.LARAVEL, *checker.ROB):
            self.assertIn(name.replace("&", "&amp;"), prompt, name)  # a group's title, as the markup writes it
        for name in (*checker.BRIEF_SECTIONS, *checker.LARAVEL_BRIEF_IDS):
            self.assertIn(name, prompt, name)
        self.assertIn("Nightly Blood", prompt)  # the section every brief from 2026-12-29 on holds
        for name in checker.BOOKMARK_GROUPS:
            self.assertIn(name, prompt, name)
        for must in ("Rob's GitHub — The window in numbers", "Rob's GitHub — Shipped &amp; merged"):
            self.assertIn(must, prompt, must)
        for text in ('<article class="lead">', '<p class="dek">', '<p class="kicker">', "editor-note", '<div class="numbers">',
                     'data-layout="brief"', '<nav class="toc">', '<ul class="kpis">', '<ul class="signals">',
                     '<table class="grid activity">', '<table class="grid ledger">', '<ol class="themes">', '<ol class="try-next">',
                     'class="verdicts"', 'class="verdict-count"', "templates/edition-brief.css", "The Daily Paper — Month D, YYYY",
                     "DAILY_PAPER_EDITIONS_START", "parse_cards.py ARCHIVE.html --ledger"):
            self.assertIn(text, prompt, text)

    def test_the_prompt_runs_the_checker_before_the_commit_with_the_feed_left_out(self):
        # Before a push the feed has no entry for the new edition yet, so the full check cannot pass there.
        # The prompt must run the one command that can, and must not send the editor to the builder's check.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        self.assertIn("python3 scripts/check_edition.py --check --skip-feed", prompt)
        self.assertNotIn("check_edition.py --check`", prompt, "the prompt never asks for the full check before a commit")
        self.assertEqual(prompt.count("build_feed.py --check"), 1, "named once, to say it is not run before a commit")
        self.assertIn("`build_feed.py --check` is not run before a commit", prompt)
        self.assertIn("six checks on the finished edition", prompt)
        section10 = prompt.split("## 11. ", 1)[1].split("## 12. ", 1)[0]
        self.assertEqual(section10.count("\n- **"), 6, "section 11 holds the six checks it announces")

    def test_the_prompt_gathers_laravel_as_it_gathers_anomaly_and_vercel(self):
        # Laravel Watch is the third organization, read the same way: the prompt must carry its watchlist, its
        # window and its checks, and keep the paper public: the app it is watched for is never named.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in ("## 5. Gather the Laravel half: the same window, the same treatment",
                     'gh api "orgs/laravel/repos?sort=created&direction=desc&per_page=100"', "the window of section 3",
                     'gh api "orgs/laravel/repos?sort=created&direction=desc&per_page=30"', "Count once, cache what you counted",
                     "Laravel's own docs before any test is proposed",
                     "the app stays unnamed", "our Laravel app", "never its name, and never name, read or link one of its repositories",
                     "any private repository of the lab's, here or anywhere in the edition",
                     "Anomaly, Vercel, Laravel or Rob",
                     "`laravel` (h2 `Laravel Watch`)", "Anomaly's box, Vercel's box, Laravel's box and Rob's box are counted separately",
                     "the same window as the three organizations", "the window in UTC for Anomaly, Vercel and Laravel",
                     "from any of the five parts", "Anomaly's repositories, commits, pull requests and releases; Vercel's; Laravel's;",
                     "`vercel`, `laravel`, `models`"):
            self.assertIn(must, prompt, must)
        for gone in ("orgs/laravel/repos?type=public&sort=pushed", "about 175 public repositories"):
            self.assertNotIn(gone, prompt, gone)

    def test_the_prompt_gathers_vercel_and_laravel_through_the_watchlist(self):
        # The Vercel and Laravel halves are curated from 2026-12-30: watchlist.json at the repository root names the
        # repositories each organization tracks, and every public organization repository created on or after
        # `track_new_since` joins on its own, so a new repository is never missed. The boxes count the tracked set
        # only, with every column the sum of the table's rows. Anomaly stays organization-wide, with its search
        # reconciliation and its outside-table names, and Rob's GitHub is untouched.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in ("watchlist.json", "`track_new_since`",
                     "every public organization repository created on or after the file's `track_new_since`",
                     "tracked automatically, with no edit to the file",
                     'gh api "orgs/vercel/repos?sort=created&direction=desc&per_page=100"',
                     'gh api "orgs/laravel/repos?sort=created&direction=desc&per_page=100"',
                     "paginating until a page's oldest `created_at` falls before `track_new_since`",
                     "rows only for active tracked repositories, busiest first",
                     "name it as new even when it has no row",
                     "<strong>N</strong> curated repositories in the watchlist · <strong>M</strong> new since YYYY-MM-DD · "
                     "<strong>K</strong> pushed in the window",
                     "The numbers box counts the tracked set only",
                     "is the sum of the activity table's rows",
                     "no organization-wide search totals and no outside-table accounting",
                     "Vercel and Laravel boxes equal their table sums in every column",
                     "Anomaly's box stays organization-wide",
                     'gh api "orgs/anomalyco/repos?sort=pushed&direction=desc&per_page=100" --paginate',
                     "set against the search API's totals for the window",
                     "What the search counts beyond the table lies in repositories without a row"):
            self.assertIn(must, prompt, must)
        for gone in ("orgs/vercel/repos?type=public&sort=pushed", "orgs/laravel/repos?type=public&sort=pushed",
                     "about 175 public repositories"):
            self.assertNotIn(gone, prompt, gone)

    def test_the_watchlist_file_holds_the_curated_repositories(self):
        # The file the prompt sends the editor to read: valid JSON, its schema, its date, and the two organizations'
        # repositories, unique, sorted and lower case.
        data = json.loads((REPOSITORY / "watchlist.json").read_text(encoding="utf-8"))
        self.assertEqual(data["schema_version"], 1)
        self.assertEqual(dt.date.fromisoformat(data["track_new_since"]), dt.date(2026, 12, 29))
        self.assertEqual(set(data["organizations"]), {"vercel", "laravel"})
        for org, names in data["organizations"].items():
            self.assertEqual(names, sorted(set(names)), org)
            for name in names:
                self.assertEqual(name, name.lower(), (org, name))
        self.assertEqual(data["organizations"]["vercel"],
                         ["ai", "board", "chat", "eve", "flags", "next.js", "sandbox", "sdk", "turborepo",
                          "vercel-plugin", "vercel-rs", "workflow"])
        self.assertEqual(data["organizations"]["laravel"],
                         ["ai", "baton", "boost", "cashier-stripe", "cloud-cli", "docs", "framework", "go-framework",
                          "horizon", "mcp", "nightwatch", "octane", "passport", "pulse", "reverb", "rust-framework",
                          "sanctum", "telescope"])

    def test_the_prompt_pairs_each_number_with_its_item_and_each_figure_with_its_source(self):
        # Seven defects of the 2026-12-27 edition: two release cells left at zero; nine open pull requests written as
        # merged or fixed, most of them inside grouped claims; two numbers written against the wrong item; a quoted
        # commit title linked to another commit; and a package description's size standing as a confirmed fact.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in ("by `published_at` inside the window, prereleases among them as the API lists them",
                     "each numeric column of each table is added up once more against its box",
                     "each ribbon figure against the figure it copies",
                     "for every item called merged, fixed or landed as much as for every item called open",
                     "is read by its own number, and an open one among merged ones is called open or left out",
                     "fixed, landed and shipped are claims of state, not titles",
                     "An item called fixed or landed is asked for the same",
                     "An issue's number goes with its title and state the same way",
                     "searched by the description's own words and its number confirmed",
                     "A quoted phrase is linked to the page that holds it",
                     "read in the README at the commit linked",
                     "a README and a release's notes are their author's claims",
                     "or measured from the published artifact on the day and said so"):
            self.assertIn(must, prompt, must)

    def test_the_prompt_writes_release_links_as_web_addresses_and_matches_nouns_to_them(self):
        # Three defects of the 2026-12-28 edition: release links written with the API path, an issue listed among open
        # pull requests, and "zero" written for activity elsewhere after one search had not answered.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in ("the link written in the page is the web address, `https://github.com/OWNER/REPO/releases/tag/TAG`",
                     "with `tag` singular and never the API path", "a `/` inside a tag written `%2F`",
                     "The noun matches the address", "is never counted or listed under the other noun",
                     "Both searches carry the window's two full timestamps",
                     "zero elsewhere is written only when both searches answered",
                     "every hit outside the account's own repositories is named with its repository, number and state"):
            self.assertIn(must, prompt, must)

    def test_the_prompt_s_sections_are_numbered_and_cross_referenced(self):
        # Fourteen sections. Every reference to one by number names the section it means; none is left over from
        # the thirteen the prompt had before Nightly Blood joined.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        sections = {int(line[3:].split(".", 1)[0]): line.split(". ", 1)[1] for line in prompt.splitlines() if line.startswith("## ")}
        self.assertEqual(sorted(sections), list(range(1, 15)))
        self.assertTrue(sections[3].startswith("Gather the Anomaly half"))
        self.assertTrue(sections[7].startswith("Gather the bookmarks half"))
        self.assertTrue(sections[8].startswith("Gather the Nightly Blood card"))
        self.assertTrue(sections[11].startswith("Check what you wrote"))
        for stale in ("two organizations", "four parts", "section 6 gives", "section 9 asks for",
                      "the link check in section 10 asks for"):
            self.assertNotIn(stale, prompt, stale)
        self.assertIn("the link check in section 11 asks for", prompt)
        self.assertIn("in the order section 7 gives", prompt)
        for number in re.findall(r"section (\d+)", prompt):
            self.assertLessEqual(int(number), 14, "a reference to a section the prompt does not have")

    def test_the_prompt_gathers_the_nightly_blood_card(self):
        # Nightly Blood joins the brief from 2026-12-29: the card is gathered from the experiment's own docs only,
        # the card's parts and the quiet fallback are both written down, and the paper stays public. The use case
        # and the pitch are our inference; what it is holds the experiment's facts, and the pitch is honest.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in ("## 8. Gather the Nightly Blood card", "../blood-nightly/experiments/",
                     "README.md", "PROJECT.md", "never run the experiment",
                     "no experiment directory exists for that date", "Never reuse an older experiment",
                     "No nightly Blood experiment landed last night.",
                     "the `<h4>` names the project with a short tagline", '<p class="seed">', '<p class="use-case">', '<p class="pitch">',
                     "<strong>Why it's wild</strong>", "Nightly free-agent experiment · YYYY-MM-DD · Blood",
                     "https://github.com/anomalyco/blood", "https://blood-lang.org/",
                     "our inference", "facts", "honest", "limits",
                     "after Rob's GitHub", "before From the Bookmarks", "`Blood`",
                     "no filesystem paths", "no host names", "session identifiers", "no private repository",
                     "no private commit hashes", "`nightly` (h2 `Nightly Blood`,"):
            self.assertIn(must, prompt, must)

    def test_the_prompt_asks_a_pull_requests_merge_a_first_s_history_and_a_read_back(self):
        # Three corrections of the 2026-12-21 edition: a pull request called merged that was only closed, a library
        # presented as new that had been there for a week, and a tool's version copied wrong from the page it linked.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in ("--jq .merged_at` before calling a pull request merged", "closed, not merged",
                     "is written only after looking at what came before", "the link's own text with it",
                     "every Watch row says its shortest \"re-check when\""):
            self.assertIn(must, prompt, must)

    def test_the_prompt_reads_yesterday_again_and_times_a_merge_against_the_window(self):
        # Three corrections of the 2026-12-22 edition: a number carried over from the day before, after its source
        # had changed; a merge written up as this window's although it belonged to the one before; and a repository's
        # pull-request listing that answers 404 read as a failed call instead of as zero.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in ("Nothing is carried over from an earlier edition", "read again from its source today",
                     "Yesterday, this window and landed are timing claims", "compared with the window's two ends",
                     "belongs to the window before", "answers 404 says pull requests are disabled there"):
            self.assertIn(must, prompt, must)

    def test_the_prompt_names_the_source_a_test_comes_from(self):
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "a test names the source it comes from",
            "not only the card number",
            "each names in its title or hypothesis the source it came from",
        ):
            self.assertIn(must, prompt, must)

    def test_the_prompt_reads_a_state_from_the_api_orders_two_items_in_time_and_quotes_the_linked_page(self):
        # Five corrections of the 2026-12-23 edition: an issue called open that a listing had shown, closed hours
        # before; two items put in the same morning that were hours apart; a commit's titles read as the README's
        # words; a span rounded down; and an earlier commit's version quoted after a later one had replaced it.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "one taken from a listing or a search result as much as one read in full",
            "`state` is read with `closed_at` and `state_reason`",
            "an issue closed before the edition is written is closed",
            "puts two items in order or a span between them",
            "a span is rounded up, never down",
            "Quotation marks hold words read back from the page the link opens",
            "linked as a commit or told as its message",
            "The newest state is the current one",
            "the later holds",
        ):
            self.assertIn(must, prompt, must)

    def test_the_prompt_lists_repositories_pushed_since_the_window_began_reconciles_a_box_re_asks_states_and_checks_a_test_s_premise(self):
        # Four lessons of the 2026-12-24 edition: two repositories active inside the window had no row because
        # their next push came after the window closed; the boxes were never set against the organization's totals;
        # a pull request called open had merged three hours before the commit; and a test asked a corpus 69 times
        # too small to decide the claim it named.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "keep those with `pushed_at` at or after the window's start",
            "counted with both ends",
            "commits?since=START&until=END",
            "`pushed_at` at or after the window's start, and let what happened inside the window decide the row",
            "set against the search API's totals for the window",
            "set the largest repositories aside with `-repo:ORG/REPO`",
            "named in the Editor's Note",
            "Right before the commit, the state of every issue and pull request the edition calls open, closed or merged is asked for again",
            "a run of hours goes stale",
            "A test's premise is checked like any claim",
            "written as a calibration and says so",
        ):
            self.assertIn(must, prompt, must)
        self.assertEqual(prompt.count("`pushed_at` at or after the window's start"), 4, "each of the three organizations keeps repositories pushed since the window began, and section 11 holds the rule for the tracked repositories")
        self.assertNotIn("`pushed_at` inside the window", prompt, "a repository pushed again after the window closed was active inside it")

    def test_the_editor_prompt_names_no_path_of_the_machine_and_still_says_where_to_work_and_how_to_clean_up(self):
        # The prompt is published with the repository. It carried the home directory of one machine's checkout and
        # the name of its temporary directory; it now says the same things without them.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"(?<![\w>])/(?:home|tmp|root|Users|var|opt|mnt|srv|etc)/", prompt), "a path of the machine the editor runs on")
        for gone in ("workspaces/", "~/"):
            self.assertNotIn(gone, prompt, gone)
        for must in ("Work in this checkout of the public repository wink-/daily-paper, the directory this run starts in",
                     "If the checkout is missing, clone https://github.com/wink-/daily-paper.git",
                     'git config user.name "Oracle Newsroom"',
                     "remove the temporary files this run wrote",
                     "remove nothing there that this run did not create"):
            self.assertIn(must, prompt, must)

    def test_the_editor_prompt_asks_states_without_links_failing_starts_re_checks_list_counts_and_real_timestamps(self):
        # Five corrections of the 2026-12-25 edition: a state written in a sentence without a link was stale; a test
        # passed without any work; six of nine Watch rows gave no "re-check when"; a list of nine was called ten; a
        # clock time was inferred. And the boxes' two bases are written down, so that nobody repairs them.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            'in its angle, the shortest "re-check when", naming an event a reader can see happen',
            "A test's pass condition must fail on its starting state",
            "seed known defects when it reports nothing",
            "on those two lines the table need not add up to the box",
            "A count that precedes a list is counted on the list",
            "A state written in a sentence that carries no link is asked for all the same",
            "A clock time comes from the API's own timestamps",
        ):
            self.assertIn(must, prompt, must)

    def test_the_editor_prompt_pairs_a_pull_request_number_with_its_title_and_names_the_machine_as_it_is(self):
        # Two corrections of the 2026-12-26 edition: three pull requests were paired with each other's purposes, and
        # both tests said the lab worker runs Linux x86_64 where it runs arm64.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "A pull request's number goes with the title and the state the API gives that number",
            "a purpose or a state is never carried from one number to another",
            "Where a test runs is named as the machine is",
            "the lab's worker is Linux arm64",
            "support for that architecture is read from its release assets",
        ):
            self.assertIn(must, prompt, must)

    def test_the_prompt_enumerates_releases_before_totals_and_none_or_all_sentences(self):
        # Two corrections of the 2026-12-29 edition: the Vercel Watch table showed 0 releases for three repositories
        # although four releases were published inside the window, and a total with a "no standalone product release
        # shipped" sentence was written from one repository's listing.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "Releases are enumerated before they are written about",
            "list `repos/ORG/REPO/releases` and keep those with `published_at` inside the window",
            "the table's release cell is that repository's in-window count",
            "the box's releases are the sum of the release cells",
            'a "no releases outside X" or "all releases from X" sentence, are written only after every active repository\'s releases are enumerated',
            "never from one repository's listing",
            "A release total or a none or all sentence about releases is written only after every active repository's releases are enumerated that way",
            "a zero or a none is never inferred from one repository's listing",
        ):
            self.assertIn(must, prompt, must)

    def test_the_prompt_writes_one_count_from_one_source_and_titles_in_digits(self):
        # Two corrections of the 2026-12-29 edition: a card title said 16 merges and the Editor's Note "sixteen
        # pulls" where the table cell and the API said 15, and a card said thirteen merged pulls from a changelog
        # total where the window's merged count was 4.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "One count comes from one source",
            "equals the table cell it belongs to, and the table cell is the count the API response gives",
            "A count in a card's title is written in digits",
            "a number word stands in a title only when it equals the table cell",
            "The merged-pull count that goes with a named release is the API's in-window count for that repository",
            "never the changelog's total",
        ):
            self.assertIn(must, prompt, must)

    def test_the_prompt_counts_named_items_asks_for_reviews_quotes_messages_and_times_spans(self):
        # Five smaller corrections of the 2026-12-29 edition: "Four pull requests opened" naming three; a pull
        # request called reviewed with zero reviews; a commit-message quote attributed to twelve commits when six
        # carried it; "seven releases in half a day" for a 14.7-hour span; and a backport named to two branches
        # where only one exists.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "A count whose sentence names its items equals the number of names written",
            "A pull request is called reviewed only when reviews exist on it in the API",
            "with none, it is opened or proposed",
            "a span is written in hours or minutes computed from the two timestamps",
            "never as a rounded-down phrase like half a day",
            "A phrase quoted from commit messages and given a count is counted on those messages",
            "the count is the commits in the window that carry the words, each message read",
            "a never or a backport is written only after looking at what came before",
        ):
            self.assertIn(must, prompt, must)

    def test_the_prompt_writes_durations_without_rounding_down(self):
        # Two corrections of the 2026-12-30 edition: a span of 18 m 46 s was written as "eighteen minutes" and
        # 3 h 02 m as "three hours", both rounded down.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "A duration under an hour is written in minutes and never rounded down",
            "18 m 46 s is written about nineteen minutes, never eighteen minutes",
            "A longer duration is written exact or rounded up",
            "3 h 02 m is just over three hours, or 3 hours 2 minutes, never three hours",
        ):
            self.assertIn(must, prompt, must)

    def test_the_prompt_makes_a_count_over_a_list_equal_the_names_printed(self):
        # A correction of the 2026-12-30 edition: "nine sharp edges" went on to name three.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "name all nine with their links, or write three of the nine sharp edges",
            "never a bare nine over three names",
            "A count that runs ahead of its list equals the names printed",
            "when only some of them are named, the sentence is written of the whole",
            "or all nine are named with their links",
        ):
            self.assertIn(must, prompt, must)

    def test_the_prompt_counts_release_trains_as_the_card_describes_them(self):
        # A correction of the 2026-12-30 edition: the lead said "one release train of 46" where the card described
        # two trains.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "What the lead and the prose say about release trains is what the card itself describes, at the card's own count",
            "two trains are two trains even when their total is one number",
            "read back from the card that describes them and counted as that card counts trains",
        ):
            self.assertIn(must, prompt, must)

    def test_the_prompt_verifies_a_state_verb_against_merged_at_and_counts_whole_lists_and_named_suites(self):
        # Four rules from the 2026-12-31 audit: open pull requests called arrived and added; a pull request merged
        # hours after a canary was said to have shipped in it; "seventeen merges:" written over seven names; and
        # a test-count parenthetical that named only some of the suites it covered.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "is read again first, `merged` true with `merged_at` inside the window, before the verb is written",
            "an open pull request is proposed or opened, whatever its card says",
            "What a release or a canary holds is read from that release's own notes",
            "and from nothing that merged after the cut",
            "a pull request merged after the canary is merged to main, not yet in a canary",
            "That is the rule for every list the edition makes, in every section and in the Editor's Note alike",
            "seven of the seventeen merges, never seventeen merges over seven names",
            "A parenthetical after a count of tests or cases names every suite the count covers",
            "and the count is read back from each of them",
            "It also refuses a state verb",
            "set directly beside a pull-request link",
        ):
            self.assertIn(must, prompt, must)
        # Section 9 keeps the writing rules beside the counts they belong to; section 11 checks them.
        section9 = prompt.split("## 9. ", 1)[1].split("## 10. ", 1)[0]
        self.assertIn("in every section and in the Editor's Note", section9)
        self.assertIn("names every suite the count covers", section9)

    def test_the_prompt_allows_a_tracked_repositorys_zero_activity_disclosure(self):
        # A correction of the 2026-12-30 edition: "not named in the Editor's Note" read as forbidding an honest
        # zero-activity disclosure of a tracked repository that has no row; the ban is on repositories outside
        # the tracked set, and it is the same for both organizations.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "a repository outside the tracked set is not named in the Editor's Note for either organization",
            "A tracked repository with no row may be named in the Editor's Note for one thing only",
            "an honest zero that is allowed for Vercel and for Laravel alike",
        ):
            self.assertIn(must, prompt, must)
        self.assertEqual(prompt.count("a tracked repository with no row may be named there to disclose that it had no activity in the window"),
                         2, "the gathering rules say it of Vercel and of Laravel, in the same words")

    def test_the_prompt_names_a_versions_reference_and_anchors_each_quotation_to_its_revision(self):
        # The audit of 2027-01-01: a lead counted five versions behind the train without naming the version the
        # count was measured against, and a card quoted words the README does not hold at the commit linked and
        # said the README grew self-host docs it does not hold there.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "names the version it is measured against",
            "computed from the release list",
            "right after the comparative",
            'as in "five versions behind 0.0.29"',
            "read again after the last edit",
            "a README's words are in that README at the commit linked",
            "words from a pull request's description are attributed to the pull request",
            "never says a document grew, added or now holds",
            "no text rule can hold a quotation to the bytes at a revision",
            "it also refuses a count of versions",
        ):
            self.assertIn(must, prompt, must)
        section9 = prompt.split("## 9. ", 1)[1].split("## 10. ", 1)[0]
        self.assertIn("names the version it is measured against", section9)
        section11 = prompt.split("## 11. ", 1)[1].split("## 12. ", 1)[0]
        self.assertIn("it also refuses a count of versions", section11)
        self.assertEqual(len(re.findall(r"(?m)^- \*\*", section11)), 6, "section 11 holds six checks")

    def test_the_prompt_reads_a_projects_kind_from_itself_and_labels_inference_as_ours(self):
        # The audit of 2027-01-02: a card called Deadbolt "the mail client" where its README opens "A local-first
        # password manager", and the Nightly Blood card's pitch attributed a next step to the docs that the docs list
        # only as a limit.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in (
            "A project's kind comes from the project itself",
            "the first sentence of its README or the repository's description",
            "read back at writing time",
            "never a guess from its name or from what it resembles",
            "inference is marked as ours",
            "distinct from what the experiment's docs or the sources propose",
            "never attributed to the docs",
            "no text rule can verify a project's kind without the API",
            "From 2027-01-03 on it also refuses wording in the Nightly Blood card's",
            "unless the same paragraph marks the inference as ours",
        ):
            self.assertIn(must, prompt, must)
        section8 = prompt.split("## 8. ", 1)[1].split("## 9. ", 1)[0]
        self.assertIn("inference is marked as ours", section8)
        self.assertIn("distinct from what the experiment's docs propose", section8)
        section9 = prompt.split("## 9. ", 1)[1].split("## 10. ", 1)[0]
        self.assertIn("A project's kind comes from the project itself", section9)
        section11 = prompt.split("## 11. ", 1)[1].split("## 12. ", 1)[0]
        self.assertIn("A project's kind comes from the project itself", section11)
        self.assertIn("no text rule can verify a project's kind without the API", section11)
        self.assertIn("From 2027-01-03 on it also refuses wording in the Nightly Blood card's", section11)
        self.assertEqual(len(re.findall(r"(?m)^- \*\*", section11)), 6, "section 11 holds six checks")

    def test_the_repository_passes_before_a_push_too(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--check", "--skip-feed"])
        self.assertEqual(code, 0, err.getvalue())
        self.assertIn("feed.xml was not checked", out.getvalue())

    def test_the_workflow_runs_the_check(self):
        workflow = read_block_yaml(REPOSITORY / ".github" / "workflows" / "feed.yml")
        steps = workflow["jobs"]["feed"]["steps"]
        by_name = {step["name"]: step for step in steps if "name" in step}
        order = [step["name"] for step in steps if "name" in step]
        name = "Every edition, the index and the feed keep the paper's shape"
        self.assertIn(name, order)
        self.assertIn("check_edition.py --check", by_name[name]["run"])
        self.assertNotIn("if", by_name[name], "it runs on a pull request and on a push")
        self.assertLess(order.index(name), order.index("Test"), "it runs before the tests")
        self.assertLess(order.index("Rebuild the feed"), order.index(name), "and after a push has rebuilt the feed")
        for trigger in ("push", "pull_request"):
            self.assertIn("editor-prompt.md", workflow["on"][trigger]["paths"], "a prompt that renames a section runs the checks")


if __name__ == "__main__":
    unittest.main()
