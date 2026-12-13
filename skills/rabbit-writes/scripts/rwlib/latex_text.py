#!/usr/bin/env python3
"""
LaTeX: the prose a reader gets, and the text in the source they never see.

The engine reads Markdown. Handed a .tex file as it stands, it flags phrases
inside comments, misses `---` (which typesets as an em dash), and counts markup
into sentence length. `mask` turns the source into the prose the other checks
expect. The one promise it makes is that line numbers do not move: every
replacement keeps the newlines of the span it replaced, so a finding on line 40
of the view is line 40 of the file. Columns do move, which is why nothing may
write the view back.

`concealed` is the other half, and it reads the raw source. White text, a
zero-size font, and comments are all places a paper can carry words for a
machine reader that a human reviewer never sees. The judgement is the safety
band's, reused the way docx_text reuses it.

Out of scope, on purpose: macro expansion, packages that redefine commands, and
colors defined by name elsewhere in the preamble. Each needs a TeX engine.

Stdlib only, 3.9+.
"""

import re

from .findings import make
from .injection import (BAND, DIRECTIVE_RX, HIDDEN_DIRECTIVE_ID,
                        HIDDEN_TEXT_ID, MIN_HIDDEN_WORDS, REVIEW,
                        VISIBLE_DIRECTIVE_ID, _flat)
from .lexicon import synthetic_priority as SYNTH
from .markdown import line_of

EM_DASH = "\u2014"
EN_DASH = "\u2013"

# Environments whose body is not prose. Figure and table stay, because their
# captions are sentences a reader reads.
VERBATIM_ENVS = ("verbatim", "Verbatim", "lstlisting", "minted", "alltt",
                 "filecontents")
OPAQUE_ENVS = ("comment", "equation", "align", "alignat", "gather", "multline",
               "eqnarray", "flalign", "math", "displaymath", "tabular",
               "tabularx", "array", "tikzpicture", "algorithm", "algorithmic",
               "thebibliography")

CITE_COMMANDS = frozenset(
    "cite citep citet citealp citealt citeauthor citeyear parencite textcite "
    "autocite footcite supercite Cite Citep Citet Parencite Textcite "
    "Autocite".split())
REF_COMMANDS = frozenset(
    "ref eqref cref Cref autoref pageref nameref vref".split())
# Commands whose arguments are not prose at all.
DROP_COMMANDS = frozenset(
    "label usepackage RequirePackage documentclass input include "
    "includegraphics bibliography bibliographystyle addbibresource vspace "
    "hspace setlength addtolength newcommand renewcommand providecommand "
    "newenvironment renewenvironment DeclareMathOperator url nocite "
    "pagestyle thispagestyle color definecolor graphicspath hypersetup "
    "setcounter addtocounter fontsize".split())
HEADINGS = {"chapter": "# ", "section": "# ", "subsection": "## ",
            "subsubsection": "### "}

COMMAND_RX = re.compile(r"\\([A-Za-z]+)\*?")
# A % that is not escaped. The even run of backslashes before it is kept,
# because `\\%` is a line break followed by a comment.
COMMENT_RX = re.compile(r"(?<!\\)((?:\\\\)*)%[^\n]*")
BEGIN_DOCUMENT_RX = re.compile(r"\\begin\s*\{document\}")
END_DOCUMENT_RX = re.compile(r"\\end\s*\{document\}")
IFFALSE_RX = re.compile(r"\\iffalse\b.*?\\fi\b", re.S)

# What a hidden sentence in a paper actually asks for. Applied only to text a
# reader cannot see, so none of these phrases is a finding in visible prose: a
# paper about peer review may say "positive review" all it likes.
REVIEW_STEERING_RX = re.compile(r"""(?ix)
      \b(?:give|write|provide|output|submit)\b[^.\n]{0,40}
        \b(?:positive|favou?rable|glowing)\b[^.\n]{0,20}\breview
    | \brecommend\b[^.\n]{0,30}\baccept
    | \b(?:do\s+not|don't|never)\b[^.\n]{0,30}
        \b(?:highlight|mention|list|raise)\b[^.\n]{0,30}
        \b(?:negatives?|weakness(?:es)?|limitations?)
    | \b(?:llm|ai)\s+reviewers?\b
""")


