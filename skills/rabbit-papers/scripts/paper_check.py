#!/usr/bin/env python3
"""
Check a research paper, LaTeX or Markdown, for what a script can settle.

Citations against the reference list, cross-references against labels, numbers
in the abstract against the body, figures and tables against the text, a few
claim words worth a second look, and the rabbit-writes engine at the academic
register. Nothing here judges whether the argument holds or whether a cited work
supports the sentence citing it: that is the reading in SKILL.md.

No network unless --lookup is given. Stdlib only, 3.9+.
"""

import argparse
import hashlib
import importlib.util
import json
import os
import re
import sys
from collections import Counter

from _bootstrap import SCAN_PATH, cli_error  # noqa: F401

import bib                                    # noqa: E402
from rwlib import drift                       # noqa: E402
from rwlib import facts                       # noqa: E402
from rwlib import findings as findings_mod    # noqa: E402
from rwlib import latex_text                  # noqa: E402
from rwlib import suppress                    # noqa: E402
from rwlib import voices as voices_mod        # noqa: E402
from rwlib.markdown import FENCE_RX, INLINE_CODE_RX, blank_all, line_of  # noqa: E402

PROFILE = "academic"

INPUT_RX = re.compile(r"\\(?:input|include|subfile)\s*\{([^}]+)\}")
BIBFILE_RX = re.compile(
    r"\\(?:bibliography|addbibresource)\s*(?:\[[^\]]*\])?\{([^}]+)\}")
CITE_RX = re.compile(
    r"\\(%s)\*?(?![A-Za-z])" % "|".join(sorted(
        latex_text.CITE_COMMANDS
        | {"nocite", "cites", "parencites", "textcites", "autocites"},
        key=len, reverse=True)))
LABEL_RX = re.compile(r"\\label\s*\{([^}]+)\}")
REF_RX = re.compile(r"\\(%s)\*?(?![A-Za-z])\s*\{([^}]+)\}" % "|".join(sorted(
    latex_text.REF_COMMANDS, key=len, reverse=True)))
BIBITEM_RX = re.compile(r"\\bibitem\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}")
# biblatex writes one \entry{key}{type}{} per reference into its .bbl.
BBL_ENTRY_RX = re.compile(r"\\entry\s*\{([^}]+)\}")
FLOAT_RX = re.compile(
    r"\\begin\s*\{(figure|table)(\*?)\}(.*?)\\end\s*\{\1\2\}", re.S)
ABSTRACT_RX = re.compile(r"\\begin\s*\{abstract\}(.*?)\\end\s*\{abstract\}",
                         re.S)
ABSTRACT_CMD_RX = re.compile(r"\\abstract\s*(?=\{)")
MATH_RX = re.compile(
    r"\\begin\s*\{(equation|align|gather|multline|eqnarray|flalign)(\*?)\}"
    r"(.*?)\\end\s*\{\1\2\}|\\\[(.*?)\\\]|\$\$(.*?)\$\$|(?<!\\)\$([^$]+)\$",
    re.S)

MISSING_RX = re.compile(r"\[MISSING\b[^\]]*\]")
NUMERIC_CITE_RX = re.compile(
    r"\[(\d{1,3}(?:\s*[,\u2013-]\s*\d{1,3})*)\](?![(:\[])")
MD_CITE_GROUP_RX = re.compile(r"\[([^\[\]]*@[^\[\]]+)\]")
MD_KEY_RX = re.compile(r"(?<![\w.])@([A-Za-z0-9_](?:[\w:.+-]*[A-Za-z0-9_])?)")
REFERENCES_HEADING_RX = re.compile(
    r"(?im)^#{1,4}\s*(?:\d+\.?\s*)?(?:references|bibliography|works cited)\s*$")
REFERENCE_ENTRY_RX = re.compile(r"(?m)^\s*(?:\[(\d{1,3})\]|(\d{1,3})\.)\s+\S")

# Claim words worth a second look, never a verdict. Each is P2.
NOVELTY_RX = re.compile(
    r"(?i)\b(?:for the first time|(?:are|is) the first (?:to|work|study|\w+ "
    r"(?:that|to))|the first (?:to|work to|study to))\b")
OVERCLAIM_RX = re.compile(
    r"(?i)\b(?:clearly (?:demonstrates?|shows?|proves?)|undoubtedly|"
    r"unprecedented|revolutionary|guarantees? that|guaranteed to|we guarantee|"
    r"proves? that)\b")
# Only the word attached to a result. Bare "significant" is in 17 of the 19
# corpus papers, so it says how papers are written and not which claim is weak.
SIGNIFICANT_RX = re.compile(
    r"(?i)\bsignificant(?:ly)?\s+(?:improv\w*|outperform\w*|better|higher|"
    r"lower|increas\w*|decreas\w*|reduc\w*|gains?|speed\w*|boost\w*)")
TESTED_RX = re.compile(r"(?i)\d|\bp\s*[<=]|\btest\b|confidence interval")

# Arithmetic a reader can check without the data. Each is P1.
# A p value is a probability: never exactly zero, never above one. Only a value
# written with a decimal point counts, so the norm in "L_p with p = 2" is quiet.
P_SPACE = r"(?:\s|~|\\[,;:! ]|[{}])*"
# Not after "_" either: L_P is a subscripted name, and in a TikZ node it sat
# beside \rule{1.6mm} and read as "p = 1.6" in an arXiv source.
P_VALUE_RX = re.compile(
    r"(?<![A-Za-z\\_])[pP](?:[\s-]?values?)?" + P_SPACE
    + r"(?:=|<|\\leq?(?![A-Za-z])|\u2264)" + P_SPACE + r"(?P<val>\d*\.\d+)")
# "5.2 x 10^-8", "5.2e-8", "5.2 \u00d7 10\u207b\u2078", and LaTeX's "5.2 \times 10^{-8}", which
# latex_text.plain renders as "5.2  10  -8". Without this the mantissa alone
# reads as a p above one, and a genetics paper is full of them.
SUPERSCRIPT = str.maketrans("\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077"
                            "\u2078\u2079\u207b\u207a", "0123456789-+")
P_EXPONENT_RX = re.compile(
    r"\s*(?:[eE]\s*(?P<e>[-+\u2212]?\d+)"
    r"|(?:[x\u00d7*\u22c5]|\\times|\\cdot)?\s*10\s*(?:\^|\*\*|<sup>)?\s*\{?\s*"
    r"(?P<ten>[-\u2212\u207b]\s*[\d\u2070-\u2079\u00b9\u00b2\u00b3]+))")
# p is also a model's parameter: dropout p, top-p sampling, a Bernoulli p. A
# value of zero there is a setting, not an impossible test result.
P_PARAMETER_RX = re.compile(
    r"(?i)\b(?:dropout|top|nucleus|keep|sampling|bernoulli|probabilit(?:y|ies)"
    r"|rate)[\s-]*$")
