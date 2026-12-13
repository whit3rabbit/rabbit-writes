#!/usr/bin/env python3
"""
Start a paper: a LaTeX or Markdown skeleton with every slot marked as a gap.

    python3 new_paper.py drafts/seagrass
    python3 new_paper.py drafts/review --form literature-review --format md

The sections come from the form file in rabbit-writes, `references/forms/`,
which is the one home of what slots a paper has. Nothing here restates them.
Every slot body is a `[MISSING: ...]` marker, which paper_check.py reports as
P0, so a skeleton cannot pass for a draft.

The LaTeX skeleton follows arXiv's TeX rules (`references/venues/arxiv.md`):
relative paths, a fixed empty date, figures under `figures/`, no comments.

Never overwrites. Exits 2 if the main file or the .bib already exists.

Stdlib only, 3.9+.
"""

import argparse
import os
import re
import sys

from _bootstrap import HERE, RWLIB_PARENT, cli_error  # noqa: F401

FORMS = ("research-paper", "literature-review", "thesis-chapter")
SLOT_RX = re.compile(r"(?m)^- \*\*(.+?)\.\*\*\s*(.*)$")
TITLE_SLOTS = {"title", "chapter title and number"}
VENUE_RX = re.compile(r"(?i)governed by the venue")


def forms_dir():
    """The bundle carries the forms beside its own references, the repo does not."""
    for candidate in (
            os.path.join(os.path.dirname(HERE), "references", "forms"),
            os.path.join(os.path.dirname(RWLIB_PARENT or ""), "references",
                         "forms")):
        if os.path.isfile(os.path.join(candidate, "research-paper.md")):
            return candidate
    return None


def slots(form_path):
    """[(name, what the slot holds)] from the form's `## Slots` list."""
    with open(form_path, encoding="utf-8") as fh:
        text = fh.read()
    m = re.search(r"(?ms)^## Slots\n(.*?)(?=^## )", text)
    if not m:
        raise ValueError("%s has no ## Slots section" % form_path)
    out = []
    for name, rest in SLOT_RX.findall(m.group(1)):
        first = re.split(r"(?<=[.!?])\s", rest.strip(), maxsplit=1)[0]
        out.append((name.strip(), first.strip()))
    if not out:
        raise ValueError("%s lists no slots" % form_path)
    return out


def gap(text):
    # A bracket in the slot text would end the marker early.
    return "[MISSING: %s]" % text.replace("[", "(").replace("]", ")").rstrip(".")


def tex_escape(text):
    return re.sub(r"([%&#_$])", r"\\\1", text)


def abstract_gap(where):
    """The abstract's own slots, from forms/abstract.md, as one marker."""
    try:
        names = [n.lower() for n, _ in slots(os.path.join(where, "abstract.md"))]
    except (OSError, ValueError):
        return gap("abstract, written last")
    return gap("abstract, written last: %s" % ", ".join(names))


def render_tex(form, found, title, abstract):
    chapter = form == "thesis-chapter"
    lines = [r"\documentclass{%s}" % ("report" if chapter else "article"),
             r"\usepackage{graphicx}",
             r"\graphicspath{{figures/}}",
             r"\usepackage{amsmath}",
             r"\usepackage{hyperref}"]
    body = []
    head_title = tex_escape(title) if title else gap("title")
    if not chapter:
        lines += [r"\title{%s}" % head_title,
                  r"\author{%s}" % gap("authors, each as Firstname Lastname"),
                  r"\date{}"]
    lines += ["", r"\begin{document}"]
    if not chapter:
        lines.append(r"\maketitle")
    for name, what in found:
        key = name.lower()
        if key in TITLE_SLOTS:
            if chapter:
                body += [r"\chapter{%s}" % head_title, ""]
        elif key == "abstract":
            body += [r"\begin{abstract}", abstract,
                     r"\end{abstract}", ""]
        elif key == "references":
            body += [r"\bibliographystyle{plain}", r"\bibliography{references}",
                     ""]
        elif VENUE_RX.search(what):
            body += [r"\section*{%s}" % tex_escape(name),
                     gap("only if the venue asks for it"), ""]
        else:
            body += [r"\section{%s}" % tex_escape(name), gap(what), ""]
    return "\n".join(lines + [""] + body + [r"\end{document}", ""])


