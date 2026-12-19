#!/usr/bin/env python3
"""Check The Daily Paper's editions, its archive index and its feed against the paper's shape.

    python3 scripts/check_edition.py --check [--skip-feed] [--root DIR]

Reads the repository and nothing else: no network, and no clock beyond a file name. Writes
nothing. Exits 0 when it finds no problem, 1 when it finds one, 2 when it cannot run.

Each edition, a `YYYY-MM-DD.html` file in the root, is held to the shape the editor's prompt asks
for (`editor-prompt.md`), because the feed and the index rely on it:

- one `<article class="paper">`, with a masthead that names the paper and a dateline that gives the
  edition's date, a window in UTC, Rob's GitHub and the bookmarks' source date;
- one `<article class="lead">` holding, in this order, a kicker, its only `<h2>` (the headline) and
  a `<p class="dek">`;
- the sections in order: Top Stories; the five Anomaly Watch sections; the four Rob's GitHub
  sections, the first with its numbers box; From the Bookmarks, with Threads to Watch and One Thing
  to Try Tomorrow; the Editor's Note as `<aside class="editor-note">`; and a footer that links the
  index. None of them empty;
- nothing that runs, frames, takes input or loads from elsewhere: no script, event handler, frame,
  form, external style sheet, font, image or beacon; every relative link and source resolves to a
  file of the repository; and no placeholder text.

`index.html` is held to its Atom link, its two insertion markers and its list of editions: one entry
per edition, newest first, each with the edition's date, headline and dek. `feed.xml` is held to a
well-formed Atom document with one entry per edition whose title, summary and link are the lead's.

Whether the feed on disk is what the builder would write is the builder's own `--check`; this script
does not repeat it. It does reuse the builder for what both read the same way: which files are
editions, and each lead's headline and dek.

Before a push, a workflow has not yet rebuilt the feed for the new edition, so the full check would
report the feed and nothing else. `--skip-feed` leaves the feed out, and the editor's prompt runs the
check that way before committing. The workflow runs the full check.

Only the standard library is used.
"""

from __future__ import annotations

import argparse
import datetime as dt
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

import build_feed as feed

ATOM = "{http://www.w3.org/2005/Atom}"
PAPER = feed.FEED_TITLE
START = "<!-- DAILY_PAPER_EDITIONS_START -->"
END = "<!-- DAILY_PAPER_EDITIONS_END -->"
EMPTY_STATE = "editions-empty"  # the index's "coming soon" item, which the first edition removes

ANOMALY = ("OpenCode & Rune", "Releases & PRs", "Tools & Libraries", "Upstream for Our Lab", "What to Watch")
ROB = ("The window in numbers", "What Rob is building", "Shipped & merged", "Open threads & next")
SECTIONS = (
    "Top Stories",
    *(f"Anomaly Watch — {name}" for name in ANOMALY),
    *(f"Rob's GitHub — {name}" for name in ROB),
    "From the Bookmarks",
)
ROB_NUMBERS = SECTIONS[1 + len(ANOMALY)]  # the one Rob's GitHub section that carries the numbers box
BOOKMARK_THREADS = ("Threads to Watch", "One Thing to Try Tomorrow")
EDITOR_NOTE = "Editor's Note"

# Elements a self-contained page of the paper has no use for: each runs code, frames another page,
# takes input, or is a common place for a beacon.
FORBIDDEN = {
    "script": "a script", "noscript": "a noscript block", "iframe": "a frame", "frame": "a frame",
    "frameset": "a frame set", "object": "an embedded object", "embed": "an embed", "applet": "an applet",
    "form": "a form", "input": "an input", "button": "a button", "select": "a select",
    "textarea": "a text area", "option": "an option", "base": "a base element",
}
# What a <link> may not load: the paper's style is inline.
LOADING = {"stylesheet", "icon", "preload", "modulepreload", "prefetch", "preconnect", "dns-prefetch", "manifest", "import"}
# Attributes that fetch a resource. An anchor's href is not among them: a link may leave the page.
RESOURCES = ("src", "srcset", "poster", "data", "background", "action", "formaction")
# An href fetches something on every element but these. A <link> that loads nothing, a canonical
# address or the feed's own, may point anywhere.
NO_LOAD = {"a", "area"}
ANCHOR_SCHEMES = {"http", "https", "mailto"}
# Text that was meant to be replaced: a template marker or filler anywhere, or a few words that are
# little more than "coming soon". A sentence that says something is coming soon is prose, and stays.
PLACEHOLDER_MARKERS = ("{{", "}}", "lorem ipsum")
PLACEHOLDER_PHRASES = ("coming soon", "to be written", "placeholder text")
PLACEHOLDER_WORDS = 4
WEEKDAY = re.compile(r"\b(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), ")
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.S)
CSS_URL = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.S | re.I)
CSS_CODE = ("expression(", "javascript:", "-moz-binding", "behavior:")
# An editor may write Rob’s with the typographic apostrophe; it names the same thing.
APOSTROPHES = str.maketrans({"\u2019": "'", "\u2018": "'", "\u02bc": "'"})


