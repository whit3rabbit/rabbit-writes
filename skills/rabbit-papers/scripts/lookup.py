#!/usr/bin/env python3
"""
Does a record like this reference exist? Ask Crossref and arXiv.

The only network code in this skill, reached through `paper_check.py
--lookup`. What leaves the machine is one DOI, arXiv identifier, or title per
reference, with a generic User-Agent: no email, no key, no manuscript text.

`found` means an index holds a record with these details. It never means the
source says what the paper claims it says, so nothing here says "verified".
`retracted` means Crossref holds a retraction notice that names the DOI.

Stdlib only, 3.9+.
"""

import html
import http.client
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ElementTree

USER_AGENT = "rabbit-papers-lookup"
CROSSREF = "https://api.crossref.org/works"
ARXIV = "https://export.arxiv.org/api/query"
HOSTS = frozenset({"api.crossref.org", "export.arxiv.org"})
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV_NS = "{http://arxiv.org/schemas/atom}"
# relation carries is-preprint-of, the published version of a posted preprint.
SELECT = ("DOI,title,subtitle,author,issued,published-print,published-online,"
          "relation")
PREPRINT_VENUE_RX = re.compile(r"(?i)arxiv|rxiv\b|preprint|ssrn|research square")
# Crossref update types that take a work out of the record. A withdrawal or a
# removal leaves nothing to cite, the same as a retraction.
RETRACTING = ("retraction", "withdrawal", "removal")

# Seconds between requests, under the published limits (read 2026-12-13):
# Crossref's public pool allows 5 DOI requests or 1 query a second, arXiv one
# request every 3 seconds. Requests are sequential, so concurrency stays 1.
DOI_GAP, QUERY_GAP, ARXIV_GAP = 0.25, 1.1, 3.1
TIMEOUT = 15
MAX_BYTES = 4 * 1024 * 1024
MAX_FAILURES = 3
ARXIV_BATCH = 50

ARXIV_ID = r"(\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})(?:v\d+)?"
ARXIV_EPRINT_RX = re.compile(r"(?:arXiv:)?%s$" % ARXIV_ID, re.I)
ARXIV_TEXT_RX = re.compile(
    r"(?:arxiv\.org/(?:abs|pdf)/|arXiv\s*:\s*)%s" % ARXIV_ID, re.I)
ARXIV_DOI_RX = re.compile(r"10\.48550/arXiv\.%s$" % ARXIV_ID, re.I)
DOI_RX = re.compile(r"10\.\d{4,9}/\S+$")
LETTER_RX = re.compile(r"\\(ss|ae|AE|oe|OE|aa|AA|[oOlLij])(?![A-Za-z])")
ACCENT_RX = re.compile(r"\\[\"'`^~=.]|\\[cuvHrkdbt](?=[\s{])")
COMMAND_RX = re.compile(r"\\[A-Za-z]+\*?")


class Unavailable(Exception):
    """An index did not answer, which says nothing about the reference."""


class _SameHosts(urllib.request.HTTPRedirectHandler):
    """A redirect may not carry an identifier to a third party."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urllib.parse.urlsplit(newurl)
        if target.scheme != "https" or target.hostname not in HOSTS:
            raise Unavailable("redirected off the index")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _fetch(url):
    """(status, body) for one GET."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    opener = urllib.request.build_opener(_SameHosts)
    try:
        with opener.open(request, timeout=TIMEOUT) as response:
            return response.status, response.read(MAX_BYTES)
    except urllib.error.HTTPError as exc:
        return exc.code, b""


class Client:
    """Spaced, sequential requests that give up on a host rather than retry."""

    def __init__(self, fetch=_fetch, sleep=time.sleep, clock=time.monotonic):
        self.fetch, self.sleep, self.clock = fetch, sleep, clock
        self.last, self.failures, self.closed = {}, {}, {}

    def get(self, url, gap):
        """The body, or None for a 404."""
        host = urllib.parse.urlsplit(url).hostname
        if host in self.closed:
            raise Unavailable(self.closed[host])
        if host in self.last:
            wait = self.last[host] + gap - self.clock()
            if wait > 0:
                self.sleep(wait)
        try:
            status, body = self.fetch(url)
        except (OSError, http.client.HTTPException) as exc:
            status, body = None, str(exc)
        self.last[host] = self.clock()
        if status in (200, 404):
            self.failures[host] = 0
            return body if status == 200 else None
        reason = "%s did not answer (%s)" % (
            host, "HTTP %d" % status if status else body)
        self.failures[host] = self.failures.get(host, 0) + 1
        # A refusal means stop asking. So does a host that keeps failing.
        if status in (403, 429) or self.failures[host] >= MAX_FAILURES:
            self.closed[host] = reason
        raise Unavailable(reason)


