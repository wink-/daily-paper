#!/usr/bin/env python3
"""Tests for build_feed.py, and for the two files it works with. Offline.

Most tests write a few small editions into a temporary directory, in the shape the editor writes
them, and build the feed from those. A few read this repository itself: its editions (none until the
first one is published), its index, the editor's prompt and the workflow.

Run from the repository:  python3 -m unittest discover -s scripts -p "test_*.py" -v
"""

from __future__ import annotations

import contextlib
import datetime as dt
import io
import os
import shutil
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # for a direct run; discovery adds it anyway
import build_feed  # noqa: E402

ATOM = "{http://www.w3.org/2005/Atom}"
REPOSITORY = Path(__file__).resolve().parent.parent
URL = build_feed.SITE_URL
D1, D2, D3 = dt.date(2026, 12, 19), dt.date(2026, 12, 20), dt.date(2027, 1, 1)
LINK = '<link rel="alternate" type="application/atom+xml" title="The Daily Paper" href="feed.xml">'
NO_EDITION = "1970-01-01T00:00:00Z"  # the fixed time of a feed with no edition yet


def page(lead: str, title: str = "The Daily Paper — December 20, 2026", masthead: str = "",
         lead_tag: str = 'article class="lead"') -> str:
    """An edition in the shape the editor writes: a masthead, the lead story, then the sections.

    `lead_tag` is the element the lead story sits in; the editor writes `<article class="lead">`."""
    opening, closing = f"<{lead_tag}>", f"</{lead_tag.split()[0]}>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  h2 {{ font-size: 20px; }}
  .lead .dek {{ font-style: italic; }}
</style>
</head>
<body>
<article class="paper">

  <header class="masthead">
    <h1>The Daily Paper</h1>
    {masthead}
    <p class="tagline">Anomaly on GitHub and Rob's X bookmarks, in one edition each morning.</p>
  </header>

  <main>
  {opening}
    {lead}
  {closing}

  <section id="top-stories">
    <h2>Top Stories</h2>
    <article class="story"><h3>A story that is not the lead</h3><p>The text of another story.</p></article>
  </section>
  <aside class="editor-note">
    <h2>Editor's Note</h2>
    <p>A note that is not the lead.</p>
  </aside>
  </main>

</article>
</body>
</html>
"""


def lead(headline: str | None = "A headline", dek: str | None = "A dek.", body: str | None = None) -> str:
    """The inside of the lead story. None leaves a part out."""
    out = ""
    if headline is not None:
        out += f'<p class="kicker">Lead Story · Agent Orchestration</p><h2>{headline}</h2>'
    if dek is not None:
        out += f'<p class="dek">{dek}</p>'
    out += '<p class="byline">From the desk of the night editor</p>'
    if body is None:
        body = ('<div class="lead-body"><p>First paragraph of the lead.</p><p>Second paragraph.</p>'
                '<p class="source-links">Sources: a link</p></div>')
    return out + body


def entries(feed: ET.Element) -> dict[str, ET.Element]:
    """The entries of a parsed feed, by title."""
    return {entry.findtext(f"{ATOM}title"): entry for entry in feed.findall(f"{ATOM}entry")}


class Sandbox(unittest.TestCase):
    """A temporary directory of editions, and the ways to build the feed from it."""

    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="daily-paper-feed-test-"))
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        self.output = self.root / build_feed.FEED_FILE

    def edition(self, day: dt.date, html: str) -> Path:
        path = self.root / f"{day.isoformat()}.html"
        path.write_text(html, encoding="utf-8")
        return path

    def index(self, head: str = LINK) -> Path:
        """The archive index, with `head` in its head after the title."""
        path = self.root / build_feed.INDEX_FILE
        path.write_text(
            '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<title>The Daily Paper — Archive</title>\n' + head + '\n<style>a { }</style>\n</head>\n'
            '<body><h1>The Daily Paper</h1></body>\n</html>\n',
            encoding="utf-8",
        )
        return path

    def build(self, *options: str) -> tuple[int, str, str]:
        """Run the command on the directory: the exit code, what it printed, what it warned."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = build_feed.main(["--root", str(self.root), *options])
        return code, out.getvalue(), err.getvalue()

    def feed(self) -> ET.Element:
        editions, _ = build_feed.collect(self.root)
        return ET.fromstring(build_feed.render_feed(editions))


