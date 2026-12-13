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

WORK = {"title": ["Deep learning"], "author": [
    {"family": "LeCun"}, {"family": "Bengio"}, {"family": "Hinton"}],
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
        author="LeCun, Yann and Bengio, Yoshua and Hinton, Geoffrey", year="2015"))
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
    # Each DOI lookup is followed by one update search, which is a query.
    index = Index(("/works/", reply(WORK)), ("filter=", reply({"items": []})))
    index.run(entry("a", doi="10.1000/a"), entry("b", doi="10.1000/b"))
    assert index.slept == [lookup.QUERY_GAP, lookup.DOI_GAP,
                           lookup.QUERY_GAP], index.slept


def notices(*items):
    """A Crossref update search reply: (notice DOI, updated DOI, type)."""
    return reply({"items": [{"DOI": notice, "update-to": [
        {"DOI": target, "type": kind}]} for notice, target, kind in items]})


def test_a_retraction_notice_for_the_cited_doi_is_retracted():
    cases = [
        # (update search reply, expected verdict, text the detail carries)
        (notices(("10.1038/notice1", "10.1038/NATURE14539", "retraction")),
         "retracted", "10.1038/notice1"),
        (notices(("10.1038/fix", "10.1038/nature14539", "correction")),
         "found", "Updated by: correction"),
        (notices(("10.1038/other", "10.1038/nature99999", "retraction")),
         "found", "by DOI"),
        ((429, b""), "found", "Retraction not checked"),
    ]
    for answer, want, text in cases:
        index = Index(("filter=updates", answer),
                      ("/works/10.1038%2Fnature14539", reply(WORK)))
        (verdict, detail), = index.run(entry(
            "a", doi="10.1038/nature14539", title="Deep learning",
            author="LeCun, Yann and others", year="2015"))
        assert verdict == want and text in detail, (want, verdict, detail)
        assert "filter=updates%3A10.1038%2Fnature14539" in index.urls[-1]


def test_an_exact_title_match_is_checked_and_a_near_one_is_not():
    work = dict(WORK, DOI="10.1038/nature14539")
    retracted = notices(("10.1/n", "10.1038/nature14539", "retraction"))
    exact = Index(("filter=updates", retracted),
                  ("query.bibliographic", reply({"items": [work]})))
    (verdict, _), = exact.run(entry("a", title="Deep learning", year="2015"))
    assert verdict == "retracted"
    near = Index(("filter=updates", retracted),
                 ("query.bibliographic", reply({"items": [work]})),
                 ("search_query", feed()))
    (verdict, _), = near.run(entry("a", title="Deep learning", year="2019"))
    assert verdict == "mismatch"
    assert not any("filter=" in url for url in near.urls), near.urls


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


def test_the_whole_author_list_is_compared():
    cases = [
        # (bib author field, verdict, text the detail carries)
        ("LeCun, Y. and Bengio, Y. and Hinton, G.", "found", "by DOI"),
        ("Yann LeCun and Yoshua Bengio and others", "found", "by DOI"),
        ("LeCun, Y. and Bengio, Y.", "mismatch", "author count (3)"),
        ("LeCun, Y. and Hinton, G. and Bengio, Y.", "mismatch", "author order"),
        ("LeCun, Y. and Bengio, Y. and Smith, J.", "mismatch",
         "author 3 (hinton)"),
    ]
    for author, want, text in cases:
        index = Index(("/works/10.1038%2Fnature14539", reply(WORK)),
                      ("filter=", reply({"items": []})))
        (verdict, detail), = index.run(entry(
            "a", doi="10.1038/nature14539", title="Deep learning",
            author=author, year="2015"))
        assert verdict == want and text in detail, (author, verdict, detail)


def test_a_preprint_with_a_published_version_says_so():
    published = (200, (
        '<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom" '
        'xmlns:arxiv="http://arxiv.org/schemas/atom"><entry>'
        '<id>http://arxiv.org/abs/1706.03762v7</id>'
        '<title>Attention Is All You Need</title>'
        '<published>2017-06-12T00:00:00Z</published>'
        '<author><name>Ashish Vaswani</name></author>'
        '<arxiv:doi>10.5555/neurips.2017</arxiv:doi></entry></feed>').encode())
    (verdict, detail), = Index(("id_list=", published)).run(entry(
        "a", eprint="1706.03762", title="Attention is all you need",
        author="Vaswani, Ashish", year="2017"))
    assert verdict == "found" and "Published as 10.5555/neurips.2017" in detail

    # Crossref marks a posted preprint with the DOI it became. Citing that DOI
    # already is the version of record, so nothing is said.
    posted = dict(WORK, relation={"is-preprint-of": [
        {"id-type": "doi", "id": "10.1038/published"}]})
    for cited, note in (("10.1101/2020.01.01", True),
                        ("10.1038/published", False)):
        index = Index(("filter=", reply({"items": []})),
                      ("/works/", reply(posted)))
        (verdict, detail), = index.run(entry(
            "a", doi=cited, title="Deep learning",
            author="LeCun, Y. and Bengio, Y. and Hinton, G.", year="2015"))
        assert verdict == "found", detail
        assert ("Published as 10.1038/published" in detail) == note, detail


def test_a_withdrawal_is_retracted_and_a_journal_entry_hears_no_version_advice():
    index = Index(("filter=updates", notices(
        ("10.1038/w1", "10.1038/nature14539", "withdrawal"))),
        ("/works/10.1038%2Fnature14539", reply(WORK)))
    (verdict, detail), = index.run(entry(
        "a", doi="10.1038/nature14539", title="Deep learning",
        author="LeCun, Yann and others", year="2015"))
    assert verdict == "retracted" and "withdrawal notice 10.1038/w1" in detail

    published = (200, (
        '<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom" '
        'xmlns:arxiv="http://arxiv.org/schemas/atom"><entry>'
        '<id>http://arxiv.org/abs/1706.03762v7</id>'
        '<title>Attention Is All You Need</title>'
        '<published>2017-06-12T00:00:00Z</published>'
        '<author><name>Ashish Vaswani</name></author>'
        '<arxiv:doi>10.5555/neurips.2017</arxiv:doi></entry></feed>').encode())
    cases = [
        # (venue fields, whether the published version is named)
        ({"booktitle": "Advances in Neural Information Processing Systems"},
         False),
        ({"journal": "arXiv preprint arXiv:1706.03762"}, True),
        ({}, True),
    ]
    for venue, note in cases:
        (verdict, detail), = Index(("id_list=", published)).run(entry(
            "a", eprint="1706.03762", title="Attention is all you need",
            author="Vaswani, Ashish", year="2017", **venue))
        assert verdict == "found", detail
        assert ("Published as" in detail) == note, (venue, detail)
