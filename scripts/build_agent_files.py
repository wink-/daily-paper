#!/usr/bin/env python3
"""Build The Daily Paper's files for agents from its editions (standard library only).

    python3 scripts/build_agent_files.py             write them, and say what changed
    python3 scripts/build_agent_files.py --check     name the ones missing or out of date; exit 1 when any is

From every edition, a `YYYY-MM-DD.html` file in the root, in either layout, it writes:

    data/YYYY-MM-DD.json    the edition as data (schema_version 1)
    YYYY-MM-DD.md           the edition as Markdown

and from all of them:

    index.json              every edition, newest first: its date, headline, dek and its addresses
    latest.json, latest.md  the newest edition's two files
    llms.txt                a short guide to the site for agents
    llms-full.txt           every edition's Markdown, oldest first, each under its date
    robots.txt, sitemap.xml

The same editions give the same files, byte for byte: nothing here reads the network, the clock or
anything but the editions. Before a push the feed workflow has not written the new edition's files yet,
as it has not rebuilt the feed; after the push it writes them, and the next `--check` passes.

In the JSON, a label keeps two voices apart: "[claim]" is what a source says, "[ours]" is what the paper
reads into it. The numbers are the paper's own counts; a number inside a bookmark's gist is its author's.
A brief's `try_next` carries `prompt`, the item's editor-authored test prompt, only when the edition
holds one: the editions before the copy-test badge keep the key out, and their files stay as they were.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys

import build_feed as feed
import check_edition as checker

SCHEMA_VERSION = 1
SITE = feed.SITE_URL.rstrip("/")
DATA_DIR = "data"
MARKDOWN_TYPE = "text/markdown"
JSON_TYPE = "application/json"
SITE_FILES = ("index.json", "latest.json", "latest.md", "llms.txt", "llms-full.txt", "robots.txt", "sitemap.xml")
BRIEF_SINCE = checker.BRIEF_SINCE.isoformat()
LARAVEL_SINCE = checker.LARAVEL_SINCE.isoformat()
NIGHTLY_SINCE = checker.NIGHTLY_SINCE.isoformat()
WATCHLIST_SINCE = checker.WATCHLIST_SINCE.isoformat()
WINDOW = checker.re.compile(r"([A-Z][a-z]{2} \d{1,2}, \d{2}:\d{2}:\d{2} UTC)\s*(?:→|->)\s*([A-Z][a-z]{2} \d{1,2}, \d{2}:\d{2}:\d{2} UTC)")
ARCHIVE_DATE = checker.re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")


# ----------------------------------------------------------------------------------------------
# Reading an edition.
# ----------------------------------------------------------------------------------------------


def url(path: str) -> str:
    return f"{SITE}/{path}"


def section_named(paper: checker.Node, ident: str) -> checker.Node | None:
    return next((node for node in paper.find_all("section") if node.attrs.get("id") == ident), None)


def absolute(href: str, day: dt.date) -> str:
    """A link as a full address: one inside the site is joined to it, a fragment to this edition's page."""
    if checker.outside(href) or checker.SCHEME.match(href):
        return href
    target, _, fragment = href.partition("#")
    page = f"{day.isoformat()}.html" if target in ("", f"{day.isoformat()}.html") else checker.reference(target)
    return url(page) + (f"#{fragment}" if fragment else "")


def placed(node: checker.Node) -> tuple[str, list[tuple[int | None, checker.Node]]]:
    """The text a reader sees under `node`, and where each anchor under it starts in that text. One walk gives both,
    so the place is exact: the text is `node.text()`, in which a run of whitespace is one space, and a place counted
    after that folding is where the link's shown text really sits. An anchor with no text starts nowhere."""
    out: list[str] = []
    opened: list[list] = []  # [start, anchor] for each anchor being walked into
    anchors: list[list] = []
    pending = False  # whitespace met since the last character: one space, once the next character comes

    def visit(current: checker.Node) -> None:
        nonlocal pending
        for child in current.children:
            if isinstance(child, checker.Node) and child.tag == "a" and child.attrs.get("href"):
                opened.append([None, child])
                anchors.append(opened[-1])
                visit(child)
                opened.pop()
            elif isinstance(child, checker.Text):
                for char in child.data:
                    if char.isspace():
                        pending = bool(out)
                        continue
                    if pending:
                        out.append(" ")
                        pending = False
                    for record in opened:
                        if record[0] is None:
                            record[0] = len(out)
                    out.append(char)
            elif isinstance(child, checker.Node):
                visit(child)

    visit(node)
    return "".join(out), [(start, anchor) for start, anchor in anchors]


