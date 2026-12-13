#!/usr/bin/env python3
"""
arXiv's TeX submission rules, as checks on a LaTeX paper's directory.

Run by `paper_check.py --arxiv`. Each rule names the arXiv help page it comes
from. Read 2026-12-13, against the current submission system (Submission 1.5,
April 2025), which runs BibTeX and biblatex itself. The legacy system did not,
so older advice to always ship a .bbl is out of date:

    https://info.arxiv.org/help/submit_tex.html       processing, figures, bbl
    https://info.arxiv.org/help/submit/index.html     file names, formats
    https://info.arxiv.org/help/faq/mistakes.html     absolute paths, \\include
    https://info.arxiv.org/help/prep.html             abstract metadata
    https://info.arxiv.org/help/faq/whytex.html       comments are published

P0 is what fails processing or is refused: a path arXiv cannot resolve, a
figure it cannot read, an index it will not build. P1 is what works at preview
and breaks after announcement, or what the metadata form will refuse. P2 is
advice arXiv gives and does not enforce.

No size rule: arXiv publishes no hard limit, only a warning above 34 megapixels
per image (sizes.html), and reading pixel counts needs an image library.

Stdlib only, 3.9+.
"""

import os
import re

from rwlib import findings as findings_mod
from rwlib import latex_text
from rwlib.markdown import line_of

# submit/index.html: "a-z A-Z 0-9 _ + - . , =", nothing else.
NAME_RX = re.compile(r"^[A-Za-z0-9_+\-.,=]+$")
GRAPHICS_RX = re.compile(
    r"\\includegraphics\s*\*?\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}")
GRAPHICSPATH_RX = re.compile(r"\\graphicspath\s*\{((?:\s*\{[^}]*\})+)\s*\}")
INPUT_RX = re.compile(r"\\(input|include|subfile)\s*\{([^}]+)\}")
BIBFILE_RX = re.compile(
    r"\\(?:bibliography|addbibresource)\s*(?:\[[^\]]*\])?\{([^}]+)\}")
PACKAGE_RX = re.compile(r"\\usepackage\s*(?:\[([^\]]*)\])?\s*\{([^}]+)\}")
CLASS_RX = re.compile(r"\\documentclass\s*(?:\[([^\]]*)\])?\s*\{([^}]+)\}")
DATE_RX = re.compile(r"\\date\s*\{([^}]*)\}")
ABSTRACT_RX = re.compile(r"\\begin\s*\{abstract\}(.*?)\\end\s*\{abstract\}",
                         re.S)
HREF_HASH_RX = re.compile(r"\\href\s*\{[^}]*\\#[^}]*\}")

# submit_tex.html: PDF mode takes these, DVI mode takes PostScript, and arXiv
# converts nothing on the fly. A paper has to pick one.
PDF_MODE = {".pdf", ".png", ".jpg", ".jpeg", ".gif"}
DVI_MODE = {".eps", ".ps"}
FIGURE_EXTENSIONS = PDF_MODE | DVI_MODE | {
    ".svg", ".tif", ".tiff", ".bmp", ".webp"}
# The order graphicx tries when \includegraphics names no extension.
TRY_EXTENSIONS = (".pdf", ".png", ".jpg", ".jpeg", ".gif", ".eps", ".ps")

ABSTRACT_LIMIT = 1920           # prep.html: longer "will not be accepted"
# Output arXiv deletes before building (submit_tex.html), or editor cruft.
LEFTOVER_SUFFIXES = (".aux", ".log", ".out", ".dvi", ".pdf", ".toc", ".lof",
                     ".lot", ".blg", ".fls", ".fdb_latexmk", ".synctex.gz")