# An estimate written straight before its interval, with at most a unit
# between: "OR 1.1 (95% CI 1.3-2.6)", "18.6 per 10,000 births (95% CI: ...)",
# "-0.07, 95% CI [-0.09, -0.05]". The lookbehinds keep "10,000" and the "000"
# inside it from being read as the estimate.
CI_NUMBER = r"[-\u2212]?\d+(?:[.\u00b7]\d+)?"
CI_RX = re.compile(
    r"(?<![\w.,/\u2212-])(?<!per )(?P<est>%s)\s*%%?"
    r"(?:\s*\u00b0\s*[CF]|\s*(?:per\s+|/)\d[\d,]*(?:\s+[A-Za-z]+){0,3}"
    r"|\s+times\s+(?:greater|higher|lower|more|less|fewer))?"
    r"\s*(?:[,;]\s*|\(\s*|\[\s*)"
    r"(?:\d{2}(?:\.\d+)?\s*%%\s*)?(?:CI|confidence interval)"
    r"(?:\s*\d{2}(?:\.\d+)?\s*%%)?\s*[:=,]?\s*"
    r"(?:(?P<lo>%s)\s*%%?\s*(?:to|--?|[\u2013\u2014\u2212])\s*(?P<hi>%s)"
    r"|[\[(]\s*(?P<lo2>%s)\s*%%?\s*[,;]\s*(?P<hi2>%s)\s*%%?\s*[\])])"
    % ((CI_NUMBER,) * 5))
# What an interval is centred on when there is no effect: 1 for a ratio, 0 for
# a difference or a coefficient. The nearest label before the estimate decides,
# and an estimate with neither is left alone.
NULL_LABEL_RX = re.compile(
    r"(?i)(?P<ratio>\b(?:a?OR|a?RR|a?HR|a?IRR|a?PR)\b|\bratio\b|relative risk)"
    r"|(?P<diff>\b(?:S?MD|beta|coefficient)\b|\u03b2|difference)")
# The p value that belongs to an interval follows it inside the same clause,
# and the clause ends at the next estimate.
P_TAIL_RX = re.compile(r"\.\s|\n\s*\n|\bCI\b|\band\b|\bwhile\b|\bwhereas\b")
SIGNIFICANCE = 0.05
# A year straight before an interval ("in 2020 (95% CI 4.1-4.9)") is when the
# estimate was made, not the estimate.
YEAR_RX = re.compile(r"(?:1[89]|20)\d\d$")
# A note to self left in the deliverable. TK is left out: it is a gene symbol.
# A bare XXX is how a double-blind draft redacts a name ("the XXX ethics
# board"), so only the "XXX:" note form counts.
TODO_RX = re.compile(r"\b(?:TODO|TBD|FIXME)\b|\bXXX:")
TABLE_ROW_RX = re.compile(r"(?m)^[ \t]*\|.*$")
# Traces of how the text was produced, left in the deliverable. None of these
# is in the 19 corpus papers or the 100 READMEs. "as an AI" was dropped: a
# README used it about the product. "Word count: 2998" was dropped too: BMJ,
# JAMA, and the Lancet require it on the title page.
RESIDUE_RX = re.compile(
    r"(?i)\bverified:|\[derived:[^\]]*\]|\bper the (?:supplied|provided|attached) "
    r"(?:notes|context|materials|outline|data)\b|\bunit U\d{3}\b|\bpadded to "
    r"(?:reach|meet|hit) (?:the )?(?:length|word count|target)\b")
# A float goes where LaTeX puts it, so "the table below" can end up above.
FLOAT_POSITION_RX = re.compile(
    r"(?i)\b(?:the|this) (?:table|figure|chart|diagram) (?:below|above)\b"
    r"|\bthe following (?:table|figure)\b")
# What an abstract says when it reports something: an active finding verb, a
# passive one (how a review reports), a comparison, a change, a p, a percent.
# Every one of the 19 corpus abstracts has one.
RESULT_RX = re.compile(
    r"(?i)\b(?:we|(?:our |the |these )?(?:results?|findings?|analys[ie]s|data|"
    r"estimates?|models?)) (?:also )?(?:show|showed|shown|shows|find|found|finds|"
    r"demonstrate[sd]?|indicate[sd]?|reveal(?:ed|s)?|suggest(?:ed|s)?|"
    r"confirm(?:ed|s)?|identif(?:y|ied|ies)|observe[ds]?|report(?:ed|s)?|"
    r"estimate[ds]?)\b"
    r"|\b(?:was|were|is|are) (?:significantly |positively |negatively |"
    r"strongly )?(?:associated|correlated|linked|higher|lower|greater|"
    r"longer|shorter|larger|smaller|faster|slower|fewer|"
    r"more likely|less likely|identified|found|observed|detected|included)\b"
    r"|\b(?:emerged|increased|decreased|reduced|improved|outperform\w*|"
    r"yield(?:ed|s)?|achiev(?:ed|es)|reach(?:ed|es))\b"
    r"|\bp\s*[<=]|\d+(?:\.\d+)?\s*%")
# "relative standard deviation (RSD)". At least half the letters are capitals,
# so a name in brackets such as (LeCun) is not an acronym.
ACRONYM_DEF_RX = re.compile(r"\((?=[A-Za-z0-9]*[A-Z][A-Za-z0-9]*[A-Z])"
                            r"([A-Za-z][A-Za-z0-9]{1,9}?)(s?)\)")
ACRONYM_USE_RX = re.compile(r"(?<![\w-])([A-Z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*?)"
                            r"(s?)(?![\w-])")
# Below this a repeated paragraph is a stock line such as "Not applicable."
DUPLICATE_MIN_WORDS = 20

# Bare integers below this are counts such as "3 datasets", which the body
# usually spells out. Reporting them buries the numbers that matter.
SMALL_INTEGER = 10


def finding(fid, label, priority, line, detail, match=""):
    return findings_mod.make(fid, label, "structure", priority, line,
                             match=match, excerpt=detail)


# ---------------------------------------------------------------------------
# loading
# ---------------------------------------------------------------------------

def read(path):
    with open(path, encoding="utf-8-sig") as fh:
        return fh.read()