def links_of(node: checker.Node, day: dt.date) -> list[dict]:
    """Every link under `node`, in order, as the text shown, where it goes, and `at`, the place of its text in the
    node's text. The address is a full one: the page writes a link to one of its own cards as "#bm-02", which leads
    nowhere outside the page. `at` is for the Markdown, which writes each link where the page has it; the JSON
    does not carry it."""
    return [{"text": checker.norm(anchor.text()), "href": absolute(checker.norm(anchor.attrs.get("href", "")), day), "at": start}
            for start, anchor in placed(node)[1]]


def rich(node: checker.Node, day: dt.date) -> dict:
    return {"text": node.text(), "links": links_of(node, day)}


def window_of(dateline: str, day: dt.date) -> dict:
    """The window the dateline names, as written and, when it can be read, as instants. The dateline gives no
    year: each end is read in the edition's year, except that a window which opens in December and closes in
    January closes in the edition's year and opens in the one before."""
    found = WINDOW.search(dateline)
    out = {"text": found.group(0) if found else dateline, "start": None, "end": None}
    moments: list[dt.datetime | None] = [None, None]
    for index, stamp in enumerate(found.groups() if found else ()):
        try:
            moments[index] = dt.datetime.strptime(f"{stamp} {day.year}", "%b %d, %H:%M:%S UTC %Y").replace(tzinfo=dt.timezone.utc)
        except ValueError:
            pass
    opening, closing = moments
    if opening is not None and closing is not None and opening.month == 12 and closing.month == 1:
        moments[0] = opening.replace(year=day.year - 1)
    for key, moment in zip(("start", "end"), moments):
        if moment is not None:
            out[key] = moment.isoformat().replace("+00:00", "Z")
    return out


def tokens_of(node: checker.Node):
    """What a line holds, in order: its text, and each figure it counts with <strong>."""
    for child in node.children:
        if isinstance(child, checker.Text):
            yield "text", child.data
        elif child.tag == "strong" and checker.WHOLE_NUMBER.fullmatch(checker.norm(child.text())):
            yield "figure", checker.norm(child.text())
        else:
            yield from tokens_of(child)


def figures_of(line: checker.Node) -> list[dict[str, str]]:
    """The figures of a line of a numbers box, each with the words that follow it, up to the next figure."""
    out: list[dict[str, str]] = []
    for kind, value in tokens_of(line):
        if kind == "figure":
            out.append({"value": value, "label": ""})
        elif out:
            out[-1]["label"] += " " + value
    for figure in out:
        figure["label"] = checker.norm(figure["label"]).strip(" \u00b7,;:\u2014-")
    return out


def table_of(node: checker.Node, day: dt.date) -> dict:
    head = node.first("thead")
    body = node.first("tbody")
    columns = [cell.text() for cell in head.find_all("th")] if head is not None else []
    rows = []
    for row in (checker.rows_of(body) if body is not None else node.find_all("tr")):
        cells = []
        for cell in row.find_all("td"):
            first = cell.first("a")
            cells.append({"text": cell.text(), "href": absolute(first.attrs.get("href", ""), day) if first is not None else ""})
        rows.append(cells)
    return {"type": "table", "kind": " ".join(name for name in node.classes if name != "grid"), "columns": columns, "rows": rows}


CARD_BLOCKS = ("h3", "h4", "p", "div", "blockquote", "table", "pre", "dl")  # a child of an item that is a block of its own