# ---------------------------------------------------------------------------
# What an entry says
# ---------------------------------------------------------------------------

def plain(value):
    """A BibTeX field as text: accents, commands, and braces removed."""
    value = LETTER_RX.sub(lambda m: m.group(1), value or "")
    value = COMMAND_RX.sub(" ", ACCENT_RX.sub("", value).replace("\\&", "and"))
    return " ".join(value.replace("{", "").replace("}", "")
                    .replace("$", "").replace("~", " ").split())


def words(value):
    value = re.sub(r"<[^>]+>", "", html.unescape(value or ""))
    value = unicodedata.normalize("NFKD", value.replace("&", " and "))
    value = "".join(c for c in value if not unicodedata.combining(c))
    return re.findall(r"[^\W_]+", value.lower())


def arxiv_id(fields):
    prefix = (fields.get("archiveprefix") or fields.get("eprinttype") or "arxiv")
    eprint = ARXIV_EPRINT_RX.match(fields.get("eprint", "").strip())
    if eprint and prefix.strip().lower() == "arxiv":
        return eprint.group(1)
    found = ARXIV_DOI_RX.search(doi(fields) or "")
    if found:
        return found.group(1)
    for name in ("journal", "journaltitle", "url", "howpublished", "note"):
        found = ARXIV_TEXT_RX.search(fields.get(name, ""))
        if found:
            return found.group(1)
    return None


def doi(fields):
    value = fields.get("doi", "").strip().replace("\\_", "_")
    value = re.sub(r"(?i)^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", value)
    return value if DOI_RX.match(value) else None


def family(name):
    """Words of one BibTeX name's family part."""
    name = name.strip()
    if "," in name:
        return words(plain(name.split(",")[0]))
    found = words(plain(name))
    return found if name.startswith("{") else found[-1:]


def author_list(value):
    """([family words per author], whether the list ends in "and others")."""
    names = [n for n in re.split(r"\s+and\s+", (value or "").strip()) if n]
    cut = bool(names) and names[-1].strip().lower() == "others"
    return [family(n) for n in names[:-1 if cut else None]], cut


def first_author(value):
    """Words of the first author's family name."""
    names, _ = author_list(value)
    return names[0] if names else []


def same_person(a, b):
    a, b = set(a), set(b)
    return bool(a and b) and (a <= b or b <= a)


def year(fields):
    found = re.search(r"\b(?:19|20)\d\d\b",
                      fields.get("year") or fields.get("date") or "")
    return int(found.group(0)) if found else None


# ---------------------------------------------------------------------------
# What an index says
# ---------------------------------------------------------------------------

def crossref_record(item):
    titles = [t for t in item.get("title") or [] if t]
    titles += ["%s %s" % (t, s) for t in titles
               for s in item.get("subtitle") or []]
    years = set()
    for name in ("issued", "published-print", "published-online"):
        parts = (item.get(name) or {}).get("date-parts") or [[None]]
        if parts[0] and parts[0][0]:
            years.add(int(parts[0][0]))
    authors = [words(a.get("family") or a.get("name") or "")
               for a in item.get("author") or []]
    return {"titles": titles, "years": years, "source": "Crossref",
            "doi": item.get("DOI"), "authors": [a for a in authors if a],
            "published": next((r.get("id") for r in (item.get("relation") or {})
                               .get("is-preprint-of") or [] if r.get("id")),
                              None),
            "author": authors[0] if authors else []}


def arxiv_records(body):
    """{identifier: record} from one Atom feed."""
    if b"<!DOCTYPE" in body or b"<!ENTITY" in body:
        raise Unavailable("arXiv sent a document type declaration")
    try:
        feed = ElementTree.fromstring(body)
    except ElementTree.ParseError as exc:
        raise Unavailable("arXiv sent unreadable XML (%s)" % exc)
    out = {}
    for entry in feed.findall(ATOM + "entry"):
        identifier = entry.findtext(ATOM + "id") or ""
        if "/api/errors" in identifier:
            raise Unavailable("arXiv rejected the query")
        key = re.sub(r"^.*?/abs/|v\d+$", "", identifier.strip())
        names = [words(a.findtext(ATOM + "name") or "")
                 for a in entry.findall(ATOM + "author")]
        published = (entry.findtext(ATOM + "published") or "")[:4]
        out[key] = {
            "titles": [" ".join((entry.findtext(ATOM + "title") or "").split())],
            "years": {int(published)} if published.isdigit() else set(),
            "author": names[0] if names else [],
            "authors": [n for n in names if n],
            "published": " ".join((entry.findtext(ARXIV_NS + "doi") or "").split())
            or " ".join((entry.findtext(ARXIV_NS + "journal_ref") or "")
                        .split()) or None,
            "source": "arXiv"}
    return out


