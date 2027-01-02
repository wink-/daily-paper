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

An edition comes in one of two layouts. From 2026-12-21 on it is a brief, `<article class="paper"
data-layout="brief">`: the paper's style sheet (`templates/edition-brief.css`) inlined whole; a
header with a table of contents, links to the archive and the feed, and a ribbon of figures copied
from the numbers boxes; the lead; then the sections Signals for us; Anomaly Watch and Vercel
Watch, each with its numbers box, its table of active repositories and its five groups; Rob's
GitHub with its numbers box, its table and its four groups; From the Bookmarks, with three to five
themes and one digest entry for every card of the archive, the source's claim apart from our read;
  a theme cites two distinct cards of the ledger, or the one card when the archive holds one;
Lab angles: try next; and the Editor's Note. From 2026-12-22 on a brief also holds Laravel Watch,
after Vercel Watch and with the same numbers box, table of active repositories and five groups; from
2026-12-29 on it also holds Nightly Blood, after Rob's GitHub: the night's free-agent experiment as
one showcase card — a title, what it is, its use case and a pitch for taking it further, why it's
wild, and the experiment, its date and the Blood version in its source line — or, when nothing
landed, one quiet line and no card; the brief of 2026-12-21 is held to the shape it was written in.
From 2026-12-30 on, the Vercel and Laravel halves count a curated watchlist (`watchlist.json`), and
their numbers boxes and headings say so; the editions before keep the full-organization wording.
The two editions before the brief keep the earlier layout, and are still held to it.

From 2026-12-30 on, a try item's Test badge is a button that copies the item's editor-authored test
prompt to the clipboard: the prompt sits in a hidden `<pre class="test-prompt" id="try-N-prompt">`
the button names, a status span announces the copy, and the page's one `<script>` is
`templates/edition-brief.js` inlined whole. The checker holds the script's bytes to the file's,
admits a button only in that exact copy-test shape, and keeps every other button and script
forbidden. From that day a brief's `<style>` is the style sheet as the repository holds it; the
briefs before it may carry the sheet an earlier revision of the file gave them, named in
`BRIEF_CSS_HISTORY` by the sha256 of its bytes.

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
from collections import Counter
import datetime as dt
from dataclasses import dataclass, field
import hashlib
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

# The brief, the layout of every edition from this date on. The editions before it keep the earlier
# layout, and are still held to it.
BRIEF_SINCE = dt.date(2026, 12, 21)
BRIEF_LAYOUT = "brief"
BRIEF_CSS = Path("templates") / "edition-brief.css"  # inlined whole into every brief
VERCEL = ("Next.js, Turborepo & AI SDK", "Releases & PRs", "Tools & Libraries", "Leading edge for us", "What to Watch")
# Laravel Watch, the third organization, joined the brief on LARAVEL_SINCE: a brief dated that day or after
# holds its section after Vercel Watch, and the brief before it is still held to the shape it was written in.
LARAVEL = ("Framework & Core Packages", "Releases & PRs", "Tools & Libraries", "For our Laravel app", "What to Watch")
LARAVEL_SINCE = dt.date(2026, 12, 22)
BRIEF_SECTIONS = ("Signals for us", "Anomaly Watch", "Vercel Watch", "Rob's GitHub", "From the Bookmarks", "Lab angles: try next")
BRIEF_IDS = {"Signals for us": "signals", "Anomaly Watch": "anomaly", "Vercel Watch": "vercel", "Rob's GitHub": "rob",
             "From the Bookmarks": "bookmarks", "Lab angles: try next": "try-next"}
LARAVEL_BRIEF_IDS = {"Signals for us": "signals", "Anomaly Watch": "anomaly", "Vercel Watch": "vercel", "Laravel Watch": "laravel",
                     "Rob's GitHub": "rob", "From the Bookmarks": "bookmarks", "Lab angles: try next": "try-next"}
# Nightly Blood, the nightly free-agent experiment's showcase card, joined the brief on NIGHTLY_SINCE: a brief dated
# that day or after holds its section after Rob's GitHub, and the briefs before it are still held to the shape they
# were written in. The section holds one card, or the quiet line a night without an experiment says.
NIGHTLY_SINCE = dt.date(2026, 12, 29)
NIGHTLY_BRIEF_IDS = {"Signals for us": "signals", "Anomaly Watch": "anomaly", "Vercel Watch": "vercel", "Laravel Watch": "laravel",
                     "Rob's GitHub": "rob", "Nightly Blood": "nightly", "From the Bookmarks": "bookmarks",
                     "Lab angles: try next": "try-next"}
# The curated watchlist: from WATCHLIST_SINCE on, a brief's Vercel and Laravel halves count the repositories
# `watchlist.json` tracks — the organization's names there plus every public repository of the organization created
# on or after its `track_new_since` — and their boxes and headings say so: the box's first line counts curated
# repositories, new since and pushed, the heading counts tracked repositories. Anomaly stays organization-wide, and
# the editions before that date keep the full-organization wording they were written with.
WATCHLIST_SINCE = dt.date(2026, 12, 30)
WATCHLIST_ORGS = ("vercel", "laravel")  # the halves read from watchlist.json; Anomaly is read organization-wide
# The copy-test badge: from TEST_PROMPT_SINCE on, a try item's Test badge is a button that copies the item's
# editor-authored test prompt — held in the hidden `<pre class="test-prompt">` the button names, announced in the
# item's status span — and the page's one `<script>` is TEST_PROMPT_JS inlined whole, byte for byte. Any other
# button and any other script stay forbidden.
TEST_PROMPT_SINCE = dt.date(2026, 12, 30)
TEST_PROMPT_JS = Path("templates") / "edition-brief.js"
TEST_PROMPT_ID = re.compile(r"^try-\d+-prompt$")
TEST_PROMPT_LEN = (400, 6000)  # a complete, standalone task brief, in characters
TEST_PROMPT_MARKERS = ("{{", "}}", "todo", "tbd", "<title>", "lorem ipsum")  # a prompt is finished, not a form
TEST_PROMPT_PRIVATE = ("/home/", "/tmp/", "~/", "workspaces/", "ses_", "aut_")  # nothing of the machine it was written on
# A count of versions compared with a reference ("five versions behind", "seven releases since"): from
# VERSION_REFERENCE_SINCE on, the comparative carries the reference version, major.minor.patch, right after it —
# the shape the checker can hold the count to without the release list. The editions before keep the wording
# they were written with.
VERSION_REFERENCE_SINCE = dt.date(2027, 1, 2)
# Inference in the Nightly Blood card's pitch: from NIGHTLY_INFERENCE_SINCE on, wording inside `<p class="pitch">`
# that attributes a next step to the experiment's docs ("the docs point at", "the docs propose", "the README
# suggests", "the experiment proposes") is reported unless the same paragraph carries an explicit "ours" marker.
# The checker reads only the edition, not the experiment's docs, so it cannot verify whether the docs propose a
# step; it holds the text to marking our inference as ours. The 2027-01-02 edition is corrected on a separate branch,
# so the rule applies from 2027-01-03 on and leaves the editions before it as written.
NIGHTLY_INFERENCE_SINCE = dt.date(2027, 1, 3)
# The style sheets briefs were built with, by the revision of the style file that gave them: (first day, last day,
# sha256 of the sheet's bytes). An edition before TEST_PROMPT_SINCE may carry one of these; from TEST_PROMPT_SINCE
# on, the `<style>` is `templates/edition-brief.css` as the repository holds it, byte for byte.
BRIEF_CSS_HISTORY = (
    (dt.date(2026, 12, 21), dt.date(2026, 12, 29), "bba36447430eda2762e90d1ae2ea6e0068f4efa9aa078eff8d69e2a1a9caade7"),
)
ORGANIZATIONS = (  # the section title, the GitHub organization it covers, what its numbers box names, its groups
    ("Anomaly Watch", "anomalyco", "Anomaly", tuple(f"Anomaly Watch — {name}" for name in ANOMALY)),
    ("Vercel Watch", "vercel", "Vercel", tuple(f"Vercel Watch — {name}" for name in VERCEL)),
    ("Laravel Watch", "laravel", "Laravel", tuple(f"Laravel Watch — {name}" for name in LARAVEL)),
)
ROB_GROUPS = tuple(f"Rob's GitHub — {name}" for name in ROB)
BOOKMARK_GROUPS = ("Themes", "Every card", "Threads to Watch")
VERDICTS = ("test", "watch", "adopt", "park")  # what a card is to us, most useful first: the order of the ledger
VERDICT_WORDS = {"test": "Test", "watch": "Watch", "adopt": "Adopt", "park": "Park"}
KINDS = ("tool", "release", "benchmark", "how-to", "showcase", "opinion", "news", "list", "pricing", "hardware", "off-topic")
KIND_RANK = {"tool": 0, "release": 0, "benchmark": 0, "how-to": 1, "showcase": 1, "opinion": 2, "news": 2, "list": 2,
             "pricing": 3, "hardware": 3, "off-topic": 3}  # a thing one can run outranks a thing one reads about