def set_aside(node: checker.Node) -> bool:
    """A part of an item the page keeps from the reader until it is asked for: the try item's hidden test prompt,
    and the span its copy button announces in. The prompt follows the item in the Markdown, as its own block."""
    return node.attrs.get("hidden") is not None or node.has_class("test-prompt") or node.has_class("copy-status")


def line_of(item: checker.Node) -> checker.Node:
    """The element whose text reads as one item of a list. Its nested lists are left out: they follow as `items`.
    An item written as a card holds several blocks, a heading, a body, its sources and "Why it matters"; read as one
    line, they ran into each other. When an item holds more than one block, its blocks are joined with a dash, and
    the label gets its colon, as a story's does. What the page has set aside is left out too."""
    parts = [child for child in item.children if not (isinstance(child, checker.Node) and child.tag in ("ul", "ol"))
             and not (isinstance(child, checker.Node) and set_aside(child))]
    card = sum(1 for child in parts if isinstance(child, checker.Node) and child.tag in CARD_BLOCKS) > 1
    text = checker.Node("li", {}, item.line)
    started = False
    for child in parts:
        block = card and isinstance(child, checker.Node) and child.tag in CARD_BLOCKS
        if block:
            if started:
                text.children.append(checker.Text(" \u2014 ", child.line))
            if child.has_class("why"):
                label = child.first("strong")
                labelled = checker.Node(child.tag, child.attrs, child.line)
                labelled.children = ([checker.Text(f"{label.text()}: ", child.line)] if label is not None else []) + [c for c in child.children if c is not label]
                child = labelled
            started = True
        if block or not card or not (isinstance(child, checker.Text) and not child.data.strip()):
            text.children.append(child)
    return text


def list_of(node: checker.Node, day: dt.date) -> dict:
    items = []
    for item in checker.items_of(node):
        text = line_of(item)
        nested = [list_of(child, day) for child in item.children if isinstance(child, checker.Node) and child.tag in ("ul", "ol")]
        entry = rich(text, day)
        if nested:
            entry["items"] = nested[0]["items"]
        items.append(entry)
    return {"type": "list", "ordered": node.tag == "ol", "items": items}


def blocks_of(node: checker.Node, day: dt.date, skip: frozenset[checker.Node] = frozenset()) -> list[dict]:
    """What a section holds, in order, as blocks an agent can read: numbers, tables, lists and prose. The elements in
    `skip` are left out: a story's title, once it has named the story."""
    out: list[dict] = []
    for child in node.children:
        if isinstance(child, checker.Text) or child in skip:
            continue
        tag = child.tag
        if tag == "h2":
            continue
        if tag == "h3":
            out.append({"type": "heading", "level": 3, "text": checker.heading_text(child)})
        elif tag == "h4":
            out.append({"type": "heading", "level": 4, "text": child.text()})
        elif tag == "div" and child.has_class("numbers"):
            title = child.first("h3")
            out.append({"type": "numbers", "title": title.text() if title is not None else "", "kind": "numbers",
                        "lines": [{"text": line.text(), "figures": figures_of(line)} for line in child.find_all("li")]})
        elif tag == "table":
            out.append(table_of(child, day))
        elif tag in ("ul", "ol"):
            out.append(list_of(child, day))
        elif tag == "article":
            title = child.first("h3")
            if title is not None:  # a story: its title once, then what it holds
                out.append({"type": "heading", "level": 3, "text": title.text()})
            out.extend(blocks_of(child, day, frozenset({title}) if title is not None else frozenset()))
        elif tag == "div" and child.has_class("why"):  # "Why it matters" and its text, as one line
            label = child.first("strong")
            line = checker.Node("div", {}, child.line)  # the label with its colon, then the rest, read as one
            line.children = ([checker.Text(f"{label.text()}: ", child.line)] if label is not None else []) + [c for c in child.children if c is not label]
            out.append({"type": "paragraph", **rich(line, day)})
        elif tag in ("p", "blockquote", "div", "aside", "dl", "pre"):
            if child.find_all("p") or child.find_all("ul") or child.find_all("table") or child.find_all("article"):
                out.extend(blocks_of(child, day))
            else:
                out.append({"type": "paragraph", **rich(child, day)})
        else:
            out.append({"type": "paragraph", **rich(child, day)})
    return out