# (command that prints it, file arXiv needs beside the main file, tool)
PREBUILT = (
    (re.compile(r"\\printindex\b"), ".ind", "makeindex"),
    (re.compile(r"\\printglossar(?:y|ies)\b"), ".gls", "the glossaries tools"),
    (re.compile(r"\\printnomenclature\b"), ".nls", "makeindex for nomencl"),
)
PACKAGE_NOTES = {
    "psfig": ("P0", "arXiv no longer supports psfig, and a bundled psfig.sty "
                    "makes the build fail. Use graphicx"),
    "minted": ("P1", "minted keeps its cache in a hidden directory, which "
                     "arXiv deletes on announcement, so a paper that builds "
                     "at preview can fail later"),
    "xr": ("P1", "external-document links break on arXiv, where file names "
                 "and locations differ. Use subfiles, or one document"),
    "xr-hyper": ("P1", "external-document links break on arXiv, where file "
                       "names and locations differ"),
}


def finding(fid, label, priority, line, detail, match=""):
    return findings_mod.make(fid, label, "structure", priority, line,
                             match=match, excerpt=detail)


def exact(root, rel):
    """'ok', 'case' (exists only with other capitals), or 'missing'.

    arXiv's file system is case-sensitive and a Mac's usually is not, so
    os.path.isfile says yes to a name arXiv will not find.
    """
    here, folded = root, False
    for part in [p for p in rel.replace("\\", "/").split("/") if p not in ("", ".")]:
        if part == "..":
            here = os.path.dirname(here)
            continue
        try:
            names = os.listdir(here)
        except OSError:
            return "missing"
        if part in names:
            here = os.path.join(here, part)
            continue
        match = [n for n in names if n.lower() == part.lower()]
        if not match:
            return "missing"
        folded, here = True, os.path.join(here, match[0])
    return "case" if folded else "ok"


def on_disk(root, rel):
    """rel with each part spelled as the directory spells it."""
    here, out = root, []
    for part in [p for p in rel.replace("\\", "/").split("/")
                 if p not in ("", ".")]:
        try:
            names = os.listdir(here)
        except OSError:
            return rel
        real = part if part in names else next(
            (n for n in names if n.lower() == part.lower()), part)
        out.append(real)
        here = os.path.join(here, real)
    return os.path.join(*out) if out else rel


def _macro(paper, name, line, value):
    """True for a path built from a macro, such as \\figdir/a.pdf.

    Expanding it needs TeX, so the path is noted and left unchecked rather
    than reported as characters arXiv refuses.
    """
    # "#1" is a macro's argument, as in \includegraphics{figures/#1}.
    if "\\" not in value and "#" not in value:
        return False
    paper.notes.append("%s:%d path %s uses a macro, so --arxiv did not check it"
                       % (name, line, value.strip()))
    return True


def _bad_path(value):
    """Why arXiv cannot use this path as written, or None."""
    value = value.strip()
    if value.startswith(("/", "~")) or re.match(r"^[A-Za-z]:[\\/]", value):
        return "is absolute, and arXiv builds in its own directory"
    parts = [p for p in value.replace("\\", "/").split("/") if p]
    if ".." in parts:
        return "leaves the submission directory"
    for part in parts:
        if part.startswith(".") and part not in (".", ".."):
            return "is hidden, and arXiv deletes hidden files on announcement"
        if not NAME_RX.match(part):
            return ("has characters arXiv refuses in a file name (allowed: "
                    "letters, digits, and _ + - . , =)")
    return None


def _figure(root, folders, value):
    """(relative path as found, status) for an \\includegraphics argument."""
    value = value.strip()
    candidates = []
    for folder in folders:
        base = os.path.join(folder, value) if folder else value
        if os.path.splitext(value)[1]:
            candidates.append(base)
        else:
            candidates.extend(base + ext for ext in TRY_EXTENSIONS)
    folded = None
    for rel in candidates:
        status = exact(root, rel)
        if status == "ok":
            return os.path.normpath(rel), "ok"
        if status == "case" and folded is None:
            folded = rel
    if folded:
        return os.path.normpath(on_disk(root, folded)), "case"
    return value, "missing"


