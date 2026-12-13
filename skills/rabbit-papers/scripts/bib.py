#!/usr/bin/env python3
"""
BibTeX, read far enough to check a reference list.

Entries, keys, and field values. `@string` macros are not expanded and
cross-references are not followed, which is why a field filled by either one
reads as whatever the entry itself says.

Stdlib only, 3.9+.
"""

import re

ENTRY_RX = re.compile(r"@\s*([A-Za-z]+)\s*([{(])")
FIELD_RX = re.compile(r"\s*([A-Za-z][\w:-]*)\s*=\s*")
NOT_ENTRIES = frozenset({"comment", "preamble", "string"})

# Each tuple is one requirement, any of whose names satisfies it. BibTeX and
# biblatex spell several of these differently.
REQUIRED = {
    "article": (("author",), ("title",), ("journal", "journaltitle"),
                ("year", "date")),
    "inproceedings": (("author",), ("title",), ("booktitle",),
                      ("year", "date")),
    "incollection": (("author",), ("title",), ("booktitle",),
                     ("year", "date")),
    "book": (("author", "editor"), ("title",), ("publisher",),
             ("year", "date")),
    "phdthesis": (("author",), ("title",), ("school", "institution"),
                  ("year", "date")),
    "mastersthesis": (("author",), ("title",), ("school", "institution"),
                      ("year", "date")),
    "techreport": (("author",), ("title",), ("institution",),
                   ("year", "date")),
}
DEFAULT_REQUIRED = (("title",),)

PLACEHOLDER_RX = re.compile(r"\b(?:TBD|TODO|FIXME|XXX)\b|\?\?")


def _value(text, pos):
    """(value, end) for one braced, quoted, or bare field value."""
    if pos >= len(text):
        return "", pos
    opener = text[pos]
    if opener in "{\"":
        depth, i = 0, pos + 1
        while i < len(text):
            ch = text[i]
            if ch == "\\":
                i += 2
                continue
            if ch == "{":
                depth += 1
            elif ch == "}":
                if depth == 0 and opener == "{":
                    return text[pos + 1:i], i + 1
                depth -= 1
            elif ch == '"' and opener == '"' and depth == 0:
                return text[pos + 1:i], i + 1
            i += 1
        return text[pos + 1:], len(text)
    m = re.compile(r"[^,}\n)]*").match(text, pos)
    return m.group(0).strip(), m.end()


def parse(text):
    """[{type, key, line, fields}] in file order."""
    entries, pos = [], 0
    while True:
        m = ENTRY_RX.search(text, pos)
        if not m:
            return entries
        kind, pos = m.group(1).lower(), m.end()
        if kind in NOT_ENTRIES:
            continue
        comma = re.compile(r"\s*([^,\s{}()]+)\s*,").match(text, pos)
        if not comma:
            continue
        pos = comma.end()
        fields = {}
        while True:
            field = FIELD_RX.match(text, pos)
            if not field:
                break
            value, pos = _value(text, field.end())
            # `"a" # macro # "b"` concatenation.
            while True:
                join = re.compile(r"\s*#\s*").match(text, pos)
                if not join:
                    break
                more, pos = _value(text, join.end())
                value += more
            fields[field.group(1).lower()] = " ".join(value.split())
            sep = re.compile(r"\s*,?").match(text, pos)
            pos = sep.end()
        entries.append({"type": kind, "key": comma.group(1),
                        "line": text.count("\n", 0, m.start()) + 1,
                        "fields": fields})


def normal_title(title):
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def first_family(value):
    """The first author's family name, lowercased, or "" without one."""
    first = re.split(r"\s+and\s+", (value or "").strip())[0]
    part = first.split(",")[0] if "," in first else (first.split() or [""])[-1]
    return re.sub(r"[^a-z]+", "", part.lower())


def problems(entries):
    """(id, label, entry, detail, other) for every defect the list shows by
    itself. `other` is the key a duplicate pairs with, else None."""
    out, keys, dois, titles = [], {}, {}, {}
    for e in entries:
        key, fields = e["key"], e["fields"]
        if key.lower() in keys:
            out.append(("paper-bib-duplicate", "Duplicate citation key", e,
                        "%r is already defined on line %d"
                        % (key, keys[key.lower()]), key))
        keys.setdefault(key.lower(), e["line"])

        doi = fields.get("doi", "").lower()
        if doi and doi in dois and dois[doi] != key:
            out.append(("paper-bib-duplicate", "Same DOI under two keys", e,
                        "%r and %r share a DOI" % (dois[doi], key), dois[doi]))
        if doi:
            dois.setdefault(doi, key)
        # "Monte Carlo Methods" is three books, by three sets of authors in
        # three years, in one arXiv source's .bib. A title pairs two entries
        # only when year and first author agree, or one side lacks them.
        title = normal_title(fields.get("title", ""))
        year = fields.get("year", "").strip()
        author = first_family(fields.get("author", ""))
        if title:
            for other, other_year, other_author in titles.get(title, ()):
                agree = (lambda x, y: not x or not y or x == y)
                if other != key and agree(year, other_year) \
                        and agree(author, other_author):
                    out.append(("paper-bib-duplicate",
                                "Same title under two keys", e,
                                "%r and %r share a title" % (other, key),
                                other))
                    break
            titles.setdefault(title, []).append((key, year, author))

        missing = ["/".join(group) for group
                   in REQUIRED.get(e["type"], DEFAULT_REQUIRED)
                   if not any(fields.get(name) for name in group)]
        if missing:
            out.append(("paper-bib-field", "Missing required field", e,
                        "%r (@%s) has no %s. Fill it from the source or drop "
                        "the claim it supports"
                        % (key, e["type"], ", ".join(missing)), None))

        for name, value in fields.items():
            if PLACEHOLDER_RX.search(value):
                out.append(("paper-bib-placeholder", "Placeholder in an entry",
                            e, "%r field %s reads %r" % (key, name, value),
                            None))
    return out