class ParsingTest(Sandbox):
    """What is read from an edition."""

    def test_the_title_is_the_lead_headline_and_the_summary_is_its_dek(self):
        self.edition(D2, page(lead("Status files over scrollback", "A durable status file for parallel orchestrators.")))
        edition = build_feed.collect(self.root)[0][0]
        self.assertEqual(
            (edition.day, edition.title, edition.summary),
            (D2, "Status files over scrollback", "A durable status file for parallel orchestrators."),
        )

    def test_the_standfirst_is_found_under_either_spelling(self):
        self.edition(D2, page(lead("Written dek", "The first spelling.")))
        self.edition(D1, page(lead("Written deck", "The second spelling.")).replace('class="dek"', 'class="deck"'))
        self.assertEqual(
            {edition.title: edition.summary for edition in build_feed.collect(self.root)[0]},
            {"Written dek": "The first spelling.", "Written deck": "The second spelling."},
        )

    def test_the_masthead_the_style_sheet_and_the_rest_of_the_paper_are_not_the_lead(self):
        # A masthead with a heading and a dek of its own, a style sheet that mentions h2 and dek, and
        # sections after the lead, each with a heading of its own.
        self.edition(D2, page(
            lead("The real headline", "The real dek."),
            masthead='<h2>A masthead heading</h2><p class="dek">A masthead dek</p>',
        ))
        feed = self.feed()
        self.assertEqual(feed.findtext(f"{ATOM}entry/{ATOM}title"), "The real headline")
        self.assertEqual(feed.findtext(f"{ATOM}entry/{ATOM}summary"), "The real dek.")

    def test_entities_and_inline_markup_become_plain_text_escaped_for_xml(self):
        self.edition(D2, page(lead(
            'OpenCode &amp; Rune — <em>Ships</em> &#8220;Fast&#8221; <a href="https://example.invalid/x">#1</a>',
            'A &lt;b&gt;bold&lt;/b&gt; claim &amp; a <code>quote</code>  with   gaps\n\tand a line break.',
        )))
        editions, _ = build_feed.collect(self.root)
        self.assertEqual(editions[0].title, "OpenCode & Rune — Ships “Fast” #1")
        self.assertEqual(editions[0].summary, "A <b>bold</b> claim & a quote with gaps and a line break.")
        written = build_feed.render_feed(editions)
        self.assertIn("<title>OpenCode &amp; Rune — Ships “Fast” #1</title>", written)
        self.assertIn("<summary>A &lt;b&gt;bold&lt;/b&gt; claim &amp; a quote with gaps and a line break.</summary>", written)
        self.assertNotIn("<em>", written)
        self.feed()  # and it is well-formed

    def test_a_missing_headline_falls_back_to_the_page_title_and_then_to_the_date(self):
        self.edition(D2, page(lead(headline=None, dek="A dek with no headline above it."), title="The Daily Paper — December 20, 2026"))
        self.edition(D1, page(lead(headline=None), title=""))
        by_day = {edition.day: edition.title for edition in build_feed.collect(self.root)[0]}
        self.assertEqual(by_day[D2], "The Daily Paper — December 20, 2026")
        self.assertEqual(by_day[D1], "The Daily Paper — 2026-12-19")

    def test_a_missing_dek_falls_back_to_the_leads_first_paragraph_and_then_to_no_summary(self):
        self.edition(D2, page(lead("With a paragraph", dek=None)))
        self.edition(D1, page(lead("Without any", dek=None, body="")))
        found = entries(self.feed())
        self.assertEqual(found["With a paragraph"].findtext(f"{ATOM}summary"), "First paragraph of the lead.")
        self.assertIsNone(found["Without any"].find(f"{ATOM}summary"), "the text of the rest of the paper is not a summary")

    def test_a_kicker_a_byline_or_a_source_list_is_never_the_summary(self):
        self.edition(D2, page(lead("Only furniture", dek=None, body='<p class="source-links">Sources: one</p><p class="kicker">Again</p>')))
        self.assertIsNone(entries(self.feed())["Only furniture"].find(f"{ATOM}summary"))

    def test_a_truncated_edition_still_has_its_entry(self):
        cut_at = "A dek that stops"
        whole = page(lead("A headline cut", cut_at + " in the middle of a sentence"))
        cut = whole[: whole.index(cut_at) + 30]
        self.edition(D2, cut)  # stops inside the dek
        self.edition(D1, page(lead("Never reached")).split("<title>")[0])  # stops before anything was read
        feed = self.feed()
        found = entries(feed)
        self.assertEqual(found["A headline cut"].findtext(f"{ATOM}summary"), cut[cut.index(cut_at):])
        self.assertIn("The Daily Paper — 2026-12-19", found, "the date stands in for what could not be read")
        self.assertEqual(len(feed.findall(f"{ATOM}entry")), 2)

    def test_a_page_that_marks_no_lead_story_is_read_up_to_its_first_section(self):
        unmarked = page(lead("The unmarked headline", "Its dek."), lead_tag="div")
        self.edition(D2, unmarked)
        edition = build_feed.collect(self.root)[0][0]
        self.assertEqual((edition.title, edition.summary), ("The unmarked headline", "Its dek."))
        # Without a headline the headings after the lead are still not the lead: the page's title stands in.
        self.edition(D1, page(lead(headline=None, dek="A dek alone."), lead_tag="div", title="The Daily Paper — December 19, 2026"))
        self.assertEqual({e.day: e.title for e in build_feed.collect(self.root)[0]}[D1], "The Daily Paper — December 19, 2026")

    def test_the_lead_story_is_found_however_it_is_marked(self):
        self.edition(D2, page(lead("Inside a section marked as the lead"), lead_tag='section class="lead-story"'))
        edition = build_feed.collect(self.root)[0][0]
        self.assertEqual((edition.title, edition.day), ("Inside a section marked as the lead", D2))

    def test_what_xml_cannot_hold_is_dropped(self):
        self.edition(D2, page(lead("A&#1;B\x07C", "Line one\n\tline two")))
        feed = self.feed()
        self.assertEqual(feed.findtext(f"{ATOM}entry/{ATOM}title"), "ABC")
        self.assertEqual(feed.findtext(f"{ATOM}entry/{ATOM}summary"), "Line one line two")