def check(paper):
    """Add the paper-arxiv-* findings. LaTeX only."""
    if not paper.is_tex:
        paper.notes.append("--arxiv reads LaTeX only. arXiv takes TeX or PDF, "
                           "so a Markdown paper is built first")
        return
    root, main_name = paper.root, paper.main_name
    stem = os.path.splitext(os.path.basename(paper.main))[0]
    lives = {name: latex_text.live(raw) for name, raw in paper.parts.items()}
    every = "\n".join(lives.values())

    if not NAME_RX.match(os.path.basename(paper.main)):
        paper.add(main_name, finding(
            "paper-arxiv-path", "File name arXiv refuses", "P0", 1,
            "%s has characters outside letters, digits, and _ + - . , ="
            % os.path.basename(paper.main)))

    folders = [""]
    for m in GRAPHICSPATH_RX.finditer(every):
        folders.extend(f for f in re.findall(r"\{([^}]*)\}", m.group(1)))

    used, kinds = set(), {}
    for name, text in sorted(lives.items()):
        for m in INPUT_RX.finditer(text):
            line = line_of(text, m.start())
            if _macro(paper, name, line, m.group(2)):
                continue
            problem = _bad_path(m.group(2))
            if problem:
                paper.add(name, finding(
                    "paper-arxiv-path", "Path arXiv cannot use", "P0", line,
                    "%s %s" % (m.group(2), problem), m.group(2)))
            elif m.group(1) == "include" and "/" in m.group(2).strip("/"):
                # faq/mistakes.html: \include writes an .aux beside the file,
                # and only the top directory is writable.
                paper.add(name, finding(
                    "paper-arxiv-include-subdir", "\\include from a "
                    "subdirectory", "P1", line, "arXiv's FAQ says "
                    "\\include{%s} fails there. Use \\input" % m.group(2),
                    m.group(2)))
            else:
                target = m.group(2).strip()
                if not os.path.splitext(target)[1]:
                    target += ".tex"
                if exact(root, target) == "case":
                    paper.add(name, finding(
                        "paper-arxiv-case", "File name differs in case",
                        "P0", line, "%s exists only with other capitals, "
                        "and arXiv's file names are case-sensitive" % target,
                        m.group(2)))
        for m in BIBFILE_RX.finditer(text):
            # With a .bbl named after the main file arXiv never opens the .bib,
            # so its path cannot fail the build. One accepted arXiv source
            # declares ../bib/mybib and ships countableScales.bbl.
            if exact(root, stem + ".bbl") == "ok":
                break
            for value in m.group(1).split(","):
                line = line_of(text, m.start())
                if _macro(paper, name, line, value):
                    continue
                problem = _bad_path(value)
                target = value.strip()
                if not os.path.splitext(target)[1]:
                    target += ".bib"
                if problem:
                    paper.add(name, finding(
                        "paper-arxiv-path", "Path arXiv cannot use", "P0",
                        line, "%s %s" % (value.strip(), problem), value))
                elif exact(root, target) == "case":
                    paper.add(name, finding(
                        "paper-arxiv-case", "File name differs in case",
                        "P0", line, "%s exists only with other capitals"
                        % target, value))
        for m in GRAPHICS_RX.finditer(text):
            value, line = m.group(1), line_of(text, m.start())
            if _macro(paper, name, line, value):
                continue
            problem = _bad_path(value)
            if problem:
                paper.add(name, finding(
                    "paper-arxiv-path", "Path arXiv cannot use", "P0", line,
                    "%s %s" % (value.strip(), problem), value))
                continue
            rel, status = _figure(root, folders, value)
            if status == "missing":
                paper.add(name, finding(
                    "paper-arxiv-figure-missing", "Figure file not found",
                    "P0", line, "%s is not in the paper's directory, and "
                    "arXiv refuses a submission with figures left out"
                    % value.strip(), value))
                continue
            used.add(rel)
            if status == "case":
                paper.add(name, finding(
                    "paper-arxiv-case", "File name differs in case", "P0",
                    line, "%s is on disk as %s, and arXiv's file names are "
                    "case-sensitive" % (value.strip(), rel), value))
            ext = os.path.splitext(rel)[1].lower()
            if ext not in PDF_MODE | DVI_MODE:
                paper.add(name, finding(
                    "paper-arxiv-figure-format", "Figure format arXiv cannot "
                    "use", "P0", line, "%s: arXiv takes PDF, PNG, JPEG, or "
                    "GIF under pdflatex, or EPS under latex" % rel, value))
            else:
                kinds.setdefault("dvi" if ext in DVI_MODE else "pdf",
                                 (name, line, rel))
            if "-eps-converted-to" in rel:
                paper.add(name, finding(
                    "paper-arxiv-figure-format", "Figure converted on the "
                    "fly", "P1", line, "%s was made by epstopdf during a "
                    "local build. Convert it yourself, check it, and include "
                    "it by its own name" % rel, value))
        for m in HREF_HASH_RX.finditer(text):
            paper.add(name, finding(
                "paper-arxiv-href", "\\# inside \\href", "P2",
                line_of(text, m.start()), "some classes print the backslash "
                "in arXiv's build. Write \\string# instead", m.group(0)[:60]))

    if len(kinds) > 1:
        name, line, rel = kinds["dvi"]
        other = kinds["pdf"][2]
        paper.add(name, finding(
            "paper-arxiv-figure-format", "PostScript and PDF-mode figures "
            "mixed", "P0", line, "%s needs latex and %s needs pdflatex. arXiv "
            "converts nothing on the fly, so convert one set" % (rel, other),
            rel))

    _packages(paper, lives)
    _prebuilt(paper, lives, stem)
    _bibliography(paper, stem)
    _abstract(paper, lives)
    _date_and_spacing(paper, lives)
    _comments(paper)
    _directory(paper, stem, used, folders)