def norm(text: str) -> str:
    """Text as the builder reads it: runs of whitespace become one space, and the ends are trimmed."""
    return " ".join(text.split())


def fold(text: str) -> str:
    """Text as `norm` gives it, with the typographic apostrophes as the plain one: for matching a heading."""
    return norm(text).translate(APOSTROPHES)


def long_date(day: dt.date) -> str:
    return f"{day:%B} {day.day}, {day.year}"


def full_date(day: dt.date) -> str:
    return f"{day:%A}, {long_date(day)}"


# ----------------------------------------------------------------------------------------------
# Reading a page.


class Text:
    __slots__ = ("data", "line")

    def __init__(self, data: str, line: int) -> None:
        self.data, self.line = data, line


class Node:
    """An element of a page: its tag, attributes, line, and what it holds, in order."""

    __slots__ = ("tag", "attrs", "children", "line")

    def __init__(self, tag: str, attrs: dict[str, str], line: int) -> None:
        self.tag, self.attrs, self.children, self.line = tag, attrs, [], line

    @property
    def classes(self) -> list[str]:
        return (self.attrs.get("class") or "").split()

    def has_class(self, name: str) -> bool:
        return name in self.classes

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def find_all(self, tag: str | None = None, cls: str | None = None) -> list["Node"]:
        return [node for node in self.walk() if node is not self
                and (tag is None or node.tag == tag) and (cls is None or node.has_class(cls))]

    def first(self, tag: str | None = None, cls: str | None = None) -> "Node | None":
        found = self.find_all(tag, cls)
        return found[0] if found else None

    def texts(self):
        """Every piece of text under this element, in order, as (text, line)."""
        for child in self.children:
            if isinstance(child, Text):
                yield child.data, child.line
            else:
                yield from child.texts()

    def text(self, without: tuple["Node", ...] = ()) -> str:
        """All the text under this element as one line, leaving out the elements in `without`."""
        parts: list[str] = []

        def visit(node: "Node") -> None:
            for child in node.children:
                if isinstance(child, Text):
                    parts.append(child.data)
                elif all(child is not skip for skip in without):
                    visit(child)

        visit(self)
        return norm("".join(parts))


def holder_of(paper: Node, node: Node) -> Node | None:
    """The element inside `paper` that holds `node` directly."""
    return next((candidate for candidate in paper.walk() if any(child is node for child in candidate.children)), None)


def visible_text(node: Node):
    """The text a reader sees under `node`, in order, as (text, line): everything but a style sheet."""
    for child in node.children:
        if isinstance(child, Text):
            yield child.data, child.line
        elif child.tag != "style":
            yield from visible_text(child)


class TreeParser(HTMLParser):
    """A page as a tree of `Node`s, each at the line where it starts, with the faults found on the way.

    Like the builder's parser, this is tolerant of what HTML allows to be left out: an end tag
    closes everything opened inside the element it closes. What it does not swallow is an end tag
    that closes nothing, and an element still open at the end of the file."""

    VOID = feed.EditionParser.VOID

    def __init__(self, offset: int = 0) -> None:
        super().__init__(convert_charrefs=True)
        # Named for what it is: HTMLParser keeps an `offset` of its own, the column it is at.
        self.line_offset = offset  # added to every line number: for a fragment of a page
        self.root = Node("[document]", {}, 1 + offset)
        self._stack: list[Node] = [self.root]
        self.problems: list[tuple[int, str]] = []

    def _line(self) -> int:
        return self.getpos()[0] + self.line_offset

    def _add(self, tag: str, attrs) -> Node:
        node = Node(tag, {name: value or "" for name, value in attrs}, self._line())
        self._stack[-1].children.append(node)
        return node

    def handle_starttag(self, tag: str, attrs) -> None:
        node = self._add(tag, attrs)
        if tag not in self.VOID:
            self._stack.append(node)

    def handle_startendtag(self, tag: str, attrs) -> None:
        self._add(tag, attrs)

    def handle_endtag(self, tag: str) -> None:
        line = self._line()
        if tag in self.VOID:
            return
        for index in range(len(self._stack) - 1, 0, -1):
            if self._stack[index].tag == tag:
                del self._stack[index:]
                return
        self.problems.append((line, f"</{tag}> closes nothing: no <{tag}> is open"))

    def handle_data(self, data: str) -> None:
        self._stack[-1].children.append(Text(data, self._line()))

    def close(self) -> None:
        super().close()
        for node in self._stack[1:]:
            self.problems.append((node.line, f"<{node.tag}> is still open at the end of the file"))