TAGS = ("agents", "computer-use", "worktrees", "opencode", "rune", "baku", "blood", "rattle", "vercel", "laravel", "models",
        "web", "mobile", "3d", "trading", "homestead", "career")
SIGNAL_KINDS = ("convergence", "use", "motion", "price", "number")  # what makes a signal worth tracking
EFFORTS = ("S", "M", "L")
SIGNALS = (3, 5)  # how many a brief holds, at least and at most
SIGNAL_WORDS = 40
THEMES = (3, 5)
TRIES = (0, 2)  # a brief proposes at most two tests
KPIS = (4, 8)
LEDGER_COLUMNS = 7
GIST_WORDS = 14
ANGLE_WORDS = 12
WATCH_RECHECK_SINCE = dt.date(2026, 12, 26)  # from this edition on, every Watch row's angle says its "re-check when"
CARD_ID = re.compile(r"^bm-(\d{2,})$")
WHOLE_NUMBER = re.compile(r"\d+")
TABLE_CELL = re.compile(r"(\d+|-|–|—)")
PICTURE = "\N{FRAME WITH PICTURE}"
PLAY = "\N{BLACK RIGHT-POINTING TRIANGLE}"
DASH = "\N{EM DASH}"
NUMBER_WORDS = ("zero", "one", "two", "three", "four", "five")  # a count as a sentence says it
MEDIA = re.compile(r"(?:%s\d*|%s)(?:\s+(?:%s\d*|%s))*|%s" % (PICTURE, PLAY, PICTURE, PLAY, DASH))  # a card's media, as text
STAMP = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:\d{2})")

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


def brief_ids(day: dt.date) -> dict[str, str]:
    """The sections a brief dated `day` holds, in order, each with the id of its element."""
    if day >= NIGHTLY_SINCE:
        return NIGHTLY_BRIEF_IDS
    return LARAVEL_BRIEF_IDS if day >= LARAVEL_SINCE else BRIEF_IDS


def organizations(day: dt.date) -> tuple[tuple[str, str, str, tuple[str, ...]], ...]:
    """The GitHub organizations a brief dated `day` watches, in the order of their sections."""
    return ORGANIZATIONS if day >= LARAVEL_SINCE else ORGANIZATIONS[:2]


def one_each(names: tuple[str, ...]) -> str:
    """"one for Anomaly, one for Vercel and one for Rob's GitHub": what a brief holds for each of `names`."""
    return ", ".join(f"one for {name}" for name in names[:-1]) + f" and one for {names[-1]}"


def either_of(names: tuple[str, ...]) -> str:
    """"Anomaly, Vercel or Rob": the names as a choice."""
    return ", ".join(names[:-1]) + " or " + names[-1]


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
    """The text a reader sees under `node`, in order, as (text, line): everything but a style sheet or the
    page's script, whose code is not prose to hold placeholders to."""
    for child in node.children:
        if isinstance(child, Text):
            yield child.data, child.line
        elif child.tag not in ("style", "script"):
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


RELEASE_ADDRESS = re.compile(r"https://github\.com/[\w.-]+/[\w.-]+/releases(/.*)?")


def outside(value: str) -> bool:
    """Whether a reference points away from the repository: a URL scheme, or a scheme-relative `//`."""
    return value.startswith("//") or bool(SCHEME.match(value))


def reference(value: str) -> str:
    """A reference without the `./` a relative link may carry, and without its query and fragment."""
    return norm(value).removeprefix("./").split("#", 1)[0].split("?", 1)[0]


def resource_urls(name: str, value: str) -> list[str]:
    """The addresses a resource attribute names. One, in every attribute but `srcset`: there each candidate is an
    address followed by its descriptors ("paper.png 1x, paper.png 2x"), and the candidates are separated by commas.
    A data URL holds commas of its own: in one address it is left whole, and in a `srcset` its pieces are joined
    again, up to the space before its descriptor."""
    if name != "srcset":
        return [value.strip()]
    urls, rest = [], value.split(",")
    while rest:
        candidate, rest = rest[0].strip(), rest[1:]
        while candidate.startswith("data:") and len(candidate.split()) < 2 and rest:
            candidate += "," + rest[0].strip()
            rest = rest[1:]
        words = candidate.split()
        if words:
            urls.append(words[0].rstrip(","))
    return urls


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


# A verb of state set directly beside a pull-request link. The checker contacts nothing, so it holds the claim to
# the one word that says the state was read: "merged" in the sentence around it.
STATE_BESIDE_PULL = re.compile(
    r'(?:<a\b[^>]*href="[^"]*/pull/\d+"[^>]*>\s*(?P<in_link>landed|arrived|shipped)\b'          # the verb is the link's own words
    r'|(?P<before_link>landed|arrived|shipped)\b\s*(?=<a\b[^>]*href="[^"]*/pull/\d+")'           # the verb directly before the link
    r'|<a\b[^>]*href="[^"]*/pull/\d+"[^>]*>[^<]*</a>\s*(?P<after_link>landed|arrived|shipped)\b)',  # the verb directly after the link
    re.IGNORECASE)
SENTENCE_EDGE = re.compile(r'[.!?](?=[\s<]|$)|</?(?:p|div|li|h[1-6]|ul|ol|aside|article|section|table|tr|td|th|blockquote|footer|header)\b',
                           re.IGNORECASE)
MERGED_WORD = re.compile(r"\bmerged\b", re.IGNORECASE)


def sentence_of(text: str, start: int, end: int) -> str:
    """The sentence `text[start:end]` sits in, cut at sentence marks and block tags."""
    left = 0
    for edge in SENTENCE_EDGE.finditer(text, 0, start):
        left = edge.end()
    right = SENTENCE_EDGE.search(text, end)
    return text[left:right.start() if right else len(text)]


def check_state_verbs(report: Report, file: str, text: str) -> None:
    """A pull request called "landed", "arrived" or "shipped" right beside its /pull/ link: a claim of state the
    checker can see in the text alone, reported unless the sentence says "merged". A verb with other words, or a
    parenthesis, between it and the link is beyond a text rule; the prompt's own checks carry those."""
    for found in STATE_BESIDE_PULL.finditer(text):
        if MERGED_WORD.search(sentence_of(text, found.start(), found.end())):
            continue
        verb = (found.group("in_link") or found.group("before_link") or found.group("after_link")).lower()
        line = text.count("\n", 0, found.start()) + 1
        report.add(file, "state", f'a pull request is called "{verb}" right beside its /pull/ link; the state is the API\'s to say: '
                   '"merged" with `merged_at` inside the window, or the pull request is opened or proposed', line)


# A count of versions compared with a reference: "five versions behind", "seven releases since", "two trains
# ahead". The checker contacts nothing and reads no release list, so it holds the count to the shape the prompt
# prescribes: the reference version, major.minor.patch, named right after the comparative. A version elsewhere
# in the sentence — the pin the count starts from — does not name the reference.
COMPARATIVE_COUNT = re.compile(
    r"\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|few|several|many)\s+"
    r"(?:versions?|releases?|trains?|pins?)\s+(behind|ahead|since)\b", re.IGNORECASE)
REFERENCE_AFTER = re.compile(
    r"(?:[\s,;:\u2014\u2013-]+|<[^>]+>|\b(?:of|by|the|a|an|at|its|compiler|release|version|pin|train|tag)\b)*"
    r"\d+\.\d+\.\d+")


def check_version_reference(report: Report, file: str, text: str) -> None:
    """A count of versions — five versions behind, seven releases since — whose comparative carries no reference
    version after it, in the sentence: a claim about the release list the checker cannot read, reported unless
    the count names what it is counted against, as "five versions behind 0.0.29" does."""
    for found in COMPARATIVE_COUNT.finditer(text):
        right = SENTENCE_EDGE.search(text, found.end())
        tail = text[found.end(): right.start() if right else len(text)]
        if REFERENCE_AFTER.match(tail):
            continue
        line = text.count("\n", 0, found.start()) + 1
        report.add(file, "version reference",
                   f'a count says "{found.group(0)}" without the version it is counted against: the reference '
                   '(major.minor.patch) is computed from the release list and named right after the comparative, '
                   'as in "five versions behind 0.0.29"', line)


