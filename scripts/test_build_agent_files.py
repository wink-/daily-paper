#!/usr/bin/env python3
"""Tests for build_agent_files.py, the paper's files for agents. Offline.

Most tests publish a brief (built as test_brief_edition builds it) or one of the paper's two earlier
editions in a temporary directory, build the files, and read them back. One reads this repository.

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
import unittest
from collections.abc import Iterator
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # for a direct run; discovery adds it anyway
import build_agent_files as agent  # noqa: E402
import build_feed  # noqa: E402
import check_edition as checker  # noqa: E402
import test_brief_edition as briefs  # noqa: E402

REPOSITORY = Path(__file__).resolve().parent.parent
DAY = briefs.DAY
EARLIER = dt.date(2026, 12, 20)
LARAVEL_DAY = briefs.LARAVEL_DAY  # the first brief with Laravel Watch
NIGHTLY_DAY = briefs.NIGHTLY_DAY  # the first brief with the Nightly Blood card
WATCHLIST_DAY = briefs.PROMPT_DAY  # the first brief that counts the watchlist and copies the test prompt
SITE = build_feed.SITE_URL.rstrip("/")  # the feed's base ends in a slash; a file is joined to it with one


def hrefs_in(value) -> Iterator[str]:
    """Every link's address in a JSON reading, wherever it sits: a block's, a list item's, a theme's, a table cell's."""
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "href" and item:
                yield item
            else:
                yield from hrefs_in(item)
    elif isinstance(value, list):
        for item in value:
            yield from hrefs_in(item)


class Built(unittest.TestCase):
    """A temporary directory with a published brief, its files built; the ways to read them."""

    def setUp(self) -> None:
        self.root = Path(briefs.tempfile.mkdtemp(prefix="daily-paper-agents-test-"))
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)

    def publish(self, *days: dt.date) -> None:
        pages = {day: (briefs.watchlist_brief(day) if day >= WATCHLIST_DAY else
                       (briefs.nightly_brief(day) if day >= NIGHTLY_DAY else briefs.brief(day)))
                 for day in (DAY, EARLIER, LARAVEL_DAY, NIGHTLY_DAY, WATCHLIST_DAY)}
        leads = {}
        for day in days:
            (self.root / f"{day.isoformat()}.html").write_text(pages[day], encoding="utf-8")
            leads[day] = (briefs.HEADLINE, briefs.DEK)
        entries = "".join(briefs.entry(day, *leads[day]) for day in sorted(leads, reverse=True))
        (self.root / build_feed.INDEX_FILE).write_text(briefs.index(entries), encoding="utf-8")
        editions, _ = build_feed.collect(self.root)
        (self.root / build_feed.FEED_FILE).write_text(build_feed.render_feed(editions), encoding="utf-8")
        self.written, _ = agent.write(self.root)

    def read(self, name: str):
        text = (self.root / name).read_text(encoding="utf-8")
        return json.loads(text) if name.endswith(".json") else text

    def run_check(self) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = agent.main(["--check", "--root", str(self.root)])
        return code, out.getvalue(), err.getvalue()