def parse_page(text: str, offset: int = 0) -> tuple[Node, list[tuple[int, str]]]:
    parser = TreeParser(offset)
    try:
        parser.feed(text)
        parser.close()
    except Exception as exc:  # HTMLParser rarely raises; a page it cannot swallow is a faulty page
        parser.problems.append((parser._line(), f"the page could not be read as HTML: {type(exc).__name__}"))
    return parser.root, parser.problems


# ----------------------------------------------------------------------------------------------
# The report.


@dataclass
class Finding:
    kind: str  # what part of the contract
    message: str
    line: int | None = None

    def __str__(self) -> str:
        return f"line {self.line}: {self.message}" if self.line else self.message


@dataclass
class Report:
    """Every problem found, grouped by the file it is in, in the order a reader meets the files."""

    findings: dict[str, list[Finding]] = field(default_factory=dict)

    def add(self, file: str, kind: str, message: str, line: int | None = None) -> None:
        self.findings.setdefault(file, []).append(Finding(kind, message, line))

    def __len__(self) -> int:
        return sum(len(found) for found in self.findings.values())

    def render(self, root: Path) -> str:
        if not self.findings:
            return ""
        out = []
        for file, found in self.findings.items():
            out.append(file)
            kinds: dict[str, list[Finding]] = {}
            for item in found:
                kinds.setdefault(item.kind, []).append(item)
            for kind, items in kinds.items():
                out.append(f"  {kind}")
                out.extend(f"    {item}" for item in items)
        out.append(f"{len(self)} problem(s) in {len(self.findings)} file(s) under {root}")
        return "\n".join(out)


# ----------------------------------------------------------------------------------------------
# One edition.


@dataclass(frozen=True)
class Lead:
    headline: str
    dek: str


def outside(value: str) -> bool:
    """Whether a reference points away from the repository: a URL scheme, or a scheme-relative `//`."""
    return value.startswith("//") or bool(SCHEME.match(value))


def reference(value: str) -> str:
    """A reference without the `./` a relative link may carry, and without its query and fragment."""
    return norm(value).removeprefix("./").split("#", 1)[0].split("?", 1)[0]


def resolves(root: Path, value: str, ids: set[str]) -> str | None:
    """Why a relative reference does not resolve inside the repository; None when it does.

    A reference to this page (`#part`, or just `#`) needs an element with that id, if it names one.
    Anything else names a file, which must be in the repository: a directory counts only with an
    index.html in it."""
    target = reference(value)
    if not target:
        fragment = norm(value).partition("#")[2]
        return None if not fragment or fragment in ids else f'no element has the id "{fragment}"'
    path = root / target
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        return f'"{target}" leaves the repository'
    if not path.exists():
        return f'"{target}" is not a file in the repository'
    if path.is_dir() and not (path / "index.html").is_file():
        return f'"{target}" is a directory without an index.html'
    return None


def is_placeholder(text: str) -> str | None:
    """The placeholder a piece of text holds, if it is one: a template marker or filler anywhere, or a
    few words that are little more than "coming soon"."""
    lowered = text.casefold()
    for marker in PLACEHOLDER_MARKERS:
        if marker in lowered:
            return marker
    stripped = norm(text).strip(" .!:;\"'").casefold()
    if len(stripped.split()) <= PLACEHOLDER_WORDS:
        for phrase in PLACEHOLDER_PHRASES:
            if phrase in stripped:
                return phrase
    return None


def check_placeholders(report: Report, file: str, doc: Node) -> None:
    for text, line in visible_text(doc):
        placeholder = is_placeholder(text)
        if placeholder is not None:
            report.add(file, "placeholders", f'the page still holds "{placeholder}": text that was meant to be replaced', line)


