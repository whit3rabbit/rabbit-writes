#!/usr/bin/env python3
"""
Did an edit change what a sentence claims?

verify.py proves a rewrite kept its facts. "may not reduce error" and "reduces
error" keep every one of them. This counts the words that carry a claim's
polarity and strength on both sides of an edit, and reports a class whose count
moved. A swap inside a class ("may" to "might") is not a change.

A count, not a parse. Two swaps in one passage can cancel, and a synonym the
lists do not hold reads as a loss. Both callers can live with that: the rewrite
gate keeps the original, and the revision check asks a person.

Stdlib only, 3.9+.
"""

import difflib
import re
from collections import Counter

from . import markdown, sentences


def _words(alternation):
    # A hyphen is part of a word here: "data-driven" states no cause.
    return re.compile(r"(?<![\w-])(?:%s)(?![\w-])" % alternation, re.I)


CLASSES = (
    ("negation", _words(
        r"not|no(?!\.\s*\d)|never|none|neither|nor|nothing|nobody|nowhere|"
        r"without|fail(?:s|ed|ing)?\s+to|unable\s+to|lack(?:s|ed|ing)?|"
        r"(?:non-?|in)significant(?:ly)?")),
    ("hedge", _words(
        r"may(?!\s+\d)|might|could|can|would|should|possibly|perhaps|probably|"
        r"likely|unlikely|potentially|presumably|apparently|arguably|plausibly|"
        r"conceivably|suggest(?:s|ed|ing)?|seem(?:s|ed)?|appear(?:s|ed)?\s+to|"
        r"tend(?:s|ed)?\s+to")),
    ("causal", _words(
        r"caus(?:e|es|ed|ing)|(?:lead|leads|led|leading)\s+to|"
        r"result(?:s|ed|ing)?\s+in|induc(?:e|es|ed|ing)|"
        r"trigger(?:s|ed|ing)?|drives|drove|driven|because|due\s+to|owing\s+to|"
        r"as\s+a\s+result\s+of")),
    ("association", _words(
        r"associated\s+with|associations?\s+(?:between|with)|"
        r"correlat(?:e|es|ed|ing|ion|ions)|linked\s+(?:to|with)")),
    ("limiter", _words(
        r"at\s+least|at\s+most|only|some|most|mostly|mainly|largely|partly|"
        r"partially|sometimes|often|usually|generally|typically|rarely|seldom|"
        r"few|several")),
    ("universal", _words(r"(?<!at )all|every|always")),
)

# "cannot" is one negator. Read as "can not" it would be a hedge too, and
# "cannot" rewritten as "is unable to" would report a lost hedge.
_CANNOT_RX = re.compile(r"(?i)\b(?:cannot|can\s+not|can't)(?![\w-])")
_WONT_RX = re.compile(r"(?i)\bwon't\b")
_CONTRACTION_RX = re.compile(r"(?i)n't\b")
_COMMENT_RX = re.compile(r"<!--.*?-->", re.S)


def _prose(text):
    text = markdown.blank_all(text, markdown.FENCE_RX, markdown.INLINE_CODE_RX,
                              _COMMENT_RX, markdown.URL_RX)
    text = text.replace("\u2019", "'")
    text = _CANNOT_RX.sub("not", text)
    text = _WONT_RX.sub("will not", text)
    return _CONTRACTION_RX.sub(" not", text)


def hits(text):
    """{class: Counter of the matched words}."""
    prose = _prose(text)
    return {name: Counter(" ".join(m.group(0).lower().split())
                          for m in rx.finditer(prose))
            for name, rx in CLASSES}


def compare(before, after, exempt=()):
    """The classes whose count moved, as dicts. [] when none did.

    `exempt` holds the phrases an edit was sent to remove. Words inside them may
    go: "it's not X, it's Y" is fixed by dropping its "not". Nothing exempts an
    added word, and a passage that hedged must still hedge, or cutting "may
    potentially" down to nothing would pass as removing the phrase.
    """
    old, new = hits(before), hits(after)
    allowed = Counter()
    for phrase in set(exempt):
        for name, found in hits(phrase or "").items():
            allowed[name] += sum(found.values())

    changes = []
    for name, _rx in CLASSES:
        was, now = sum(old[name].values()), sum(new[name].values())
        if was == now:
            continue
        if now < was and was - now <= allowed[name]:
            if not (name == "hedge" and not now):
                continue
        changes.append({
            "class": name, "before": was, "after": now,
            "lost": sorted((old[name] - new[name]).elements()),
            "added": sorted((new[name] - old[name]).elements()),
        })
    return changes


def describe(changes):
    """'negation lost 'not', causal added 'causes''.

    No semicolon: rewrite.py joins its rejection reasons with one and bench.py
    splits on it.
    """
    out = []
    for change in changes:
        for verb in ("lost", "added"):
            if change[verb]:
                out.append("%s %s %s" % (
                    change["class"], verb,
                    ", ".join(repr(w) for w in change[verb])))
    return ", ".join(out)


def units(text):
    """[(sentence, line)], whitespace collapsed so a reflow is not an edit."""
    out = []
    pos = 0
    for block in re.split(r"(\n[ \t]*\n)", text):
        cursor = 0
        for sentence in sentences.split_sentences(block):
            found = block.find(sentence, cursor)
            if found >= 0:
                cursor = found + len(sentence)
            at = pos + (found if found >= 0 else cursor)
            out.append((" ".join(sentence.split()),
                        markdown.line_of(text, at)))
        pos += len(block)
    return out


def changed_pairs(before, after):
    """Meaning changes between two lists of sentences, pair by pair.

    Counting over a whole document lets one dropped "not" cancel one added
    elsewhere. A sentence with no counterpart, deleted or new, is not a change
    of meaning and is left to the checks that count content. Where the two sides
    split or merged differently, the whole replaced run is compared at once.

    Returns [{"index", "before", "after", "changes"}], `index` into `after`.
    """
    matcher = difflib.SequenceMatcher(None, before, after, autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag != "replace":
            continue
        if i2 - i1 == j2 - j1:
            pairs = [(j1 + k, before[i1 + k], after[j1 + k])
                     for k in range(i2 - i1)]
        else:
            pairs = [(j1, " ".join(before[i1:i2]), " ".join(after[j1:j2]))]
        for index, old, new in pairs:
            changes = compare(old, new)
            if changes:
                out.append({"index": index, "before": old, "after": new,
                            "changes": changes})
    return out