def ledger_of(section: checker.Node, day: dt.date) -> dict:
    """The bookmarks of a brief: the archive they come from, every card as a row, the themes and the counts."""
    table = section.first("table", "ledger")
    out: dict = {"archive_date": None, "cards": 0, "verdict_counts": {}, "themes": [], "ledger": [], "tag_index": {}}
    if table is None:
        return out
    for row in checker.rows_of(table.first("tbody") or table):
        cells = row.find_all("td")
        if len(cells) < checker.LEDGER_COLUMNS:
            continue
        who = cells[1].first("a", "handle")
        angle = checker.split_claim(cells[6].text())
        mark = checker.re.search(checker.PICTURE + r"(\d*)", cells[4].text())
        out["ledger"].append({
            "n": int(checker.CARD_ID.match(row.attrs.get("id", "")).group(1)) if checker.CARD_ID.match(row.attrs.get("id", "")) else None,
            "handle": checker.norm(who.text()) if who is not None else "",
            "url": checker.norm(who.attrs.get("href", "")) if who is not None else "",
            "gist": cells[2].text(),
            "kind": row.attrs.get("data-kind", ""),
            "tags": [checker.norm(tag.text()) for tag in cells[3].find_all(cls="tag")],
            "media": {"text": checker.norm(cells[4].text()), "images": int(mark.group(1) or 1) if mark else 0,
                      "video": checker.PLAY in cells[4].text()},
            "for_us": row.attrs.get("data-verdict", ""),
            "angle": {"claim": angle[0], "ours": angle[1], "text": checker.norm(cells[6].text())},
        })
    out["cards"] = len(out["ledger"])
    out["verdict_counts"] = {verdict: sum(1 for row in out["ledger"] if row["for_us"] == verdict) for verdict in checker.VERDICTS}
    themes = section.first("ol", "themes")
    if themes is not None:
        for theme in checker.items_of(themes):
            title = theme.first("b")
            out["themes"].append({"title": title.text() if title is not None else "", "text": theme.text(), "cards": sorted(checker.cited_cards(theme)),
                                  "links": links_of(theme, day)})
    index = section.first("p", "tag-index")
    if index is not None:
        out["tag_index"] = {checker.norm(tag.text()): int(tag.attrs.get("data-count", "0")) for tag in index.find_all(cls="tag")}
    return out


def signals_of(section: checker.Node | None, day: dt.date) -> list[dict]:
    out = []
    lists = section.find_all("ul", "signals") if section is not None else []
    for signal in checker.items_of(lists[0]) if lists else []:
        claim, ours = checker.split_claim(signal.text())
        out.append({"kind": signal.attrs.get("data-signal", ""), "text": checker.norm(signal.text()), "claim": claim, "ours": ours, "links": links_of(signal, day)})
    return out


def prompt_of(item: checker.Node) -> str | None:
    """The item's editor-authored test prompt, as its hidden `<pre class="test-prompt">` holds it: the newlines
    kept, the entities already read. None when the edition carries none — the editions before the copy-test
    badge do not."""
    pre = next((node for node in item.find_all("pre") if node.has_class("test-prompt")), None)
    if pre is None:
        return None
    return "".join(data for data, _ in pre.texts()) or None


def tries_of(section: checker.Node | None, day: dt.date) -> list[dict]:
    out = []
    lists = section.find_all("ol", "try-next") if section is not None else []
    for try_item in checker.items_of(lists[0]) if lists else []:
        def part(name: str) -> str:
            found = try_item.first(cls=name)
            return checker.norm(found.text()) if found is not None else ""
        effort = try_item.first(cls="effort")
        title = try_item.first("h4")
        entry = {"title": title.text() if title is not None else "", "hypothesis": part("hypothesis"),
                 "pass_fail": part("pass-fail"),
                 "effort": {"size": effort.attrs.get("data-size", "") if effort is not None else "", "text": part("effort")},
                 "from_cards": sorted(checker.cited_cards(try_item)), "links": links_of(try_item, day)}
        prompt = prompt_of(try_item)
        if prompt is not None:  # the key is here only when the edition holds a prompt, so older files keep their shape
            entry["prompt"] = prompt
        out.append(entry)
    return out


