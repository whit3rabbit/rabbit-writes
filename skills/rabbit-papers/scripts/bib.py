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


def problems(entries):
    """(id, label, entry, detail) for every defect the list shows by itself."""
    out, keys, dois, titles = [], {}, {}, {}
    for e in entries:
        key, fields = e["key"], e["fields"]
        if key.lower() in keys:
            out.append(("paper-bib-duplicate", "Duplicate citation key", e,
                        "%r is already defined on line %d"
                        % (key, keys[key.lower()])))
        keys.setdefault(key.lower(), e["line"])

        for seen, value, what in (
                (dois, fields.get("doi", "").lower(), "DOI"),
                (titles, normal_title(fields.get("title", "")), "title")):
            if not value:
                continue
            if value in seen and seen[value] != key:
                out.append(("paper-bib-duplicate",
                            "Same %s under two keys" % what, e,
                            "%r and %r share a %s" % (seen[value], key, what)))
            seen.setdefault(value, key)

        missing = ["/".join(group) for group
                   in REQUIRED.get(e["type"], DEFAULT_REQUIRED)
                   if not any(fields.get(name) for name in group)]
        if missing:
            out.append(("paper-bib-field", "Missing required field", e,
                        "%r (@%s) has no %s. Fill it from the source or drop "
                        "the claim it supports"
                        % (key, e["type"], ", ".join(missing))))

        for name, value in fields.items():
            if PLACEHOLDER_RX.search(value):
                out.append(("paper-bib-placeholder", "Placeholder in an entry",
                            e, "%r field %s reads %r" % (key, name, value)))
    return out