# Wording in a Nightly Blood card's pitch that attributes a next step or proposal to the experiment's docs.
# The checker contacts nothing and reads no experiment docs, so it refuses such wording unless the same paragraph
# carries an explicit "ours" marker separating our inference from what the docs propose.
NIGHTLY_DOCS_NOUN = (
    r"(?:(?:the|its|this|tonight's|the\s+experiment's)\s+)?"
    r"(?:docs|docs'(?:\s+own)?|documentation|readme|project\.md|charter|experiment|evaluation|eval(?:\s+results?)?)"
)
NIGHTLY_DOCS_ATTRIBUTE = re.compile(
    r"\b" + NIGHTLY_DOCS_NOUN + r"\s+"
    r"(?:point(?:s|ed)?\s+(?:at|to|toward(?:s)?)|propose(?:s|d)?|suggest(?:s|ed)?|call(?:s|ed)?\s+for|"
    r"recommend(?:s|ed)?|aim(?:s|ed)?\s+(?:at|for)|plan(?:s|ned)?|outline(?:s|d)?|ask(?:s|ed)?\s+for|"
    r"direct(?:s|ed)?\s+(?:us\s+)?to|name(?:s|d)?\s+as\s+(?:the\s+)?next|set(?:s)?\s+as\s+(?:the\s+)?next)\b"
    r"|\b" + NIGHTLY_DOCS_NOUN + r"(?:'s)?\s+(?:next|future|follow-?up)\s+steps?\b",
    re.IGNORECASE,
)
NIGHTLY_OURS_MARKER = re.compile(
    r"\b(?:our inference|ours to propose|we propose|in our view|our read|our proposal|we suggest)\b|\[ours\]",
    re.IGNORECASE,
)


def check_nightly_inference(report: Report, file: str, section: Node) -> None:
    """A Nightly Blood card's `<p class="pitch">` that attributes a next step to the docs ("the docs point at",
    "the docs propose", "the README suggests", "the experiment proposes") without marking the inference as ours
    in the same paragraph."""
    for pitch in section.find_all("p", "pitch"):
        text = fold(pitch.text())
        if NIGHTLY_OURS_MARKER.search(text):
            continue
        found = NIGHTLY_DOCS_ATTRIBUTE.search(text)
        if found is None:
            continue
        report.add(file, "nightly inference",
                   f'the Nightly Blood pitch attributes "{found.group(0)}" to the docs without marking our inference '
                   'as ours in the same paragraph: write the next step as our own inference, or carry an explicit '
                   '"ours" marker ("our inference", "ours to propose", "we propose", "in our view")', pitch.line)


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


def css_of_history(day: dt.date, css: str) -> bool:
    """Whether a brief of `day` may carry `css` when it is not the style file as the repository holds it: the
    sheet one of the file's earlier revisions gave its editions, named in BRIEF_CSS_HISTORY by the sha256 of
    its bytes. From TEST_PROMPT_SINCE on, only the file as it is held will do."""
    if day >= TEST_PROMPT_SINCE:
        return False
    digest = hashlib.sha256(css.encode("utf-8")).hexdigest()
    return any(first <= day <= last and digest == held for first, last, held in BRIEF_CSS_HISTORY)


def release_address_problem(href: str) -> str | None:
    """Why a link to a release is not a web address: the API path (`/releases/tags/`) or a path that is not a
    tag's page. None for `/releases/tag/TAG`, with a slash in the tag bare or as `%2F`, and for `/releases`."""
    if not RELEASE_ADDRESS.fullmatch(href):
        return None
    rest = href.partition("/releases")[2]
    if not rest:
        return None
    if rest.startswith("/tags/"):
        return "it names a release by the API path (/releases/tags/)"
    if not rest.startswith("/tag/") or rest == "/tag/":
        return "it is not a release's web address"
    # A tag may hold a slash, bare or as %2F: the web answers both, and the earlier editions wrote it bare.
    return None


def is_index_link(href: str) -> bool:
    """Whether an href is the archive index: `index.html`, with or without a leading `./`, a query or a fragment."""
    return reference(href) == feed.INDEX_FILE


def check_legacy_sections(report: Report, file: str, paper: Node, leads: list[Node]) -> None:
    """The sections of an edition in the paper's earlier layout, the two before the brief."""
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


def within(ancestor: Node, node: Node) -> bool:
    """Whether `node` lies under `ancestor`, `ancestor` itself included."""
    return any(candidate is node for candidate in ancestor.walk())


def items_of(node: Node) -> list[Node]:
    """The <li> elements `node` holds directly: a list's own items, not those of a list inside one of them."""
    return [child for child in node.children if isinstance(child, Node) and child.tag == "li"]


def rows_of(node: Node) -> list[Node]:
    """The <tr> elements `node` holds directly."""
    return [child for child in node.children if isinstance(child, Node) and child.tag == "tr"]


def heading_text(node: Node) -> str:
    """A section's title as its heading writes it, without the aside a brief may set to its right."""
    return fold(node.text(without=tuple(node.find_all("small"))))


def text_after(section: Node, heading: Node, group_headings: list[Node]) -> str:
    """The text that follows `heading` inside `section`, up to the next group heading: the title of a numbers
    box is an <h3> too, and it ends nothing."""
    parts: list[str] = []
    collecting = False
    for node in section.walk():
        if node is heading:
            collecting = True
        elif collecting and any(node is other for other in group_headings):
            break
        elif collecting:
            parts.extend(child.data for child in node.children if isinstance(child, Text))
    return norm("".join(parts))


def words(text: str) -> int:
    """How many words a piece of text holds, its labels left out."""
    return len([word for word in norm(text).split() if word not in ("[claim]", "[ours]")])


def split_claim(text: str) -> tuple[str, str]:
    """What a labelled text says the source claims, and what it says we read into it."""
    text = norm(text)
    claim = ours = ""
    if "[claim]" in text:
        claim = text.split("[claim]", 1)[1]
        if "[ours]" in claim:
            claim, ours = claim.split("[ours]", 1)
    elif "[ours]" in text:
        ours = text.split("[ours]", 1)[1]
    return norm(claim), norm(ours)


def cited_cards(node: Node) -> set[int]:
    """The cards of the ledger a piece of the page cites, by their number in the archive."""
    found = set()
    for anchor in node.find_all("a"):
        match = re.match(r"#bm-(\d+)", norm(anchor.attrs.get("href", "")))
        if match:
            found.add(int(match.group(1)))
    return found


def check_angle(report: Report, file: str, item: Node, what: str) -> str | None:
    """A card or a try says what it is to us: in `data-angle`, and in one badge that agrees with it."""
    angle = item.attrs.get("data-angle", "")
    if angle not in VERDICTS:
        report.add(file, "angles", f'{what} says what it is to us in data-angle, one of {", ".join(VERDICTS)}; it says "{angle}"', item.line)
    badges = item.find_all(cls="angle")
    if len(badges) != 1:
        report.add(file, "angles", f'{what} holds one element of class "angle" that names its verdict; it holds {len(badges)}', item.line)
    elif angle in VERDICTS and fold(badges[0].text()) != VERDICT_WORDS[angle]:
        report.add(file, "angles", f'{what} is "{VERDICT_WORDS[angle]}" in data-angle and "{badges[0].text()}" in its badge; the two agree',
                   badges[0].line)
    return angle if angle in VERDICTS else None


def check_nightly(report: Report, file: str, section: Node) -> None:
    """The Nightly Blood section: the night's free-agent experiment as one showcase card, or the quiet line a
    night without one says — never both, never neither. The card's parts are held to their own counts: the spec
    change of 2026-12-29 asks what it is, the use case and the pitch for taking it further, each its own part."""
    lists, quiets = section.find_all("ul", "cards"), section.find_all("p", "quiet")
    if len(lists) > 1:
        report.add(file, "nightly", f'"Nightly Blood" holds at most one <ul class="cards">; it holds {len(lists)}', section.line)
        return
    if not lists:
        if not quiets:
            report.add(file, "nightly", '"Nightly Blood" holds neither a card nor the line a night with no experiment says: one '
                       '<ul class="cards"> of one card, or one <p class="quiet">', section.line)
        elif len(quiets) > 1:
            report.add(file, "nightly", f'"Nightly Blood" holds {len(quiets)} <p class="quiet">; a night with no experiment says so in one',
                       quiets[1].line)
        elif not quiets[0].text():
            report.add(file, "nightly", 'the quiet line of "Nightly Blood" is empty: it says that no experiment landed, in words',
                       quiets[0].line)
        return
    if quiets:
        report.add(file, "nightly", '"Nightly Blood" holds a card and a quiet line together; a night holds one or the other', quiets[0].line)
        return
    items = items_of(lists[0])
    cards = [item for item in items if item.has_class("card")]
    if len(items) != 1 or len(cards) != 1:
        report.add(file, "nightly", f'"Nightly Blood" holds exactly one direct <li class="card">; it holds {len(items)} items, '
                   f"{len(cards)} of them cards", lists[0].line)
        return
    check_nightly_card(report, file, cards[0])