def read(path: Path) -> dict:
    """One edition as data."""
    day = dt.date(*(int(part) for part in feed.EDITION_NAME.match(path.name).groups()))
    doc, _ = checker.parse_page(path.read_text(encoding="utf-8", errors="replace"))
    paper = doc.first("article", "paper")
    lead = paper.first("article", "lead")
    masthead = paper.first("header", "masthead")
    dateline = masthead.first(cls="dateline") if masthead is not None else None
    dateline_text = checker.fold(dateline.text()) if dateline is not None else ""
    layout = paper.attrs.get("data-layout") or "legacy"
    kicker = lead.first("p", "kicker")
    byline = lead.first("p", "byline")
    deck = lead.first("p", "dek")
    sections = []
    for node in paper.children:
        if isinstance(node, checker.Node) and node.tag == "section":
            title = node.first("h2")
            if title is not None:
                sections.append({"id": node.attrs.get("id", ""), "title": checker.heading_text(title), "blocks": blocks_of(node, day)})
    note = paper.first("aside", "editor-note")
    if note is not None:
        title = note.first("h2")
        sections.append({"id": note.attrs.get("id", "editors-note"), "title": title.text() if title is not None else checker.EDITOR_NOTE, "blocks": blocks_of(note, day)})
    by_id = {section["id"]: section for section in sections}
    out = {
        "schema_version": SCHEMA_VERSION,
        "paper": feed.FEED_TITLE,
        "date": day.isoformat(),
        "published_at": feed.stamp(day),
        "layout": layout,
        "headline": lead.first("h2").text(),
        "dek": deck.text(),
        "kicker": kicker.text() if kicker is not None else "",
        "window": window_of(dateline_text, day),
        "lead": blocks_of(lead, day, frozenset(node for node in (kicker, deck, byline, lead.first("h2")) if node is not None)),
        "sections": sections,
        "editor_note": note.text(without=(note.first("h2"),)) if note is not None and note.first("h2") is not None else (note.text() if note is not None else ""),
        "links": {"html": url(f"{day.isoformat()}.html"), "json": url(f"{DATA_DIR}/{day.isoformat()}.json"),
                  "markdown": url(f"{day.isoformat()}.md"), "feed": url(feed.FEED_FILE), "index": url(feed.INDEX_FILE)},
    }
    if byline is not None:
        out["byline"] = byline.text()
    ribbon = paper.first("ul", "kpis")
    if ribbon is not None:
        out["kpis"] = [{"value": item.first(cls="kpi-value").text(), "label": item.first(cls="kpi-label").text()} for item in checker.items_of(ribbon)]
    bookmarks = section_named(paper, "bookmarks")
    if bookmarks is not None:  # a brief
        found = ARCHIVE_DATE.search(dateline_text)
        out["bookmarks"] = ledger_of(bookmarks, day)
        out["bookmarks"]["archive_date"] = found.group(1) if found else None
        out["signals"] = signals_of(section_named(paper, "signals"), day)
        out["try_next"] = tries_of(section_named(paper, "try-next"), day)
    else:  # the paper's earlier layout: its bookmarks are prose in its sections, not a ledger
        out["bookmarks"] = {"archive_date": None, "cards": 0, "verdict_counts": {}, "themes": [], "ledger": [], "tag_index": {}}
    return out


# ----------------------------------------------------------------------------------------------
# Markdown.
# ----------------------------------------------------------------------------------------------


def md(text: str) -> str:
    """Text for a Markdown table cell: a pipe would end the cell. Brackets stay as written, so that the
    labels "[claim]" and "[ours]" reach an agent as they are."""
    return text.replace("|", "\\|")