def same_title(mine, theirs):
    a = words(mine)
    for title in theirs:
        b = words(title)
        short, long_ = sorted((a, b), key=len)
        # A subtitle dropped on one side, or a hyphen written on one side.
        if "".join(a) == "".join(b) or (len(short) >= 5
                                        and long_[:len(short)] == short):
            return True
    return False


def differences(fields, record):
    out = []
    title = plain(fields.get("title", ""))
    if title and record["titles"] and not same_title(title, record["titles"]):
        out.append('title ("%s")' % _clip(record["titles"][0]))
    mine, theirs = year(fields), record["years"]
    if mine and theirs:
        # arXiv dates the first submission, so a later year cites a later
        # version and only an earlier one is impossible.
        early = mine < min(theirs)
        if early if record["source"] == "arXiv" else mine not in theirs:
            out.append("year (%s)" % "/".join(map(str, sorted(theirs))))
    a, b = set(first_author(fields.get("author"))), set(record["author"])
    if a and b and not (a <= b or b <= a):
        out.append("first author (%s)" % _clip(" ".join(record["author"])))
        return out
    out.extend(author_differences(fields, record))
    return out


def author_differences(fields, record):
    """The list past its first name: how many, and in what order."""
    mine, cut = author_list(fields.get("author"))
    theirs = record.get("authors") or []
    # "A and others" says nothing past the first name, which is checked above.
    if (len(mine) < 2 and cut) or not mine or not theirs:
        return []
    if not cut and len(mine) != len(theirs):
        return ["author count (%d)" % len(theirs)]
    for i, name in enumerate(mine[:len(theirs)]):
        if not same_person(name, theirs[i]):
            if any(same_person(name, other) for other in theirs):
                return ["author order"]
            return ["author %d (%s)" % (i + 1, _clip(" ".join(theirs[i])))]
    return []


def _clip(value):
    """Index text is somebody else's: one short printable line of it."""
    value = "".join(c for c in " ".join(value.split()) if c.isprintable())
    return value if len(value) <= 70 else value[:67] + "..."


def judge(fields, record, how):
    diffs = differences(fields, record)
    if diffs:
        return "mismatch", "%s record %s differs in %s" % (
            record["source"], how, ", ".join(diffs))
    compared = "" if fields.get("title") else ", no title to compare"
    return "found", "%s, %s%s%s" % (record["source"], how, compared,
                                   published(fields, record))


def published(fields, record):
    """A preprint with a version of record: the author decides which to cite."""
    target = record.get("published")
    if not target or (doi(fields) or "").lower() == target.lower():
        return ""
    # An entry that names a journal or proceedings already cites the published
    # version, DOI or not. Google Scholar writes a preprint's venue as
    # "arXiv preprint arXiv:...", which is still a preprint.
    venue = fields.get("journal") or fields.get("booktitle") or ""
    if venue.strip() and not PREPRINT_VENUE_RX.search(venue):
        return ""
    return ". Published as %s: cite that, or say why the preprint" % _clip(
        target)


# ---------------------------------------------------------------------------
# Lookups
# ---------------------------------------------------------------------------

def _json(body):
    try:
        return json.loads(body.decode("utf-8"))["message"]
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        raise Unavailable("Crossref sent an unreadable reply (%s)" % exc)


def update_notices(client, identifier):
    """((type, notice DOI) or None, [other update types]) for one DOI.

    The type is one of RETRACTING.

    A notice records what it updates, and the retracted work's own record may
    not, so ask for the works that update this one. Only an `update-to` that
    names this DOI counts, whatever else the reply holds.
    """
    url = "%s?%s" % (CROSSREF, urllib.parse.urlencode(
        {"filter": "updates:%s" % identifier, "rows": 20}))
    body = client.get(url, QUERY_GAP)
    if body is None:
        raise Unavailable("the update search returned 404")
    notice, other = None, set()
    for item in _json(body).get("items") or []:
        for update in item.get("update-to") or []:
            if str(update.get("DOI") or "").lower() != identifier.lower():
                continue
            kind = str(update.get("type") or "").lower().replace("_", " ")
            if kind in RETRACTING:
                notice = notice or (kind, item.get("DOI") or "with no DOI")
            elif kind:
                other.add(kind)
    return notice, sorted(other)


def with_updates(client, verdict, detail, identifier):
    """A found record may still be retracted. Existence stands either way."""
    if verdict not in ("found", "mismatch") or not identifier:
        return verdict, detail
    try:
        notice, other = update_notices(client, identifier)
    except Unavailable as exc:
        return verdict, "%s. Retraction not checked (%s)" % (detail, exc)
    if notice:
        return "retracted", "%s notice %s. %s" % (notice[0], _clip(notice[1]),
                                                  detail)
    if other:
        detail += ". Updated by: %s" % ", ".join(_clip(k) for k in other)
    return verdict, detail