class EditionFilesTest(Built):
    def setUp(self) -> None:
        super().setUp()
        self.publish(DAY)

    def test_one_edition_gives_its_two_files_and_the_site_s(self):
        day = DAY.isoformat()
        self.assertEqual(set(self.written), {f"data/{day}.json", f"{day}.md", "index.json", "latest.json", "latest.md", "llms.txt",
                                             "llms-full.txt", "robots.txt", "sitemap.xml"})
        self.assertEqual(agent.check(self.root), [])
        code, out, err = self.run_check()
        self.assertEqual((code, err), (0, ""))
        self.assertIn("OK: 9 files", out)

    def test_the_json_holds_the_edition_as_data(self):
        data = self.read(f"data/{DAY.isoformat()}.json")
        self.assertEqual(data["schema_version"], 1)
        self.assertEqual((data["layout"], data["date"], data["published_at"]), ("brief", DAY.isoformat(), f"{DAY.isoformat()}T00:00:00Z"))
        self.assertEqual((data["headline"], data["dek"]), (briefs.HEADLINE, briefs.DEK))
        self.assertEqual((data["window"]["start"], data["window"]["end"]), ("2026-12-20T12:00:10Z", "2026-12-21T12:00:10Z"))
        self.assertEqual(data["links"], {"html": f"{SITE}/{DAY.isoformat()}.html", "json": f"{SITE}/data/{DAY.isoformat()}.json",
                                         "markdown": f"{SITE}/{DAY.isoformat()}.md", "feed": f"{SITE}/feed.xml", "index": f"{SITE}/index.html"})
        self.assertEqual([section["id"] for section in data["sections"]],
                         ["signals", "anomaly", "vercel", "rob", "bookmarks", "try-next", "editors-note"])
        numbers = next(block for section in data["sections"] for block in section["blocks"] if block["type"] == "numbers")
        self.assertEqual(numbers["lines"][0]["figures"][:2], [{"value": "110", "label": "public repos scanned"}, {"value": "2", "label": "pushed in the window"}])
        table = next(block for block in data["sections"][1]["blocks"] if block.get("kind") == "activity")
        self.assertEqual(table["rows"][0][0], {"text": "rune", "href": "https://github.com/anomalyco/rune"})
        self.assertEqual(data["kpis"][0], {"value": "229", "label": "Anomaly commits"})

    def test_the_ledger_keeps_the_claim_apart_from_our_read(self):
        bookmarks = self.read(f"data/{DAY.isoformat()}.json")["bookmarks"]
        self.assertEqual((bookmarks["archive_date"], bookmarks["cards"]), ("2026-12-20", 3))
        self.assertEqual(bookmarks["verdict_counts"], {"test": 1, "watch": 1, "adopt": 0, "park": 1})
        first, parked = bookmarks["ledger"][0], bookmarks["ledger"][2]
        self.assertEqual((first["n"], first["handle"], first["url"], first["for_us"], first["kind"], first["tags"]),
                         (2, "@rauchg", "https://x.com/rauchg/status/1002", "test", "pricing", ["vercel"]))
        self.assertEqual(first["angle"], {"claim": "zero data retention, any coding agent.", "ours": "could fund the night editor",
                                          "text": "[claim] zero data retention, any coding agent. [ours] could fund the night editor"})
        self.assertEqual(parked["media"], {"text": "\N{FRAME WITH PICTURE}1", "images": 1, "video": False})
        self.assertEqual(parked["angle"]["claim"], "")
        self.assertEqual([(theme["title"], theme["cards"]) for theme in bookmarks["themes"]][:1], [("Agents get a computer", [1, 2])])
        self.assertEqual(bookmarks["tag_index"], {"vercel": 1})

    def test_the_signals_and_the_test_come_through(self):
        data = self.read(f"data/{DAY.isoformat()}.json")
        self.assertEqual([(signal["kind"], signal["ours"]) for signal in data["signals"]][:1], [("price", "count one edition's tokens first. link")])
        (try_item,) = data["try_next"]
        self.assertEqual((try_item["title"], try_item["from_cards"], try_item["effort"]), ("Count the night editor's tokens", [2], {"size": "S", "text": "S \u00b7 about thirty minutes"}))
        self.assertIn("Passes when", try_item["pass_fail"])
        self.assertIn("Fails when", try_item["pass_fail"])

    def test_links_in_the_json_are_full_addresses(self):
        # The page links a signal, a theme and a test to one of its own cards by a fragment alone, "#bm-02", as its
        # template writes it. Left that way in the JSON, the link leads nowhere outside the page: the page's own
        # address goes in front of it, as the Markdown always had. An address that is full already stays.
        data = self.read(f"data/{DAY.isoformat()}.json")
        page = f"{SITE}/{DAY.isoformat()}.html"
        self.assertEqual([link["href"] for signal in data["signals"] for link in signal["links"]], [f"{page}#bm-02", f"{page}#anomaly", f"{page}#bm-01"])
        self.assertEqual([theme["links"] for theme in data["bookmarks"]["themes"]][:1],
                         [[{"text": "1", "href": f"{page}#bm-01"}, {"text": "2", "href": f"{page}#bm-02"}]])
        self.assertEqual(data["try_next"][0]["links"], [{"text": "card 2", "href": f"{page}#bm-02"}])
        self.assertEqual([href for href in hrefs_in(data) if not href.startswith("https://")], [])
        self.assertIn(f"From [card 2]({page}#bm-02)", self.read(f"{DAY.isoformat()}.md"))

    def test_the_markdown_is_the_edition_in_text(self):
        markdown = self.read(f"{DAY.isoformat()}.md")
        self.assertTrue(markdown.startswith(f"# The Daily Paper — December 21, 2026\n\n**{briefs.HEADLINE}**\n"), markdown[:120])
        for wanted in (f"*{briefs.DEK}*", "[claim]", "| For us |", "[@rauchg](https://x.com/rauchg/status/1002)",
                       "[rune](https://github.com/anomalyco/rune)", "## From the Bookmarks", "## Editor's Note"):
            self.assertIn(wanted, markdown)
        self.assertEqual(self.read("latest.md"), markdown)
        self.assertEqual(self.read("latest.json"), self.read(f"data/{DAY.isoformat()}.json"))

    def test_a_card_s_parts_are_joined_with_a_dash_and_its_label_gets_its_colon(self):
        # A card holds a heading, a body, its sources and "Why it matters": four blocks of the page. Read as one
        # line, they ran into each other, "in preview"A new terminal client" and "releaseWhy it matters". The parts
        # are joined with a dash, and the label has its colon, in the Markdown and in the JSON alike.
        page = briefs.brief(DAY).replace('rune/pull/1">PR</a></p></li>',
                                         'rune/pull/1">PR</a></p><p class="why"><strong>Why it matters</strong> a second client is worth a try.</p></li>', 1)
        (self.root / f"{DAY.isoformat()}.html").write_text(page, encoding="utf-8")
        agent.write(self.root)
        line = next(l for l in self.read(f"{DAY.isoformat()}.md").splitlines() if "An item" in l)
        self.assertEqual(line, "- An item — What changed, in a sentence. — repo · [PR](https://github.com/anomalyco/rune/pull/1)"
                              " — Why it matters: a second client is worth a try.")
        item = next(item for section in self.read(f"data/{DAY.isoformat()}.json")["sections"] for block in section["blocks"]
                    for item in block.get("items", []) if "An item" in item["text"])
        self.assertEqual(item["text"], "An item — What changed, in a sentence. — repo · PR — Why it matters: a second client is worth a try.")
        self.assertEqual([link["text"] for link in item["links"]], ["PR"])

    def test_building_again_changes_nothing(self):
        written, unchanged = agent.write(self.root)
        self.assertEqual((written, unchanged), ([], 9))
        again = agent.render(agent.collect(self.root)[0])
        self.assertEqual({name: (self.root / name).read_text(encoding="utf-8") for name in again}, again)


