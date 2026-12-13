"""--lookup, with both indexes stubbed. Nothing here touches the network."""

import json
import os
import sys
import urllib.parse

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "scripts"))

import lookup  # noqa: E402

ATOM = ('<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">%s'
        '</feed>')
ENTRY = ('<entry><id>http://arxiv.org/abs/%s</id><title>%s</title>'
         '<published>%d-06-12T00:00:00Z</published>'
         '<author><name>%s</name></author></entry>')

WORK = {"title": ["Deep learning"], "author": [{"family": "LeCun"}],
        "issued": {"date-parts": [[2015]]}}


def entry(key, **fields):
    return {"key": key, "fields": fields}


def reply(message):
    return 200, json.dumps({"message": message}).encode()


def feed(*entries):
    return 200, (ATOM % "".join(ENTRY % e for e in entries)).encode()


class Index:
    """Answers from `routes`: (substring of the URL, reply) in order."""

    def __init__(self, *routes):
        self.routes, self.urls, self.slept = routes, [], []

    def fetch(self, url):
        self.urls.append(url)
        for part, answer in self.routes:
            if part in url:
                if isinstance(answer, Exception):
                    raise answer
                return answer
        return 404, b""

    def run(self, *entries):
        client = lookup.Client(self.fetch, self.slept.append, lambda: 0.0)
        return [(r["verdict"], r["detail"])
                for r in lookup.run(list(entries), client)]


def test_a_doi_with_matching_details_is_found():
    index = Index(("/works/10.1038%2Fnature14539", reply(WORK)))
    (verdict, _), = index.run(entry(
        "a", doi="https://doi.org/10.1038/nature14539", title="{Deep} Learning",
        author="LeCun, Yann and Bengio, Yoshua", year="2015"))
    assert verdict == "found"


def test_wrong_title_year_and_author_are_a_mismatch():
    index = Index(("/works/", reply(WORK)))
    (verdict, detail), = index.run(entry(
        "a", doi="10.1038/nature14539", title="Shallow learning",
        author="Smith, Jo", year="2019"))
    assert verdict == "mismatch"
    for word in ("title", "year (2015)", "first author (lecun)"):
        assert word in detail, detail


def test_an_unregistered_doi_is_not_found_and_a_datacite_one_is_unknown():
    (missing, _), = Index().run(entry("a", doi="10.9999/nope"))
    assert missing == "not-found"
    agency = reply({"agency": {"label": "DataCite"}})
    (verdict, detail), = Index(("/agency", agency)).run(
        entry("b", doi="10.5281/zenodo.1"))
    assert verdict == "unknown" and "DataCite" in detail


def test_arxiv_ids_go_in_one_request_and_a_missing_one_is_not_found():
    index = Index(("id_list=", feed(("1706.03762v7", "Attention Is All You "
                                     "Need", 2017, "Ashish Vaswani"))))
    rows = index.run(
        entry("a", eprint="1706.03762", title="Attention is all you need",
              author="Vaswani, Ashish", year="2018"),
        entry("b", journal="arXiv preprint arXiv:2601.99999"),
        entry("c", doi="10.48550/arXiv.1706.03762", year="2016"))
    assert [v for v, _ in rows] == ["found", "not-found", "mismatch"], rows
    assert len(index.urls) == 1


def test_a_title_search_falls_back_to_arxiv_then_says_how_weak_it_is():
    index = Index(("query.bibliographic", reply({"items": []})),
                  ("search_query", feed()))
    (verdict, detail), = index.run(entry("a", title="Nothing anybody wrote"))
    assert verdict == "not-found" and "Weak evidence" in detail
    assert len(index.urls) == 2


def test_a_search_that_did_not_answer_stays_unknown():
    index = Index(("query.bibliographic", OSError("offline")),
                  ("search_query", feed()))
    (verdict, _), = index.run(entry("a", title="Nothing anybody wrote"))
    assert verdict == "unknown"


def test_a_refusal_stops_further_requests_to_that_host():
    index = Index(("/works/", (429, b"")))
    rows = index.run(entry("a", doi="10.1000/a"), entry("b", doi="10.1000/b"))
    assert [v for v, _ in rows] == ["unknown", "unknown"]
    assert len(index.urls) == 1


def test_only_identifiers_and_titles_leave_the_machine():
    index = Index()
    index.run(
        entry("secretkey", doi="10.1000/a", title="T", author="Private, P",
              note="draft note", abstract="our unpublished idea"),
        entry("k2", title="A public title", author="Private, P", year="2020"))
    sent = urllib.parse.unquote_plus(" ".join(index.urls))
    for leak in ("secretkey", "Private", "draft note", "unpublished", "2020"):
        assert leak not in sent, sent
    for url in index.urls:
        assert urllib.parse.urlsplit(url).scheme == "https"
        assert urllib.parse.urlsplit(url).hostname in lookup.HOSTS


def test_requests_are_spaced():
    index = Index(("/works/", reply(WORK)))
    index.run(entry("a", doi="10.1000/a"), entry("b", doi="10.1000/b"))
    assert index.slept == [lookup.DOI_GAP]


def test_a_redirect_off_the_index_is_refused():
    handler = lookup._SameHosts()
    for url in ("https://example.com/x", "http://api.crossref.org/works"):
        try:
            handler.redirect_request(None, None, 301, "", {}, url)
        except lookup.Unavailable:
            continue
        raise AssertionError(url)


def test_a_feed_with_a_doctype_is_refused():
    bomb = (200, b'<!DOCTYPE x [<!ENTITY a "b">]><feed/>')
    (verdict, _), = Index(("id_list=", bomb)).run(entry("a",
                                                        eprint="1706.03762"))
    assert verdict == "unknown"
