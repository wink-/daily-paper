#!/usr/bin/env python3
"""Parse one day of the wink-/Twitter-bookmarks archive into its cards (standard library only).

    python3 scripts/parse_cards.py ARCHIVE.html            one block of text per card, to read
    python3 scripts/parse_cards.py ARCHIVE.html --json     one JSON array, a field per card
    python3 scripts/parse_cards.py ARCHIVE.html --ledger   the rows of the paper's ledger, as HTML, in the archive's order
    python3 scripts/parse_cards.py ARCHIVE.html --count    the number of cards, and nothing else

It reads the file given and writes nothing. The paper's editor reads the archive with it, so that the
number of each card, its handle, its link and its media are the archive's own and not copied by hand.

Card grammar, read from the archive's markup:
  <div class="card">
    <div class="h"><b>Display name</b> <span>@handle</span></div>
    <div class="t"><a href="https://x.com/HANDLE/status/ID">Mon D, YYYY, H:MM AM ET</a></div>   first .t row: the post
    <p>text</p>
    <img src="https://pbs.twimg.com/…" alt="">            0..n images; a video adds a thumbnail and a second .t row
    <div class="t">Video: <a href="https://video.twimg.com/…mp4">…</a></div>
    <blockquote><b>Name</b> @handle · <a href="…/status/ID">time</a><br>quoted text</blockquote>
    <div class="thr"><b>Rest of author's thread (N):</b><div class="tp"><a href="…">time</a><p>text</p></div>…</div>
  </div>

The archive does not hold likes, reposts, views, the time of the bookmark, tags, replies or alt text, and
none of them is read here.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys

TAG = re.compile(r"<[^>]+>")
POST = re.compile(r"^https://(?:x|twitter)\.com/([^/]+)/status/(\d+)")
HEAD = re.compile(r'<div class="h"><b>(.*?)</b> <span>(.*?)</span></div>', re.S)
ROW = re.compile(r'<div class="t">(.*?)</div>', re.S)
LINKED = re.compile(r'<a href="([^"]+)"[^>]*>(.*?)</a>', re.S)


def plain(fragment: str) -> str:
    """Card text as readable text: line breaks kept, links as [shown text](url), entities decoded."""
    out, pos = [], 0
    for match in re.finditer(r'<a href="([^"]+)"[^>]*>(.*?)</a>|<br\s*/?>', fragment, re.S):
        out.append(html.unescape(TAG.sub("", fragment[pos:match.start()])))
        if match.group(1) is not None:
            shown = html.unescape(TAG.sub("", match.group(2))).strip()
            out.append(f"[{shown}]({match.group(1)})" if shown != match.group(1) else f"<{match.group(1)}>")
        else:
            out.append("\n")
        pos = match.end()
    out.append(html.unescape(TAG.sub("", fragment[pos:])))
    return re.sub(r"\n{3,}", "\n\n", "".join(out)).strip()


def links(fragment: str) -> list[dict[str, str]]:
    return [{"text": html.unescape(TAG.sub("", m.group(2))).strip(), "url": m.group(1)} for m in LINKED.finditer(fragment)]


def parse(path: str) -> list[dict]:
    """Every card of the archive at `path`, in its order, each with what the markup exposes."""
    raw = open(path, encoding="utf-8").read()
    out: list[dict] = []
    for chunk in raw.split('<div class="card">')[1:]:
        chunk = chunk.split("</body>")[0]
        head = HEAD.search(chunk)
        rows = ROW.findall(chunk)
        first = re.match(r'\s*<a href="([^"]+)"[^>]*>(.*?)</a>\s*$', rows[0], re.S) if rows else None
        main = re.search(r"<p>(.*?)</p>", chunk, re.S)
        rest = chunk[main.end():] if main else ""
        media_zone = re.split(r"<blockquote>|<div class=\"thr\">", rest, maxsplit=1)[0]
        images = re.findall(r'<img src="([^"]+)"', media_zone)
        video = []
        for row in rows[1:]:
            found = LINKED.search(row)
            if found:
                video.append({"label": html.unescape(TAG.sub("", row.split("<a")[0])).strip(": "), "url": found.group(1)})
        quotes = []
        for quote in re.findall(r"<blockquote>(.*?)</blockquote>", chunk, re.S):
            found = re.match(r'\s*<b>(.*?)</b>\s*(\S+)\s*·\s*<a href="([^"]+)"[^>]*>(.*?)</a><br\s*/?>(.*)', quote, re.S)
            if found:
                quotes.append({"author": html.unescape(found.group(1)), "handle": found.group(2), "url": found.group(3),
                               "time": html.unescape(found.group(4)), "text": plain(found.group(5)), "links": links(found.group(5))})
            else:
                quotes.append({"author": "", "handle": "", "url": "", "time": "", "text": plain(quote), "links": links(quote)})
        thread = []
        for post in re.findall(r'<div class="tp">(.*?)</div>', chunk, re.S):
            found = LINKED.search(post)
            text = re.search(r"<p>(.*?)</p>", post, re.S)
            thread.append({"url": found.group(1) if found else "", "time": html.unescape(found.group(2)) if found else "",
                           "text": plain(text.group(1)) if text else plain(post), "links": links(text.group(1)) if text else []})
        url = first.group(1) if first else ""
        post = POST.match(url)
        out.append({
            "n": len(out) + 1,
            "author": html.unescape(head.group(1)) if head else "",
            "handle": head.group(2) if head else "",
            "time": html.unescape(first.group(2)) if first else "",
            "url": url,
            "id": post.group(2) if post else "",
            "text": plain(main.group(1)) if main else "",
            "links": links(main.group(1)) if main else [],
            "images": images,
            "video": video,
            "quotes": quotes,
            "thread": thread,
        })
    return out


def media_mark(card: dict) -> str:
    """What a card holds beyond its text, as the ledger shows it: a picture count, a video mark, or a dash."""
    parts = []
    if card["images"]:
        parts.append("\N{FRAME WITH PICTURE}" + str(len(card["images"])))
    if card["video"]:
        parts.append("\N{BLACK RIGHT-POINTING TRIANGLE}")
    return " ".join(parts) if parts else "\N{EM DASH}"


def ledger_rows(cards: list[dict]) -> str:
    """The ledger's rows as the editor starts them: number, handle and link, and media from the archive; the
    gist, the kind, the verdict and the angle left to write. The rows are in the archive's order; the editor
    sorts them as the paper asks and fills every placeholder."""
    out = []
    for card in cards:
        verdict = "{{test}}"
        out.append(
            f'        <tr id="bm-{card["n"]:02d}" data-verdict="{verdict}" data-kind="{{{{kind}}}}">\n'
            f'          <td class="n">#{card["n"]:02d}</td>\n'
            f'          <td class="who"><a class="handle" href="{html.escape(card["url"], quote=True)}">{html.escape(card["handle"])}</a></td>\n'
            f'          <td class="what">{{{{gist}}}}</td>\n'
            f'          <td class="kind">{{{{kind}}}}</td>\n'
            f'          <td class="media">{media_mark(card)}</td>\n'
            f'          <td class="verdict">{{{{Test}}}}</td>\n'
            f'          <td class="angle-text">{{{{[claim] … [ours] …}}}}</td>\n'
            f'        </tr>'
        )
    return "\n".join(out)


def as_text(cards: list[dict]) -> str:
    blocks = []
    for card in cards:
        lines = [f'#{card["n"]:02d} {card["author"]} ({card["handle"]}) | {card["time"]} | {card["url"]} | {media_mark(card)}',
                 card["text"] or "(no text: the substance is in the media)"]
        for quote in card["quotes"]:
            lines.append(f'  [quoted {quote["author"]} {quote["handle"]} | {quote["time"]} | {quote["url"]}] '
                         + quote["text"].replace("\n", " ⏎ "))
        for post in card["thread"]:
            lines.append(f'  [thread {post["time"]} | {post["url"]}] ' + post["text"].replace("\n", " ⏎ "))
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Parse one day of the bookmarks archive into its cards; writes nothing.")
    parser.add_argument("archive", help="the archive's HTML file, YYYY-MM-DD.html of wink-/Twitter-bookmarks")
    kind = parser.add_mutually_exclusive_group()
    kind.add_argument("--json", action="store_true", help="one JSON array")
    kind.add_argument("--ledger", action="store_true", help="the ledger's rows as HTML, in the archive's order")
    kind.add_argument("--count", action="store_true", help="the number of cards")
    args = parser.parse_args(argv)
    try:
        cards = parse(args.archive)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if not cards:
        print("error: no card in the file: is this an archive page?", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(cards, indent=1, ensure_ascii=False))
    elif args.ledger:
        print(ledger_rows(cards))
    elif args.count:
        print(len(cards))
    else:
        print(as_text(cards))
    return 0


if __name__ == "__main__":
    sys.exit(main())