class LaravelWatchFilesTest(Built):
    """A brief with Laravel Watch: the section comes through in the JSON and the Markdown as the other two do,
    with nothing in the builder naming it."""

    def setUp(self) -> None:
        super().setUp()
        self.publish(LARAVEL_DAY)

    def test_the_json_holds_the_section_between_vercel_and_rob(self):
        data = self.read(f"data/{LARAVEL_DAY.isoformat()}.json")
        self.assertEqual((data["schema_version"], data["layout"], data["date"]), (1, "brief", LARAVEL_DAY.isoformat()))
        self.assertEqual([section["id"] for section in data["sections"]],
                         ["signals", "anomaly", "vercel", "laravel", "rob", "bookmarks", "try-next", "editors-note"])
        laravel = next(section for section in data["sections"] if section["id"] == "laravel")
        self.assertEqual(laravel["title"], "Laravel Watch")
        numbers = next(block for block in laravel["blocks"] if block["type"] == "numbers")
        self.assertEqual(numbers["title"], "The Laravel window in numbers (verified via the GitHub API)")
        self.assertEqual(numbers["lines"][0]["figures"], [{"value": "175", "label": "public repos scanned"},
                                                          {"value": "2", "label": "pushed in the window"}, {"value": "1", "label": "new"}])
        table = next(block for block in laravel["blocks"] if block.get("kind") == "activity")
        self.assertEqual([row[0] for row in table["rows"]], [{"text": "framework", "href": "https://github.com/laravel/framework"},
                                                            {"text": "framework-ai", "href": "https://github.com/laravel/framework-ai"}])
        self.assertEqual([block["text"] for block in laravel["blocks"] if block["type"] == "heading"],
                         [f"Laravel Watch — {name}" for name in checker.LARAVEL])
        self.assertEqual([href for href in hrefs_in(data) if not href.startswith("https://")], [])

    def test_the_markdown_holds_the_section_between_vercel_and_rob(self):
        markdown = self.read(f"{LARAVEL_DAY.isoformat()}.md")
        for wanted in ("## Laravel Watch", "**The Laravel window in numbers (verified via the GitHub API)**",
                       "- 175 public repos scanned · 2 pushed in the window · 1 new", "[framework](https://github.com/laravel/framework)",
                       "### Laravel Watch — For our Laravel app"):
            self.assertIn(wanted, markdown, wanted)
        self.assertLess(markdown.index("## Vercel Watch"), markdown.index("## Laravel Watch"))
        self.assertLess(markdown.index("## Laravel Watch"), markdown.index("## Rob's GitHub"))
        self.assertIn("## Laravel Watch", self.read("llms-full.txt"))

    def test_the_window_and_the_archive_date_are_read_from_the_dateline(self):
        # "Anomaly, Vercel and Laravel window: Dec 21, 12:00:10 UTC → Dec 22, 12:00:10 UTC": read as the others are.
        data = self.read(f"data/{LARAVEL_DAY.isoformat()}.json")
        self.assertEqual((data["window"]["start"], data["window"]["end"]), ("2026-12-21T12:00:10Z", "2026-12-22T12:00:10Z"))
        self.assertEqual(data["bookmarks"]["archive_date"], "2026-12-21")

    def test_the_guide_says_five_parts_and_when_each_organization_joined(self):
        guide = self.read("llms.txt")
        for wanted in ("five parts", "Anomaly, Vercel and Laravel on GitHub",
                       f"Vercel joined on {agent.BRIEF_SINCE} and Laravel on {agent.LARAVEL_SINCE}",
                       f"the edition of {agent.BRIEF_SINCE} has four parts, and the editions before it three",
                       f"`laravel` from {agent.LARAVEL_SINCE}", "`vercel` and `laravel` among it",
                       "curated watchlist", "track_new_since"):
            self.assertIn(wanted, guide, wanted)
        self.assertLessEqual(guide.count("\n"), 40)
        self.assertEqual(agent.check(self.root), [])

    def test_a_card_may_be_tagged_laravel(self):
        # `laravel` is one of the paper's tags: the checker takes it, and the files for agents carry it.
        page = briefs.brief(LARAVEL_DAY).replace('<span class="tag">vercel</span>', '<span class="tag">laravel</span>')
        page = page.replace('<span class="tag" data-count="1">vercel</span>', '<span class="tag" data-count="1">laravel</span>')
        (self.root / f"{LARAVEL_DAY.isoformat()}.html").write_text(page, encoding="utf-8")
        self.assertEqual(len(checker.check(self.root)), 0, checker.check(self.root).render(self.root))
        agent.write(self.root)
        data = self.read(f"data/{LARAVEL_DAY.isoformat()}.json")
        tested = next(row for row in data["bookmarks"]["ledger"] if row["for_us"] == "test")
        self.assertEqual(tested["tags"], ["laravel"])
        self.assertEqual(data["bookmarks"]["tag_index"], {"laravel": 1})
        self.assertIn("pricing laravel", self.read(f"{LARAVEL_DAY.isoformat()}.md"))