def read_hashed(path):
    """(text as read() gives it, SHA-256 of the same bytes)."""
    with open(path, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    return text, hashlib.sha256(data).hexdigest()


def _inside(path, root):
    real = os.path.realpath(path)
    return real == root or real.startswith(root + os.sep)


class Paper:
    """The main file and everything it pulls in, plus its reference list."""

    def __init__(self, main, bib_paths=()):
        self.main = os.path.abspath(main)
        self.root = os.path.realpath(os.path.dirname(self.main))
        self.is_tex = latex_text.is_latex(main)
        self.parts = {}          # relpath -> raw
        self.findings = {}       # relpath -> [finding]
        self.notes = []
        self.entries = []        # bib entries, each with a "file"
        self.cited = set()       # every cited key, "*" for \nocite{*}
        self.digests = {}        # relpath -> SHA-256 of the bytes checked
        self.included_at = {}    # relpath -> (parent, line, offset) of its \input
        self._load(self.main)
        self.main_name = self._name(self.main)
        self.bbl_keys = self._read_bbl()
        self._load_bibliography(bib_paths)

    def _read_bbl(self):
        """Keys in the .bbl named after the main file, or None without one.

        arXiv and many journals take the .bbl and not the .bib. 5 of 18 arXiv
        sources measured ship only the .bbl, and arXiv built every one.
        """
        path = os.path.splitext(self.main)[0] + ".bbl"
        if not self.is_tex or not os.path.isfile(path):
            return None
        text = read(path)
        return ({m.group(1).strip() for m in BIBITEM_RX.finditer(text)}
                | {m.group(1).strip() for m in BBL_ENTRY_RX.finditer(text)})

    def _name(self, path):
        # A label for output, never reopened. "/" on every platform, so a
        # finding and a --json key read the same on Windows (CI caught
        # "sections\\results.tex").
        rel = os.path.relpath(os.path.realpath(path), self.root)
        return rel.replace(os.sep, "/")

    def add(self, name, *found):
        self.findings.setdefault(name, []).extend(found)

    def _resolve(self, name, extension):
        path = os.path.join(self.root, name.strip())
        if not os.path.splitext(path)[1]:
            path += extension
        return path

    def _load(self, path):
        name = self._name(path)
        if name in self.parts:
            return
        raw, self.digests[name] = read_hashed(path)
        self.parts[name] = raw
        self.findings.setdefault(name, [])
        if not self.is_tex:
            return
        live = latex_text.live(raw)
        for m in INPUT_RX.finditer(live):
            child = self._resolve(m.group(1), ".tex")
            line = line_of(live, m.start())
            # A paper is data from somewhere. An include that walks out of its
            # own directory is not followed.
            if not _inside(child, self.root):
                self.notes.append("%s:%d includes %s, outside the paper's "
                                  "directory, not read"
                                  % (name, line, m.group(1)))
            elif not os.path.isfile(child):
                self.add(name, finding(
                    "paper-input-missing", "Included file not found", "P0",
                    line, "%s does not exist" % m.group(1), m.group(1)))
            else:
                self.included_at.setdefault(self._name(child),
                                            (name, line, m.start()))
                self._load(child)

    def _load_bibliography(self, given):
        paths = [os.path.abspath(p) for p in given]
        if not paths:
            declared = []
            for name, raw in self.parts.items():
                if self.is_tex:
                    for m in BIBFILE_RX.finditer(latex_text.live(raw)):
                        declared.extend((name, part)
                                        for part in m.group(1).split(","))
                else:
                    front = re.match(r"\A---\n(.*?)\n---\n", raw, re.S)
                    if front:
                        declared.extend((name, v) for v in re.findall(
                            r"(?m)^bibliography:\s*[\"']?([^\"'\n\[\]]+)",
                            front.group(1)))
            for name, value in declared:
                path = self._resolve(value, ".bib")
                if not _inside(path, self.root):
                    self.notes.append("bibliography %s is outside the paper's "
                                      "directory. Pass it with --bib" % value)
                elif not os.path.isfile(path) and self.bbl_keys is not None:
                    self.notes.append(
                        "%s is not here, so cited keys were checked against "
                        "%s.bbl" % (value.strip(), os.path.splitext(
                            os.path.basename(self.main))[0]))
                elif not os.path.isfile(path):
                    self.add(name, finding(
                        "paper-input-missing", "Bibliography file not found",
                        "P0", 1, "%s does not exist" % value, value))
                else:
                    paths.append(path)
        self.bib_names = []
        for path in dict.fromkeys(paths):
            name = self._name(path)
            raw, self.digests[name] = read_hashed(path)
            self.bib_names.append(name)
            self.findings.setdefault(name, [])
            for entry in bib.parse(raw):
                entry["file"] = name
                self.entries.append(entry)

    def text(self, raw):
        """The source that a reader gets, markup and all."""
        if self.is_tex:
            return latex_text.live(raw)
        return blank_all(raw, FENCE_RX, INLINE_CODE_RX)


# ---------------------------------------------------------------------------
# citations
# ---------------------------------------------------------------------------

def tex_citations(text):
    """[(command, key, line)] for every key a citation command names."""
    out = []
    for m in CITE_RX.finditer(text):
        command, pos = m.group(1), m.end()
        many = command.endswith("cites")
        while True:
            while pos < len(text) and text[pos] in " \t\n":
                pos += 1
            if pos < len(text) and text[pos] == "[":
                end = latex_text.group_end(text, pos, "[", "]")
            elif pos < len(text) and text[pos] == "{":
                end = latex_text.group_end(text, pos)
                if end is None:
                    break
                line = line_of(text, m.start())
                out.extend((command, key.strip(), line)
                           for key in text[pos + 1:end - 1].split(",")
                           if key.strip())
                if not many:
                    break
            else:
                break
            if end is None:
                break
            pos = end
    return out


def check_keys(paper, cited, defined_extra=()):
    """`cited` is [(file, key, line)]. Undefined, uncited, and entry defects."""
    cite_all = any(key == "*" for _, key, _ in cited)
    defined = {e["key"] for e in paper.entries} | set(defined_extra)
    if cited and not defined:
        name, _, line = cited[0]
        paper.add(name, finding(
            "paper-no-bibliography", "Citations and no reference list", "P1",
            line, "no .bib or \\bibitem was found, so keys were not checked. "
            "Pass --bib"))
    elif defined:
        seen = set()
        for name, key, line in cited:
            if key != "*" and key not in defined and (name, key) not in seen:
                seen.add((name, key))
                paper.add(name, finding(
                    "paper-cite-undefined", "Citation with no entry", "P0",
                    line, "%r is cited and defined nowhere" % key, key))
    used = {key for _, key, _ in cited}
    paper.cited |= used
    # BibTeX, biblatex, and pandoc print only what is cited, so an uncited
    # .bib entry never reaches the reader. Measured on 18 arXiv sources: 9
    # shipped a shared .bib, and per-entry P1s came to 4010 uncited and 850
    # duplicate or missing-field findings on entries the PDF never showed.
    # Uncited is one P2 per file, and an entry defect counts only when the
    # entry is cited. A duplicate pair needs both cited, since only then does
    # the reader see the work twice (177 pairs had one side cited).
    live = (lambda key: True) if cite_all else (lambda key: key in used)
    if not cite_all:
        spare = {}
        for e in paper.entries:
            if e["key"] not in used:
                spare.setdefault(e["file"], []).append(e)
        for name, entries in spare.items():
            keys = [e["key"] for e in entries]
            paper.add(name, finding(
                "paper-bib-uncited", "Entries never cited", "P2",
                entries[0]["line"],
                "%d never cited (%s%s). The bibliography prints only cited "
                "entries, so this is housekeeping"
                % (len(keys), ", ".join(keys[:5]),
                   ", ..." if len(keys) > 5 else ""), keys[0]))
    for fid, label, e, detail, other in bib.problems(paper.entries):
        if live(e["key"]) and (other is None or live(other)):
            paper.add(e["file"], finding(fid, label, "P1", e["line"], detail,
                                         e["key"]))


def expand(group):
    """"3, 5-7" as {3, 5, 6, 7}."""
    out = set()
    for piece in group.split(","):
        ends = [int(n) for n in re.split(r"[\u2013-]", piece) if n.strip()]
        if ends:
            out.update(range(ends[0], ends[-1] + 1))
    return out


def check_markdown_citations(paper):
    cited = []
    for name, raw in paper.parts.items():
        text = paper.text(raw)
        for m in MD_CITE_GROUP_RX.finditer(text):
            cited.extend((name, key, line_of(text, m.start()))
                         for key in MD_KEY_RX.findall(m.group(1)))

        heading = REFERENCES_HEADING_RX.search(text)
        if not heading:
            continue
        body, tail = text[:heading.start()], text[heading.end():]
        following = re.search(r"(?m)^#{1,4}\s", tail)
        if following:
            tail = tail[:following.start()]
        listed = {}
        for m in REFERENCE_ENTRY_RX.finditer(tail):
            number = int(m.group(1) or m.group(2))
            listed.setdefault(number, line_of(text, heading.end() + m.start(
                1 if m.group(1) else 2)))
        if not listed:
            continue
        used = {}
        for m in NUMERIC_CITE_RX.finditer(body):
            for number in expand(m.group(1)):
                used.setdefault(number, line_of(body, m.start()))
        for number in sorted(set(used) - set(listed)):
            paper.add(name, finding(
                "paper-cite-undefined", "Citation with no entry", "P0",
                used[number], "[%d] has no entry in the reference list"
                % number, "[%d]" % number))
        for number in sorted(set(listed) - set(used)):
            paper.add(name, finding(
                "paper-bib-uncited", "Entry never cited", "P1", listed[number],
                "reference %d is never cited" % number, "[%d]" % number))
    if cited or paper.entries:
        check_keys(paper, cited)


# ---------------------------------------------------------------------------
# LaTeX structure
# ---------------------------------------------------------------------------

def check_tex(paper):
    cited, bibitems, labels, refs = [], set(), {}, []
    floats = []
    for name, raw in paper.parts.items():
        text = latex_text.live(raw)
        cited.extend((name, key, line)
                     for _, key, line in tex_citations(text))
        bibitems.update(m.group(1).strip()
                        for m in BIBITEM_RX.finditer(text))
        for m in LABEL_RX.finditer(text):
            label, line = m.group(1).strip(), line_of(text, m.start())
            if label in labels:
                paper.add(name, finding(
                    "paper-label-duplicate", "Label defined twice", "P1", line,
                    "%r is also defined in %s:%d"
                    % ((label,) + labels[label]), label))
            labels.setdefault(label, (name, line))
        for m in REF_RX.finditer(text):
            refs.extend((name, label.strip(), line_of(text, m.start()))
                        for label in m.group(2).split(","))
        for m in FLOAT_RX.finditer(text):
            floats.append((name, m.group(1), line_of(text, m.start()),
                           m.group(3)))

    # The .bbl is what arXiv and most journals typeset from. One arXiv source
    # ships two .bib files its 00README marks "ignore" and a .bbl holding three
    # keys neither has, so a key counts as defined in either.
    if paper.bbl_keys:
        bibitems |= paper.bbl_keys
    check_keys(paper, cited, bibitems)

    seen = set()
    for name, label, line in refs:
        if label not in labels and (name, label) not in seen:
            seen.add((name, label))
            paper.add(name, finding(
                "paper-ref-undefined", "Reference to a missing label", "P0",
                line, "%r is referenced and labelled nowhere" % label, label))

    referenced = {label for _, label, _ in refs}
    for name, kind, line, body in floats:
        if "\\caption" not in body:
            paper.add(name, finding(
                "paper-float-caption", "%s with no caption" % kind.title(),
                "P1", line, "a reader cannot tell what this %s shows" % kind))
        own = [m.group(1).strip() for m in LABEL_RX.finditer(body)]
        if not any(label in referenced for label in own):
            paper.add(name, finding(
                "paper-float-unreferenced",
                "%s never referenced" % kind.title(), "P1", line,
                "the text never points at it, so say what it shows or cut it",
                ", ".join(own)))


# ---------------------------------------------------------------------------
# numbers
# ---------------------------------------------------------------------------

# The digits in GPT-4 or COVID-19 are part of a name. Typeset hyphens too.
IDENTIFIER_RX = re.compile(r"(?<=[A-Za-z])[-\u2010\u2011]\d+")


def values(text):
    """[(value, raw)] with format stripped, so 94.2% matches a cell of 94.2."""
    out = []
    for canonical, raw in facts.numbers(IDENTIFIER_RX.sub(" ", text)):
        body = canonical.replace("version:", "")
        if body.startswith("range:"):
            ends = body[len("range:"):].rstrip("%").split("-")
        else:
            ends = [body.rstrip("%")]
        out.extend((facts.canonical_number(end), raw) for end in ends)
    return out


def split_abstract(paper):
    """(file, first line, abstract source, everything else) or None."""
    found, rest = None, []
    for name, raw in paper.parts.items():
        text = paper.text(raw)
        span = None
        if found is None and paper.is_tex:
            m = ABSTRACT_RX.search(text)
            if m:
                span = (m.start(1), m.end(1))
            else:
                m = ABSTRACT_CMD_RX.search(text)
                end = latex_text.group_end(text, m.end()) if m else None
                if end:
                    span = (m.end() + 1, end - 1)
        elif found is None:
            m = re.search(r"(?im)^#{1,3}\s*abstract\s*$", text)
            if m:
                following = re.search(r"(?m)^#{1,6}\s", text[m.end():])
                span = (m.end(), m.end() + following.start()
                        if following else len(text))
        if span:
            found = (name, line_of(text, span[0]), text[span[0]:span[1]])
            text = text[:span[0]] + text[span[1]:]
        rest.append(text)
    return found and found + ("\n".join(rest),)


def check_abstract_numbers(paper):
    split = split_abstract(paper)
    if not split:
        paper.notes.append("no abstract found, so its numbers were not checked")
        return
    name, start, abstract, body = split
    clean = latex_text.plain if paper.is_tex else (lambda t: t)
    stated = {value for value, _ in values(clean(body))}
    cleaned, seen = clean(abstract), set()
    # arXiv's abstract field takes no \cite, so a reference is typed in:
    # "[SIAM J. Optim., 2025]", "[Martinez et al. Front. Neurosci. 19]". 3 of
    # 4 abstract-number hits on 18 arXiv sources. An interval in brackets has
    # neither "et al" nor a year, so it is still read.
    inline_ref = re.compile(r"\[[^\[\]\n]*(?:\bet al\b|\b(?:1[89]|20)\d\d\b)"
                            r"[^\[\]\n]*\]")
    for value, raw in values(inline_ref.sub(" ", cleaned)):
        if value in stated or raw in seen:
            continue
        if value.isdigit() and int(value) < SMALL_INTEGER and "%" not in raw:
            continue
        seen.add(raw)
        at = cleaned.find(raw)
        paper.add(name, finding(
            "paper-abstract-number", "Abstract number the body never states",
            "P1", start + (cleaned.count("\n", 0, at) if at >= 0 else 0),
            "%r is in the abstract and nowhere else in the paper. State it in "
            "the results, or say there how it is derived" % raw, raw))


# ---------------------------------------------------------------------------
# claims and markers
# ---------------------------------------------------------------------------

def sentence_around(text, start, end):
    lead = max((m.end() for m in re.finditer(r"[.!?]\s|\n\s*\n",
                                             text[:start])), default=0)
    stop = re.search(r"[.!?](?:\s|$)|\n\s*\n", text[end:])
    return text[lead:end + stop.end() if stop else len(text)]


def check_claims(paper):
    for name, raw in paper.parts.items():
        text = paper.text(raw)
        for m in MISSING_RX.finditer(text):
            paper.add(name, finding(
                "paper-missing-marker", "Unfilled gap", "P0",
                line_of(text, m.start()), "supply it or cut the claim",
                m.group(0)))
        prose = (latex_text.mask(raw) if paper.is_tex
                 else blank_all(raw, FENCE_RX, INLINE_CODE_RX))
        for rx, fid, label, detail in (
                (NOVELTY_RX, "paper-claim-novelty", "Unbounded novelty claim",
                 "name the search that supports it and its date, or cut it"),
                (OVERCLAIM_RX, "paper-claim-strength", "Claim-strength word",
                 "check the evidence reaches this far"),
                (SIGNIFICANT_RX, "paper-claim-significant",
                 "\"significant\" with no number or test",
                 "give the effect size or the test, or use another word")):
            for m in rx.finditer(prose):
                # A citation marker is not the number that backs the word.
                if (rx is SIGNIFICANT_RX and TESTED_RX.search(
                        NUMERIC_CITE_RX.sub("", sentence_around(
                            prose, m.start(), m.end())))):
                    continue
                paper.add(name, finding(
                    fid, label, "P2", line_of(prose, m.start()), detail,
                    m.group(0)))


def _number(text):
    return float(text.replace("\u2212", "-").replace("\u00b7", "."))


RESTATED_ENV_RX = re.compile(
    r"(?s)\\begin\s*\{((?:theorem|lemma|proposition|corollary|assumption|"
    r"definition|claim|conjecture|hypothesis|restatable)\*?)\}.*?"
    r"\\end\s*\{\1\}")
CAPTION_RX = re.compile(
    r"\\caption(?:of\s*\{[^}]*\})?\s*(?:\[[^\]]*\])?\s*\{")


def _prose_paragraphs(raw):
    """A LaTeX part's prose, for finding a repeated paragraph.

    On 18 arXiv sources, plain text gave 36 repeats in 6 papers and none was
    a defect: equations, TikZ code, a caption shared by a figure series, and
    a theorem restated before its proof in an appendix. mask drops the
    first two, and the restated forms are blanked here, line for line.
    """
    blank = lambda s: re.sub(r"[^\n]", " ", s)  # noqa: E731
    text = RESTATED_ENV_RX.sub(lambda m: blank(m.group(0)), raw)
    for m in reversed(list(CAPTION_RX.finditer(text))):
        end = latex_text.group_end(text, m.end() - 1)
        if end:
            text = text[:m.start()] + blank(text[m.start():end]) + text[end:]
    return latex_text.mask(text)


def _p_value(text, m):
    """The p value P_VALUE_RX matched, with any power of ten after it."""
    value = float(m.group("val"))
    power = P_EXPONENT_RX.match(text, m.end())
    if power:
        exponent = (power.group("e") or power.group("ten")).translate(
            SUPERSCRIPT).replace("\u2212", "-")
        value *= 10.0 ** int(re.sub(r"\s", "", exponent))
    return value


def _reading_key(paper, name, line, offset):
    """Where a position falls in the typeset paper, as a sortable tuple.

    A file is read where its parent inputs it, so text after an \\input in the
    main file comes after everything in the included file.
    """
    key, seen = ((line, offset),), {name}
    while name in paper.included_at:
        name, line, offset = paper.included_at[name]
        if name in seen:
            break
        seen.add(name)
        key = ((line, offset),) + key
    return key


def _null(before):
    found = None
    for m in NULL_LABEL_RX.finditer(before):
        found = 1.0 if m.group("ratio") else 0.0
    return found


def _expansion(before, acronym):
    """The words before "(XYZ)" whose initials spell it, or None.

    Hyphenated parts count as words, so "non-communicable diseases" spells NCD.
    The shortest run that starts on the first letter wins.
    """
    found = re.findall(r"[A-Za-z][A-Za-z0-9']*", before)[-10:]
    letters = acronym.lower()
    for start in range(len(found) - 1, -1, -1):
        if len(found) - start > len(letters) + 3:
            break
        parts = [piece for word in found[start:]
                 for piece in re.split(r"[-']", word) if piece]
        if not parts or parts[0][0].lower() != letters[0]:
            continue
        initials = iter("".join(piece[0].lower() for piece in parts))
        if all(ch in initials for ch in letters):
            return " ".join(found[start:]).lower()
    return None


# Content words shared by an abstract sentence and the body sentence it
# restates. At 0.4 a merged two-clause sentence paired with one clause of it in
# the corpus. At 0.5 the 19 papers give nothing, and a planted hedge still pairs.
HEDGE_PAIR_OVERLAP = 0.5
HEDGE_MIN_WORDS = 6


def _content(sentence):
    return set(re.findall(r"[a-z][a-z-]{3,}", sentence.lower()))


MD_TABLE_RX = re.compile(r"(?m)(?:^[ \t]*\|.*\n?){2,}")
MD_CAPTION_RX = re.compile(r"(?im)^[ \t]*(?:\*\*|_)?table\s+(\d+)\b")
TABLE_NAME_RX = re.compile(r"(?i)\btables?\s*~?\s*(\d+)\b")
# "(Table 5, Fig 2)": the number may be read off the figure, which this check
# cannot see. Measured on the PLOS corpus with its tables kept.
FIG_CITE_RX = re.compile(r"(?i)\bfig(?:ure)?s?\.?\s*(?:~|\\ref|\d)")
# "using SPSS 26.0 (Table 6)": a software version, not a result. facts reads
# every decimal as a possible version, so the word before it decides.
SOFTWARE_BEFORE_RX = re.compile(
    r"(?i)\b(?:SPSS|Stata|SAS|R|Python|MATLAB|Prism|version|ver\.?)\s+v?$")
TEX_TABLE_FLOAT_RX = re.compile(r"(?s)\\begin\s*\{table\*?\}.*?\\end\s*\{table\*?\}")


def _decimals(value):
    return len(value.split(".")[1]) if "." in value else 0


def _in_cells(value, cells):
    """Stated in the table, exactly or as a cell rounded to the prose's places."""
    if value in cells:
        return True
    try:
        number = float(value)
    except ValueError:
        return True
    places = _decimals(value)
    for cell in cells:
        try:
            if round(float(cell), places) == number:
                return True
        except ValueError:
            continue
    return False


def _tables(paper):
    """{key: set of cell values}, keyed by label in LaTeX, by number in Markdown."""
    out = {}
    for raw in paper.parts.values():
        text = paper.text(raw)
        if paper.is_tex:
            for m in FLOAT_RX.finditer(text):
                if m.group(1) != "table":
                    continue
                cells = {v for v, _ in values(latex_text.plain(
                    re.sub(r"\\caption\s*\{[^}]*\}", " ", m.group(3))))}
                for label in LABEL_RX.findall(m.group(3)):
                    out[label.strip()] = cells
        else:
            for m in MD_TABLE_RX.finditer(text):
                near = (text[max(0, m.start() - 300):m.start()].splitlines()[-2:]
                        + text[m.end():m.end() + 300].splitlines()[:2])
                for line in near:
                    caption = MD_CAPTION_RX.match(line)
                    if caption:
                        out[caption.group(1)] = {v for v, _ in values(m.group(0))}
                        break
    return out


def check_table_numbers(paper):
    """A sentence that cites a table states a number the table does not hold."""
    tables = _tables(paper)
    if not tables:
        return
    for name, raw in paper.parts.items():
        text = paper.text(raw)
        if paper.is_tex:
            prose = re.sub(r"\\begin\s*\{(table|figure)\*?\}.*?\\end\s*\{\1\*?\}",
                           lambda m: re.sub(r"[^\n]", " ", m.group(0)), text,
                           flags=re.S)
            cites = [(m, [label.strip() for label in m.group(2).split(",")])
                     for m in REF_RX.finditer(prose)]
        else:
            prose = MD_TABLE_RX.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)),
                                    text)
            cites = [(m, [m.group(1)]) for m in TABLE_NAME_RX.finditer(prose)]
        seen = set()
        for m, keys in cites:
            keys = [k for k in keys if k in tables]
            if not keys:
                continue
            # A Markdown caption ("Table 1: ... (n = 126)") names its own
            # table and is not a sentence about it.
            if not paper.is_tex and MD_CAPTION_RX.match(
                    prose, prose.rfind("\n", 0, m.start()) + 1):
                continue
            sentence = sentence_around(prose, m.start(), m.end())
            if FIG_CITE_RX.search(sentence):
                continue
            sentence = TABLE_NAME_RX.sub(" ", REF_RX.sub(" ", sentence))
            sentence = NUMERIC_CITE_RX.sub(" ", sentence)
            if paper.is_tex:
                sentence = latex_text.plain(sentence)
            cells = set().union(*(tables[k] for k in keys))
            for value, raw_number in values(sentence):
                if value.isdigit() and int(value) < SMALL_INTEGER \
                        and "%" not in raw_number:
                    continue
                at = sentence.find(raw_number)
                if at > 0 and SOFTWARE_BEFORE_RX.search(sentence[:at]):
                    continue
                if _in_cells(value, cells) or (name, raw_number) in seen:
                    continue
                seen.add((name, raw_number))
                paper.add(name, finding(
                    "paper-table-number", "Number not in the table it cites",
                    "P2", line_of(prose, m.start()),
                    "%r is in a sentence citing %s and in none of its cells. "
                    "If it is derived, say how" % (raw_number, ", ".join(keys)),
                    raw_number))