def md_links(text: str, links: list[dict]) -> str:
    """Prose as Markdown: each link's shown text becomes a link to its full address, where the page has it. The
    place is the link's own `at`, counted when the edition was read: a shown text that occurs earlier in the
    prose, as a cited "4" does inside "$24", is not taken for the link."""
    out, rest = [], 0
    for link in links:
        shown, at = link["text"], link.get("at")
        if at is None or at < rest or text[at:at + len(shown)] != shown:
            continue
        out.append(md(text[rest:at]) + f"[{md(shown)}]({link['href']})")
        rest = at + len(shown)
    return "".join(out) + md(text[rest:])


def md_block(block: dict, out: list[str]) -> None:
    kind = block["type"]
    if kind == "heading":
        out.append(f"{'#' * block['level']} {block['text']}\n")
    elif kind == "numbers":
        out.append(f"**{md(block['title'])}**\n")
        out.extend(f"- {md(line['text'])}" for line in block["lines"])
        out.append("")
    elif kind == "table" and block["columns"]:
        out.append("| " + " | ".join(md(cell) for cell in block["columns"]) + " |")
        out.append("|" + "---|" * len(block["columns"]))
        for row in block["rows"]:
            cells = [f"[{md(cell['text'])}]({cell['href']})" if cell["href"] else md(cell["text"]) for cell in row]
            out.append("| " + " | ".join(cells) + " |")
        out.append("")
    elif kind == "list":
        for index, item in enumerate(block["items"], 1):
            out.append(f"{index}. " if block["ordered"] else "- ")
            out[-1] += md_links(item["text"], item["links"])
            for nested in item.get("items", []):
                out.append(f"  - {md_links(nested['text'], nested['links'])}")
        out.append("")
    elif kind == "paragraph" and block["text"]:
        out.append(md_links(block["text"], block["links"]) + "\n")


def markdown(edition: dict) -> str:
    day = dt.date.fromisoformat(edition["date"])
    out = [f"# {feed.FEED_TITLE} — {checker.long_date(day)}", "", f"**{edition['headline']}**", "", f"*{edition['dek']}*", ""]
    if edition.get("kicker"):
        out.append(f"_{edition['kicker']}_\n")
    out.append(f"Edition: {edition['links']['html']} · Data: {edition['links']['json']}\n")
    out.append(f"Window: {edition['window']['text']}\n")
    for block in edition["lead"]:
        md_block(block, out)
    for section in edition["sections"]:
        out.append(f"## {section['title']}\n")
        for block in section["blocks"]:
            md_block(block, out)
        if section["id"] == "try-next":  # each test prompt, whole, under the list the page hides it behind
            for item in edition.get("try_next", []):
                if item.get("prompt"):
                    out.append(f"### Test prompt: {item['title']}\n")
                    out.append("```text")
                    out.append(item["prompt"])
                    out.append("```")
                    out.append("")
    return "\n".join(out).rstrip() + "\n"


# ----------------------------------------------------------------------------------------------
# The site's files.
# ----------------------------------------------------------------------------------------------


def sitemap(days: list[dt.date]) -> str:
    newest = days[0].isoformat() if days else dt.date(1970, 1, 1).isoformat()
    locs = [(url(""), newest), (url(feed.INDEX_FILE), newest), (url(feed.FEED_FILE), newest), (url("index.json"), newest),
            (url("llms.txt"), newest), (url("llms-full.txt"), newest)]
    for day in days:
        for path in (f"{day.isoformat()}.html", f"{day.isoformat()}.md", f"{DATA_DIR}/{day.isoformat()}.json"):
            locs.append((url(path), day.isoformat()))
    if days:
        locs += [(url("latest.json"), newest), (url("latest.md"), newest)]
    rows = "".join(f"  <url><loc>{loc}</loc><lastmod>{stamp}</lastmod></url>\n" for loc, stamp in locs)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + "</urlset>\n")


