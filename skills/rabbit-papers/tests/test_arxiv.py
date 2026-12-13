#!/usr/bin/env python3
"""paper_check.py --arxiv: arXiv's TeX submission rules, one case per rule.

Each case starts from a paper arXiv would take and breaks one thing, so a
finding cannot be standing in for another. The clean paper must produce none.
"""

from helpers import check, run, tree

MAIN = r"""\documentclass{article}
\usepackage{graphicx}
\graphicspath{{figures/}}
\title{Seed burial and crab predation}
\author{A. Author}
\date{1 December 2026}
\begin{document}
\maketitle
\begin{abstract}
Buried seeds lost less to crabs.
\end{abstract}
\section{Results}
\includegraphics[width=\linewidth]{plot}
See \cite{lee2020}.
\bibliographystyle{plain}
\bibliography{refs}
\end{document}
"""
BIB = "@article{lee2020, title={A}, author={Lee, A.}, year={2020}}\n"
CLEAN = {"main.tex": MAIN, "refs.bib": BIB, "figures/plot.pdf": "%PDF\n"}


def arxiv(files, *flags):
    return sorted({f[0] for f in check(files, "main.tex", "--arxiv", *flags)
                   if f[0].startswith("paper-arxiv")})


def edit(old, new, extra=None, drop=()):
    files = dict(CLEAN, **{"main.tex": MAIN.replace(old, new, 1)})
    assert old in MAIN, old
    files.update(extra or {})
    for name in drop:
        files.pop(name)
    return files


def test_a_paper_arxiv_would_take_reports_nothing():
    assert arxiv(CLEAN) == []


def test_each_rule_reports_alone():
    cases = [
        # (files, the one id expected)
        (edit("{plot}", "{/home/me/paper/figures/plot}"), "paper-arxiv-path"),
        (edit("{plot}", "{my plot}", {"figures/my plot.pdf": "%PDF\n"},
              ["figures/plot.pdf"]), "paper-arxiv-path"),
        (edit("{plot}", "{../plot}"), "paper-arxiv-path"),
        (edit("{plot}", "{Plot}"), "paper-arxiv-case"),
        (edit("{plot}", "{scatter}"), "paper-arxiv-figure-missing"),
        (edit("{plot}", "{plot}\n\\includegraphics{map.eps}",
              {"figures/map.eps": "%!PS\n"}), "paper-arxiv-figure-format"),
        (edit("{plot}", "{plot.svg}", {"figures/plot.svg": "<svg/>"},
              ["figures/plot.pdf"]), "paper-arxiv-figure-format"),
        (edit("\\end{document}", "\\printindex\n\\end{document}"),
         "paper-arxiv-prebuilt"),
        (dict(CLEAN, **{"paper.bbl": "\\begin{thebibliography}{1}\n"}),
         "paper-arxiv-bbl"),
        (edit("Buried seeds lost less to crabs.", "Buried seeds. " * 200),
         "paper-arxiv-abstract-length"),
        (edit("1 December 2026", "\\today"), "paper-arxiv-today"),
        (edit("\\date{1 December 2026}\n", ""), "paper-arxiv-today"),
        (edit("{graphicx}", "{graphicx}\n\\usepackage{psfig}"),
         "paper-arxiv-package"),
        (edit("{graphicx}", "{graphicx,minted}"), "paper-arxiv-package"),
        (edit("\\section{Results}", "\\include{sec/results}"),
         "paper-arxiv-include-subdir"),
        (edit("\\section{Results}", "\\section{Results} % TODO cut"),
         "paper-arxiv-comments"),
        (dict(CLEAN, **{"main.aux": "\\relax\n"}), "paper-arxiv-leftover"),
        (dict(CLEAN, **{"figures/old.png": "png"}),
         "paper-arxiv-unused-figure"),
        (edit("\\documentclass", "\\pdfoutput=1\n\\documentclass"),
         "paper-arxiv-pdfoutput"),
        (edit("{article}", "[referee]{article}"), "paper-arxiv-spacing"),
        (edit("See \\cite", "\\href{http://a.org/p\\#s}{s}. See \\cite"),
         "paper-arxiv-href"),
    ]
    for files, want in cases:
        if "sec/results" in files["main.tex"]:
            files["sec/results.tex"] = "\\section{Results}\n"
        assert arxiv(files) == [want], (want, arxiv(files))


def test_a_generated_file_named_after_the_main_clears_its_rule():
    assert arxiv(edit("\\end{document}", "\\printindex\n\\end{document}",
                      {"main.ind": "\\begin{theindex}\n"})) == []


def test_without_the_flag_no_arxiv_rule_runs():
    broken = edit("{plot}", "{/abs/Plot}", {"main.aux": "x"})
    assert not [f for f in check(broken, "main.tex")
                if f[0].startswith("paper-arxiv")]


def test_markdown_gets_a_note_not_findings():
    with tree({"paper.md": "# Abstract\n\nText.\n"}) as root:
        proc = run(root, "paper.md", "--arxiv", "--no-voice")
    assert "--arxiv reads LaTeX only" in proc.stdout, proc.stdout


def test_a_path_built_from_a_macro_is_noted_not_refused():
    files = edit("{plot}", "{\\figdir/plot}")
    files["main.tex"] = files["main.tex"].replace(
        "\\begin{document}", "\\newcommand{\\figdir}{figures}\n\\begin{document}")
    assert arxiv(files) == []
    with tree(files) as root:
        proc = run(root, "main.tex", "--arxiv", "--no-voice")
    assert "uses a macro, so --arxiv did not check it" in proc.stdout, proc.stdout


def test_accepted_source_forms_stay_quiet():
    """Forms from 18 CC BY arXiv sources arXiv built: a macro argument in a
    graphics path, and a .bib declared outside the directory with the .bbl
    shipped beside main.tex."""
    macro = edit(r"\includegraphics[width=\linewidth]{plot}",
                 "\\newcommand{\\fig}[1]{\\includegraphics{figures/#1.pdf}}\n"
                 "\\fig{plot}")
    assert arxiv(macro) == [], arxiv(macro)
    bbl = edit("{refs}", "{../bib/refs}",
               {"main.bbl": "\\begin{thebibliography}{1}\n\\bibitem{lee2020} A.\n"
                            "\\end{thebibliography}\n"}, ["refs.bib"])
    found = check(bbl, "main.tex", "--arxiv")
    assert [f for f in found if f[0] in ("paper-arxiv-path", "paper-input-missing",
                                         "paper-cite-undefined")] == [], found