def check_style(report: Report, file: str, css: str, line: int, root: Path, ids: set[str]) -> None:
    """A style sheet or a style attribute that stays inside the page. What is commented out is not style."""
    css = CSS_COMMENT.sub("", css)
    lowered = css.lower()
    if "@import" in lowered:
        report.add(file, "style", "the style sheet imports another with @import; the paper's style is inline", line)
    for code in CSS_CODE:
        if code in lowered:
            report.add(file, "style", f"the style sheet holds {code!r}, which runs or binds script", line)
    for _, url in CSS_URL.findall(css):
        url = url.strip()
        if url.startswith("data:"):
            continue
        if outside(url):
            report.add(file, "style", f"the style sheet loads {url} from outside the paper", line)
            continue
        problem = resolves(root, url, ids)
        if problem:
            report.add(file, "style", f"the style sheet's url({url}): {problem}", line)


def is_index_link(href: str) -> bool:
    """Whether an href is the archive index: `index.html`, with or without a leading `./`, a query or a fragment."""
    return reference(href) == feed.INDEX_FILE


def check_edition(path: Path, day: dt.date, root: Path, report: Report) -> Lead | None:
    """One edition against the shape; its lead when the lead could be read."""
    file = path.name
    doc, problems = parse_page(path.read_text(encoding="utf-8", errors="replace"))
    for line, message in problems:
        report.add(file, "structure", message, line)

    title = doc.first("title")
    wanted = f"{PAPER} — {long_date(day)}"
    if title is None:
        report.add(file, "masthead", f"the page has no <title>; it should be {wanted}")
    elif title.text() != wanted:
        report.add(file, "masthead", f"the <title> is \"{title.text()}\"; it should be \"{wanted}\"", title.line)

    papers = doc.find_all("article", "paper")
    if len(papers) != 1:
        report.add(file, "structure", f"the page must hold exactly one <article class=\"paper\">; it holds {len(papers)}",
                   papers[0].line if papers else None)
        if not papers:
            return None
    paper = papers[0]

    masthead = paper.first("header", "masthead")
    if masthead is None:
        report.add(file, "masthead", "the paper has no <header class=\"masthead\">")
    else:
        heading = masthead.first("h1")
        if heading is None:
            report.add(file, "masthead", "the masthead has no <h1>", masthead.line)
        elif fold(heading.text()) != PAPER:
            report.add(file, "masthead", f"the masthead's <h1> is \"{heading.text()}\"; it should be \"{PAPER}\"", heading.line)
        dateline = masthead.first(cls="dateline")
        if dateline is None:
            report.add(file, "masthead", "the masthead has no dateline: an element of class \"dateline\"", masthead.line)
        else:
            text = fold(dateline.text())
            line = dateline.line
            if long_date(day) not in text:
                report.add(file, "masthead", f"the dateline does not name the edition's date, {long_date(day)}", line)
            named = WEEKDAY.search(text)
            if named and text[named.start():named.end() + len(long_date(day))] != full_date(day):
                report.add(file, "masthead", f"the dateline names a weekday that does not go with the date; it should read {full_date(day)}", line)
            if "UTC" not in text:
                report.add(file, "masthead", "the dateline gives no window in UTC", line)
            if "Rob's GitHub" not in text:
                report.add(file, "masthead", "the dateline does not name Rob's GitHub", line)
            if not re.search(r"\b\d{4}-\d{2}-\d{2}\b", text):
                report.add(file, "masthead", "the dateline gives no date for the bookmarks' source", line)

    # The lead: its kicker, its one headline, its dek, in that order.
    lead: Lead | None = None
    leads = paper.find_all("article", "lead")
    if len(leads) != 1:
        report.add(file, "lead", f"the paper must hold exactly one <article class=\"lead\">; it holds {len(leads)}",
                   leads[0].line if leads else None)
    else:
        story = leads[0]
        kicker = story.first("p", "kicker")
        headlines = story.find_all("h2")
        deks = story.find_all("p", "dek")
        if len(headlines) != 1:
            report.add(file, "lead", f"the lead must hold exactly one <h2>, its headline; it holds {len(headlines)}",
                       headlines[0].line if headlines else story.line)
        if len(deks) != 1:
            report.add(file, "lead", f"the lead must hold exactly one <p class=\"dek\">; it holds {len(deks)}",
                       deks[0].line if deks else story.line)
        if kicker is None:
            report.add(file, "lead", "the lead has no <p class=\"kicker\">", story.line)
        if len(headlines) == 1 and len(deks) == 1:
            headline, dek = headlines[0], deks[0]
            if not headline.text():
                report.add(file, "lead", "the headline is empty", headline.line)
            if not dek.text():
                report.add(file, "lead", "the dek is empty", dek.line)
            order = [node.line for node in (kicker, headline, dek) if node is not None]
            if order != sorted(order):
                report.add(file, "lead", "the lead holds its kicker, headline and dek out of order", story.line)
            if headline.text() and dek.text():
                lead = Lead(headline.text(), dek.text())

    # The sections, in order, each in its own element, none of them empty. The paper's section headings
    # are its <h2>s that are not the lead's; they must be the expected ones, each once, in the expected order.
    expected = list(SECTIONS) + [EDITOR_NOTE]
    lead_headlines = leads[0].find_all("h2") if leads else []
    titled = [(node, fold(node.text())) for node in paper.find_all("h2") if not any(node is h for h in lead_headlines)]
    found = [text for _, text in titled]
    for wanted_title in expected:
        if wanted_title not in found:
            report.add(file, "sections", f'no section is headed "{wanted_title}"')
    unique = list(dict.fromkeys(found))
    if [text for text in unique if text in expected] != [text for text in expected if text in unique]:
        report.add(file, "sections", "the sections are out of order; the paper runs: " + "; ".join(found))
    by_title: dict[str, Node] = {}
    for node, text in titled:
        if text not in expected:
            report.add(file, "sections", f'"{text}" is not a section of the paper', node.line)
        elif text in by_title:
            report.add(file, "sections", f'"{text}" is headed twice, at lines {by_title[text].line} and {node.line}; a section is headed once', node.line)
        else:
            by_title[text] = node
    for title_text, node in by_title.items():
        holder = holder_of(paper, node)
        if holder is None:
            continue
        if title_text == EDITOR_NOTE:
            right = holder.tag == "aside" and holder.has_class("editor-note")
            where = '<aside class="editor-note">'
        else:
            right = holder.tag == "section" or (holder.tag == "article" and holder.has_class("story"))
            where = "a <section> or an <article class=\"story\">"
        if not right:
            report.add(file, "sections", f'"{title_text}" sits in <{holder.tag}>; it belongs in {where}', node.line)
        if not holder.text(without=(node,)):
            report.add(file, "sections", f'"{title_text}" is empty: a section with nothing to say says so in a line', node.line)

    numbers = by_title.get(ROB_NUMBERS)
    if numbers is not None:
        holder = holder_of(paper, numbers)
        boxes = holder.find_all("div", "numbers") if holder is not None else []
        if len(boxes) != 1:
            report.add(file, "sections", f'"{ROB_NUMBERS}" must hold exactly one <div class="numbers">; it holds {len(boxes)}', numbers.line)
        else:
            if boxes[0].first("h3") is None:
                report.add(file, "sections", "the numbers box has no <h3> to title it", boxes[0].line)
            if boxes[0].first("ul") is None or not boxes[0].find_all("li"):
                report.add(file, "sections", "the numbers box holds no list of figures", boxes[0].line)

    bookmarks = by_title.get("From the Bookmarks")
    if bookmarks is not None:
        holder = holder_of(paper, bookmarks)
        names = [fold(node.text()) for node in holder.find_all("h3")] if holder is not None else []
        for name in BOOKMARK_THREADS:
            if name not in names:
                report.add(file, "sections", f'From the Bookmarks has no subsection "{name}"', bookmarks.line)

    # The footer links the index.
    footers = paper.find_all("footer")
    if len(footers) != 1:
        report.add(file, "footer", f"the paper must hold exactly one <footer>; it holds {len(footers)}", footers[0].line if footers else None)
    elif not any(is_index_link(a.attrs.get("href", "")) for a in footers[0].find_all("a")):
        report.add(file, "footer", f"the footer does not link {feed.INDEX_FILE}", footers[0].line)

    # Nothing that runs, frames, takes input or loads from elsewhere; every reference resolves.
    ids = {node.attrs["id"] for node in doc.walk() if node.attrs.get("id")}
    for node in doc.walk():
        line = node.line
        if node.tag in FORBIDDEN:
            report.add(file, "forbidden", f"the page holds <{node.tag}>, {FORBIDDEN[node.tag]}: the paper is a self-contained page of text", line)
        for name in node.attrs:
            if name.lower().startswith("on"):
                report.add(file, "forbidden", f'<{node.tag} {name}> is an event handler: it runs script, and the paper is a self-contained page of text', line)
        if "http-equiv" in node.attrs:
            report.add(file, "forbidden", f'<meta http-equiv="{node.attrs["http-equiv"]}"> has no place in the paper', line)
        if "ping" in node.attrs:
            report.add(file, "forbidden", "a ping attribute reports back where a link was followed", line)
        loading = node.tag == "link" and bool(LOADING.intersection(node.attrs.get("rel", "").lower().split()))
        if loading:
            report.add(file, "forbidden", f'<link rel="{node.attrs["rel"]}"> loads {node.attrs.get("href") or "nothing"}; the paper\'s style is inline', line)
        if "style" in node.attrs:
            check_style(report, file, node.attrs["style"], line, root, ids)
        if node.tag == "style":
            check_style(report, file, "".join(data for data, _ in node.texts()), line, root, ids)
        references = [(name, node.attrs[name]) for name in RESOURCES if node.attrs.get(name)]
        href = node.attrs.get("href")
        if href and node.tag not in NO_LOAD and not (node.tag == "link" and outside(href)):
            references.append(("href", href))  # <use>, <image>, and a <link> to something in the repository
        for name, value in references:
            for candidate in [reference(part) for part in value.split(",") if part.strip()]:
                if not candidate:
                    continue
                if candidate.startswith("data:"):
                    continue
                if outside(candidate):
                    report.add(file, "external", f'<{node.tag} {name}="{value.strip()}"> loads it from outside the paper', line)
                    break  # one report for the attribute, with its value as written
                problem = resolves(root, candidate, ids)
                if problem:
                    report.add(file, "links", f'<{node.tag} {name}="{candidate}"> does not resolve: {problem}', line)
        if node.tag == "a" and href:
            scheme = SCHEME.match(norm(href))
            if scheme and scheme.group(0)[:-1].lower() not in ANCHOR_SCHEMES:
                report.add(file, "links", f'<a href="{norm(href)}"> is a link the page cannot follow', line)
            elif not scheme and not outside(href):
                problem = resolves(root, href, ids)
                if problem:
                    report.add(file, "links", f'<a href="{norm(href)}"> does not resolve: {problem}', line)

    check_placeholders(report, file, doc)
    return lead