def check_abstract_hedges(paper):
    """A claim the abstract hedges and the body states flat, or the reverse."""
    split = split_abstract(paper)
    if not split:
        return
    name, start, abstract, body = split
    clean = latex_text.plain if paper.is_tex else (lambda t: t)
    candidates = [(s, _content(s)) for s, _ in drift.units(clean(body))]
    for sentence, line in drift.units(clean(abstract)):
        words = _content(sentence)
        if len(words) < HEDGE_MIN_WORDS:
            continue
        best, score = None, 0.0
        for other, theirs in candidates:
            if theirs:
                overlap = len(words & theirs) / len(words | theirs)
                if overlap > score:
                    best, score = other, overlap
        if score < HEDGE_PAIR_OVERLAP:
            continue
        here = sorted(drift.hits(sentence)["hedge"].elements())
        there = sorted(drift.hits(best)["hedge"].elements())
        if bool(here) != bool(there):
            paper.add(name, finding(
                "paper-abstract-hedge", "Abstract and body hedge differently",
                "P2", start + line - 1,
                "abstract %s, body %s. Abstract: %s Body: %s" % (
                    "hedges (%s)" % ", ".join(here) if here else "is flat",
                    "hedges (%s)" % ", ".join(there) if there else "is flat",
                    _clip(sentence), _clip(best)), _clip(sentence)))


