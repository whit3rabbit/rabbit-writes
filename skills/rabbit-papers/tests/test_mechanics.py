#!/usr/bin/env python3
"""p values, intervals, repeated paragraphs, and notes to self.

Each rule gets planted flaws that must report and decoys that must not, in
LaTeX and in Markdown. The decoys are forms taken from the academic corpus.
"""

import os

from helpers import check, ids

MAIN = r"""\documentclass{article}
\begin{document}
%s
\end{document}
"""

MECHANICS = {"paper-p-value", "paper-ci-estimate", "paper-duplicate-paragraph",
             "paper-todo-marker", "paper-ci-null", "paper-process-residue",
             "paper-float-position", "paper-abstract-no-result"}

PARAGRAPH = ("We recruited participants from three clinics over two years and "
             "followed each of them for at least six months after enrolment.")


def tex(body):
    return check({"main.tex": MAIN % body})


def md(body):
    return check({"paper.md": "# Results\n\n" + body + "\n"}, "paper.md")


def mechanics(found):
    return [f for f in found if f[0] in MECHANICS]


def test_planted_flaws_report_in_latex_and_markdown():
    cases = [
        # (body, expected id)
        (r"The effect held ($p = 0.000$).", "paper-p-value"),
        (r"The effect held ($p\,{=}\,0.000$).", "paper-p-value"),
        ("The effect held (p-value = 1.20).", "paper-p-value"),
        ("Exposure raised the odds (OR 1.1, 95% CI 1.3-2.6).",
         "paper-ci-estimate"),
        ("Risk fell (HR 0.80 (95% CI 0.9 to 1.2)).", "paper-ci-estimate"),
        ("Risk rose (RR 2.0 (95% CI 3.1-1.2)).", "paper-ci-estimate"),
        ("We compare against TODO and report it.", "paper-todo-marker"),
        ("The sample size is TBD.", "paper-todo-marker"),
        (PARAGRAPH + "\n\nMiddle text.\n\n" + PARAGRAPH,
         "paper-duplicate-paragraph"),
    ]
    for body, want in cases:
        for name, run in (("tex", tex), ("md", md)):
            source = body.replace("%", r"\%") if name == "tex" else body
            if name == "md" and "\\" in body:
                continue
            found = mechanics(run(source))
            assert ids(found) == {want}, (name, body, found)


def test_corpus_forms_and_decoys_stay_quiet():
    quiet = [
        "Odds were higher (adjusted OR 3.23, 95% CI 2.27\u20134.58).",
        "Prevalence was 18.6 per 10,000 live births (95% CI: 15.3\u201323.0).",
        "Birth prevalence per 10,000 (95% CI: 15.3\u201323.0) was high.",
        "Mean difference = \u22120.07, 95% CI [\u22120.09, \u22120.05].",
        "It changed by -1.2 (95% CI -2.0 to -0.4).",
        "Mean temperature was 27.9 \u00b0C (95% CI, 27.8-30.0).",
        "Rates fell in 10,000 births (95% CI: 15.3\u201323.0).",
        "The difference held (p < 0.001) and (p = .02).",
        "Not applicable.\n\nNot applicable.",
        "| Item | Status |\n|---|---|\n| baseline | TBD |",
    ]
    for body in quiet:
        assert mechanics(md(body)) == [], (body, md(body))
    latex_quiet = [
        r"We use the $L_p$ norm with $p = 2$.",
        r"Odds were higher (OR~1.8, 95\% CI 1.2--2.6).",
        "% TODO: rerun the ablation\nThe ablation holds.",
        r"\begin{tabular}{ll} baseline & TBD \\ \end{tabular}",
    ]
    for body in latex_quiet:
        assert mechanics(tex(body)) == [], (body, tex(body))


def test_an_interval_across_the_null_with_a_significant_p():
    loud = [
        "Exposure mattered (OR 1.4, 95% CI 0.8-2.5, p = 0.03).",
        "Catches rose (density ratio = 1.4; 95% CI: 0.8-2.5; p < 0.01).",
        "Scores moved (mean difference = 0.5, 95% CI [-0.1, 1.1], p = .02).",
        "Exposure mattered (aRR = 1.2 times greater, CI95% = 0.83-1.7, "
        "p = .01).",
    ]
    for body in loud:
        assert ids(mechanics(md(body))) == {"paper-ci-null"}, (body, md(body))
    quiet = [
        # Forms from the corpus, each consistent.
        "Catches rose (density ratio = 1.6; 95% CI: 1.0-2.6; p = 0.048).",
        "The HR was 0.746 (95% CI: 0.553-1.006; p = 0.054).",
        "Shade mattered little (aRR = 1.2, CI95% = 0.83-1.7, p = .35).",
        # No label, so no null to compare against.
        "Prevalence was 2.0 (95% CI 0.5-2.5; p < 0.01).",
        # The p belongs to the second estimate.
        "OR 1.4 (95% CI 0.8-2.5) and OR 3.0 (95% CI 1.5-4.0, p = 0.01).",
    ]
    for body in quiet:
        assert mechanics(md(body)) == [], (body, md(body))