# ----------------------------------------------------------------------------------------------
# The index and the feed.


def check_index(root: Path, leads: dict[dt.date, Lead | None], days: list[dt.date], report: Report) -> None:
    file = feed.INDEX_FILE
    path = root / file
    text = path.read_text(encoding="utf-8", errors="replace")
    doc, problems = parse_page(text)
    for line, message in problems:
        report.add(file, "structure", message, line)

    link_problem = feed.autodiscovery_problem(root)
    if link_problem:
        # The builder names the index by its path; the report already names the file.
        report.add(file, "feed link", link_problem.replace(f"{root / file}", file, 1))

    starts, ends = text.count(START), text.count(END)
    for marker, count in ((START, starts), (END, ends)):
        if count != 1:
            report.add(file, "markers", f"the index must hold the marker {marker} exactly once; it holds it {count} times")
    entries: list[Node] = []
    if starts == 1 and ends == 1:
        start, end = text.index(START), text.index(END)
        if start >= end:
            report.add(file, "markers", "the START marker comes after the END marker")
        else:
            start_line, end_line = text[:start].count("\n") + 1, text[:end].count("\n") + 1
            first_line = text[: start + len(START)].count("\n") + 1
            fragment, fragment_problems = parse_page(text[start + len(START): end], first_line - 1)
            for line, message in fragment_problems:
                report.add(file, "structure", message, line)
            entries = fragment.find_all("li", "edition")
            # The page and the fragment are two parses, so entries are told apart by where they are.
            stray = [node for node in doc.find_all("li", "edition") if not start_line <= node.line <= end_line]
            for node in stray:
                report.add(file, "markers", "this edition entry is outside the insertion markers; a new edition goes directly below the START marker", node.line)

    listed: list[tuple[dt.date, Node]] = []
    for entry in entries:
        line = entry.line
        link = entry.first("a")
        match = feed.EDITION_NAME.match(reference(link.attrs.get("href", ""))) if link is not None else None
        if link is None or match is None:
            report.add(file, "entries", 'an entry has no link to an edition file, <a href="YYYY-MM-DD.html">', line)
            continue
        try:
            day = dt.date(*(int(part) for part in match.groups()))
        except ValueError:
            report.add(file, "entries", f"the entry links {match.group(0)}, which is not a calendar date", link.line)
            continue
        listed.append((day, entry))
        heading = entry.first("h3")
        date = entry.first("p", "edition-date")
        dek = entry.first("p", "dek")
        if heading is None or heading.first("a") is None:
            report.add(file, "entries", f"the entry for {day.isoformat()} has no <h3> holding the headline's link", line)
        if date is None:
            report.add(file, "entries", f"the entry for {day.isoformat()} has no <p class=\"edition-date\">", line)
        elif date.text() != full_date(day):
            report.add(file, "entries", f"the entry's date is \"{date.text()}\"; it should be \"{full_date(day)}\"", date.line)
        if dek is None:
            report.add(file, "entries", f"the entry for {day.isoformat()} has no <p class=\"dek\">", line)
        lead = leads.get(day)
        if lead is not None:
            if heading is not None and heading.text() != lead.headline:
                report.add(file, "entries", f"the entry's headline is \"{heading.text()}\"; the lead of {day.isoformat()}.html reads \"{lead.headline}\"", heading.line)
            if dek is not None and dek.text() != lead.dek:
                report.add(file, "entries", f"the entry's dek differs from the dek of {day.isoformat()}.html", dek.line)

    seen: set[dt.date] = set()
    for day, entry in listed:
        if day in seen:
            report.add(file, "entries", f"{day.isoformat()}.html is listed twice", entry.line)
        seen.add(day)
        if day not in days:
            report.add(file, "entries", f"{day.isoformat()}.html is listed, but there is no such edition", entry.line)
    for day in days:
        if day not in seen:
            report.add(file, "entries", f"the index does not list {day.isoformat()}.html")
    order = [day for day, _ in listed]
    if order != sorted(set(order), reverse=True) and len(set(order)) == len(order):
        first_wrong = next(index for index in range(1, len(order)) if order[index] > order[index - 1])
        report.add(file, "entries", f"{order[first_wrong].isoformat()} is listed above {order[first_wrong - 1].isoformat()}: editions are newest first",
                   listed[first_wrong][1].line)
    if days and doc.first("li", EMPTY_STATE) is not None:
        node = doc.first("li", EMPTY_STATE)
        report.add(file, "entries", "the \"coming soon\" item is still here; the first edition removes it", node.line)

    ids = {node.attrs["id"] for node in doc.walk() if node.attrs.get("id")}
    for node in doc.walk():
        for name in ("href", "src"):
            value = node.attrs.get(name)
            if not value or outside(value) or SCHEME.match(value):
                continue
            problem = resolves(root, value, ids)
            if problem:
                report.add(file, "links", f'<{node.tag} {name}="{norm(value)}"> does not resolve: {problem}', node.line)
    if days:  # with no edition yet, the index rightly says the first is coming
        check_placeholders(report, file, doc)