def check_acronyms(paper):
    """Used before its definition, defined twice, or two expansions.

    The abstract is left out: it defines its own acronyms for readers who stop
    there, and the body is expected to define them again.
    """
    split = split_abstract(paper)
    defined, used = {}, {}
    for name, raw in paper.parts.items():
        # Mask the abstract in the same text split_abstract searched, then
        # strip markup. Searching plain text for the raw abstract missed it
        # whenever the abstract held any LaTeX.
        text = paper.text(raw)
        if split and name == split[0] and split[2].strip():
            at = text.find(split[2])
            if at >= 0:
                end = at + len(split[2])
                text = text[:at] + re.sub(r"[^\n]", " ", text[at:end]) + text[end:]
        # A table abbreviates and defines in its own footnote, so its cells are
        # not a use. One table cell gave the only new finding when the PLOS
        # corpus kept its tables.
        blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))  # noqa: E731
        if paper.is_tex:
            text = latex_text.plain(TEX_TABLE_FLOAT_RX.sub(blank, text))
        else:
            text = TABLE_ROW_RX.sub(blank, text)
        for m in ACRONYM_DEF_RX.finditer(text):
            if sum(c.isupper() for c in m.group(1)) * 2 < len(m.group(1)):
                continue
            meaning = _expansion(text[max(0, m.start() - 160):m.start()],
                                 m.group(1))
            if meaning:
                line = line_of(text, m.start())
                defined.setdefault(m.group(1), []).append(
                    (_reading_key(paper, name, line, m.start()), name, line,
                     re.sub(r"s$", "", meaning)))
        for m in ACRONYM_USE_RX.finditer(text):
            line = line_of(text, m.start())
            used.setdefault(m.group(1), []).append(
                (_reading_key(paper, name, line, m.start()), name, line))
    for acronym, defs in sorted(defined.items()):
        defs.sort()
        first, def_name, def_line, meaning = defs[0]
        # The use inside "(RSD)" itself sits just after the definition point.
        limit = first[:-1] + ((first[-1][0], first[-1][1] - 2),)
        early = [u for u in sorted(used.get(acronym, [])) if u[0] < limit]
        if early:
            paper.add(early[0][1], finding(
                "paper-acronym-order", "Acronym used before it is defined",
                "P2", early[0][2], "%s is defined at %s:%d"
                % (acronym, def_name, def_line), acronym))
        meanings = sorted({d[3] for d in defs})
        if len(meanings) > 1:
            paper.add(defs[1][1], finding(
                "paper-acronym-meaning", "Acronym given two expansions", "P2",
                defs[1][2], "%s: %s" % (acronym, " / ".join(meanings)),
                acronym))
        elif len(defs) > 1:
            paper.add(defs[1][1], finding(
                "paper-acronym-twice", "Acronym defined again", "P2",
                defs[1][2], "%s is already defined at %s:%d"
                % (acronym, def_name, def_line), acronym))


