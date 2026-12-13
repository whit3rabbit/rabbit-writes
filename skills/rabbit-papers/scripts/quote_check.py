#!/usr/bin/env python3
"""
Does each quoted sentence appear in the source it claims to quote?

The review pass in references/review.md asks for the sentence in a cited
source that carries a claim. A model can produce a plausible sentence that the
source never contains. This script settles that one mechanical part: the
quote is in the extracted text, or it is not. Whether the sentence supports
the claim stays a reading.

The source must already be text (.txt, .md, .tex). For a PDF, EPUB, or Word
file, extract it first with the rabbit-reads skill:

    python3 skills/rabbit-reads/scripts/extract_text.py paper.pdf

Matching ignores case, whitespace, curly versus straight quotes, dash forms,
ligatures, and hyphens inside a word, so "well-known" broken across a line by
an extractor still matches. An ellipsis in a quote ("...", "[...]") splits it
into parts that must appear in order. Each part starts and ends on a word
boundary. Nothing else is forgiven: a changed or cut word is a different quote.

No network. Stdlib only, 3.9+.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import unicodedata
from collections import Counter

from _bootstrap import cli_error  # noqa: F401

from rwlib import latex_text  # noqa: E402

TEXT_EXTENSIONS = (".txt", ".md", ".markdown", ".tex")
ELLIPSIS_RX = re.compile(r"\s*(?:\[\s*(?:\.\s*){3}\]|\.{3}|\u2026)\s*")
QUOTE_MARKS = "\"'\u201c\u201d\u2018\u2019\u00ab\u00bb"
# A part shorter than this, once an ellipsis splits a quote, matches too much
# of any source to mean anything.
MIN_PART_WORDS = 3
GRAM = 4


def normalize(text):
    """One comparable form: what an extractor or a typist may have changed."""
    text = unicodedata.normalize("NFKC", text)
    for curly, plain in (("\u201c", '"'), ("\u201d", '"'), ("\u2018", "'"),
                         ("\u2019", "'"), ("\u00ab", '"'), ("\u00bb", '"')):
        text = text.replace(curly, plain)
    text = re.sub(r"[\u2010\u2011\u2012\u2013\u2014\u2212]", "-", text)
    # "infor-\nmation" in an extracted PDF is one word, and so is "well-\nknown",
    # which a quote spells "well-known". A line-end hyphen cannot say which it
    # was, so every hyphen inside a word goes, on both sides of the comparison.
    text = re.sub(r"(\w)-[ \t]*\n[ \t]*(\w)", r"\1\2", text)
    text = re.sub(r"(?<=\w)-(?=\w)", "", text)
    return " ".join(text.lower().split())


def read_source(path):
    with open(path, encoding="utf-8-sig") as fh:
        raw = fh.read()
    return latex_text.plain(raw) if latex_text.is_latex(path) else raw


def read_quotes(path):
    """One quote per line. Blank lines and lines starting with # are skipped."""
    out = []
    with open(path, encoding="utf-8-sig") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            out.append(re.sub(r"^>\s*", "", line))
    return out


def parts(quote):
    body = normalize(quote).strip(QUOTE_MARKS + " ")
    return [p.strip(QUOTE_MARKS + " ") for p in ELLIPSIS_RX.split(body)
            if p.strip(QUOTE_MARKS + " ")]


def closest(source_words, index, quote):
    """(share of the quote's 4-word runs found together, the passage there)."""
    words = normalize(quote).strip(QUOTE_MARKS).split()
    grams = [tuple(words[i:i + GRAM]) for i in range(len(words) - GRAM + 1)]
    if not grams:
        return 0.0, ""
    starts = Counter()
    for i, gram in enumerate(grams):
        for pos in index.get(gram, ()):
            starts[pos - i] += 1
    if not starts:
        return 0.0, ""
    start, hits = starts.most_common(1)[0]
    start = max(start, 0)
    passage = " ".join(source_words[start:start + len(words)])
    return hits / len(grams), _clip(passage)


def _clip(text, limit=200):
    text = "".join(c for c in text if c.isprintable())
    return text if len(text) <= limit else text[:limit - 3] + "..."


