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
        self._load(self.main)
        self.main_name = self._name(self.main)
        self._load_bibliography(bib_paths)

    def _name(self, path):
        return os.path.relpath(os.path.realpath(path), self.root)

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
        raw = read(path)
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
                elif not os.path.isfile(path):
                    self.add(name, finding(
                        "paper-input-missing", "Bibliography file not found",
                        "P0", 1, "%s does not exist" % value, value))
                else:
                    paths.append(path)
        self.bib_names = []
        for path in dict.fromkeys(paths):
            raw = read(path)
            name = self._name(path)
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
    if not cite_all:
        for e in paper.entries:
            if e["key"] not in used:
                paper.add(e["file"], finding(
                    "paper-bib-uncited", "Entry never cited", "P1", e["line"],
                    "%r is in the list and the paper never cites it"
                    % e["key"], e["key"]))
    for fid, label, e, detail in bib.problems(paper.entries):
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
    for value, raw in values(cleaned):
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
                voice_rules=None, no_ste=False):
    """(paper, voice name). The whole battery, without the network."""
    paper = Paper(main, bib_paths)
    if paper.is_tex:
        check_tex(paper)
    else:
        check_markdown_citations(paper)
    check_abstract_numbers(paper)
    check_claims(paper)
    if against:
        check_against(paper, Paper(against, bib_paths))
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
            voice_rules=args.voice_rules, no_ste=args.no_ste)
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
            "files": [{"file": name, "findings": paper.findings[name]}
                      for name in sorted(paper.findings)],
            "lookup": rows,
        }, indent=2))
    else:
        print(report(paper, voice, rows))
    return 1 if args.check and total["P0"] else 0


if __name__ == "__main__":
    sys.exit(main())