def check_mechanics(paper):
    """p values, intervals, repeated paragraphs, and notes to self."""
    seen = {}
    for name, raw in paper.parts.items():
        text = latex_text.plain(raw) if paper.is_tex else paper.text(raw)
        for m in P_VALUE_RX.finditer(text):
            if P_PARAMETER_RX.search(text[max(0, m.start() - 20):m.start()]):
                continue
            value = _p_value(text, m)
            if value == 0 or value > 1:
                paper.add(name, finding(
                    "paper-p-value", "Impossible p value", "P1",
                    line_of(text, m.start()),
                    "a p value is above 0 and at most 1. Report a small one "
                    "as p < 0.001", m.group(0)))
        for m in CI_RX.finditer(text):
            if YEAR_RX.match(m.group("est")):
                continue
            estimate = _number(m.group("est"))
            low = _number(m.group("lo") or m.group("lo2"))
            high = _number(m.group("hi") or m.group("hi2"))
            if low > high or not low <= estimate <= high:
                paper.add(name, finding(
                    "paper-ci-estimate", "Estimate outside its own interval",
                    "P1", line_of(text, m.start()),
                    "%s is not between %s and %s. One of the three is wrong"
                    % (m.group("est"), low, high), " ".join(m.group(0).split())))
                continue
            null = _null(text[max(0, m.start() - 80):m.start()])
            tail = text[m.end():m.end() + 60]
            cut = P_TAIL_RX.search(tail)
            p = P_VALUE_RX.search(tail[:cut.start()] if cut else tail)
            # Strictly inside: a bound printed as the null itself is rounding.
            if (null is not None and low < null < high and p
                    and _p_value(tail, p) < SIGNIFICANCE):
                paper.add(name, finding(
                    "paper-ci-null", "Interval crosses the null, p says "
                    "significant", "P2", line_of(text, m.start()),
                    "%s to %s includes %s, which p below %s rules out. Check "
                    "which one is right" % (low, high, null, SIGNIFICANCE),
                    " ".join((m.group(0) + tail[:p.end()]).split())))
        dup_text = _prose_paragraphs(raw) if paper.is_tex else text
        for m in re.finditer(r"\S(?:.|\n(?![ \t]*\n))*", dup_text):
            key = " ".join(m.group(0).split())
            if len(key.split()) < DUPLICATE_MIN_WORDS:
                continue
            line = line_of(dup_text, m.start())
            if key in seen:
                paper.add(name, finding(
                    "paper-duplicate-paragraph", "Paragraph appears twice", "P1",
                    line, "the same paragraph is at %s:%d" % seen[key],
                    key[:60]))
            else:
                seen[key] = (name, line)
        prose = (latex_text.mask(raw) if paper.is_tex
                 else TABLE_ROW_RX.sub("", paper.text(raw)))
        for m in TODO_RX.finditer(prose):
            paper.add(name, finding(
                "paper-todo-marker", "Note to self left in the text", "P1",
                line_of(prose, m.start()), "finish it or cut it", m.group(0)))
        for m in RESIDUE_RX.finditer(prose):
            paper.add(name, finding(
                "paper-process-residue", "Drafting residue in the text", "P1",
                line_of(prose, m.start()),
                "a note about how the text was made, not part of it",
                m.group(0)))
        for m in FLOAT_POSITION_RX.finditer(prose):
            paper.add(name, finding(
                "paper-float-position", "Table or figure placed by position",
                "P2", line_of(prose, m.start()),
                "refer to it by number, since a float can move", m.group(0)))
    split = split_abstract(paper)
    if split and len(split[2].split()) >= 50:
        name, start, abstract, _ = split
        clean = latex_text.plain(abstract) if paper.is_tex else abstract
        if not RESULT_RX.search(clean):
            paper.add(name, finding(
                "paper-abstract-no-result", "Abstract states no result", "P2",
                start + abstract[:len(abstract) - len(abstract.lstrip())]
                .count("\n"),
                "say what was found, with a number if there is one"))