def guide(days: list[dt.date]) -> str:
    latest = f"- Latest edition, {days[0].isoformat()}: {url('latest.json')} (JSON) · {url('latest.md')} (Markdown)\n" if days else ""
    return f"""# {feed.FEED_TITLE}

> A daily intelligence brief in five parts: Anomaly, Vercel and Laravel on GitHub, Rob's public GitHub, and Rob's X bookmarks, in one edition each morning. Written by an automation as the night editor. Vercel joined on {BRIEF_SINCE} and Laravel on {LARAVEL_SINCE}; the edition of {BRIEF_SINCE} has four parts, and the editions before it three. From {NIGHTLY_SINCE} on each edition also carries Nightly Blood, one card on the lab's nightly free-agent experiment. From {WATCHLIST_SINCE} on, the Vercel and Laravel halves cover a curated watchlist, `watchlist.json` in the repository: the repositories named there for each organization plus every public organization repository created on or after its `track_new_since`; Anomaly stays organization-wide.

## Start here
- Human page: {url('')}
- Atom feed: {url(feed.FEED_FILE)}
{latest}- Every edition as data, newest first: {url('index.json')}

## Per edition, one file per date (YYYY-MM-DD)
- HTML: {url('YYYY-MM-DD.html')}
- JSON: {url(f'{DATA_DIR}/YYYY-MM-DD.json')} (schema_version {SCHEMA_VERSION})
- Markdown: {url('YYYY-MM-DD.md')}
- All editions in full text, oldest first, each under its date: {url('llms-full.txt')}
- Sitemap: {url('sitemap.xml')}

## Field notes (JSON, schema_version {SCHEMA_VERSION})
- `headline`, `dek`, `date`, `published_at` (the date at 00:00 UTC), `layout` (`brief` from {BRIEF_SINCE}, `legacy` before), `window`, `lead`, `sections` (in page order, each with its `id`: `signals`, `anomaly`, `vercel`, `laravel` from {LARAVEL_SINCE}, `rob`, `nightly` from {NIGHTLY_SINCE}, `bookmarks`, `try-next`, `editors-note`; blocks of `numbers`, `table`, `list`, `paragraph`), `editor_note`, `links`.
- In a brief: `kpis` (the ribbon), `signals` (worth tracking: `convergence`, `use`, `motion`, `price`, `number`), `try_next` (at most two time-boxed tests; from 2026-12-30 on each carries `prompt` when the edition holds one: the editor-authored, standalone task brief the page's Test badge copies to the clipboard, the Markdown carrying it under `### Test prompt:`), and `bookmarks`: every card of the day's X bookmarks archive as one row of `ledger` (`n`, `handle`, `url`, `gist`, `kind`, `tags` (the paper's vocabulary, `vercel` and `laravel` among it), `media`, `for_us`: `test` | `watch` | `adopt` | `park`, `angle`), with `themes` and `verdict_counts`.
- From {NIGHTLY_SINCE} on a brief also holds the Nightly Blood card in its `nightly` section: what the night's free-agent experiment is, its use case and a pitch for taking it further (our inference, the pitch honest about limits), why it's wild, and a source line naming the experiment, its date and the Blood version — or the quiet line a night without one says.
- `[claim]` is what a source says; `[ours]` is the paper's inference. A number inside a bookmark is its author's.
- Links in Markdown and JSON data are full addresses.

## Update schedule
One edition a day at about 12:00 UTC (07:00 America/New_York); its JSON and Markdown follow within minutes of the push. Nothing else on the site changes between editions.
"""


def index(editions: list[dict]) -> dict:
    return {"schema_version": SCHEMA_VERSION, "paper": feed.FEED_TITLE, "updated_at": editions[0]["published_at"] if editions else feed.stamp(feed.NO_DATE),
            "editions": [{"date": e["date"], "headline": e["headline"], "dek": e["dek"], "layout": e["layout"],
                          "html": e["links"]["html"], "json": e["links"]["json"], "markdown": e["links"]["markdown"]} for e in editions]}


def full_text(editions: list[dict]) -> str:
    out = []
    for edition in reversed(editions):  # oldest first
        out.append(f"----- edition {edition['date']} · {edition['links']['html']} · {edition['links']['json']} -----\n\n{markdown(edition)}")
    return "\n".join(out)