def _packages(paper, lives):
    for name, text in sorted(lives.items()):
        for m in PACKAGE_RX.finditer(text):
            for package in (p.strip() for p in m.group(2).split(",")):
                if package in PACKAGE_NOTES:
                    priority, why = PACKAGE_NOTES[package]
                    paper.add(name, finding(
                        "paper-arxiv-package", "Package that fails on arXiv",
                        priority, line_of(text, m.start()),
                        "%s: %s" % (package, why), package))
            if "setspace" in m.group(2) and "doublespacing" in (m.group(1) or ""):
                paper.add(name, finding(
                    "paper-arxiv-spacing", "Double spacing", "P2",
                    line_of(text, m.start()), "arXiv asks for single spacing, "
                    "as a reader would see it in print", "doublespacing"))
        for m in re.finditer(r"\\pdfoutput\s*=", text):
            paper.add(name, finding(
                "paper-arxiv-pdfoutput", "\\pdfoutput set", "P2",
                line_of(text, m.start()), "arXiv says not to set the output "
                "format this way. It picks pdflatex from the source. Use the "
                "ifpdf package for a branch", "\\pdfoutput"))


def _prebuilt(paper, lives, stem):
    every = "\n".join(lives.values())
    for rx, suffix, tool in PREBUILT:
        m = rx.search(every)
        if m and exact(paper.root, stem + suffix) != "ok":
            name = next(n for n, t in sorted(lives.items()) if rx.search(t))
            paper.add(name, finding(
                "paper-arxiv-prebuilt", "Generated file arXiv will not build",
                "P0", line_of(lives[name], rx.search(lives[name]).start()),
                "arXiv does not run %s. Include %s%s from your own build, "
                "named after the main file" % (tool, stem, suffix),
                m.group(0)))


def _bibliography(paper, stem):
    """A .bbl is optional now, but arXiv reads only one named after the main."""
    try:
        names = os.listdir(paper.root)
    except OSError:
        return
    bbls = [n for n in names if n.endswith(".bbl")]
    if bbls and stem + ".bbl" not in bbls:
        paper.add(paper.main_name, finding(
            "paper-arxiv-bbl", ".bbl named after another file", "P1", 1,
            "%s is ignored: arXiv reads only %s.bbl, and otherwise builds "
            "the bibliography from the .bib files" % (", ".join(sorted(bbls)),
                                                     stem), bbls[0]))