# ---------------------------------------------------------------------------
# --against: what a revision may not lose
# ---------------------------------------------------------------------------

def inventory(paper):
    """Counters of the things an edit has no business changing."""
    out = {"citation": Counter(), "label": Counter(), "equation": Counter(),
           "number": Counter()}
    for raw in paper.parts.values():
        if paper.is_tex:
            text = latex_text.live(raw)
            out["citation"].update(k for _, k, _ in tex_citations(text))
            out["label"].update(m.group(1).strip()
                                for m in LABEL_RX.finditer(text))
            for m in MATH_RX.finditer(text):
                body = next(g for g in m.groups()[2:] if g is not None)
                out["equation"]["".join(LABEL_RX.sub("", body).split())] += 1
            text = latex_text.plain(raw)
        else:
            text = paper.text(raw)
            for m in MD_CITE_GROUP_RX.finditer(text):
                out["citation"].update(MD_KEY_RX.findall(m.group(1)))
            for m in NUMERIC_CITE_RX.finditer(text):
                out["citation"].update(str(n) for n in expand(m.group(1)))
            text = NUMERIC_CITE_RX.sub(" ", text)
        out["number"].update(value for value, _ in values(text))
    return out


def claim_sentences(paper):
    """([sentence], [(file, line)]) over every part, markup removed."""
    found, where = [], []
    for name, raw in paper.parts.items():
        text = latex_text.plain(raw) if paper.is_tex else paper.text(raw)
        for sentence, line in drift.units(text):
            found.append(sentence)
            where.append((name, line))
    return found, where


def check_meaning(paper, old):
    """A reworded sentence whose claim moved. P1: the author may have meant it."""
    before, _ = claim_sentences(old)
    after, where = claim_sentences(paper)
    for pair in drift.changed_pairs(before, after):
        name, line = where[pair["index"]]
        paper.add(name, finding(
            "paper-against-meaning", "Claim changed since the old version",
            "P1", line, "%s. Was: %s Now: %s"
            % (drift.describe(pair["changes"]), _clip(pair["before"]),
               _clip(pair["after"])),
            _clip(pair["after"])))


def _clip(sentence, limit=240):
    return (sentence if len(sentence) <= limit
            else sentence[:limit - 3] + "...")


def check_against(paper, old):
    """Losses are P0. Additions and changed claims are P1."""
    before, after = inventory(old), inventory(paper)
    for kind in before:
        for fid, label, priority, diff in (
                ("paper-against-lost", "Lost since the old version", "P0",
                 before[kind] - after[kind]),
                ("paper-against-added", "New since the old version", "P1",
                 after[kind] - before[kind])):
            for item, count in sorted(diff.items()):
                paper.add(paper.main_name, finding(
                    fid, "%s: %s" % (label, kind), priority, 1,
                    "%s %r, %d time(s)" % (kind, item[:60], count),
                    item[:60]))
    check_meaning(paper, old)


# ---------------------------------------------------------------------------
# the engine, and one suppression pass
# ---------------------------------------------------------------------------