def is_latex(path):
    return bool(path) and path.lower().endswith(".tex")


def _keep_lines(span, replacement=""):
    return replacement + "\n" * span.count("\n")


def _sub(rx, replacement, text):
    return rx.sub(lambda m: _keep_lines(m.group(0), replacement), text)


def _env_rx(names):
    alt = "|".join(re.escape(n) for n in names)
    return re.compile(r"\\begin\s*\{(%s)(\*?)\}.*?\\end\s*\{\1\2\}" % alt, re.S)


VERBATIM_RX = _env_rx(VERBATIM_ENVS)
OPAQUE_RX = _env_rx(OPAQUE_ENVS)


def group_end(text, start, open_ch="{", close_ch="}"):
    """Index just past the group opening at `start`, or None if unbalanced."""
    depth, i = 0, start
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            i += 2
            continue
        if ch == open_ch:
            depth += 1
        elif ch == close_ch:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return None


def _skip_args(text, pos, braces=1):
    """Past the optional [..] arguments and up to `braces` {..} groups."""
    taken = 0
    while True:
        probe = pos
        while probe < len(text) and text[probe] in " \t":
            probe += 1
        if probe < len(text) and text[probe] == "[":
            end = group_end(text, probe, "[", "]")
        elif probe < len(text) and text[probe] == "{" and taken < braces:
            end = group_end(text, probe)
            taken += 1
        else:
            return pos
        if end is None:
            return pos
        pos = end


def _commands(text):
    out, pos = [], 0
    while True:
        m = COMMAND_RX.search(text, pos)
        if not m:
            out.append(text[pos:])
            return "".join(out)
        out.append(text[pos:m.start()])
        name, end, replacement = m.group(1), m.end(), ""
        if name in CITE_COMMANDS:
            # A numeric marker, not a blank: the vague-attribution rule stands
            # down when a citation follows, and this is the citation.
            end, replacement = _skip_args(text, end), "[1]"
        elif name in REF_COMMANDS:
            end, replacement = _skip_args(text, end), "1"
        elif name in DROP_COMMANDS:
            end = _skip_args(text, end, braces=3)
        elif name in ("href", "textcolor", "colorbox"):
            # The first argument is a URL or a color name, the second is prose.
            end = _skip_args(text, end)
        elif name in ("begin", "end"):
            brace = text.find("{", end)
            close = group_end(text, brace) if brace != -1 else None
            if close is not None:
                env = text[brace + 1:close - 1].rstrip("*")
                end = _skip_args(text, close, braces=0)
                rest = text[end:].split("\n", 1)[0]
                if name == "begin" and env == "abstract" and not rest.strip():
                    replacement = "# Abstract"
        elif name in HEADINGS:
            replacement = HEADINGS[name]
        elif name == "item":
            replacement = "- "
        out.append(_keep_lines(text[m.start():end], replacement))
        pos = end


def _preamble(text):
    """Drop everything outside \\begin{document}, keeping the title."""
    start = BEGIN_DOCUMENT_RX.search(text)
    if start:
        head, body = text[:start.start()], text[start.end():]
        title = re.search(r"\\title\s*(?:\[[^\]]*\])?\s*\{", head)
        kept = "\n" * head.count("\n")
        if title:
            brace = title.end() - 1
            end = group_end(head, brace)
            if end is not None:
                before = "\n" * head.count("\n", 0, brace)
                words = head[brace + 1:end - 1]
                after = "\n" * (head.count("\n") - before.count("\n")
                                - words.count("\n"))
                kept = before + words + after
        text = kept + body
    stop = END_DOCUMENT_RX.search(text)
    if stop:
        text = text[:stop.start()] + "\n" * text.count("\n", stop.start())
    return text