def check_nightly_card(report: Report, file: str, card: Node) -> None:
    """One Nightly Blood card against its parts: a title; at least one plain paragraph of what it is; the optional
    seed; the use case and the pitch for taking it further, one each; why it's wild; and the source line, one each
    and none of them empty."""
    titles = card.find_all("h4")
    if not titles:
        report.add(file, "nightly", "the Nightly Blood card has no <h4> to title it", card.line)
    elif len(titles) > 1:
        report.add(file, "nightly", f"the Nightly Blood card holds {len(titles)} <h4>; it is titled once", titles[1].line)
    elif not titles[0].text():
        report.add(file, "nightly", "the Nightly Blood card's <h4> is empty", titles[0].line)
    plain = [child for child in card.children if isinstance(child, Node) and child.tag == "p"
             and not any(child.has_class(part) for part in ("seed", "use-case", "pitch", "why", "src"))]
    if not any(p.text() for p in plain):
        report.add(file, "nightly", "the Nightly Blood card says what it is in a non-empty <p>; it holds none", card.line)
    seeds = card.find_all("p", "seed")
    if len(seeds) > 1:
        report.add(file, "nightly", f'the Nightly Blood card holds {len(seeds)} <p class="seed">; the seed is told once', seeds[1].line)
    elif seeds and not seeds[0].text():
        report.add(file, "nightly", 'the <p class="seed"> of the Nightly Blood card is empty', seeds[0].line)
    for cls, what in (("use-case", "the use case, who it is for and why"), ("pitch", "the pitch for taking it further")):
        parts = card.find_all("p", cls)
        if not parts:
            report.add(file, "nightly", f'the Nightly Blood card has no <p class="{cls}"> saying {what}', card.line)
        elif len(parts) > 1:
            report.add(file, "nightly", f'the Nightly Blood card holds {len(parts)} <p class="{cls}">; it holds it once', parts[1].line)
        elif not parts[0].text():
            report.add(file, "nightly", f'the <p class="{cls}"> of the Nightly Blood card is empty', parts[0].line)
    whys = card.find_all("p", "why")
    if not whys:
        report.add(file, "nightly", 'the Nightly Blood card has no <p class="why"> saying why it is wild', card.line)
    elif len(whys) > 1:
        report.add(file, "nightly", f'the Nightly Blood card holds {len(whys)} <p class="why">; it says why once', whys[1].line)
    else:
        strongs = whys[0].find_all("strong")
        if not strongs:
            report.add(file, "nightly", 'the <p class="why"> of the Nightly Blood card says why it is wild after a <strong>, '
                       "as <strong>Why it's wild</strong> what makes it stand out", whys[0].line)
        elif not whys[0].text(without=tuple(strongs)):
            report.add(file, "nightly", 'the <p class="why"> of the Nightly Blood card holds a <strong> and nothing after it; '
                       "the text follows it", whys[0].line)
    sources = card.find_all("p", "src")
    if not sources:
        report.add(file, "nightly", 'the Nightly Blood card has no <p class="src"> naming the experiment, its date and the Blood version',
                   card.line)
    elif len(sources) > 1:
        report.add(file, "nightly", f'the Nightly Blood card holds {len(sources)} <p class="src">; it names the experiment once',
                   sources[1].line)
    elif not sources[0].text():
        report.add(file, "nightly", 'the <p class="src"> of the Nightly Blood card is empty', sources[0].line)


def check_try_prompts(report: Report, file: str, doc: Node, root: Path, holders: dict[str, Node]) -> set[Node]:
    """The copy-test shape a brief carries from TEST_PROMPT_SINCE on: the try item's Test badge as the button that
    copies the item's editor-authored test prompt out of the hidden pre the button names; the status span the copy
    announces in; and the page's one `<script>`, TEST_PROMPT_JS inlined whole, byte for byte, with no attributes.
    A button in any other shape, and a `<script>` in any other number or form, is left to the walk that holds the
    self-contained page to itself — this returns the elements that walk may skip: the one sound script and the
    buttons in the exact copy-test shape."""
    exempt: set[Node] = set()
    js_file = root / TEST_PROMPT_JS
    if not js_file.is_file():
        js_file = Path(__file__).resolve().parent.parent / TEST_PROMPT_JS
    scripts = [node for node in doc.walk() if node.tag == "script"]
    if len(scripts) != 1:
        report.add(file, "script", f"a brief from {TEST_PROMPT_SINCE.isoformat()} on holds exactly one inline <script>, "
                   f"{TEST_PROMPT_JS} inlined whole; it holds {len(scripts)}", scripts[0].line if scripts else None)
    else:
        script = scripts[0]
        if script.attrs:
            report.add(file, "script", f'the <script> carries the attributes {", ".join(sorted(script.attrs))}: the helper is '
                       "inlined bare, with no src and no attributes", script.line)
        written = "".join(data for data, _ in script.texts())
        wanted = js_file.read_text(encoding="utf-8") if js_file.is_file() else None
        if wanted is None:
            report.add(file, "script", f"{TEST_PROMPT_JS} is missing, so the page's script cannot be held to it", script.line)
        elif written != wanted:
            first = next((i for i, (a, b) in enumerate(zip(wanted.splitlines(), written.splitlines())) if a != b), 0)
            report.add(file, "script", f"the <script> is not {TEST_PROMPT_JS} as the repository holds it: the page inlines the file "
                       "whole and changes nothing in it", script.line + first)
        else:
            exempt.add(script)
    holder = holders.get("Lab angles: try next")
    lists = holder.find_all("ol", "try-next") if holder is not None else []
    tries = items_of(lists[0]) if lists else []
    for index, item in enumerate(tries, 1):
        ident = f"try-{index}-prompt"
        badges = [node for node in item.find_all("button") if node.has_class("copy-test")]
        pres = [node for node in item.find_all("pre") if node.has_class("test-prompt")]
        shape = ('<button type="button" class="angle test copy-test" data-copy-target="' + ident + '" '
                 'aria-label="Copy the test prompt for this test\'s title">Test</button>')
        if len(badges) != 1:
            report.add(file, "try next", f"try {index} holds exactly one copy-test button, its Test badge: {shape}; it holds {len(badges)}",
                       item.line)
        if len(pres) != 1:
            report.add(file, "try next", f'try {index} holds exactly one <pre class="test-prompt" id="{ident}" hidden> with its test '
                       f"prompt in it; it holds {len(pres)}", item.line)
        if not badges or not pres:
            continue
        button, pre = badges[0], pres[0]
        classes = button.attrs.get("class", "").split()
        target = button.attrs.get("data-copy-target", "")
        if (button.attrs.get("type") != "button" or classes != ["angle", "test", "copy-test"]
                or not TEST_PROMPT_ID.fullmatch(target) or not norm(button.attrs.get("aria-label", ""))):
            report.add(file, "try next", f"try {index}'s Test badge is {shape}", button.line)
        elif target != ident:
            report.add(file, "try next", f"try {index}'s button copies {target}; this item's prompt is {ident}", button.line)
        else:
            exempt.add(button)
        statuses = item.find_all(cls="copy-status")
        if len(statuses) != 1 or statuses[0].attrs.get("aria-live") != "polite":
            report.add(file, "try next", f'try {index} holds one <span class="copy-status" aria-live="polite"></span> beside its button, '
                       f"where the copy announces itself; it holds {len(statuses)}", item.line)
        if pre.attrs.get("hidden") is None:
            report.add(file, "try next", f'try {index}\'s test prompt is not hidden: the <pre class="test-prompt"> carries the hidden '
                       "attribute until a failed copy reveals it", pre.line)
        if pre.attrs.get("id") != ident:
            report.add(file, "try next", f'try {index}\'s prompt pre has the id "{pre.attrs.get("id", "")}"; the shape names it "{ident}", '
                       "the id its button copies", pre.line)
        text = "".join(data for data, _ in pre.texts())
        low, high = TEST_PROMPT_LEN
        if not low <= len(text) <= high:
            report.add(file, "try next", f"try {index}'s test prompt holds {len(text)} characters; it holds {low} to {high}: a complete, "
                       "standalone task brief", pre.line)
        lowered = text.casefold()
        for marker in TEST_PROMPT_MARKERS:
            if marker in lowered:
                report.add(file, "try next", f'try {index}\'s test prompt holds "{marker}": a placeholder, not the finished prompt', pre.line)
        for private in TEST_PROMPT_PRIVATE:
            if private in text:
                report.add(file, "try next", f'try {index}\'s test prompt holds "{private}": the paper is public, and the prompt names '
                           "nothing of the machine it was written on", pre.line)
    return exempt