class NightlyBloodFilesTest(Built):
    """A brief with the Nightly Blood card: the section comes through in the JSON and the Markdown as the other
    sections do, with nothing in the builder naming it."""

    def setUp(self) -> None:
        super().setUp()
        self.publish(NIGHTLY_DAY)

    def test_the_json_holds_the_section_between_rob_and_the_bookmarks(self):
        data = self.read(f"data/{NIGHTLY_DAY.isoformat()}.json")
        self.assertEqual([section["id"] for section in data["sections"]],
                         ["signals", "anomaly", "vercel", "laravel", "rob", "nightly", "bookmarks", "try-next", "editors-note"])
        nightly = next(section for section in data["sections"] if section["id"] == "nightly")
        self.assertEqual(nightly["title"], "Nightly Blood")
        (item,) = next(block["items"] for block in nightly["blocks"] if block["type"] == "list")
        for part in ("What tonight's experiment is", "The seed it ran on tonight", "Who it is for and why",
                     "Take it further", "Why it's wild: ", "Nightly free-agent experiment · 2026-12-29"):
            self.assertIn(part, item["text"], part)
        self.assertEqual([link["href"] for link in item["links"]], ["https://github.com/anomalyco/blood"])

    def test_the_markdown_holds_the_section_between_rob_and_the_bookmarks(self):
        markdown = self.read(f"{NIGHTLY_DAY.isoformat()}.md")
        self.assertIn("## Nightly Blood", markdown)
        self.assertLess(markdown.index("## Rob's GitHub"), markdown.index("## Nightly Blood"))
        self.assertLess(markdown.index("## Nightly Blood"), markdown.index("## From the Bookmarks"))
        self.assertIn("## Nightly Blood", self.read("llms-full.txt"))

    def test_the_quiet_night_is_a_paragraph(self):
        (self.root / f"{NIGHTLY_DAY.isoformat()}.html").write_text(briefs.nightly_brief(NIGHTLY_DAY, nightly=None), encoding="utf-8")
        agent.write(self.root)
        nightly = next(section for section in self.read(f"data/{NIGHTLY_DAY.isoformat()}.json")["sections"]
                       if section["id"] == "nightly")
        self.assertEqual([block["type"] for block in nightly["blocks"]], ["paragraph"])
        self.assertIn("No nightly Blood experiment landed", nightly["blocks"][0]["text"])

    def test_the_guide_names_the_card_and_when_it_joined(self):
        guide = self.read("llms.txt")
        for wanted in ("Nightly Blood", f"`nightly` from {agent.NIGHTLY_SINCE}", f"From {agent.NIGHTLY_SINCE} on"):
            self.assertIn(wanted, guide, wanted)
        self.assertEqual(agent.check(self.root), [])