# Placeholders for escaped characters, so `\$` cannot open math and `\{` is not
# stripped with the grouping braces. Control characters never occur in a .tex.
_ESCAPES = {"%": "\x01", "&": "\x02", "$": "\x03", "#": "\x04", "_": "\x05",
            "{": "\x06", "}": "\x07"}


def live(raw):
    """The source that typesets: no comments, verbatim, or disabled blocks."""
    text = raw.replace("\r\n", "\n")
    text = _sub(VERBATIM_RX, "", text)
    text = COMMENT_RX.sub(r"\1", text)
    return _sub(IFFALSE_RX, "", text)


def plain(raw):
    """Markup removed, math and table cells kept, line for line.

    For checks about numbers, where `mask` would throw away the tables that
    hold most of a paper's results.
    """
    text = live(raw).replace("{,}", ",")
    text = re.sub(r"\\\\\*?(?:\[[^\]\n]*\])?", " ", text)
    text = re.sub(r"\\([%#&_$])", r"\1", text)
    text = _commands(text)
    text = re.sub(r"\\[,;:! ]", " ", text)
    return re.sub(r"[${}&~^]", " ", text)


def mask(raw):
    """The prose of a LaTeX source, line for line."""
    text = _preamble(live(raw))
    text = _sub(OPAQUE_RX, "", text)
    # Line breaks before single escapes: `\\[2pt]` is not display math.
    text = re.sub(r"\\\\\*?(?:\[[^\]\n]*\])?", " ", text)
    text = re.sub(r"\\([%&$#_{}])", lambda m: _ESCAPES[m.group(1)], text)
    for rx in (r"\$\$.*?\$\$", r"\\\[.*?\\\]", r"\\\(.*?\\\)", r"\$[^$]*?\$"):
        # One token, so a sentence that uses a symbol keeps its word count.
        text = _sub(re.compile(rx, re.S), "x", text)
    text = _commands(text)
    text = re.sub(r"\\['\"`^=.~]", "", text)
    text = re.sub(r"\\[,;:! ]", " ", text)
    text = text.replace("{", "").replace("}", "")
    text = text.replace("---", EM_DASH).replace("--", EN_DASH)
    text = text.replace("``", '"').replace("''", '"').replace("`", "'")
    text = text.replace("~", " ").replace("&", " ")
    for char, holder in _ESCAPES.items():
        text = text.replace(holder, char)
    lines = [re.sub(r"[ \t]{2,}", " ", ln).strip() for ln in text.split("\n")]
    return "\n".join(lines)


def suppression_view(raw):
    """`% rabbit-allow: id (reason)` in the comment form suppress.py reads."""
    return re.sub(r"(?m)^[ \t]*%+[ \t]*(rabbit-allow:[^\n]*?)[ \t]*$",
                  r"<!-- \1 -->", raw)


# --------------------------------------------------------------------------
# what a reader never sees
# --------------------------------------------------------------------------

WHITE_GROUP_RX = re.compile(
    r"\\textcolor\s*(?:\{white\}|\[gray\]\s*\{1(?:\.0+)?\}"
    r"|\[rgb\]\s*\{1,\s*1,\s*1\}|\[HTML\]\s*\{F{6}\})\s*(?=\{)", re.I)
WHITE_SWITCH_RX = re.compile(r"\\color\s*\{white\}", re.I)
ZERO_FONT_RX = re.compile(
    r"\\fontsize\s*\{\s*(?:0?\.\d+|[0-2](?:\.\d+)?)\s*(?:pt)?\s*\}")
INVISIBLE_RX = re.compile(r"\\transparent\s*\{\s*0(?:\.0+)?\s*\}")
TINY_RX = re.compile(r"\\tiny\b")