def check(source_text, quotes):
    """[{quote, verdict, share, closest}] in quote order."""
    source = normalize(source_text)
    source_words = source.split()
    index = {}
    for i in range(len(source_words) - GRAM + 1):
        index.setdefault(tuple(source_words[i:i + GRAM]), []).append(i)
    rows = []
    for quote in quotes:
        pieces = parts(quote)
        if not pieces:
            rows.append({"quote": quote, "verdict": "empty", "share": 0.0,
                         "closest": ""})
            continue
        if len(pieces) > 1 and any(len(p.split()) < MIN_PART_WORDS
                                   for p in pieces):
            rows.append({"quote": quote, "verdict": "too-short",
                         "share": 0.0, "closest": "a part between ellipses "
                         "has fewer than %d words" % MIN_PART_WORDS})
            continue
        at, found = 0, True
        for piece in pieces:
            # A plain substring search took "the rate increase" from "the rate
            # increased": a cut word is a changed quote.
            hit = re.compile(r"(?<!\w)%s(?!\w)" % re.escape(piece)).search(
                source, at)
            if not hit:
                found = False
                break
            at = hit.end()
        if found:
            rows.append({"quote": quote, "verdict": "found", "share": 1.0,
                         "closest": ""})
        else:
            share, passage = closest(source_words, index, quote)
            rows.append({"quote": quote, "verdict": "not-found",
                         "share": round(share, 2), "closest": passage})
    return rows


def main():
    examples = [
        "python3 quote_check.py source.txt --quote \"the effect held in adults\"",
        "python3 quote_check.py source.txt --quotes quotes.txt --check",
        "python3 quote_check.py source.md --quotes quotes.txt --json",
    ]
    ap = cli_error.LLMArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        examples=examples)
    ap.add_argument("source", help="the cited source as text: .txt, .md, or .tex")
    ap.add_argument("--quote", action="append", default=[], metavar="TEXT",
                    help="a quoted sentence, repeatable")
    ap.add_argument("--quotes", metavar="PATH",
                    help="a file with one quote per line")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if any quote is not in the source")
    args = ap.parse_args()

    for flag, path in (("source", args.source), ("--quotes", args.quotes)):
        if path is not None and not os.path.isfile(path):
            print(cli_error.format_file_error(
                "quote_check.py", path, flag, expected_type="file path",
                details="no such file", examples=examples), file=sys.stderr)
            return 2
    if not args.source.lower().endswith(TEXT_EXTENSIONS):
        print(cli_error.format_file_error(
            "quote_check.py", args.source, "source",
            expected_type="text file (.txt, .md, .tex)",
            details="extract it first: python3 skills/rabbit-reads/scripts/"
                    "extract_text.py %s" % args.source,
            examples=examples), file=sys.stderr)
        return 2
    try:
        text = read_source(args.source)
        quotes = list(args.quote) + (read_quotes(args.quotes)
                                     if args.quotes else [])
    except (OSError, UnicodeDecodeError) as exc:
        print(cli_error.format_file_error(
            "quote_check.py", args.source, "source",
            expected_type="readable UTF-8 file", details=str(exc),
            examples=examples), file=sys.stderr)
        return 2
    if not quotes:
        print(cli_error.format_file_error(
            "quote_check.py", "", "--quote", expected_type="text",
            details="give at least one --quote or a --quotes file",
            examples=examples), file=sys.stderr)
        return 2

    rows = check(text, quotes)
    with open(args.source, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    missing = sum(1 for r in rows if r["verdict"] != "found")
    if args.json:
        print(json.dumps({"source": args.source, "sha256": digest,
                          "quotes": rows}, indent=2))
    else:
        print("quote check: %s" % args.source)
        print("found %d of %d" % (len(rows) - missing, len(rows)))
        for r in rows:
            print("  %-10s %s" % (r["verdict"], _clip(r["quote"], 100)))
            if r["closest"]:
                print("             closest (%d%% of the quote's runs): %s"
                      % (round(r["share"] * 100), r["closest"]))
        print("A quote that is found is in the source. Whether it supports "
              "the claim is still a reading.")
    return 1 if args.check and missing else 0


if __name__ == "__main__":
    sys.exit(main())