def render_md(form, found, title, abstract):
    lines = ["---", "title: \"%s\"" % (title.replace('"', "'") if title
                                       else gap("title")),
             "bibliography: references.bib", "---", ""]
    for name, what in found:
        key = name.lower()
        if key in TITLE_SLOTS or key == "references":
            continue
        if key == "abstract":
            lines += ["## Abstract", "", abstract, ""]
            continue
        if VENUE_RX.search(what):
            lines += ["## %s" % name, "", gap("only if the venue asks for it"),
                      ""]
        else:
            lines += ["## %s" % name, "", gap(what), ""]
    lines += ["## References", ""]
    return "\n".join(lines)


def main():
    examples = [
        "python3 new_paper.py drafts/seagrass",
        "python3 new_paper.py drafts/review --form literature-review --format md",
        "python3 new_paper.py thesis/ch3 --form thesis-chapter --title \"Seed burial\"",
    ]
    ap = cli_error.LLMArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        examples=examples)
    ap.add_argument("directory", help="where to write the paper; created if absent")
    ap.add_argument("--form", choices=FORMS, default="research-paper",
                    help="which form's slots to use (default research-paper)")
    ap.add_argument("--format", choices=("tex", "md"), default="tex",
                    help="LaTeX or Markdown (default tex)")
    ap.add_argument("--title", default="", help="the working title, if known")
    args = ap.parse_args()

    where = forms_dir()
    if not where:
        print(cli_error.format_file_error(
            "new_paper.py", os.path.join(HERE, "..", "references", "forms"),
            "--form", expected_type="directory of form files",
            details="no references/forms beside this skill or in rabbit-writes",
            examples=examples), file=sys.stderr)
        return 2
    try:
        found = slots(os.path.join(where, args.form + ".md"))
    except (OSError, ValueError) as exc:
        print(cli_error.format_file_error(
            "new_paper.py", os.path.join(where, args.form + ".md"), "--form",
            expected_type="form file with a ## Slots list", details=str(exc),
            examples=examples), file=sys.stderr)
        return 2

    main_path = os.path.join(args.directory, "main." + args.format)
    bib_path = os.path.join(args.directory, "references.bib")
    for path in (main_path, bib_path):
        if os.path.exists(path):
            print(cli_error.format_file_error(
                "new_paper.py", path, "directory",
                expected_type="a directory without a paper in it",
                details="%s exists, and this never overwrites. Edit it, or "
                        "audit it with paper_check.py" % path,
                examples=examples), file=sys.stderr)
            return 2
    os.makedirs(os.path.join(args.directory, "figures"), exist_ok=True)
    render = render_tex if args.format == "tex" else render_md
    # "x" refuses an existing file at the moment of opening, so a file that
    # appears after the check above is still never overwritten.
    try:
        with open(bib_path, "x", encoding="utf-8") as fh:
            fh.write("")
        with open(main_path, "x", encoding="utf-8") as fh:
            fh.write(render(args.form, found, args.title.strip(),
                            abstract_gap(where)))
    except FileExistsError as exc:
        print(cli_error.format_file_error(
            "new_paper.py", exc.filename, "directory",
            expected_type="a directory without a paper in it",
            details="%s appeared while writing, and this never overwrites"
                    % exc.filename, examples=examples), file=sys.stderr)
        return 2
    print("wrote %s, %s, and figures/ from the %s form (%d slots)"
          % (main_path, bib_path, args.form, len(found)))
    print("Every [MISSING: ...] is a P0 in paper_check.py until it is filled.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