def test_the_research_probe_now_reports():
    # The probe from docs/paper-research/implementation.md, which reported
    # nothing before these rules.
    body = (r"Survey respondents who exercised were healthier ($p = 0.000$). "
            r"Exercise raised the odds of good health (OR 2.9, 95\% CI "
            r"1.2--2.4).")
    assert ids(mechanics(tex(body))) == {"paper-p-value", "paper-ci-estimate"}


def test_a_duplicate_across_files_names_the_first():
    main = MAIN % (PARAGRAPH + "\n\n\\input{appendix}")
    found = mechanics(check({"main.tex": main,
                             "appendix.tex": "\n" + PARAGRAPH + "\n"}))
    assert found == [("paper-duplicate-paragraph", "appendix.tex", 2)], found


ABSTRACT_SETUP = ("We study how clinics schedule follow-up visits for adults with "
                  "diabetes in three regions. Records from two years were "
                  "collected and reviewed by two coders, who agreed on a coding "
                  "frame before reading. The scheduling rules of each clinic were "
                  "compared with national guidance and with the visit intervals "
                  "patients actually experienced over the period.")


def test_residue_and_float_position():
    cases = [
        # (body, expected ids)
        ("Verified: the totals match the ledger.", {"paper-process-residue"}),
        ("Mortality fell [derived: table 3 minus table 2].",
         {"paper-process-residue"}),
        ("Per the supplied notes, the cohort is adults.",
         {"paper-process-residue"}),
        ("This section was padded to reach length.", {"paper-process-residue"}),
        ("The table below shows each run.", {"paper-float-position"}),
        ("See the following figure for the trend.", {"paper-float-position"}),
        ("Table 2 shows each run.", set()),
        ("We verified the totals against the ledger.", set()),
    ]
    for body, want in cases:
        assert ids(mechanics(md(body))) == want, (body, md(body))
        assert ids(mechanics(tex(body))) == want, (body, tex(body))


def test_an_abstract_with_no_result_is_reported():
    def run(abstract):
        found = check({"paper.md": "# Abstract\n\n%s\n\n# Results\n\nText.\n"
                       % abstract}, "paper.md")
        return [f for f in found if f[0] == "paper-abstract-no-result"]
    assert run(ABSTRACT_SETUP) == [("paper-abstract-no-result", "paper.md", 3)]
    for result in (" We found that 40% of visits came late.",
                   " Visit intervals were longer than guidance in two regions.",
                   " Late visits were associated with rural clinics.",
                   " Three patterns emerged from the coding."):
        assert run(ABSTRACT_SETUP + result) == [], result
    # Too short to judge: a stub abstract is a draft, not a finding.
    assert run("We study clinic schedules.") == []


def test_acronyms_out_of_order_twice_or_with_two_meanings():
    def acronyms(body, abstract=""):
        head = "# Abstract\n\n%s\n\n" % abstract if abstract else ""
        found = check({"paper.md": head + "# Results\n\n" + body + "\n"},
                      "paper.md")
        return [(f[0], f[2]) for f in found if f[0].startswith("paper-acronym")]
    cases = [
        # (body, abstract, expected [(id, line)])
        ("The RSD was low.\n\nThe relative standard deviation (RSD) held.",
         "", [("paper-acronym-order", 3)]),
        ("A hospital information system (HIS) logs data.\n\nEach hospital "
         "information system (HIS) differs.", "", [("paper-acronym-twice", 5)]),
        ("A hospital information system (HIS) logs data.\n\nA health "
         "insurance scheme (HIS) pays.", "", [("paper-acronym-meaning", 5)]),
        # Defined in the abstract and again in the body: each reader is served.
        ("The relative standard deviation (RSD) held. The RSD was low.",
         "The relative standard deviation (RSD) was low in every batch.", []),
        # Plural, hyphenated words, and a bracketed name that is not one.
        ("Non-communicable diseases (NCDs) rise. NCDs cost more. As shown by "
         "Lee and Cun (LeCun), it holds.", "", []),
    ]
    for body, abstract, want in cases:
        assert acronyms(body, abstract) == want, (body, acronyms(body, abstract))