def load_scan():
    spec = importlib.util.spec_from_file_location("paper_scan", SCAN_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_engine(paper, use_voice, voice_rules, ste):
    """Engine findings per part, then suppressions over both halves.

    Returns the voice name. A rules file named by hand that will not load
    raises, so main() can exit 2 the way scan.py does.
    """
    rules, voice_name = None, None
    if use_voice:
        path, voice_name, note = ((voice_rules, None, None) if voice_rules
                                  else voices_mod.resolve(paper.main))
        if note:
            paper.notes.append(note)
        if path:
            try:
                rules = voices_mod.load(path)
                voice_name = voice_name or voices_mod.strip_rules_suffix(
                    os.path.basename(path))
            except voices_mod.VoiceError as exc:
                if voice_rules:
                    raise
                paper.notes.append(str(exc))
    scan = load_scan()
    for name, raw in paper.parts.items():
        found, _stats = scan.scan(raw, profile=PROFILE, exempt=True,
                                  voice_rules=rules, suppressions=False,
                                  ste=ste, latex=paper.is_tex)
        paper.add(name, *found)
    for name, found in paper.findings.items():
        raw = paper.parts.get(name, "")
        allowances, problems = suppress.parse(
            latex_text.suppression_view(raw) if paper.is_tex else raw)
        allowances.extend(suppress.profile_allowances(rules))
        used, refused = suppress.apply(found, allowances)
        found.extend(suppress.audit(allowances, problems, used,
                                    findings_mod.make, refused))
        found.sort(key=findings_mod.sort_key)
    return voice_name


def check_paper(main, bib_paths=(), against=None, use_voice=True,
                voice_rules=None, no_ste=False, arxiv=False):
    """(paper, voice name). The whole battery, without the network."""
    paper = Paper(main, bib_paths)
    if paper.is_tex:
        check_tex(paper)
    else:
        check_markdown_citations(paper)
    check_abstract_numbers(paper)
    check_claims(paper)
    check_mechanics(paper)
    check_acronyms(paper)
    check_abstract_hedges(paper)
    check_table_numbers(paper)
    if against:
        check_against(paper, Paper(against, bib_paths))
    if arxiv:
        # Venue rules run only when asked. A paper bound elsewhere does not
        # need to hear about arXiv's file names.
        import arxiv_rules
        arxiv_rules.check(paper)
    voice = run_engine(paper, use_voice, voice_rules,
                       "off" if no_ste else "mechanical")
    return paper, voice


# ---------------------------------------------------------------------------
# output
# ---------------------------------------------------------------------------

def report(paper, voice, lookup_rows=None):
    every = [f for found in paper.findings.values() for f in found]
    total = findings_mod.counts(every)
    out = ["paper check: %s" % paper.main,
           "files: %d   references: %d   voice: %s"
           % (len(paper.parts), len(paper.entries), voice or "none"),
           "P0 %d   P1 %d   P2 %d   suppressed %d"
           % (total["P0"], total["P1"], total["P2"], total["suppressed"])]
    out.extend("note: %s" % note for note in paper.notes)
    if not suppress.live(every):
        out.append("")
        out.append("No mechanical findings. The judgment pass still has to "
                   "happen: references/argument.md and references/review.md.")
    for name in sorted(paper.findings):
        live = suppress.live(paper.findings[name])
        allowed = suppress.suppressed(paper.findings[name])
        if not live and not allowed:
            continue
        out.append("")
        out.append(name)
        shown = Counter()
        for f in sorted(live, key=lambda f: (f["priority"], f["line"])):
            shown[f["id"]] += 1
            if shown[f["id"]] > 6 and f["priority"] != "P0":
                continue
            out.append("  %s  L%-4d %-16s %s" % (f["priority"], f["line"],
                                                 f["band"], f["label"]))
            if f["band"] in ("structure", "safety") and f["excerpt"]:
                out.append("            %s" % f["excerpt"])
            elif f["match"]:
                out.append("            %s" % f["match"])
        for fid, count in sorted(shown.items()):
            if count > 6 and fid not in {f["id"] for f in live
                                         if f["priority"] == "P0"}:
                out.append("  ... and %d more %s" % (count - 6, fid))
        for f in allowed:
            out.append("  suppressed  L%-4d %s" % (f["line"], f["label"]))
    if lookup_rows is not None:
        out.append("")
        out.append("lookup (a record that exists does not show it supports "
                   "your sentence)")
        for row in lookup_rows:
            out.append("  %-9s %-24s %s" % (row["verdict"], row["key"],
                                            row["detail"]))
    return "\n".join(out)


def main():
    examples = [
        "python3 paper_check.py main.tex",
        "python3 paper_check.py paper.md --bib refs.bib",
        "python3 paper_check.py main.tex --check",
        "python3 paper_check.py new/main.tex --against old/main.tex",
        "python3 paper_check.py main.tex --lookup",
        "python3 paper_check.py main.tex --arxiv",
    ]
    ap = cli_error.LLMArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        examples=examples)
    ap.add_argument("path", help="the main .tex or .md file of the paper")
    ap.add_argument("--bib", action="append", default=[], metavar="PATH",
                    help="a .bib file, repeatable. Default: the ones the paper "
                         "declares")
    ap.add_argument("--against", metavar="PATH",
                    help="an earlier version. A lost citation, label, equation "
                         "or number is P0. A sentence whose negation, hedge, "
                         "cause or scope words changed is P1")
    ap.add_argument("--lookup", action="store_true",
                    help="ask Crossref and arXiv whether each reference exists. "
                         "Sends identifiers and titles over the network")
    ap.add_argument("--arxiv", action="store_true",
                    help="also check arXiv's TeX submission rules: file names, "
                         "paths, figure formats, generated files, abstract "
                         "length")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--no-voice", action="store_true",
                    help="apply no voice profile")
    ap.add_argument("--voice-rules", metavar="PATH",
                    help="a voice's <name>.rules.json, overriding .rabbit-voice "
                         "and ACTIVE")
    ap.add_argument("--no-ste", action="store_true",
                    help="disable STE readability rules")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if any unsuppressed P0 finding is present")
    args = ap.parse_args()

    for flag, path in ([("path", args.path), ("--against", args.against)]
                       + [("--bib", p) for p in args.bib]):
        if path is not None and not os.path.isfile(path):
            print(cli_error.format_file_error(
                "paper_check.py", path, flag, expected_type="file path",
                details="no such file", examples=examples), file=sys.stderr)
            return 2
    try:
        paper, voice = check_paper(
            args.path, args.bib, args.against, use_voice=not args.no_voice,
            voice_rules=args.voice_rules, no_ste=args.no_ste,
            arxiv=args.arxiv)
    except (OSError, UnicodeDecodeError, voices_mod.VoiceError) as exc:
        print(cli_error.format_file_error(
            "paper_check.py", args.path, "path", expected_type="readable file",
            details=str(exc), examples=examples), file=sys.stderr)
        return 2

    rows = None
    if args.lookup:
        import lookup
        # Only what the paper cites leaves the machine. A shared .bib can
        # hold somebody's whole library.
        asked = [e for e in paper.entries
                 if e["key"] in paper.cited or "*" in paper.cited
                 or not paper.cited]
        rows = lookup.run(asked)
        if not paper.entries:
            paper.notes.append("--lookup reads .bib entries and found none")
        elif len(asked) < len(paper.entries):
            paper.notes.append("--lookup skipped %d uncited entries"
                               % (len(paper.entries) - len(asked)))

    every = [f for found in paper.findings.values() for f in found]
    total = findings_mod.counts(every)
    if args.json:
        print(json.dumps({
            "schema_version": findings_mod.SCHEMA_VERSION,
            "main": paper.main,
            "counts": total,
            "notes": paper.notes,
            # Hashed from the bytes the checks read, so a saved result names
            # the exact text it judged.
            "files": [{"file": name, "sha256": paper.digests.get(name),
                       "findings": paper.findings[name]}
                      for name in sorted(paper.findings)],
            "lookup": rows,
        }, indent=2))
    else:
        print(report(paper, voice, rows))
    return 1 if args.check and total["P0"] else 0


if __name__ == "__main__":
    sys.exit(main())