def check_brief(report: Report, file: str, doc: Node, paper: Node, root: Path, day: dt.date, leads: list[Node]) -> set[Node]:
    """A brief against its shape: its style sheet, its header, its sections and their groups, its numbers,
    its ledger of every bookmark, its signals and its tests. The shape is the one of the brief's date: from
    LARAVEL_SINCE it holds Laravel Watch, after Vercel Watch, and from NIGHTLY_SINCE Nightly Blood, after
    Rob's GitHub. Returns the elements the self-contained-page walk skips: the one sound copy-test script and
    the sound copy-test buttons, from TEST_PROMPT_SINCE on."""
    ids, orgs = brief_ids(day), organizations(day)
    # The style sheet, inlined whole.
    sheets = [node for node in doc.walk() if node.tag == "style"]
    css_file = root / BRIEF_CSS
    if not css_file.is_file():
        css_file = Path(__file__).resolve().parent.parent / BRIEF_CSS
    if len(sheets) != 1:
        report.add(file, "style", f"a brief holds exactly one <style>, the paper's style sheet inlined whole; it holds {len(sheets)}",
                   sheets[0].line if sheets else None)
    elif not css_file.is_file():
        report.add(file, "style", f"{BRIEF_CSS} is missing, so the brief's style cannot be held to it", sheets[0].line)
    else:
        written = "".join(data for data, _ in sheets[0].texts()).strip()
        wanted = css_file.read_text(encoding="utf-8").strip()
        if written != wanted and not css_of_history(day, written):
            first = next((i for i, (a, b) in enumerate(zip(wanted.splitlines(), written.splitlines())) if a != b), 0)
            report.add(file, "style", f"the <style> is not {BRIEF_CSS} as the repository holds it: the editor inlines the file whole "
                       "and changes nothing in it", sheets[0].line + 1 + first)

    # The page's own files for agents, linked from its head.
    alternates = {(norm(node.attrs.get("type", "")), reference(node.attrs.get("href", "")))
                  for node in doc.find_all("link") if "alternate" in node.attrs.get("rel", "").split()}
    for kind, target in (("application/json", f"data/{day.isoformat()}.json"), ("text/markdown", f"{day.isoformat()}.md")):
        if (kind, target) not in alternates:
            report.add(file, "links", f'the head does not link this edition\'s {kind} file: <link rel="alternate" type="{kind}" href="{target}">')

    # The header: a table of contents that reaches every section, the archive and the feed, and the day in numbers.
    masthead = paper.first("header", "masthead")
    bookmark_count = None
    if masthead is not None:
        count = masthead.first(cls="bookmark-count")
        if count is not None and WHOLE_NUMBER.fullmatch(norm(count.text())):
            bookmark_count = norm(count.text())
        held = {reference(a.attrs.get("href", "")) for a in masthead.find_all("a")}
        for wanted_link, what in ((feed.INDEX_FILE, "the archive index"), (feed.FEED_FILE, "the feed")):
            if wanted_link not in held:
                report.add(file, "header", f"the masthead does not link {wanted_link}, {what}", masthead.line)
    tocs = paper.find_all("nav", "toc")
    if len(tocs) != 1:
        report.add(file, "header", f'the brief holds exactly one <nav class="toc">, its table of contents; it holds {len(tocs)}',
                   tocs[0].line if tocs else None)
    elif masthead is None or not within(masthead, tocs[0]):
        report.add(file, "header", "the table of contents sits in the masthead", tocs[0].line)
    else:
        links = {norm(a.attrs.get("href", "")) for a in tocs[0].find_all("a")}
        for title, ident in ids.items():
            if f"#{ident}" not in links:
                report.add(file, "header", f"the table of contents does not link #{ident}, {title}", tocs[0].line)
    kpi_values: dict[str, int] = {}
    ribbons = paper.find_all("ul", "kpis")
    if len(ribbons) != 1:
        report.add(file, "header", f'the brief holds exactly one <ul class="kpis">, its ribbon of figures; it holds {len(ribbons)}',
                   ribbons[0].line if ribbons else None)
    elif masthead is None or not within(masthead, ribbons[0]):
        report.add(file, "header", "the ribbon of figures sits in the masthead", ribbons[0].line)
    else:
        figures_listed = items_of(ribbons[0])
        if not KPIS[0] <= len(figures_listed) <= KPIS[1]:
            report.add(file, "header", f"the ribbon holds {len(figures_listed)} figures; it holds {KPIS[0]} to {KPIS[1]}", ribbons[0].line)
        for item in figures_listed:
            values, labels = item.find_all(cls="kpi-value"), item.find_all(cls="kpi-label")
            if len(values) != 1 or len(labels) != 1:
                report.add(file, "header", 'a figure of the ribbon holds one element of class "kpi-value" and one of class "kpi-label"; '
                           f"this one holds {len(values)} and {len(labels)}", item.line)
                continue
            value = norm(values[0].text())
            if not WHOLE_NUMBER.fullmatch(value):
                report.add(file, "header", f'the ribbon\'s figure "{value}" is not a whole number', values[0].line)
            else:
                kpi_values[value] = values[0].line
            if not labels[0].text():
                report.add(file, "header", "a figure of the ribbon has no label", item.line)

    # The sections, in order, each in its own element with its own id, none of them empty.
    lead_headlines = leads[0].find_all("h2") if leads else []
    titled = [(node, heading_text(node)) for node in paper.find_all("h2") if not any(node is h for h in lead_headlines)]
    found = [text for _, text in titled]
    expected = list(ids) + [EDITOR_NOTE]
    for wanted_title in expected:
        if wanted_title not in found:
            report.add(file, "sections", f'no section is headed "{wanted_title}"')
    unique = list(dict.fromkeys(found))
    if [text for text in unique if text in expected] != [text for text in expected if text in unique]:
        report.add(file, "sections", "the sections are out of order; the brief runs: " + "; ".join(found))
    by_title: dict[str, Node] = {}
    for node, text in titled:
        if text not in expected:
            report.add(file, "sections", f'"{text}" is not a section of the brief', node.line)
        elif text in by_title:
            report.add(file, "sections", f'"{text}" is headed twice, at lines {by_title[text].line} and {node.line}; a section is headed once', node.line)
        else:
            by_title[text] = node
    holders: dict[str, Node] = {}
    for title_text, node in by_title.items():
        holder = holder_of(paper, node)
        if holder is None:
            continue
        ident = ids.get(title_text)
        if ident is not None:
            right = holder.tag == "section" and holder.attrs.get("id") == ident
            where = f'<section id="{ident}">'
        else:
            right = holder.tag == "aside" and holder.has_class("editor-note")
            where = '<aside class="editor-note">'
        if not right:
            named = f'<{holder.tag}' + (f' id="{holder.attrs["id"]}">' if holder.attrs.get("id") else ">")
            report.add(file, "sections", f'"{title_text}" sits in {named}; it belongs in {where}', node.line)
        else:
            holders[title_text] = holder
        if not holder.text(without=(node,)):
            report.add(file, "sections", f'"{title_text}" is empty: a section with nothing to say says so in a line', node.line)
    if leads and leads[0].find_all("h3"):
        report.add(file, "sections", "the lead holds no <h3>: its groups are titled inside the sections", leads[0].find_all("h3")[0].line)

    # The numbers boxes: one for each organization the brief watches and one for Rob's GitHub, each before its section's groups.
    order = {id(node): index for index, node in enumerate(paper.walk())}
    boxes = paper.find_all("div", "numbers")
    figures: set[str] = set()
    titles: list[str] = []
    named_by = {org[0]: org[2] for org in orgs} | {"Rob's GitHub": "Rob"}  # each section with a box, and what its box is titled for
    halves = either_of(tuple(named_by.values()))  # "Anomaly, Vercel or Rob", with Laravel before Rob from LARAVEL_SINCE
    sections_boxed = either_of(tuple(f'"{title}"' for title in named_by))  # the same sections, quoted
    if len(boxes) != len(named_by):
        held_for = (*(org[2] for org in orgs), "Rob's GitHub")  # what each box counts, Rob's half named as its section
        report.add(file, "numbers", f'a brief holds {NUMBER_WORDS[len(named_by)]} <div class="numbers">, {one_each(held_for)}; '
                   f"it holds {len(boxes)}", boxes[0].line if boxes else None)
    group_h3s = [node for node in paper.find_all("h3") if not any(within(box, node) for box in boxes)]
    for box in boxes:
        home = [title for title, holder in holders.items() if within(holder, box)]
        title_node = box.first("h3")
        lines = box.find_all("li")
        if title_node is None:
            report.add(file, "numbers", "the numbers box has no <h3> to title it", box.line)
        else:
            titles.append(fold(title_node.text()))
        if box.first("ul") is None or not lines:
            report.add(file, "numbers", "the numbers box holds no list of figures", box.line)
        for line in lines:
            counted = [strong for strong in line.find_all("strong") if WHOLE_NUMBER.fullmatch(norm(strong.text()))]
            if not counted:
                report.add(file, "numbers", "a line of a numbers box counts with <strong> around each figure, as <strong>18</strong> pushed", line.line)
            figures.update(norm(strong.text()) for strong in counted)
        named = next((word for word in named_by.values() if title_node is not None and word in fold(title_node.text())), None)
        if title_node is not None and named is None:
            report.add(file, "numbers", f"the numbers box's title names its half: {halves}", title_node.line)
        if len(home) != 1:
            report.add(file, "numbers", f"a numbers box sits in one section: {sections_boxed}", box.line)
        elif named is not None and named_by.get(home[0]) != named:
            report.add(file, "numbers", f"a numbers box titled for {named} sits in \"{home[0]}\"", box.line)
        elif home[0] == "Rob's GitHub":
            first = next((node for node in group_h3s if within(holders[home[0]], node) and fold(node.text()) == ROB_GROUPS[0]), None)
            second = next((node for node in group_h3s if within(holders[home[0]], node) and fold(node.text()) == ROB_GROUPS[1]), None)
            if first is not None and order[id(box)] < order[id(first)]:
                report.add(file, "numbers", f"Rob's numbers box sits under \"{ROB_GROUPS[0]}\"", box.line)
            if second is not None and order[id(box)] > order[id(second)]:
                report.add(file, "numbers", f"Rob's numbers box sits above \"{ROB_GROUPS[1]}\"", box.line)
        else:
            first = next((node for node in group_h3s if within(holders[home[0]], node)), None)
            if first is not None and order[id(box)] > order[id(first)]:
                report.add(file, "numbers", "the numbers box comes before the section's groups", box.line)
    if len(set(titles)) != len(titles):
        report.add(file, "numbers", "two numbers boxes carry the same title; each half counts its own", boxes[0].line if boxes else None)

    # The activity table of each half: a row for every repository the numbers box counts.
    for title_text, owner in (*((org[0], org[1]) for org in orgs), ("Rob's GitHub", "wink-")):
        holder = holders.get(title_text)
        if holder is None:
            continue
        tables = holder.find_all("table", "activity")
        if len(tables) != 1:
            report.add(file, "activity", f'"{title_text}" holds exactly one <table class="grid activity">, a row for each repository '
                       f"active in the window; it holds {len(tables)}", holder.line)
            continue
        table = tables[0]
        head, body = table.first("thead"), table.first("tbody")
        columns = head.find_all("th") if head is not None else []
        rows = rows_of(body) if body is not None else []
        if head is None or body is None or len(columns) < 3:
            report.add(file, "activity", "the table has a <thead> of at least three <th> and a <tbody> of rows", table.line)
            continue
        prefix = f"https://github.com/{owner}/"
        for row in rows:
            cells = row.find_all("td")
            if len(cells) != len(columns):
                report.add(file, "activity", f"a row of the table holds {len(cells)} cells; its head has {len(columns)} columns", row.line)
                continue
            link = cells[0].first("a")
            href = norm(link.attrs.get("href", "")) if link is not None else ""
            if not href.startswith(prefix) or not cells[0].text():
                report.add(file, "activity", f"the first cell of a row names a repository of {owner}, as a link to {prefix}REPO", row.line)
            for cell in cells[1:]:
                if not TABLE_CELL.fullmatch(norm(cell.text())):
                    report.add(file, "activity", f'the cell "{norm(cell.text())}" is not a count: a whole number, or a dash for none', cell.line)
        box = next((node for node in boxes if within(holder, node)), None)
        if box is not None:
            text = fold(box.text())
            match = re.search(r"(\d+)\s+public repositories active", text) if owner == "wink-" else re.search(r"(\d+)\s+pushed", text)
            if match is None:
                report.add(file, "activity", 'the numbers box does not say how many repositories the table lists: "<strong>N</strong> pushed" '
                           'for an organization, "<strong>N</strong> public repositories active" for Rob\'s GitHub', box.line)
            elif int(match.group(1)) != len(rows):
                report.add(file, "activity", f"the numbers box counts {match.group(1)} repositories and the table lists {len(rows)} rows", table.line)
        # The curated watchlist, from WATCHLIST_SINCE on: the Vercel and Laravel boxes count the tracked set of
        # `watchlist.json` — not every public repository — and say so. The box's first line is N curated repositories
        # in the watchlist · M new since DATE · K pushed, K the table's rows; the heading's <small> counts tracked
        # repositories, K again. N and M are the edition's own counts: the file may be edited, and this holds no view
        # of what it names. The editions before keep the full-organization wording they were written with.
        if box is not None and owner in WATCHLIST_ORGS and day >= WATCHLIST_SINCE:
            text = fold(box.text())
            curated = re.search(r"(\d+)\s+curated repositories in the watchlist · (\d+)\s+new since \d{4}-\d{2}-\d{2} · (\d+)\s+pushed", text)
            if curated is None:
                report.add(file, "numbers", 'the numbers box counts the curated watchlist: its first line is "<strong>N</strong> curated '
                           'repositories in the watchlist · <strong>M</strong> new since YYYY-MM-DD · <strong>K</strong> pushed in the window"',
                           box.line)
            elif int(curated.group(3)) != len(rows):
                report.add(file, "activity", f"the numbers box counts {curated.group(3)} repositories and the table lists {len(rows)} rows", table.line)
            if "public repos scanned" in text:
                report.add(file, "numbers", f'the numbers box still says "public repos scanned"; from {WATCHLIST_SINCE.isoformat()} on the half '
                           "counts its curated watchlist, not every public repository", box.line)
            heading = next((node for node in holder.find_all("h2")
                            if fold(node.text(without=tuple(node.find_all("small")))) == title_text), None)
            smalls = heading.find_all("small") if heading is not None else []
            tracked = re.search(r"(\d+)\s+tracked repositories · (\d+)\s+pushed", fold(smalls[0].text())) if len(smalls) == 1 else None
            if tracked is None:
                report.add(file, "numbers", f'"{title_text}"\'s <small> counts the tracked set: "N tracked repositories · K pushed in the window"',
                           heading.line if heading is not None else holder.line)
            elif int(tracked.group(2)) != len(rows):
                report.add(file, "activity", f"the heading counts {tracked.group(2)} repositories and the table lists {len(rows)} rows", table.line)

    # The ribbon's figures are the boxes' figures, or the bookmark count.
    for value, line in kpi_values.items():
        if value not in figures and value != bookmark_count:
            report.add(file, "header", f"the ribbon's figure {value} is in no numbers box: each figure of the ribbon is copied from one, "
                       "or is the bookmark count", line)

    # The groups: each section's, in order, each once, none of them empty; no other <h3> anywhere.
    groups = {org[0]: org[3] for org in orgs} | {"Rob's GitHub": ROB_GROUPS, "From the Bookmarks": BOOKMARK_GROUPS}
    per_section: dict[str, list[tuple[Node, str]]] = {title: [] for title in holders}
    for node in group_h3s:
        home = [title for title, holder in holders.items() if within(holder, node)]
        if len(home) != 1:
            report.add(file, "groups", "every <h3> of a brief is the title of a group inside a section, or the title of a numbers box", node.line)
            continue
        per_section[home[0]].append((node, fold(node.text())))
    for title_text, holder in holders.items():
        wanted = groups.get(title_text, ())
        got = [text for _, text in per_section[title_text]]
        for name in wanted:
            if name not in got:
                report.add(file, "groups", f'"{title_text}" has no group "{name}"', holder.line)
        unique = list(dict.fromkeys(got))
        if [text for text in unique if text in wanted] != [text for text in wanted if text in unique]:
            report.add(file, "groups", f'the groups of "{title_text}" are out of order; the section runs: ' + "; ".join(got), holder.line)
        seen: set[str] = set()
        for node, text in per_section[title_text]:
            if text not in wanted:
                report.add(file, "groups", f'"{text}" is not a group of "{title_text}"', node.line)
            elif text in seen:
                report.add(file, "groups", f'"{text}" is titled twice in "{title_text}"; a group is titled once', node.line)
            seen.add(text)
            if text in wanted and not text_after(holder, node, group_h3s):
                report.add(file, "groups", f'"{text}" is empty: a group with nothing to say says so in a line', node.line)

    # Signals for us: three to five worth tracking, each labelled as the source's claim and as our read.
    holder = holders.get("Signals for us")
    if holder is not None:
        lists = holder.find_all("ul", "signals")
        if len(lists) != 1:
            report.add(file, "signals", f'"Signals for us" holds exactly one <ul class="signals">; it holds {len(lists)}', holder.line)
        else:
            signals = items_of(lists[0])
            if not SIGNALS[0] <= len(signals) <= SIGNALS[1]:
                report.add(file, "signals", f'"Signals for us" holds {len(signals)} signals; it holds {SIGNALS[0]} to {SIGNALS[1]}', lists[0].line)
            for index, signal in enumerate(signals, 1):
                kind = signal.attrs.get("data-signal", "")
                if kind not in SIGNAL_KINDS:
                    report.add(file, "signals", f'signal {index} says its kind in data-signal, one of {", ".join(SIGNAL_KINDS)}; it says "{kind}"',
                               signal.line)
                text = norm(signal.text())
                claim, ours = split_claim(text)
                if not claim or not ours:
                    report.add(file, "signals", f"signal {index} labels what the source claims with [claim] and what we read into it with [ours]", signal.line)
                if words(text) > SIGNAL_WORDS:
                    report.add(file, "signals", f"signal {index} holds {words(text)} words; it holds {SIGNAL_WORDS} at most", signal.line)
                if not signal.find_all("a"):
                    report.add(file, "signals", f"signal {index} links what it cites", signal.line)

    # From the Bookmarks: the themes, and the ledger, one row for every card of the archive.
    holder = holders.get("From the Bookmarks")
    row_verdict: dict[int, str] = {}
    if holder is not None:
        ledgers, themes, counts = holder.find_all("table", "ledger"), holder.find_all("ol", "themes"), holder.first("p", "verdicts")
        numbers_seen: list[int] = []
        if len(ledgers) != 1:
            report.add(file, "ledger", f'"From the Bookmarks" holds exactly one <table class="grid ledger">, a row for every card of the archive; '
                       f"it holds {len(ledgers)}", holder.line)
        else:
            table = ledgers[0]
            head, body = table.first("thead"), table.first("tbody")
            columns = head.find_all("th") if head is not None else []
            rows = rows_of(body) if body is not None else []
            if head is None or body is None or len(columns) != LEDGER_COLUMNS:
                report.add(file, "ledger", f"the ledger has a <thead> of {LEDGER_COLUMNS} <th> and a <tbody> of rows", table.line)
            if bookmark_count is not None and len(rows) != int(bookmark_count):
                report.add(file, "ledger", f"the archive holds {bookmark_count} cards and the ledger has {len(rows)} rows: every card gets one", table.line)
            posts: set[str] = set()
            previous: tuple[int, int, int] | None = None
            for index, row in enumerate(rows, 1):
                cells = row.find_all("td")
                match = CARD_ID.match(row.attrs.get("id", ""))
                number = int(match.group(1)) if match else None
                if number is None:
                    report.add(file, "ledger", f'row {index} of the ledger has id "{row.attrs.get("id", "")}"; it is "bm-NN", NN the card\'s '
                               "number in the archive", row.line)
                else:
                    numbers_seen.append(number)
                verdict = row.attrs.get("data-verdict", "")
                if verdict not in VERDICTS:
                    report.add(file, "ledger", f'row {index} of the ledger says its verdict in data-verdict, one of {", ".join(VERDICT_WORDS[v] for v in VERDICTS)} '
                               f'in lower case; it says "{verdict}"', row.line)
                elif number is not None:
                    row_verdict[number] = verdict
                kind = row.attrs.get("data-kind", "")
                if kind not in KINDS:
                    report.add(file, "ledger", f'row {index} of the ledger says its kind in data-kind, one of {", ".join(KINDS)}; it says "{kind}"', row.line)
                if len(cells) != LEDGER_COLUMNS:
                    report.add(file, "ledger", f"a row of the ledger holds {LEDGER_COLUMNS} cells; this one holds {len(cells)}", row.line)
                    continue
                number_cell, who, gist, kind_cell, media, verdict_cell, angle = cells
                if number is not None and norm(number_cell.text()) != f"#{number:02d}":
                    report.add(file, "ledger", f'the first cell of row {index} is the card\'s number in the archive, "#{number:02d}"; it reads '
                               f'"{number_cell.text()}"', number_cell.line)
                link = who.first("a", "handle")
                href = norm(link.attrs.get("href", "")) if link is not None else ""
                handle = norm(link.text()) if link is not None else ""
                if (not re.match(r"https://(x|twitter)\.com/[^/\s]+/status/\d+", href) or not handle.startswith("@")
                        or href.split("/status/")[0].rsplit("/", 1)[-1].lower() != handle[1:].lower()):
                    report.add(file, "ledger", f'the second cell of row {index} is the author\'s handle, linked to the post: '
                               '<a class="handle" href="https://x.com/HANDLE/status/ID">@HANDLE</a>', who.line)
                if href in posts:
                    report.add(file, "ledger", f"row {index} links a post an earlier row links: each card of the archive is one row", who.line)
                posts.add(href)
                if not gist.text():
                    report.add(file, "ledger", f"row {index} has no gist", gist.line)
                elif words(gist.text()) > GIST_WORDS:
                    report.add(file, "ledger", f"the gist of row {index} holds {words(gist.text())} words; it holds {GIST_WORDS} at most", gist.line)
                named = norm(kind_cell.text()).split()
                if not named or named[0] != kind:
                    report.add(file, "ledger", f"the fourth cell of row {index} names its kind first, as data-kind does", kind_cell.line)
                tags = kind_cell.find_all(cls="tag")
                if len(tags) > 3:
                    report.add(file, "ledger", f"row {index} carries at most three tags; it carries {len(tags)}", kind_cell.line)
                for tag in tags:
                    if norm(tag.text()) not in TAGS:
                        report.add(file, "ledger", f'"{norm(tag.text())}" is not one of the paper\'s tags: {", ".join(TAGS)}', tag.line)
                if not MEDIA.fullmatch(norm(media.text())):
                    report.add(file, "ledger", f'the fifth cell of row {index} shows the card\'s media as text, "\N{FRAME WITH PICTURE}2 '
                               f'\N{BLACK RIGHT-POINTING TRIANGLE}" or "\N{EM DASH}"; it reads "{media.text()}"', media.line)
                badges = verdict_cell.find_all(cls="angle")
                if len(badges) != 1:
                    report.add(file, "ledger", f'the sixth cell of row {index} holds one badge of class "angle" that names its verdict', verdict_cell.line)
                elif verdict in VERDICTS and fold(badges[0].text()) != VERDICT_WORDS[verdict]:
                    report.add(file, "ledger", f'row {index} is "{VERDICT_WORDS[verdict]}" in data-verdict and "{badges[0].text()}" in its badge; '
                               "the two agree", badges[0].line)
                text = norm(angle.text())
                claim, ours = split_claim(text)
                if words(text) > ANGLE_WORDS:
                    report.add(file, "ledger", f"the angle of row {index} holds {words(text)} words; it holds {ANGLE_WORDS} at most: when it cannot be "
                               "said in them, the card is Watch or Park", angle.line)
                if verdict == "park":
                    if not text.startswith("\N{EM DASH}"):
                        report.add(file, "ledger", f'a Park row says what little it has to say after a dash, or only a dash; row {index} reads '
                                   f'"{text[:40]}"', angle.line)
                elif not claim or not ours:
                    report.add(file, "ledger", f"the angle of row {index} labels what the author claims with [claim] and what we read into it with [ours]",
                               angle.line)
                elif verdict == "watch" and day >= WATCH_RECHECK_SINCE and not re.search(r"re-check when\b", text, re.I):
                    report.add(file, "ledger", f'the angle of Watch row {index} says its "re-check when", the words and an event to wait for; it reads '
                               f'"{text[:40]}"', angle.line)
                if verdict in VERDICTS and kind in KINDS and number is not None:
                    key = (VERDICTS.index(verdict), KIND_RANK[kind], number)
                    if previous is not None and key < previous:
                        report.add(file, "ledger", f"row {index} is out of order: the ledger runs Test, Watch, Adopt, Park; within a verdict tool, "
                                   "release and benchmark, then how-to and showcase, then the rest; within a kind, the archive's order", row.line)
                    previous = key
            if bookmark_count is not None and sorted(numbers_seen) != list(range(1, int(bookmark_count) + 1)):
                report.add(file, "ledger", f"the archive numbers its cards 1 to {bookmark_count}; the ledger's rows are numbered "
                           f"{', '.join(f'#{n:02d}' for n in sorted(numbers_seen))}", table.line)
        if counts is None:
            report.add(file, "ledger", 'the ledger is summed up in a <p class="verdicts">: how many rows carry each verdict', holder.line)
        else:
            for verdict in VERDICTS:
                named = [node for node in counts.find_all(cls="verdict-count") if node.attrs.get("data-verdict") == verdict]
                held = sum(1 for value in row_verdict.values() if value == verdict)
                if len(named) != 1 or not WHOLE_NUMBER.fullmatch(norm(named[0].text())):
                    report.add(file, "ledger", f'the verdict counts give one whole number for {VERDICT_WORDS[verdict]}: '
                               f'<span class="verdict-count" data-verdict="{verdict}">N</span>', counts.line)
                elif int(norm(named[0].text())) != held:
                    report.add(file, "ledger", f"the counts say {norm(named[0].text())} {VERDICT_WORDS[verdict]} and the ledger holds {held}", named[0].line)
        card_numbers: set[int] = set()
        if len(ledgers) == 1:
            card_numbers = {int(m.group(1)) for row in rows_of(ledgers[0].first("tbody") or ledgers[0])
                            if (m := CARD_ID.match(row.attrs.get("id", "")))}
        if len(themes) != 1:
            report.add(file, "themes", f'"From the Bookmarks" holds exactly one <ol class="themes">; it holds {len(themes)}', holder.line)
        else:
            named = items_of(themes[0])
            if not THEMES[0] <= len(named) <= THEMES[1]:
                report.add(file, "themes", f'"From the Bookmarks" holds {len(named)} themes; it holds {THEMES[0]} to {THEMES[1]}', themes[0].line)
            # A one-card archive can only cite that card; from two cards on, every theme cites two distinct cards.
            needed = 1 if bookmark_count == "1" else 2
            for index, theme in enumerate(named, 1):
                title = theme.first("b")
                if title is None or not title.text():
                    report.add(file, "themes", f"theme {index} is named in a <b>", theme.line)
                cites = cited_cards(theme)
                if len(cites) < needed:
                    if needed == 1:
                        report.add(file, "themes", f"theme {index} names the card it draws on: one at least, as a link to #bm-NN", theme.line)
                    else:
                        report.add(file, "themes", f"theme {index} names the cards it draws on: two at least, as links to #bm-NN", theme.line)
                for number in sorted(cites):
                    if number not in card_numbers:
                        report.add(file, "themes", f"theme {index} cites card {number:02d}, which is no row of the ledger", theme.line)
        index = holder.first("p", "tag-index")
        if index is not None and len(ledgers) == 1:
            used = Counter(norm(tag.text()) for tag in ledgers[0].find_all(cls="tag"))
            listed = {norm(tag.text()): tag for tag in index.find_all(cls="tag")}
            for name, tag in listed.items():
                claimed = norm(tag.attrs.get("data-count", ""))
                if not WHOLE_NUMBER.fullmatch(claimed):
                    report.add(file, "tag index", 'each tag of the index carries its count, as <span class="tag" data-count="4">agents</span>', tag.line)
                elif int(claimed) != used.get(name, 0):
                    report.add(file, "tag index", f'the index counts {claimed} cards tagged "{name}"; the ledger holds {used.get(name, 0)}', tag.line)
            for name in used:
                if name not in listed:
                    report.add(file, "tag index", f'"{name}" tags a card of the ledger and is missing from the index', index.line)

    # Lab angles: try next: at most two tests, each with its hypothesis, its pass or fail, its time box, and the Test row it comes from.
    holder = holders.get("Lab angles: try next")
    if holder is not None:
        lists = holder.find_all("ol", "try-next")
        if len(lists) > 1:
            report.add(file, "try next", f'"Lab angles: try next" holds at most one <ol class="try-next">; it holds {len(lists)}', holder.line)
        else:
            tries = items_of(lists[0]) if lists else []
            if len(tries) > TRIES[1]:
                report.add(file, "try next", f'"Lab angles: try next" holds at most {TRIES[1]} tests in an edition; it holds {len(tries)}', holder.line)
            for index, try_item in enumerate(tries, 1):
                verdict = check_angle(report, file, try_item, f"try {index}")
                if verdict is not None and verdict != "test":
                    report.add(file, "try next", f'try {index} is a test: a thing to adopt goes in the ledger as Adopt, and a thing to watch as Watch',
                               try_item.line)
                title = try_item.first("h4")
                if title is None or not title.text():
                    report.add(file, "try next", f"try {index} is titled in an <h4>", try_item.line)
                for cls in ("hypothesis", "pass-fail"):
                    part = try_item.first(cls=cls)
                    if part is None or not part.text():
                        report.add(file, "try next", f'try {index} has no {cls}: an element of class "{cls}" with something in it', try_item.line)
                condition = try_item.first(cls="pass-fail")
                if condition is not None and not (re.search(r"(?i)\bpass", condition.text()) and re.search(r"(?i)\bfail", condition.text())):
                    report.add(file, "try next", f"the pass-fail of try {index} says what passes and what fails, written before the test starts", condition.line)
                effort = try_item.first(cls="effort")
                if effort is None:
                    report.add(file, "try next", f'try {index} says its time box in an element of class "effort"', try_item.line)
                else:
                    if effort.attrs.get("data-size", "") not in EFFORTS:
                        report.add(file, "try next", f'the effort of try {index} is S, M or L, in data-size; it says "{effort.attrs.get("data-size", "")}"',
                                   effort.line)
                    if not effort.text():
                        report.add(file, "try next", f"the effort of try {index} says how long, in hours or days", effort.line)
                from_cards = cited_cards(try_item)
                if not any(row_verdict.get(number) == "test" for number in from_cards):
                    report.add(file, "try next", f"try {index} comes from a Test row of the ledger, and links it: at most two tests in an edition, "
                               "each from the Test rows", try_item.line)

    # Nightly Blood: the night's experiment as one showcase card, or the line a night without one says.
    holder = holders.get("Nightly Blood")
    if holder is not None:
        check_nightly(report, file, holder)
        if day >= NIGHTLY_INFERENCE_SINCE:
            check_nightly_inference(report, file, holder)

    # The copy-test badge: the button, the hidden prompt, the status span, and the page's one script.
    if day >= TEST_PROMPT_SINCE:
        return check_try_prompts(report, file, doc, root, holders)
    return set()