def by_doi(client, fields, identifier):
    url = "%s/%s" % (CROSSREF, urllib.parse.quote(identifier, safe=""))
    body = client.get(url, DOI_GAP)
    if body is not None:
        verdict, detail = judge(fields, crossref_record(_json(body)), "by DOI")
        return with_updates(client, verdict, detail, identifier)
    # Crossref answers 404 for every DOI another agency registered, so ask
    # which agency holds it before calling it missing.
    body = client.get(url + "/agency", DOI_GAP)
    if body is None:
        return "not-found", "no agency has registered this DOI"
    agency = (_json(body).get("agency") or {}).get("label") or "another agency"
    return "unknown", ("registered with %s, which this lookup does not query"
                       % _clip(agency))


def by_title(client, fields, title):
    query = urllib.parse.urlencode(
        {"query.bibliographic": title, "rows": 20, "select": SELECT})
    phrase = " ".join(re.sub(r"[^\w\s-]", " ", title).split())
    arxiv_query = urllib.parse.urlencode(
        {"search_query": 'ti:"%s"' % phrase, "max_results": 5})
    searches = (
        ("%s?%s" % (CROSSREF, query), QUERY_GAP,
         lambda body: map(crossref_record, _json(body).get("items") or [])),
        ("%s?%s" % (ARXIV, arxiv_query), ARXIV_GAP,
         lambda body: arxiv_records(body).values()))
    near, silent = [], []
    for url, gap, records in searches:
        try:
            body = client.get(url, gap)
            if body is None:
                raise Unavailable("the search address returned 404")
            for record in records(body):
                if not same_title(title, record["titles"]):
                    continue
                if not differences(fields, record):
                    return with_updates(client, *judge(fields, record,
                                                       "by title"),
                                        record.get("doi"))
                near.append(record)
        except Unavailable as exc:
            silent.append(str(exc))
    if silent and not near:
        return "unknown", silent[0]
    if near:
        # A near match may be another work, so its retractions are not this
        # entry's. Only a cited DOI or an exact title match is asked about.
        best = min(near, key=lambda r: len(differences(fields, r)))
        return judge(fields, best, "with this title")
    return "not-found", ("no title match in Crossref or arXiv results. Weak "
                         "evidence: many venues are in neither")


def run(entries, client=None):
    """[{key, verdict, detail}] in entry order."""
    client = client or Client()
    plans = []
    for entry in entries:
        fields = entry["fields"]
        number = arxiv_id(fields)
        published = doi(fields)
        # A publisher's DOI names the version of record, so it wins over arXiv.
        if published and not ARXIV_DOI_RX.search(published):
            plans.append(("doi", published))
        elif number:
            plans.append(("arxiv", number))
        elif plain(fields.get("title", "")):
            plans.append(("title", plain(fields["title"])[:300]))
        else:
            plans.append((None, None))
    if entries:
        print("lookup: asking Crossref and arXiv about %d references, a few "
              "seconds each at most" % len(entries), file=sys.stderr)

    # arXiv takes many identifiers in one request, which spends one slot.
    numbers = sorted({value for kind, value in plans if kind == "arxiv"})
    records, failed = {}, {}
    for start in range(0, len(numbers), ARXIV_BATCH):
        batch = numbers[start:start + ARXIV_BATCH]
        url = "%s?%s" % (ARXIV, urllib.parse.urlencode(
            {"id_list": ",".join(batch), "max_results": len(batch)},
            safe=",/"))
        try:
            body = client.get(url, ARXIV_GAP)
            if body is None:
                raise Unavailable("the arXiv address returned 404")
            records.update(arxiv_records(body))
        except Unavailable as exc:
            failed.update(dict.fromkeys(batch, str(exc)))

    rows = []
    for entry, (kind, value) in zip(entries, plans):
        fields = entry["fields"]
        try:
            if kind == "doi":
                verdict, detail = by_doi(client, fields, value)
            elif kind == "title":
                verdict, detail = by_title(client, fields, value)
            elif kind is None:
                verdict, detail = "unknown", "no DOI, arXiv id, or title"
            elif value in failed:
                verdict, detail = "unknown", failed[value]
            elif value in records:
                verdict, detail = judge(fields, records[value], "by arXiv id")
            else:
                verdict, detail = "not-found", "arXiv has no %s" % value
        except (Unavailable, ValueError, KeyError, TypeError,
                AttributeError, IndexError) as exc:
            verdict, detail = "unknown", _clip(str(exc))
        rows.append({"key": entry["key"], "verdict": verdict, "detail": detail})
    return rows