def collect(root: Path) -> tuple[list[dict], list[str]]:
    """Every edition under `root` as data, newest first; and the files that are no edition."""
    days, warnings = feed.edition_days(root)
    return [read(root / f"{day.isoformat()}.html") for day in sorted(days, reverse=True)], warnings


def public(value):
    """A reading of an edition without what only the Markdown needs: the `at` of a link, its place in the prose."""
    if isinstance(value, dict):
        return {key: public(item) for key, item in value.items() if key != "at"}
    if isinstance(value, list):
        return [public(item) for item in value]
    return value


def render(editions: list[dict]) -> dict[str, str]:
    """Every file the editions give, by path: the same editions give the same text."""
    out: dict[str, str] = {}
    for edition in editions:
        out[f"{DATA_DIR}/{edition['date']}.json"] = json.dumps(public(edition), indent=1, ensure_ascii=False) + "\n"
        out[f"{edition['date']}.md"] = markdown(edition)
    if editions:
        out["latest.json"] = out[f"{DATA_DIR}/{editions[0]['date']}.json"]
        out["latest.md"] = out[f"{editions[0]['date']}.md"]
    out["index.json"] = json.dumps(index(editions), indent=1, ensure_ascii=False) + "\n"
    out["llms.txt"] = guide([dt.date.fromisoformat(e["date"]) for e in editions])
    out["llms-full.txt"] = full_text(editions) or f"# {feed.FEED_TITLE}\n\nNo edition yet.\n"
    out["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {url('sitemap.xml')}\n"
    out["sitemap.xml"] = sitemap([dt.date.fromisoformat(e["date"]) for e in editions])
    return out


def check(root: Path) -> list[str]:
    """What is wrong with the files under `root`: missing, out of date, or left over; nothing when all is current."""
    editions, warnings = collect(root)
    problems = list(warnings)
    wanted = render(editions)
    for path, text in sorted(wanted.items()):
        file = root / path
        if not file.is_file():
            problems.append(f"{path} is missing: run `python3 scripts/build_agent_files.py` and commit the result")
        elif file.read_text(encoding="utf-8") != text:
            problems.append(f"{path} is out of date: it is not what the editions give")
    # A file named like an edition's, that no edition gives any more: an edition was removed and its files stayed.
    present = {f"{DATA_DIR}/{file.name}" for file in root.glob(f"{DATA_DIR}/*.json") if feed.EDITION_NAME.match(file.name.replace(".json", ".html"))}
    present |= {file.name for file in root.glob("*.md") if feed.EDITION_NAME.match(file.name.replace(".md", ".html"))}
    for path in sorted(present - set(wanted)):
        problems.append(f"{path} is left over: no edition gives it")
    return problems


def write(root: Path) -> tuple[list[str], int]:
    """Write the files under `root`; the paths written, and how many were already right."""
    editions, _ = collect(root)
    written, unchanged = [], 0
    for path, text in sorted(render(editions).items()):
        file = root / path
        if file.is_file() and file.read_text(encoding="utf-8") == text:
            unchanged += 1
            continue
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")
        written.append(path)
    return written, unchanged


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=f"Build the files for agents of {feed.FEED_TITLE} from its editions.")
    parser.add_argument("--check", action="store_true", help="name the files missing or out of date, and exit 1 when there are any")
    parser.add_argument("--root", type=Path, default=feed.default_root(), help="the directory holding the editions (default: this repository)")
    args = parser.parse_args(argv)
    root: Path = args.root
    if not root.is_dir():
        print(f"error: {root} is not a directory", file=sys.stderr)
        return 2
    if args.check:
        problems = check(root)
        for problem in problems:
            print(problem, file=sys.stderr)
        if problems:
            return 1
        print(f"OK: {len(render(collect(root)[0]))} files for agents are what the editions give")
        return 0
    written, unchanged = write(root)
    print(f"{feed.FEED_TITLE}: wrote {len(written)} file(s) for agents, {unchanged} already current" + (": " + ", ".join(written) if written else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
