#!/usr/bin/env python3
"""Markdown citations, and the guard a revision runs against."""

from helpers import check, ids

PAPER = """## Abstract

We reach 94.2% accuracy.

## Results

Ours reaches 94.2 points, above prior work [1].

## References

[1] A. Smith. A Study of Things. 2020.
"""


def md(body, extra=None):
    files = {"paper.md": body}
    files.update(extra or {})
    return check(files, "paper.md")


def test_clean_markdown_paper():
    assert md(PAPER) == [], md(PAPER)


def test_numeric_citation_without_an_entry_and_entry_never_cited():
    found = md(PAPER.replace("prior work [1]", "prior work [2-3]"))
    assert ids(found) == {"paper-cite-undefined", "paper-bib-uncited"}, found


def test_pandoc_keys_against_a_bib():
    body = "---\nbibliography: refs.bib\n---\n\nSee [@smith; @ghost, p. 3].\n"
    bib = "@misc{smith, title={A Study}}\n"
    found = md(body, {"refs.bib": bib})
    assert found == [("paper-cite-undefined", "paper.md", 5)], found


OLD = r"""\begin{document}
We reach 94.2\% over 120 runs~\cite{a}.\label{sec:x}
\begin{equation} y = x^2 \end{equation}
\end{document}
"""
REFS = "@misc{a, title={A}}\n@misc{b, title={B}}\n"


def against(new):
    files = {"main.tex": new + "\\bibliography{refs}\n", "old.tex": OLD,
             "refs.bib": REFS}
    return check(files, "main.tex", "--against", "old.tex")


def test_an_edit_that_keeps_everything_is_quiet():
    new = OLD.replace("We reach", "The model reaches")
    found = [f for f in against(new) if f[0].startswith("paper-against")]
    assert found == [], found


def test_an_edit_that_drops_and_adds_is_reported():
    new = (OLD.replace(r"~\cite{a}", "").replace("x^2", "x^3")
           .replace("120 runs", "150 runs"))
    found = ids(against(new))
    assert {"paper-against-lost", "paper-against-added"} <= found, found


def meaning(old, new, main="main.tex"):
    other = "old" + main[main.index("."):]
    found = check({main: new, other: old}, main, "--against", other)
    return [f for f in found if f[0] == "paper-against-meaning"]


def test_a_flipped_negation_is_reported_on_its_line():
    old = ("\\begin{document}\nWe ran it twice.\n\n"
           "The method may not reduce error.\n\\end{document}\n")
    new = old.replace("may not reduce", "reduces")
    assert meaning(old, new) == [("paper-against-meaning", "main.tex", 4)]


def test_association_turned_into_cause_is_reported_in_markdown():
    old = "## Results\n\nScreen time is associated with poor sleep.\n"
    new = old.replace("is associated with", "causes")
    assert meaning(old, new, "paper.md") == [
        ("paper-against-meaning", "paper.md", 3)]


def test_a_rewording_that_keeps_the_claim_is_quiet():
    old = "## Results\n\nThe method may not reduce error in adults.\n"
    new = "## Results\n\nIn adults, the method might not cut error.\n"
    assert meaning(old, new, "paper.md") == []