def _abstract(paper, lives):
    for name, text in sorted(lives.items()):
        m = ABSTRACT_RX.search(text)
        if not m:
            continue
        flat = " ".join(latex_text.plain(m.group(1)).split())
        if len(flat) > ABSTRACT_LIMIT:
            paper.add(name, finding(
                "paper-arxiv-abstract-length", "Abstract too long for arXiv",
                "P1", line_of(text, m.start()), "%d characters. arXiv's "
                "abstract field refuses more than %d, so the metadata "
                "abstract has to be cut" % (len(flat), ABSTRACT_LIMIT)))
        return


def _date_and_spacing(paper, lives):
    every = "\n".join(lives.values())
    for name, text in sorted(lives.items()):
        for m in DATE_RX.finditer(text):
            if "\\today" in m.group(1):
                paper.add(name, finding(
                    "paper-arxiv-today", "\\today in the date", "P2",
                    line_of(text, m.start()), "arXiv rebuilds PDFs, and the "
                    "printed date changes with each build. Write the date",
                    "\\today"))
        for m in CLASS_RX.finditer(text):
            options = {o.strip() for o in (m.group(1) or "").split(",")}
            if options & {"referee", "doublespacing", "doublespace"}:
                paper.add(name, finding(
                    "paper-arxiv-spacing", "Referee mode", "P2",
                    line_of(text, m.start()), "arXiv asks for the compact "
                    "single-spaced version, not referee mode",
                    ",".join(sorted(options & {"referee", "doublespacing",
                                               "doublespace"}))))
        for m in re.finditer(r"\\doublespacing\b", text):
            paper.add(name, finding(
                "paper-arxiv-spacing", "Double spacing", "P2",
                line_of(text, m.start()), "arXiv asks for single spacing",
                "\\doublespacing"))
    if re.search(r"\\maketitle\b", every) and not DATE_RX.search(every):
        text = lives[paper.main_name]
        at = re.search(r"\\maketitle\b", text)
        paper.add(paper.main_name, finding(
            "paper-arxiv-today", "No \\date, so the title shows today", "P2",
            line_of(text, at.start()) if at else 1, "without \\date, "
            "\\maketitle prints the build date, which changes when arXiv "
            "rebuilds. Add \\date{} or a fixed date", "\\maketitle"))


def _comments(paper):
    """arXiv serves the source, so every comment is published."""
    for name, raw in sorted(paper.parts.items()):
        count = sum(1 for line in raw.splitlines()
                    if re.search(r"(?<!\\)%.*[A-Za-z]", line))
        if count:
            paper.add(name, finding(
                "paper-arxiv-comments", "Comments are published with the "
                "source", "P2", 1, "%d comment line(s). Anyone can download "
                "arXiv's source. Strip them, for example with "
                "arxiv_latex_cleaner, and check the result builds" % count))


def _directory(paper, stem, used, folders):
    """Build output and figures nothing includes. Neither belongs in the upload."""
    leftovers, unused = [], []
    for here, dirs, files in os.walk(paper.root):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for fname in sorted(files):
            rel = os.path.normpath(os.path.relpath(os.path.join(here, fname),
                                                   paper.root))
            if here == paper.root and fname.startswith(stem) and \
                    fname[len(stem):] in LEFTOVER_SUFFIXES:
                leftovers.append(rel)
            elif os.path.splitext(fname)[1].lower() in FIGURE_EXTENSIONS \
                    and rel not in used and not fname.startswith("."):
                unused.append(rel)
    if leftovers:
        paper.add(paper.main_name, finding(
            "paper-arxiv-leftover", "Build output in the directory", "P2", 1,
            "%s. arXiv deletes these before building. Leave them out of the "
            "upload" % ", ".join(leftovers[:6])))
    if unused and used:
        paper.add(paper.main_name, finding(
            "paper-arxiv-unused-figure", "Figure files nothing includes",
            "P2", 1, "%s%s. arXiv asks for no unused figure files in the "
            "upload" % (", ".join(unused[:5]),
                        " and %d more" % (len(unused) - 5)
                        if len(unused) > 5 else "")))