def check_feed(root: Path, leads: dict[dt.date, Lead | None], days: list[dt.date], report: Report) -> None:
    file = feed.FEED_FILE
    path = root / file
    try:
        tree = ET.parse(path)
    except ET.ParseError as exc:
        report.add(file, "feed", f"the feed is not well-formed XML: {exc}")
        return
    except (OSError, ValueError) as exc:
        report.add(file, "feed", f"the feed could not be read: {exc}")
        return
    document = tree.getroot()
    if document.tag != f"{ATOM}feed":
        report.add(file, "feed", f"the root element is <{document.tag}>; an Atom feed's is <feed> in the Atom namespace")
        return
    for tag, wanted in (("title", PAPER), ("id", feed.SITE_URL)):
        found = document.findtext(f"{ATOM}{tag}")
        if found is None:
            report.add(file, "feed", f"the feed has no <{tag}>; it should be \"{wanted}\"")
        elif found != wanted:
            report.add(file, "feed", f"the feed's <{tag}> is \"{found}\"; it should be \"{wanted}\"")

    urls = {feed.edition_url(day): day for day in days}
    seen: dict[dt.date, int] = {}
    order: list[dt.date] = []
    for entry in document.findall(f"{ATOM}entry"):
        links = [link for link in entry.findall(f"{ATOM}link") if link.get("type", "text/html") == "text/html"]
        href = links[0].get("href", "") if links else ""
        title = norm("".join(entry.find(f"{ATOM}title").itertext())) if entry.find(f"{ATOM}title") is not None else ""
        day = urls.get(href)
        if day is None:
            report.add(file, "feed", f'the entry "{title}" links to {href or "nothing"}, which is no edition of this repository')
            continue
        seen[day] = seen.get(day, 0) + 1
        order.append(day)
        lead = leads.get(day)
        if lead is None:
            continue
        if title != lead.headline:
            report.add(file, "feed", f'the entry for {day.isoformat()} is titled "{title}"; the lead reads "{lead.headline}"')
        summary = entry.find(f"{ATOM}summary")
        if summary is None:
            report.add(file, "feed", f"the entry for {day.isoformat()} has no <summary>; the lead's dek is its summary")
        elif norm("".join(summary.itertext())) != lead.dek:
            report.add(file, "feed", f"the summary of the entry for {day.isoformat()} differs from the dek of its lead")
    for day, count in seen.items():
        if count > 1:
            report.add(file, "feed", f"{day.isoformat()} has {count} entries")
    for day in days:
        if day not in seen:
            report.add(file, "feed", f"the feed has no entry for {day.isoformat()}.html")
    if order != sorted(order, reverse=True):
        report.add(file, "feed", "the entries are not newest first")