class NoEditionTest(Sandbox):
    """A paper that has not published its first edition."""

    def test_with_no_edition_the_feed_is_empty_and_valid(self):
        self.index()
        code, out, _ = self.build()
        self.assertEqual((code, "no edition yet" in out, "written" in out), (0, True, True), out)
        feed = ET.parse(self.output).getroot()
        self.assertEqual(feed.tag, f"{ATOM}feed")
        self.assertEqual(feed.findall(f"{ATOM}entry"), [])
        for tag in ("id", "title", "updated"):
            self.assertEqual(len(feed.findall(f"{ATOM}{tag}")), 1, tag)
        self.assertEqual(feed.findtext(f"{ATOM}title"), "The Daily Paper")
        self.assertEqual(feed.findtext(f"{ATOM}id"), URL)
        self.assertEqual(feed.findtext(f"{ATOM}updated"), NO_EDITION)
        links = {(link.get("rel"), link.get("type")): link.get("href") for link in feed.findall(f"{ATOM}link")}
        self.assertEqual(links, {("alternate", "text/html"): URL, ("self", "application/atom+xml"): URL + "feed.xml"})

    def test_an_empty_feed_is_the_same_bytes_every_time_and_passes_the_check(self):
        self.index()
        self.assertEqual(self.build()[0], 0)
        first = self.output.read_bytes()
        os.utime(self.index(), (0, 0))
        code, out, _ = self.build()
        self.assertEqual((code, "unchanged" in out, self.output.read_bytes() == first), (0, True, True), out)
        code, out, err = self.build("--check")
        self.assertEqual((code, "up to date" in out), (0, True), err or out)

    def test_without_an_index_the_empty_feed_is_still_written_and_the_check_fails(self):
        code, _, err = self.build()
        self.assertEqual((code, self.output.is_file(), "warning:" in err), (0, True, True), err)
        code, _, err = self.build("--check")
        self.assertEqual((code, "index.html is missing" in err), (1, True), err)

    def test_the_first_edition_makes_the_committed_feed_stale(self):
        self.index()
        self.assertEqual(self.build()[0], 0)
        self.edition(D2, page(lead()))
        code, _, err = self.build("--check")
        self.assertEqual((code, "is out of date" in err), (1, True), err)
        self.assertEqual(self.build()[0], 0)
        self.assertEqual(len(ET.parse(self.output).getroot().findall(f"{ATOM}entry")), 1)

    def test_a_directory_that_is_not_there_is_an_error(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = build_feed.main(["--root", str(self.root / "nowhere")])
        self.assertEqual((code, "is not a directory" in err.getvalue()), (2, True))


class FeedTest(Sandbox):
    """The document built from the editions."""

    def test_the_newest_edition_comes_first_whatever_the_order_on_disk(self):
        for day in (D1, D3, D2):
            self.edition(day, page(lead(f"Edition {day.isoformat()}")))
        self.assertEqual(
            [entry.findtext(f"{ATOM}title") for entry in self.feed().findall(f"{ATOM}entry")],
            ["Edition 2027-01-01", "Edition 2026-12-20", "Edition 2026-12-19"],
        )

    def test_the_feed_names_itself_and_where_it_is(self):
        self.edition(D2, page(lead()))
        feed = self.feed()
        self.assertEqual(feed.tag, f"{ATOM}feed")
        for tag in ("id", "title", "updated"):
            self.assertEqual(len(feed.findall(f"{ATOM}{tag}")), 1, tag)
        self.assertEqual(feed.findtext(f"{ATOM}title"), "The Daily Paper")
        self.assertEqual(feed.findtext(f"{ATOM}id"), URL)
        subtitle = feed.findtext(f"{ATOM}subtitle") or ""
        for source in ("Anomaly on GitHub", "Rob's GitHub", "Rob's X bookmarks"):
            self.assertIn(source, subtitle, "the subtitle names all three sources")
        self.assertEqual(feed.findtext(f"{ATOM}author/{ATOM}name"), "Oracle Newsroom")
        links = {(link.get("rel"), link.get("type")): link.get("href") for link in feed.findall(f"{ATOM}link")}
        self.assertEqual(links, {
            ("alternate", "text/html"): "https://wink-.github.io/daily-paper/",
            ("self", "application/atom+xml"): "https://wink-.github.io/daily-paper/feed.xml",
        })

    def test_every_entry_links_to_its_edition_and_names_it(self):
        for day in (D1, D2, D3):
            self.edition(day, page(lead(f"Edition {day.isoformat()}")))
        for entry in self.feed().findall(f"{ATOM}entry"):
            url = f"{URL}{entry.findtext(f'{ATOM}published')[:10]}.html"
            link = entry.find(f"{ATOM}link")
            self.assertEqual((link.get("rel"), link.get("href")), ("alternate", url))
            self.assertEqual(entry.findtext(f"{ATOM}id"), url)
            for tag in ("title", "updated"):
                self.assertTrue(entry.findtext(f"{ATOM}{tag}"), tag)

    def test_times_come_from_the_edition_dates(self):
        for day in (D1, D2):
            self.edition(day, page(lead()))
        feed = self.feed()
        self.assertEqual(feed.findtext(f"{ATOM}updated"), "2026-12-20T00:00:00Z")
        for entry in feed.findall(f"{ATOM}entry"):
            stamp = entry.findtext(f"{ATOM}published")
            self.assertTrue(stamp.endswith("T00:00:00Z"), stamp)
            self.assertEqual(entry.findtext(f"{ATOM}updated"), stamp)
            dt.datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
        self.edition(D3, page(lead()))
        self.assertEqual(self.feed().findtext(f"{ATOM}updated"), "2027-01-01T00:00:00Z", "the feed moves with its newest edition")

    def test_the_same_editions_give_the_same_bytes_however_the_files_changed(self):
        self.edition(D2, page(lead("Second", "Its dek.")))
        self.edition(D1, page(lead("First", "The other dek.")))
        self.index()
        _, out, _ = self.build()
        self.assertIn("written", out)
        first = self.output.read_bytes()
        for path in self.root.iterdir():
            os.utime(path, (0, 0))  # another time on every file
        self.edition(D1, page(lead("First", "The other dek.")))  # and the same content written again
        _, out, _ = self.build()
        self.assertEqual(self.output.read_bytes(), first)
        self.assertIn("unchanged", out)

    def test_only_editions_in_the_root_are_read(self):
        self.edition(D2, page(lead("The one edition")))
        (self.root / "index.html").write_text(page(lead("The index"), title="The index"), encoding="utf-8")
        (self.root / "README.md").write_text("# Not an edition\n", encoding="utf-8")
        (self.root / "editor-prompt.md").write_text("# Not an edition\n", encoding="utf-8")
        self.output.write_text("<feed/>", encoding="utf-8")
        (self.root / "scripts").mkdir()
        (self.root / "scripts" / "2026-01-01.html").write_text(page(lead("In a folder")), encoding="utf-8")
        (self.root / "2026-1-1.html").write_text(page(lead("Bad name")), encoding="utf-8")
        (self.root / "2026-02-30.html").write_text(page(lead("No such day")), encoding="utf-8")
        (self.root / "2026-13-45.html").write_text(page(lead("No such month")), encoding="utf-8")
        code, _, err = self.build()
        self.assertEqual(code, 0, err)
        self.assertEqual(list(entries(self.feed())), ["The one edition"])
        warnings = sorted(err.splitlines())
        self.assertEqual([line for line in warnings if "named like an edition" in line], [
            "warning: 2026-02-30.html is named like an edition but is not a calendar date; left out",
            "warning: 2026-13-45.html is named like an edition but is not a calendar date; left out",
        ])
        self.assertEqual(len(warnings), 3, warnings)  # and one about the index, which here does not link the feed

    def test_check_mode_writes_nothing_and_says_when_the_feed_is_stale(self):
        self.edition(D2, page(lead()))
        self.index()
        code, _, err = self.build("--check")
        self.assertEqual((code, "is missing" in err, self.output.exists()), (1, True, False), err)
        self.assertEqual(self.build()[0], 0)
        code, out, _ = self.build("--check")
        self.assertEqual((code, "up to date" in out), (0, True), out)
        before = self.output.read_bytes()
        self.edition(D1, page(lead()))
        code, _, err = self.build("--check")
        self.assertEqual((code, "is out of date" in err, self.output.read_bytes() == before), (1, True, True), err)

    def test_the_feed_can_be_written_somewhere_else(self):
        self.edition(D2, page(lead()))
        other = self.root / "elsewhere.xml"
        self.assertEqual(self.build("--output", str(other))[0], 0)
        self.assertTrue(other.is_file())
        self.assertFalse(self.output.exists())


class AutodiscoveryTest(Sandbox):
    """`--check` also verifies that the archive index links the feed, so that an index written again
    without the link is caught before it is published."""

    def setUp(self) -> None:
        super().setUp()
        self.edition(D2, page(lead()))
        self.assertEqual(self.build()[0], 0)  # the feed is current: only the index is in question
        self.index()

    def check(self) -> tuple[int, str]:
        code, out, err = self.build("--check")
        return code, err or out

    def test_an_index_that_links_the_feed_passes_however_the_link_is_written(self):
        for link in (
            LINK,
            '<link href="feed.xml" type="application/atom+xml" rel="alternate">',  # another attribute order
            '<link rel="alternate home" type="Application/Atom+XML" href="./feed.xml">',  # an extra rel token, a type in upper case, a dot
            '<link REL="ALTERNATE" TYPE="APPLICATION/ATOM+XML" HREF="feed.xml">',  # names and values in upper case
            f'<link rel="alternate" type="application/atom+xml" href="{URL}feed.xml">',  # the absolute address
            "<link rel='alternate' type='application/atom+xml' href='feed.xml'/>",  # single quotes, an XHTML close
            '<link rel="alternate" type="application/atom+xml; charset=utf-8" href="feed.xml">',  # a type with a parameter
        ):
            with self.subTest(link=link):
                self.index(link)
                code, said = self.check()
                self.assertEqual((code, "links the feed" in said), (0, True), said)

    def test_a_missing_index_fails_the_check(self):
        (self.root / build_feed.INDEX_FILE).unlink()
        code, said = self.check()
        self.assertEqual((code, "index.html is missing" in said), (1, True), said)

    def test_an_index_without_the_link_fails_the_check_and_says_what_it_needs(self):
        self.index('<link rel="stylesheet" href="paper.css">')
        code, said = self.check()
        self.assertEqual(code, 1)
        self.assertIn("does not link the feed", said)
        self.assertIn('rel="alternate" type="application/atom+xml"', said)
        self.assertIn('href="feed.xml"', said)

    def test_a_link_that_points_somewhere_else_fails_the_check(self):
        for link in (
            '<link rel="alternate" type="application/rss+xml" href="feed.xml">',  # another kind of feed
            '<link rel="stylesheet" type="application/atom+xml" href="feed.xml">',  # not the alternate
            '<link rel="alternate" type="application/atom+xml" href="feed2.xml">',  # another file
            '<link rel="alternate" type="application/atom+xml" href="Feed.xml">',  # another case: the site has no such file
            '<link rel="alternate" type="application/atom+xml" href="https://wink-.github.io/daily-paper/elsewhere/feed.xml">',  # another directory
            '<link rel="alternate" type="application/atom+xml">',  # no address
            '<link rel="alternate" type="application/atom+xml" href="https://wink-.github.io/Daily-Paper/feed.xml">',  # the site's path is case-sensitive
        ):
            with self.subTest(link=link):
                self.index(link)
                self.assertEqual(self.check()[0], 1)

    def test_a_link_inside_a_comment_does_not_count(self):
        self.index(f"<!-- {LINK} -->")
        self.assertEqual(self.check()[0], 1)

    def test_building_warns_about_the_link_and_still_writes_the_feed(self):
        (self.root / build_feed.INDEX_FILE).unlink()
        code, _, err = self.build()
        self.assertEqual((code, self.output.is_file(), "warning:" in err, "index.html is missing" in err),
                         (0, True, True, True), err)

    def test_the_check_reports_a_stale_feed_and_a_missing_link_together(self):
        (self.root / build_feed.INDEX_FILE).unlink()
        self.edition(D1, page(lead()))
        code, said = self.check()
        self.assertEqual(code, 1)
        self.assertIn("is out of date", said)
        self.assertIn("index.html is missing", said)


class RepositoryTest(unittest.TestCase):
    """This repository: its editions, its index, the editor's prompt and the workflow."""

    def test_the_repository_s_feed_is_what_the_builder_writes(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = build_feed.main(["--check"])
        self.assertEqual(code, 0, err.getvalue() or out.getvalue())
        self.assertTrue((REPOSITORY / build_feed.FEED_FILE).is_file())

    def test_every_edition_of_the_repository_is_an_entry_newest_first(self):
        # None until the first edition is published; then one for each YYYY-MM-DD.html in the root.
        files = sorted(path.name[:-5] for path in REPOSITORY.iterdir() if build_feed.EDITION_NAME.match(path.name))
        editions, warnings = build_feed.collect(REPOSITORY)
        self.assertEqual(warnings, [])
        self.assertEqual([edition.day.isoformat() for edition in editions], sorted(files, reverse=True))
        feed = ET.fromstring(build_feed.render_feed(editions))
        self.assertEqual([entry.findtext(f"{ATOM}title") for entry in feed.findall(f"{ATOM}entry")],
                         [edition.title for edition in editions])
        self.assertTrue(all(edition.title for edition in editions))

    def test_the_repository_index_links_the_feed(self):
        self.assertIsNone(build_feed.autodiscovery_problem(REPOSITORY))

    def test_the_editor_prompt_and_the_index_agree_on_where_a_new_edition_goes(self):
        # The prompt tells the editor to insert each edition after a marker; the index carries that marker, once.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        index = (REPOSITORY / build_feed.INDEX_FILE).read_text(encoding="utf-8")
        for marker in ("DAILY_PAPER_EDITIONS_START", "DAILY_PAPER_EDITIONS_END"):
            self.assertIn(marker, prompt)
            self.assertEqual(index.count(marker), 1, marker)
        self.assertLess(index.index("DAILY_PAPER_EDITIONS_START"), index.index("DAILY_PAPER_EDITIONS_END"))
        for what in ("Add The Daily Paper for", "git pull --ff-only origin main", 'class="edition"'):
            self.assertIn(what, prompt)

    def test_the_editor_prompt_keeps_robs_github_to_public_repositories(self):
        # The paper is public. The prompt's third part must be built on the one public listing, forbid anything
        # else, and carry the check that enforces it; a later edit that drops one of those would be a leak.
        prompt = (REPOSITORY / "editor-prompt.md").read_text(encoding="utf-8")
        for must in ('gh api "users/wink-/repos?type=public&sort=pushed&direction=desc&per_page=100"',
                     "not `gh api user/repos`", "is:public", "--jq .private", "covers public repositories only",
                     "Never name, quote, link or describe a private repository", "do not read, name, quote or link a private repository",
                     "Rob's GitHub — The window in numbers", "Rob's GitHub — Open threads &amp; next"):
            self.assertIn(must, prompt, must)
        sections = [line.split(".")[0][3:] for line in prompt.splitlines() if line.startswith("## ")]
        self.assertEqual(sections, [str(n) for n in range(1, 14)], "thirteen sections, numbered in order")

    def test_the_workflow_keeps_its_contract(self):
        workflow = read_block_yaml(REPOSITORY / ".github" / "workflows" / "feed.yml")
        paths = ["*.html", "scripts/**", "templates/**", "editor-prompt.md", ".github/workflows/feed.yml"]
        self.assertEqual(workflow["on"]["push"]["branches"], ["main"])
        self.assertEqual(workflow["on"]["push"]["paths"], paths)
        self.assertEqual(workflow["on"]["pull_request"]["paths"], paths)
        self.assertNotIn(build_feed.FEED_FILE, paths, "the bot's own commit must not start a run")
        self.assertEqual(workflow["permissions"], {"contents": "write"})
        self.assertEqual(workflow["concurrency"]["cancel-in-progress"], "false")
        steps = workflow["jobs"]["feed"]["steps"]
        by_name = {step["name"]: step for step in steps if "name" in step}
        self.assertEqual([step.get("uses") for step in steps if "uses" in step], ["actions/checkout@v7", "actions/setup-python@v7"])
        order = [step["name"] for step in steps if "name" in step]
        self.assertEqual(order, [
            "A pull request commits the current feed and an index that links it",
            "A pull request commits the current files for agents",
            "Rebuild the feed",
            "Build the files for agents",
            "The rebuilt feed is current and the index links it",
            "Every edition, the index and the feed keep the paper's shape",
            "Test",
            "Commit the feed and the files for agents to main when they changed",
        ])
        for name in order[:2]:
            self.assertIn("pull_request", by_name[name]["if"])
        for name in order[2:5] + order[-1:]:
            self.assertIn("push", by_name[name]["if"])
        self.assertNotIn("if", by_name["Test"])
        self.assertNotIn("if", by_name["Every edition, the index and the feed keep the paper's shape"])
        self.assertIn("check_edition.py --check", by_name["Every edition, the index and the feed keep the paper's shape"]["run"])
        for name in order[:2] + [order[4]]:
            self.assertIn("--check", by_name[name]["run"])
        # After a push the new edition's files for agents are written before the shape check reads the links to them.
        self.assertLess(order.index("Build the files for agents"), order.index("Every edition, the index and the feed keep the paper's shape"))
        self.assertIn("--check", by_name[order[4]]["run"], "a push is checked before anything is committed")
        self.assertIn("unittest", by_name["Test"]["run"])
        commit = by_name[order[-1]]["run"]
        for part in ("git status --porcelain", "git add -A", "github-actions[bot]", "git push origin HEAD:main"):
            self.assertIn(part, commit)
        self.assertNotIn("secrets.", (REPOSITORY / ".github" / "workflows" / "feed.yml").read_text(encoding="utf-8"))


def read_block_yaml(path: Path):
    """A workflow file written in simple block style, as nested dictionaries and lists.

    It reads what this repository's workflow uses: `key:` with an indented block, `key: value` with a
    plain or quoted value or a `[one, two]` list, `- item` as a plain value or the start of a mapping,
    and `key: |` with an indented block of text. It has no anchors, tags or types, so it is not a YAML
    parser: GitHub is the authority on whether the file is valid YAML. For this file it reads the same
    structure a YAML parser does, which is what the contract above rests on."""
    root: dict = {}
    # (indent, container): the container that a line at that indent or deeper belongs to
    stack: list[tuple[int, object]] = [(-1, root)]
    lines = path.read_text(encoding="utf-8").splitlines()

    def value_of(text: str):
        text = text.strip()
        if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
            return text[1:-1]  # quoted all round: the quotes are not part of the value
        return text

    index = 0
    while index < len(lines):
        raw = lines[index]
        index += 1
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        line = raw.strip()
        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if line.startswith("- "):
            line = line[2:]
            key, separator, value = line.partition(":")
            if not separator:
                if not isinstance(parent, list):
                    raise ValueError(f"a plain item under a mapping at indent {indent}: {raw}")
                parent.append(value_of(line))
                continue
            if not isinstance(parent, list):
                raise ValueError(f"a list item under a mapping at indent {indent}: {raw}")
            parent.append({})
            # The item's keys sit two spaces in; they belong to it while they are deeper than its dash.
            stack.append((indent + 1, parent[-1]))
            parent = parent[-1]
        key, separator, value = line.partition(":")
        if not separator:
            raise ValueError(f"not key: value at indent {indent}: {raw}")
        key, value = key.strip(), value.strip()
        if value == "|":
            block = []
            while index < len(lines) and (not lines[index].strip() or len(lines[index]) - len(lines[index].lstrip(" ")) > indent):
                block.append(lines[index])
                index += 1
            # As YAML reads a block: by the indent of its first line that has text, with its last line break kept.
            depths = [len(line) - len(line.lstrip(" ")) for line in block if line.strip()]
            margin = min(depths) if depths else 0
            body = "\n".join(line[margin:] if line.strip() else "" for line in block).rstrip("\n")
            parent[key] = body + "\n" if body else ""
            continue
        if value.startswith("[") and value.endswith("]"):
            parent[key] = [value_of(item) for item in value[1:-1].split(",") if item.strip()]
            continue
        if value == "":
            following = next((item for item in lines[index:] if item.strip() and not item.lstrip().startswith("#")), "")
            if following.strip().startswith("- "):
                child: object = []
                # A list may sit at its key's own indent, so it holds while lines are not shallower.
                stack.append((indent - 1, child))
            else:
                child = {}
                stack.append((indent, child))
            parent[key] = child
        else:
            parent[key] = value_of(value)
    return root


if __name__ == "__main__":
    unittest.main()