class TestPromptFilesTest(Built):
    """A brief from 2026-12-30 on: the try item's editor-authored test prompt comes through whole — into the JSON
    as `try_next[].prompt`, a key the editions before do not carry, and into the Markdown under its own heading —
    with nothing of it leaking into the visible sections, and the guide naming it."""

    def setUp(self) -> None:
        super().setUp()
        self.publish(WATCHLIST_DAY, DAY)

    def test_the_json_holds_the_prompt_whole_and_the_older_editions_hold_none(self):
        (item,) = self.read(f"data/{WATCHLIST_DAY.isoformat()}.json")["try_next"]
        self.assertEqual(item["prompt"], briefs.PROMPT)
        self.assertNotIn("prompt", self.read(f"data/{DAY.isoformat()}.json")["try_next"][0])

    def test_the_prompt_leaks_nowhere_into_the_visible_sections(self):
        data = self.read(f"data/{WATCHLIST_DAY.isoformat()}.json")
        (item,) = data["try_next"]
        sections = json.dumps(data["sections"], ensure_ascii=False)
        self.assertNotIn(briefs.PROMPT, sections)
        self.assertNotIn(briefs.PROMPT, item["hypothesis"])
        self.assertNotIn(briefs.PROMPT, item["pass_fail"])

    def test_the_markdown_carries_the_prompt_under_its_own_heading(self):
        markdown = self.read(f"{WATCHLIST_DAY.isoformat()}.md")
        self.assertIn("### Test prompt: Count the night editor's tokens", markdown)
        self.assertIn(f"```text\n{briefs.PROMPT}\n```", markdown)
        self.assertLess(markdown.index("## Lab angles: try next"), markdown.index("### Test prompt:"))
        self.assertIn("### Test prompt:", self.read("llms-full.txt"))
        self.assertIn(briefs.PROMPT, self.read("llms-full.txt"))

    def test_the_script_and_the_hidden_prompt_are_no_prose(self):
        markdown = self.read(f"{WATCHLIST_DAY.isoformat()}.md")
        self.assertNotIn("function", markdown)
        self.assertNotIn("aria-live", markdown)

    def test_the_guide_names_the_prompt_and_the_copy_button(self):
        guide = self.read("llms.txt")
        self.assertIn("`prompt`", guide)
        self.assertIn("Test badge copies", guide)
        self.assertEqual(agent.check(self.root), [])