# ----------------------------------------------------------------------------------------------
# The command.


def check(root: Path, skip_feed: bool = False) -> Report:
    """Everything that is wrong with the editions, the index and the feed under `root`; with
    `skip_feed`, the editions and the index only."""
    report = Report()
    days, warnings = feed.edition_days(root)
    for warning in warnings:
        report.add(Path(warning.split(" ", 1)[0]).name, "editions", warning)
    days.sort(reverse=True)
    leads: dict[dt.date, Lead | None] = {}
    for day in sorted(days):  # oldest first: the order a reader meets them
        leads[day] = check_edition(root / f"{day.isoformat()}.html", day, root, report)
    if not (root / feed.INDEX_FILE).is_file():
        report.add(feed.INDEX_FILE, "index", f"{feed.INDEX_FILE} is missing: the archive index lists every edition")
    else:
        check_index(root, leads, days, report)
    if not skip_feed:  # before a push, the workflow has not rebuilt the feed for the new edition yet
        if not (root / feed.FEED_FILE).is_file():
            report.add(feed.FEED_FILE, "feed", f"{feed.FEED_FILE} is missing: run `python3 scripts/build_feed.py` and commit the result")
        else:
            check_feed(root, leads, days, report)
    # The report reads in the order a reader meets the files: editions, then the index, then the feed.
    report.findings = {name: report.findings[name] for name in sorted(report.findings,
                      key=lambda name: (0, name) if feed.EDITION_NAME.match(name) else (1 if name == feed.INDEX_FILE else 2, name))}
    return report