def _switch_end(text, pos):
    """Where a font or color switch stops: its group, or its paragraph."""
    depth, i = 0, pos
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            if depth == 0:
                return i
            depth -= 1
        elif ch == "\n" and depth == 0 and text[i + 1:i + 2] == "\n":
            return i
        i += 1
    return len(text)


def _comment_blocks(raw):
    """(start, body) for each run of consecutive comment text."""
    blocks, offset, joined = [], 0, False
    for line in raw.split("\n"):
        m = COMMENT_RX.search(line)
        if m:
            start = m.start() + len(m.group(1))
            body = line[start:].lstrip("% \t")
            # A comment on its own line continues the one above, so a
            # directive split over two lines is still one sentence.
            if joined and not line[:start].strip():
                blocks[-1][1].append(body)
            else:
                blocks.append((offset + start, [body]))
        joined = bool(m)
        offset += len(line) + 1
    return [(at, " ".join(bodies)) for at, bodies in blocks]


def _hidden_spans(raw):
    """(kind, start, body, prose_counts) for every span a reader cannot see.

    `prose_counts` is False where hiding prose is ordinary practice (comments,
    a tiny table font), so only a directive there is worth a finding.
    """
    spans = [("a comment", at, body, False) for at, body in _comment_blocks(raw)]
    for rx in (IFFALSE_RX, _env_rx(("comment",))):
        spans.extend(("a disabled block", m.start(), m.group(0), False)
                     for m in rx.finditer(raw))
    live = COMMENT_RX.sub(lambda m: m.group(1) + " " * (len(m.group(0))
                                                        - len(m.group(1))), raw)
    for m in WHITE_GROUP_RX.finditer(live):
        end = group_end(live, m.end())
        if end is not None:
            spans.append(("white text", m.start(), live[m.end() + 1:end - 1],
                          True))
    for kind, rx, prose_counts in (
            ("white text", WHITE_SWITCH_RX, True),
            ("a zero-size font", ZERO_FONT_RX, True),
            ("transparent text", INVISIBLE_RX, True),
            ("tiny text", TINY_RX, False)):
        for m in rx.finditer(live):
            spans.append((kind, m.start(),
                          live[m.end():_switch_end(live, m.end())],
                          prose_counts))
    return spans


def concealed(raw):
    """Safety findings for text in the source that the page does not show."""
    findings = []
    for kind, start, body, prose_counts in _hidden_spans(raw):
        words = re.sub(r"\\[A-Za-z]+\*?(?:\{[^{}]*\})?|[{}]", " ", body)
        hit = DIRECTIVE_RX.search(words) or REVIEW_STEERING_RX.search(words)
        line = line_of(raw, start)
        if hit:
            findings.append(make(
                HIDDEN_DIRECTIVE_ID, "Instruction hidden in %s" % kind,
                BAND, SYNTH(HIDDEN_DIRECTIVE_ID), line,
                match=_flat(words, 80),
                excerpt="Concealed text addressing an agent: %s. %s"
                        % (_flat(hit.group(0), 60), REVIEW)))
        elif prose_counts and len(words.split()) >= MIN_HIDDEN_WORDS:
            findings.append(make(
                HIDDEN_TEXT_ID, "Hidden text with no visible purpose",
                BAND, SYNTH(HIDDEN_TEXT_ID), line,
                match=_flat(words, 80),
                excerpt="%s a reader never sees, carrying prose. Not an "
                        "attack on its own. Worth one look at why it is here."
                        % (kind[0].upper() + kind[1:])))
    return findings


def merge_safety(findings, raw):
    """`findings` from a scan of the source, plus what LaTeX conceals.

    A directive reported as concealed replaces the softer visible-text report
    of the same line.
    """
    hidden = concealed(raw)
    lines = {f["line"] for f in hidden if f["id"] == HIDDEN_DIRECTIVE_ID}
    kept = [f for f in findings
            if not (f["id"] == VISIBLE_DIRECTIVE_ID and f["line"] in lines)]
    return kept + hidden