def test_abstract_and_body_that_hedge_differently():
    def hedges(abstract, body):
        found = check({"paper.md": "# Abstract\n\n%s\n\n# Results\n\n%s\n"
                       % (abstract, body)}, "paper.md")
        return [(f[0], f[2]) for f in found if f[0] == "paper-abstract-hedge"]
    flat = ("Weekly coaching sessions reduce hospital readmission among older "
            "adults with heart failure.")
    hedged = ("Weekly coaching sessions may reduce hospital readmission among "
              "older adults with heart failure.")
    assert hedges(flat, hedged) == [("paper-abstract-hedge", 3)]
    assert hedges(hedged, flat) == [("paper-abstract-hedge", 3)]
    assert hedges(hedged, hedged) == []
    assert hedges(flat, flat) == []
    # A body sentence about something else is not the claim restated.
    assert hedges(flat, "Rainfall may affect the clinic schedule in winter.") == []


TEX_TABLE = r"""
\begin{table}
\caption{Accuracy by method.}\label{tab:acc}
\begin{tabular}{lr} ours & 94.23 \\ baseline & 88.1 \\ \end{tabular}
\end{table}
"""

MD_TABLE = """
Table 2: Accuracy by method.

| Method | Accuracy |
|---|---|
| ours | 94.23 |
| baseline | 88.1 |
"""


def test_a_number_the_cited_table_does_not_hold():
    def table_numbers(found):
        return [f for f in found if f[0] == "paper-table-number"]
    cases = [
        # (sentence, expected number of findings)
        ("Ours reaches 94.2 against 88.1.", 0),     # rounded from the cell
        ("Ours reaches 94.23 against 88.1.", 0),
        ("Ours reaches 95.1 against 88.1.", 1),
        ("Ours gains 6.1 points.", 1),              # derived, and not said so
        ("Ours wins on 3 tasks.", 0),               # a small count
    ]
    for sentence, want in cases:
        # Only the sentence that cites the table is checked, so the number
        # goes in that sentence.
        tex_found = table_numbers(tex(
            TEX_TABLE + "\nIn Table~\\ref{tab:acc}, " + sentence[0].lower()
            + sentence[1:]))
        md_found = table_numbers(md(
            MD_TABLE + "\nIn Table 2, " + sentence[0].lower() + sentence[1:]))
        assert len(tex_found) == want, (sentence, tex_found)
        assert len(md_found) == want, (sentence, md_found)
    # A sentence that cites no table is not checked against one.
    assert table_numbers(md(MD_TABLE + "\nOurs reaches 95.1 elsewhere.")) == []


def test_review_fixes_stay_quiet_where_the_text_is_right():
    """Each came from a false P1 found in review, outside the 19-paper corpus:
    genetics p values, model parameters, a year before an interval, a
    double-blind redaction, and a journal's required title-page line."""
    quiet = [
        "The locus was associated with height (P = 5.2 \u00d7 10^-8).",
        "The locus was associated with weight (p = 3.1e-12).",
        "The locus was associated with height (p = 4.0 \u00d7 10\u207b\u2076).",
        "We train with dropout p = 0.0 and top-p = 0.0 for greedy decoding.",
        "The incidence was 4.5 per 1000 in 2020 (95% CI 4.1-4.9).",
        "The study was approved by the XXX ethics board at XXX University.",
        "Word count: 2998",
    ]
    for body in quiet:
        assert mechanics(md(body)) == [], (body, md(body))
    assert mechanics(tex(r"Height mattered ($P = 5.2 \times 10^{-8}$).")) == []
    loud = [
        # A power of ten cannot rescue a mantissa read on its own.
        ("The effect held (p = 1.2 \u00d7 10^3).", "paper-p-value"),
        ("XXX: rerun this with the second season.", "paper-todo-marker"),
        # The exponent is read, so this p is significant and the interval
        # crosses the null.
        ("Exposure mattered (OR 1.4, 95% CI 0.8-2.5, p = 3.0 \u00d7 10^-4).",
         "paper-ci-null"),
    ]
    for body, want in loud:
        assert ids(mechanics(md(body))) == {want}, (body, md(body))


def test_acronyms_in_a_latex_abstract_and_across_inputs():
    filler = ("We studied the outcome in a large sample of adults across "
              "several regions over two years of follow-up. ")
    # An abstract with markup in it was never masked, so its definition made
    # the body's look like a second one.
    abstract = (MAIN % ("\\begin{abstract}\nWe study large language models "
                        "(LLMs) on $n=5$ tasks \\cite{a}. " + filler * 3
                        + "\n\\end{abstract}\n\\section{Intro}\nLarge "
                        "language models (LLMs) are widely used."))
    found = [f for f in check({"main.tex": abstract})
             if f[0].startswith("paper-acronym")]
    assert found == [], found
    # A definition in an included file comes before a use after the \input.
    main = MAIN % ("\\section{Intro}\n\\input{method}\n\\section{End}\n"
                   "The RSD stayed low throughout.")
    method = "\\section{Method}\nWe report the relative standard deviation (RSD).\n"
    found = [f for f in check({"main.tex": main, "method.tex": method})
             if f[0].startswith("paper-acronym")]
    assert found == [], found
    # A use before the \input is still early.
    main = MAIN % ("The RSD stayed low.\n\\input{method}")
    found = [f[0] for f in check({"main.tex": main, "method.tex": method})
             if f[0].startswith("paper-acronym")]
    assert found == ["paper-acronym-order"], found