def summarize(days: list[dt.date], feed_checked: bool = True) -> str:
    listed = "the index lists each newest first with its headline and dek"
    if not days:
        return "no edition yet; the index and the feed are in order" if feed_checked else "no edition yet; the index is in order"
    span = days[0].isoformat() if len(days) == 1 else f"{days[-1].isoformat()} to {days[0].isoformat()}"
    count = f"{len(days)} edition{'s' if len(days) != 1 else ''}"
    if feed_checked:
        return f"OK: {count} ({span}); {listed}, and {feed.FEED_FILE} carries each"
    return f"OK: {count} ({span}); {listed}; {feed.FEED_FILE} was not checked"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=f"Check the editions, the index and the feed of {PAPER} against the paper's shape.")
    parser.add_argument("--check", action="store_true", required=True,
                        help="the only mode: write nothing, and exit 1 when something is wrong")
    parser.add_argument("--skip-feed", action="store_true",
                        help="leave feed.xml out: before a push, the workflow has not rebuilt it for the new edition yet")
    parser.add_argument("--root", type=Path, default=feed.default_root(),
                        help="the directory holding the editions (default: the repository this script is in)")
    args = parser.parse_args(argv)
    root: Path = args.root
    if not root.is_dir():
        print(f"error: {root} is not a directory", file=sys.stderr)
        return 2
    report = check(root, skip_feed=args.skip_feed)
    if report.findings:
        print(report.render(root), file=sys.stderr)
        return 1
    days, _ = feed.edition_days(root)
    print(summarize(sorted(days, reverse=True), not args.skip_feed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