def check_edition(path: Path, day: dt.date, root: Path, report: Report, pending: frozenset[str] = frozenset()) -> Lead | None:
    """One edition against the shape; its lead when the lead could be read. A reference in `pending` may name a file that is
    not there yet: before a push, the workflow has not written this edition's files for agents."""
    file = path.name
    raw = path.read_text(encoding="utf-8", errors="replace")
    doc, problems = parse_page(raw)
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
    layout = paper.attrs.get("data-layout")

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
            if layout == BRIEF_LAYOUT:
                if "Vercel" not in text:
                    report.add(file, "masthead", "the dateline does not name Vercel", line)
                if day >= LARAVEL_SINCE and "Laravel" not in text:
                    report.add(file, "masthead", "the dateline does not name Laravel", line)
                count = dateline.first(cls="bookmark-count")
                if count is None or not WHOLE_NUMBER.fullmatch(norm(count.text())):
                    report.add(file, "masthead", 'the dateline gives no bookmark count: an element of class "bookmark-count" holding a whole number', line)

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

    # The sections: in the layout the edition declares.
    layout = paper.attrs.get("data-layout")
    exempt: set[Node] = set()
    if layout == BRIEF_LAYOUT:
        exempt = check_brief(report, file, doc, paper, root, day, leads)
    elif layout is None and day < BRIEF_SINCE:
        check_legacy_sections(report, file, paper, leads)
    elif layout is None:
        report.add(file, "layout", f"an edition dated {day.isoformat()} is a brief: <article class=\"paper\" data-layout=\"brief\">; "
                   f"the paper's earlier layout ended with {BRIEF_SINCE}", paper.line)
    else:
        report.add(file, "layout", f'data-layout="{layout}" names no layout of the paper: a brief declares "{BRIEF_LAYOUT}", '
                   f"and an edition before {BRIEF_SINCE} declares none", paper.line)

    # The footer links the index.
    footers = paper.find_all("footer")
    if len(footers) != 1:
        report.add(file, "footer", f"the paper must hold exactly one <footer>; it holds {len(footers)}", footers[0].line if footers else None)
    elif not any(is_index_link(a.attrs.get("href", "")) for a in footers[0].find_all("a")):
        report.add(file, "footer", f"the footer does not link {feed.INDEX_FILE}", footers[0].line)

    # Nothing that runs, frames, takes input or loads from elsewhere; every reference resolves.
    ids = {node.attrs["id"] for node in doc.walk() if node.attrs.get("id")}
    for node in doc.walk():
        if node in exempt:  # the sound copy-test script and the sound copy-test buttons of a brief from TEST_PROMPT_SINCE on
            continue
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
            for url in resource_urls(name, value):
                candidate = reference(url)
                if not candidate or candidate.startswith("data:"):
                    continue
                if outside(candidate):
                    report.add(file, "external", f'<{node.tag} {name}="{value.strip()}"> loads it from outside the paper', line)
                    break  # one report for the attribute, with its value as written
                problem = resolves(root, candidate, ids)
                if problem and candidate in pending:
                    continue
                if problem:
                    # the attribute as written: a `srcset` names several addresses, and this one of them is the one
                    report.add(file, "links", f'<{node.tag} {name}="{value.strip()}"> does not resolve: {problem}', line)
        if node.tag == "a" and href:
            scheme = SCHEME.match(norm(href))
            release = release_address_problem(norm(href))
            if release:
                report.add(file, "links", f'<a href="{norm(href)}"> is not a web address for a release: {release}; write /releases/tag/TAG, a slash in the tag as %2F', line)
            elif scheme and scheme.group(0)[:-1].lower() not in ANCHOR_SCHEMES:
                report.add(file, "links", f'<a href="{norm(href)}"> is a link the page cannot follow', line)
            elif not scheme and not outside(href):
                problem = resolves(root, href, ids)
                if problem:
                    report.add(file, "links", f'<a href="{norm(href)}"> does not resolve: {problem}', line)

    check_state_verbs(report, file, raw)
    if day >= VERSION_REFERENCE_SINCE:
        check_version_reference(report, file, raw)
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
    pending: frozenset[str] = frozenset()
    if skip_feed:  # the workflow writes each edition's files for agents after the push, as it rebuilds the feed
        pending = frozenset(path for day in days for path in (f"data/{day.isoformat()}.json", f"{day.isoformat()}.md"))
    for day in sorted(days):  # oldest first: the order a reader meets them
        leads[day] = check_edition(root / f"{day.isoformat()}.html", day, root, report, pending)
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