class WindowTest(Built):
    def test_a_window_is_read_in_the_edition_s_year(self):
        window = agent.window_of("Dec 20, 12:00:10 UTC → Dec 21, 12:00:10 UTC", DAY)
        self.assertEqual(window, {"text": "Dec 20, 12:00:10 UTC → Dec 21, 12:00:10 UTC", "start": "2026-12-20T12:00:10Z", "end": "2026-12-21T12:00:10Z"})

    def test_the_edition_of_new_year_s_day_opens_its_window_in_the_year_before(self):
        # The dateline gives no year, and each end was read in the edition's year: for January 1, 2027 a window
        # from December 31 came out as opening eleven months after it closed.
        new_year = dt.date(2027, 1, 1)
        page = briefs.brief(new_year)  # its window opens the day before, in the year before
        (self.root / f"{new_year.isoformat()}.html").write_text(page, encoding="utf-8")
        window = agent.read(self.root / f"{new_year.isoformat()}.html")["window"]
        self.assertEqual(window, {"text": "Dec 31, 12:00:10 UTC → Jan 1, 12:00:10 UTC", "start": "2026-12-31T12:00:10Z", "end": "2027-01-01T12:00:10Z"})

    def test_every_other_window_is_read_as_it_is_written(self):
        # Only December to January is the turn of a year. A window that closes before it opens at any other time
        # is a slip in the edition, and it stays visible as one.
        for line, day, start, end in (
            ("Jan 1, 12:00:10 UTC → Jan 2, 12:00:10 UTC", dt.date(2027, 1, 2), "2027-01-01T12:00:10Z", "2027-01-02T12:00:10Z"),
            ("Dec 30, 12:00:10 UTC → Dec 31, 12:00:10 UTC", dt.date(2026, 12, 31), "2026-12-30T12:00:10Z", "2026-12-31T12:00:10Z"),
            ("Dec 20, 12:00:10 UTC → Dec 19, 12:00:10 UTC", DAY, "2026-12-20T12:00:10Z", "2026-12-19T12:00:10Z"),
        ):
            with self.subTest(line=line):
                window = agent.window_of(line, day)
                self.assertEqual((window["start"], window["end"]), (start, end))


class LinkPlaceTest(Built):
    def test_a_link_is_written_where_the_page_has_it(self):
        # The shown text of a link can occur earlier in the prose: a theme cites its cards by number, after a
        # sentence that may hold the same digits. Looked for as text, the first "1" is the one inside "$1".
        page = briefs.brief(DAY).replace("What the cards together say. (", "Costs $1 and $2: what the cards say. (")
        (self.root / f"{DAY.isoformat()}.html").write_text(page, encoding="utf-8")
        line = next(l for l in agent.markdown(agent.read(self.root / f"{DAY.isoformat()}.html")).splitlines() if "Costs $1 and $2" in l)
        site = f"{SITE}/{DAY.isoformat()}.html"
        self.assertIn(f"Costs $1 and $2: what the cards say. ([1]({site}#bm-01), [2]({site}#bm-02))", line)
        self.assertNotIn("$[", line)

    def test_every_link_s_place_is_where_its_text_is(self):
        # `at` is counted in the walk that folds whitespace into single spaces, the way the text is folded, so it is
        # a place in the very text the reading carries.
        editions, _ = agent.collect(REPOSITORY)
        checked = 0
        for edition in editions:
            for block in [block for section in edition["sections"] for block in section["blocks"]] + edition["lead"]:
                holders = [block] + [item for item in block.get("items", [])] + [nested for item in block.get("items", []) for nested in item.get("items", [])]
                for holder in holders:
                    for link in holder.get("links", []):
                        checked += 1
                        self.assertEqual(holder["text"][link["at"]:link["at"] + len(link["text"])], link["text"], (edition["date"], link))
        self.assertGreater(checked, 200)

    def test_the_json_does_not_carry_a_link_s_place(self):
        for name, text in agent.render(agent.collect(REPOSITORY)[0]).items():
            if name.endswith(".json"):
                self.assertNotIn('"at"', text, name)


class CurrentTest(Built):
    def test_before_a_push_the_new_edition_s_files_are_named_missing(self):
        self.publish(EARLIER)
        (self.root / f"{DAY.isoformat()}.html").write_text(briefs.brief(DAY), encoding="utf-8")
        problems = agent.check(self.root)
        self.assertIn(f"data/{DAY.isoformat()}.json is missing: run `python3 scripts/build_agent_files.py` and commit the result", problems)
        self.assertIn(f"{DAY.isoformat()}.md is missing: run `python3 scripts/build_agent_files.py` and commit the result", problems)
        self.assertIn("index.json is out of date: it is not what the editions give", problems)

    def test_a_file_that_is_not_what_the_editions_give_is_named_and_the_command_exits_one(self):
        self.publish(DAY)
        (self.root / "latest.md").write_text("# something else\n", encoding="utf-8")
        self.assertIn("latest.md is out of date: it is not what the editions give", agent.check(self.root))
        code, _, err = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("latest.md is out of date", err)

    def test_a_file_no_edition_gives_is_named(self):
        self.publish(DAY)
        (self.root / "data").mkdir(exist_ok=True)
        (self.root / "data" / "2026-01-01.json").write_text("{}", encoding="utf-8")
        self.assertIn("data/2026-01-01.json is left over: no edition gives it", agent.check(self.root))


