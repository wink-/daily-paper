#!/usr/bin/env python3
"""Tests for parse_cards.py, the reader of a day of the bookmarks archive. Offline.

Run from the repository:  python3 -m unittest discover -s scripts -p "test_*.py" -v
"""

from __future__ import annotations

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # for a direct run; discovery adds it anyway
import parse_cards  # noqa: E402

PICTURE = "\N{FRAME WITH PICTURE}"
PLAY = "\N{BLACK RIGHT-POINTING TRIANGLE}"
DASH = "\N{EM DASH}"

# A day of the archive in its own markup: a card with text, a link, two images and a video; one that quotes a post;
# one with text only.
ARCHIVE = """<!DOCTYPE html>
<html lang="en"><head><title>Bookmarks for 2026-12-20 (3 posts)</title></head><body>
<h1>Bookmarks for 2026-12-20</h1>
<div class="card"><div class="h"><b>Theo</b> <span>@theo</span></div><div class="t"><a href="https://x.com/theo/status/101">Dec 19, 2026, 7:57 PM ET</a></div><p>If I made a KVM, would you use it? <a href="https://t.co/x">https://t.co/x</a><br>Second line.</p><img src="https://pbs.twimg.com/media/a.jpg" alt=""><img src="https://pbs.twimg.com/media/b.jpg" alt=""><div class="t">Video: <a href="https://video.twimg.com/ext_tw_video/1.mp4">https://video.twimg.com/ext_tw_video/1.mp4</a></div></div>
<div class="card"><div class="h"><b>rose</b> <span>@rosenacry</span></div><div class="t"><a href="https://x.com/rosenacry/status/202">Dec 19, 2026, 8:00 AM ET</a></div><p>This is insane. Google keeps a whole AI team.</p><img src="https://pbs.twimg.com/media/c.jpg" alt=""><blockquote><b>aki</b> @akarixbt · <a href="https://x.com/akarixbt/status/9">Dec 18, 2026, 1:00 PM ET</a><br>Every agent runs on 3 layers</blockquote></div>
<div class="card"><div class="h"><b>rauchg</b> <span>@rauchg</span></div><div class="t"><a href="https://x.com/rauchg/status/303">Dec 19, 2026, 9:00 AM ET</a></div><p>The legendary plan is here. <a href="https://vercel.com/changelog">the changelog</a></p></div>
</body></html>
"""


class ReaderTest(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="daily-paper-cards-test-"))
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        self.archive = self.root / "2026-12-20.html"
        self.archive.write_text(ARCHIVE, encoding="utf-8")

    def run_main(self, *argv: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = parse_cards.main([str(self.archive), *argv])
        return code, out.getvalue(), err.getvalue()

    def test_every_card_is_read_in_the_archive_s_order(self):
        cards = parse_cards.parse(str(self.archive))
        self.assertEqual([card["n"] for card in cards], [1, 2, 3])
        self.assertEqual([(card["author"], card["handle"], card["id"]) for card in cards],
                         [("Theo", "@theo", "101"), ("rose", "@rosenacry", "202"), ("rauchg", "@rauchg", "303")])
        self.assertEqual(cards[0]["url"], "https://x.com/theo/status/101")
        self.assertEqual(cards[0]["time"], "Dec 19, 2026, 7:57 PM ET")

    def test_text_keeps_its_line_breaks_and_its_links(self):
        first = parse_cards.parse(str(self.archive))[0]
        self.assertEqual(first["text"], "If I made a KVM, would you use it? <https://t.co/x>\nSecond line.")
        self.assertEqual(first["links"], [{"text": "https://t.co/x", "url": "https://t.co/x"}])
        third = parse_cards.parse(str(self.archive))[2]
        self.assertEqual(third["links"], [{"text": "the changelog", "url": "https://vercel.com/changelog"}])

    def test_images_video_quotes_and_thread_are_counted_not_loaded(self):
        cards = parse_cards.parse(str(self.archive))
        self.assertEqual((len(cards[0]["images"]), cards[0]["video"]), (2, [{"label": "Video", "url": "https://video.twimg.com/ext_tw_video/1.mp4"}]))
        self.assertEqual((len(cards[1]["images"]), cards[1]["video"]), (1, []))
        self.assertEqual(cards[1]["quotes"], [{"author": "aki", "handle": "@akarixbt", "url": "https://x.com/akarixbt/status/9",
                                               "time": "Dec 18, 2026, 1:00 PM ET", "text": "Every agent runs on 3 layers", "links": []}])
        self.assertEqual((cards[2]["images"], cards[2]["video"], cards[2]["quotes"], cards[2]["thread"]), ([], [], [], []))

    def test_the_media_mark_is_text(self):
        marks = [parse_cards.media_mark(card) for card in parse_cards.parse(str(self.archive))]
        self.assertEqual(marks, [f"{PICTURE}2 {PLAY}", f"{PICTURE}1", DASH])
        self.assertNotIn("<", "".join(marks))

    def test_the_ledger_starts_every_card_with_what_the_archive_knows(self):
        rows = parse_cards.ledger_rows(parse_cards.parse(str(self.archive)))
        self.assertEqual(rows.count("<tr "), 3)
        self.assertLess(rows.index('id="bm-01"'), rows.index('id="bm-02"'))
        self.assertIn('<tr id="bm-01" data-verdict="{{test}}" data-kind="{{kind}}">', rows)
        self.assertIn('<td class="n">#01</td>', rows)
        self.assertIn('<a class="handle" href="https://x.com/theo/status/101">@theo</a>', rows)
        self.assertIn(f'<td class="media">{PICTURE}2 {PLAY}</td>', rows)
        self.assertEqual(rows.count("{{gist}}"), 3)
        self.assertEqual(rows.count("{{[claim]"), 3)

    def test_the_text_form_names_each_card_and_its_media(self):
        text = parse_cards.as_text(parse_cards.parse(str(self.archive)))
        self.assertIn("#01 Theo (@theo) | Dec 19, 2026, 7:57 PM ET | https://x.com/theo/status/101 | " + f"{PICTURE}2 {PLAY}", text)
        self.assertIn("[quoted aki @akarixbt | Dec 18, 2026, 1:00 PM ET | https://x.com/akarixbt/status/9] Every agent runs on 3 layers", text)

    def test_the_command_counts_prints_json_and_prints_rows(self):
        code, out, _ = self.run_main("--count")
        self.assertEqual((code, out), (0, "3\n"))
        code, out, _ = self.run_main("--json")
        self.assertEqual([card["n"] for card in json.loads(out)], [1, 2, 3])
        code, out, _ = self.run_main("--ledger")
        self.assertEqual((code, out.count("<tr ")), (0, 3))
        code, out, _ = self.run_main()
        self.assertEqual((code, out.count("\n\n")), (0, 2))

    def test_a_file_that_is_no_archive_says_so(self):
        (self.root / "not-an-archive.html").write_text("<html><body><p>No card here.</p></body></html>", encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = parse_cards.main([str(self.root / "not-an-archive.html"), "--count"])
        self.assertEqual(code, 2)
        self.assertIn("no card", err.getvalue())
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = parse_cards.main([str(self.root / "missing.html"), "--count"])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