def test_json_hashes_the_bytes_that_were_checked():
    import hashlib
    import json
    from helpers import run, tree
    body = MAIN % "The effect held."
    with tree({"main.tex": body}) as root:
        payload = json.loads(run(root, "main.tex", "--json",
                                 "--no-voice").stdout)
        # The bytes on disk, which carry CRLF on Windows (text-mode write).
        with open(os.path.join(root, "main.tex"), "rb") as fh:
            want = hashlib.sha256(fh.read()).hexdigest()
    digests = {f["file"]: f["sha256"] for f in payload["files"]}
    assert digests["main.tex"] == want


def test_table_corpus_forms_stay_quiet():
    """From the 19 PLOS papers with their tables kept (35 tables): a caption
    naming its own table, a sentence that also cites a figure, a software
    version, and a table cell using an acronym the body defines later."""
    def table_numbers(found):
        return [f for f in found if f[0] == "paper-table-number"]
    quiet = [
        MD_TABLE.replace("Table 2: Accuracy by method.",
                         "Table 2: Accuracy by method (n = 126)."),
        MD_TABLE + "\nIn Table 2 and Fig 3, 97.43% of runs passed.",
        MD_TABLE + "\nData were analyzed using SPSS 26.0 (Table 2).",
    ]
    for body in quiet:
        assert table_numbers(md(body)) == [], (body, md(body))
    # Still loud: the number is in neither the table nor a figure.
    assert len(table_numbers(md(MD_TABLE + "\nIn Table 2, ours reaches 95.1."))) == 1
    table = ("Table 1: Goals.\n\n| Goal | Share |\n|---|---|\n| SDG 3 | 40 |\n\n"
             "Each Sustainable Development Goal (SDG) was coded.")
    found = [f for f in md(table) if f[0].startswith("paper-acronym")]
    assert found == [], found


def test_arxiv_source_forms_stay_quiet():
    """From 18 arXiv sources: a theorem restated in an appendix, captions
    shared across a figure series (\\caption and \\captionof), an equation
    repeated in a proof, L_P beside a rule width, and a bibliography that is
    only a .bbl. Each was a false finding before."""
    theorem = "\\begin{theorem}\\label{t%d}" + PARAGRAPH + "\\end{theorem}"
    caption = ("\\begin{figure}\\caption{" + PARAGRAPH + "}\\label{f%d}"
               "\\end{figure}\nFigure~\\ref{f%d}.")
    captionof = "\\captionof{table}{" + PARAGRAPH + "}\\label{x%d}\n\\ref{x%d}"
    equation = "\\begin{equation}a + b = c\\end{equation}"
    bodies = [
        "\n\n".join([theorem % 1, theorem % 2]),
        "\n\n".join([caption % (1, 1), caption % (2, 2)]),
        "\n\n".join([captionof % (1, 1), captionof % (2, 2)]),
        "\n\n".join([equation, equation]),
        r"$\mathcal{L}_P=\{\rule{1.6mm}{1.6mm}\}$",
    ]
    for body in bodies:
        assert mechanics(tex(body)) == [], (body, tex(body))
    # A prose paragraph said twice still reports.
    assert ids(tex(PARAGRAPH + "\n\n" + PARAGRAPH)) >= {"paper-duplicate-paragraph"}
    bbl_only = {"main.tex": MAIN % "See \\cite{lee2020}.\n\\bibliography{refs}",
                "main.bbl": "\\bibitem{lee2020} A.\n"}
    assert ids(check(bbl_only)) & {"paper-input-missing", "paper-cite-undefined",
                                   "paper-no-bibliography"} == set()
    assert "paper-cite-undefined" in ids(check(dict(bbl_only, **{
        "main.tex": MAIN % "See \\cite{gone}.\n\\bibliography{refs}"})))


def test_an_acronym_in_a_latex_table_is_not_a_use():
    body = ("\\begin{table}\\caption{Goals.}\\label{t1}\\begin{tabular}{l}"
            "SDG 3\\end{tabular}\\end{table}\n\nTable~\\ref{t1} lists them. "
            "Each Sustainable Development Goal (SDG) was coded.")
    found = [f for f in tex(body) if f[0].startswith("paper-acronym")]
    assert found == [], found