class SiteTest(Built):
    def setUp(self) -> None:
        super().setUp()
        self.publish(DAY, EARLIER)

    def test_the_index_lists_every_edition_newest_first(self):
        index = self.read("index.json")
        self.assertEqual([edition["date"] for edition in index["editions"]], [DAY.isoformat(), EARLIER.isoformat()])
        self.assertEqual(index["editions"][1]["markdown"], f"{SITE}/{EARLIER.isoformat()}.md")
        self.assertEqual(index["updated_at"], f"{DAY.isoformat()}T00:00:00Z")

    def test_the_guide_is_short_and_names_the_way_in(self):
        guide = self.read("llms.txt")
        self.assertLessEqual(guide.count("\n"), 40)
        for wanted in (f"{SITE}/latest.json", f"{SITE}/latest.md", f"{SITE}/index.json", f"{SITE}/llms-full.txt", f"{SITE}/sitemap.xml",
                       f"{SITE}/YYYY-MM-DD.md", f"{SITE}/data/YYYY-MM-DD.json", "[claim]", "Update schedule"):
            self.assertIn(wanted, guide)

    def test_the_full_text_holds_every_edition_under_its_date_oldest_first(self):
        full = self.read("llms-full.txt")
        self.assertLess(full.index(f"edition {EARLIER.isoformat()}"), full.index(f"edition {DAY.isoformat()}"))
        self.assertEqual(full.count("\n# The Daily Paper — "), 2)

    def test_the_sitemap_and_robots_name_everything(self):
        sitemap = self.read("sitemap.xml")
        for day in (DAY, EARLIER):
            for path in (f"{day.isoformat()}.html", f"{day.isoformat()}.md", f"data/{day.isoformat()}.json"):
                self.assertIn(f"<loc>{SITE}/{path}</loc><lastmod>{day.isoformat()}</lastmod>", sitemap)
        self.assertIn(f"<loc>{SITE}/latest.json</loc>", sitemap)
        self.assertIn(f"<loc>{SITE}/feed.xml</loc>", sitemap)
        self.assertEqual(self.read("robots.txt"), f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


class EarlierLayoutTest(Built):
    def test_a_story_is_written_once_in_the_earlier_layout(self):
        # An edition of the earlier layout keeps each story in an <article> whose <h3> is its title: the title named
        # the story, and then the walk through the story named it again, so every heading came out twice.
        for day, story in ((dt.date(2026, 12, 19), "Nightmail's Rust Origin Ramp"), (dt.date(2026, 12, 20), "Darkline's Sixth Release in Two Days")):
            with self.subTest(day=day):
                editions, _ = agent.collect(REPOSITORY)
                edition = next(e for e in editions if e["date"] == day.isoformat())
                headings = [block["text"] for section in edition["sections"] for block in section["blocks"] if block["type"] == "heading"]
                self.assertEqual(len(headings), len(set(headings)), "a heading that comes twice")
                self.assertEqual(sum(1 for h in headings if h.startswith(story)), 1, story)
                markdown = agent.markdown(edition)
                self.assertEqual(sum(1 for line in markdown.splitlines() if line.startswith(f"### {story}")), 1)
                self.assertEqual(markdown.count("### One Thing to Try Tomorrow\n"), 1)
                self.assertIn("\nWhy it matters: ", markdown)

    def test_the_lead_of_the_earlier_layout_keeps_its_numbers_box(self):
        # That layout sets the Anomaly numbers box beside the lead's prose, inside the lead: it belongs to the lead.
        editions, _ = agent.collect(REPOSITORY)
        edition = next(e for e in editions if e["date"] == "2026-12-20")
        numbers = [block for block in edition["lead"] if block["type"] == "numbers"]
        self.assertEqual(len(numbers), 1)
        self.assertEqual(numbers[0]["lines"][1]["figures"], [{"value": "622", "label": "commits on default branches"}])
        self.assertIn("- 622 commits on default branches\n", agent.markdown(edition))

    def test_an_edition_in_the_earlier_layout_gives_its_files_with_no_ledger(self):
        old = build_feed.read_edition(REPOSITORY / "2026-12-19.html", dt.date(2026, 12, 19))
        day = dt.date(2026, 12, 19)
        (self.root / f"{day.isoformat()}.html").write_text((REPOSITORY / "2026-12-19.html").read_text(encoding="utf-8"), encoding="utf-8")
        (self.root / build_feed.INDEX_FILE).write_text(briefs.index(briefs.entry(day, old.title, old.summary)), encoding="utf-8")
        (self.root / build_feed.FEED_FILE).write_text("<feed/>", encoding="utf-8")
        agent.write(self.root)
        data = self.read(f"data/{day.isoformat()}.json")
        self.assertEqual((data["layout"], data["headline"], data["bookmarks"]["cards"]), ("legacy", old.title, 0))
        self.assertIn("Top Stories", [section["title"] for section in data["sections"]])
        self.assertEqual(data["window"]["start"], "2026-12-18T14:44:45Z")  # what that dateline names
        self.assertIn(f"**{old.title}**", self.read(f"{day.isoformat()}.md"))


class RepositoryTest(unittest.TestCase):
    def test_the_first_brief_s_fourth_theme_links_its_citations_and_nothing_else(self):
        # The fourth theme of 2026-12-21 says "$24 backup dish, $5 ESP32s" and then cites cards (4, 5, 21). Built by
        # looking for each shown text, the Markdown linked the "4" inside "$24" and the "5" inside "$5", and left the
        # citations bare. Each link is now written where the page has it.
        edition = next(e for e in agent.collect(REPOSITORY)[0] if e["date"] == "2026-12-21")
        markdown = agent.markdown(edition)
        line = next(l for l in markdown.splitlines() if "Cheap silicon, cheap sensing" in l)
        page = f"{SITE}/2026-12-21.html"
        self.assertIn("$24 backup dish, $5 ESP32s doing eSIM and WiFi sensing: the price of lab-adjacent hardware keeps falling. (", line)
        self.assertTrue(line.endswith(f"([4]({page}#bm-04), [5]({page}#bm-05), [21]({page}#bm-21))"), line)
        self.assertIsNone(re.search(r"[$\d]\[\d+\]\(", markdown), "a link whose shown text sits inside a number")

    def test_no_card_of_the_editions_runs_its_parts_together(self):
        # Every file for agents is the builder's. In the four briefs a card's "Why it matters" followed its sources
        # with nothing between them, and its heading ran into its body: both now stand apart, in every edition.
        cards = 0
        for edition in agent.collect(REPOSITORY)[0]:
            markdown = agent.markdown(edition)
            self.assertIsNone(re.search(r"\SWhy it matters", markdown), edition["date"])
            for section in edition["sections"]:
                for block in section["blocks"]:
                    for item in block.get("items", []):
                        if "Why it matters" in item["text"]:
                            cards += 1
                            self.assertIn(" — Why it matters: ", item["text"], (edition["date"], item["text"][:90]))
        self.assertGreater(cards, 60)

    def test_the_repository_s_files_for_agents_are_what_its_editions_give(self):
        self.assertEqual(agent.check(REPOSITORY), [])

    def test_the_repository_s_guide_names_laravel_watch_and_when_it_joined(self):
        # The guide is built from the editions alone, so the template and the checker changing does not change it:
        # the guide's wording is the builder's, and the committed file is what the builder writes.
        guide = (REPOSITORY / "llms.txt").read_text(encoding="utf-8")
        for wanted in ("five parts", f"Vercel joined on {agent.BRIEF_SINCE} and Laravel on {agent.LARAVEL_SINCE}", "`laravel` from",
                       "curated watchlist", "watchlist.json", "`track_new_since`"):
            self.assertIn(wanted, guide, wanted)
        self.assertNotIn("Laravel", "\n".join((REPOSITORY / name).read_text(encoding="utf-8") for name in
                                             ("2026-12-21.md", "index.json", "feed.xml")), "the editions before Laravel Watch joined do not change")

    def test_the_links_the_brief_s_template_makes_to_its_cards_become_addresses_of_the_page(self):
        # The template links a theme to the cards it draws on, and a test to the card it comes from, by a fragment
        # alone. Read from the template's own lines, each becomes the address of the edition's page and that anchor.
        template = (REPOSITORY / "templates" / "edition-brief.html").read_text(encoding="utf-8")
        lines = [line for line in template.splitlines() if 'href="#bm-' in line]
        self.assertTrue(lines, "the template links nothing to a card by a fragment")
        page = f"{SITE}/{DAY.isoformat()}.html"
        for line in lines:
            with self.subTest(line=line.strip()[:70]):
                doc, _ = checker.parse_page(f'<article class="paper"><section><div>{line}</div></section></article>')
                anchors = re.findall(r'href="(#[^"]+)"', line)
                self.assertEqual([link["href"] for link in agent.links_of(doc.first("div"), DAY)], [page + anchor for anchor in anchors])


if __name__ == "__main__":
    unittest.main()
