#!/usr/bin/env python3
"""new_paper.py: a skeleton built from the form file, and nothing else in it.

A fresh skeleton must report only its own gap markers, under --arxiv too, so
the first findings an author sees are the gaps and not the scaffold's mistakes.
"""

import os
import subprocess
import sys

from helpers import SCRIPTS, check, tree

sys.path.insert(0, SCRIPTS)
import new_paper  # noqa: E402

NEW = os.path.join(SCRIPTS, "new_paper.py")


def scaffold(root, *args):
    return subprocess.run([sys.executable, NEW, os.path.join(root, "p")]
                          + list(args), capture_output=True, text=True)


def built(root, name):
    with open(os.path.join(root, "p", name), encoding="utf-8") as fh:
        return fh.read()


def test_each_form_gives_its_own_sections_and_only_gap_findings():
    for form in new_paper.FORMS:
        for fmt in ("tex", "md"):
            with tree({}) as root:
                proc = scaffold(root, "--form", form, "--format", fmt)
                assert proc.returncode == 0, proc.stderr
                text = built(root, "main." + fmt)
                files = {"main." + fmt: text, "references.bib": ""}
            sections = [name for name, what in new_paper.slots(os.path.join(
                new_paper.forms_dir(), form + ".md"))
                if name.lower() not in new_paper.TITLE_SLOTS
                and name.lower() not in ("abstract", "references")]
            for name in sections:
                assert name in text, (form, fmt, name)
            flags = ("--arxiv",) if fmt == "tex" else ()
            found = check(files, "main." + fmt, *flags)
            assert {f[0] for f in found} == {"paper-missing-marker"}, (
                form, fmt, found)
            assert len(found) == text.count("[MISSING:"), (form, fmt)


def test_a_title_is_escaped_and_fills_its_gap():
    with tree({}) as root:
        scaffold(root, "--title", "Seeds & crabs: 50% fewer")
        text = built(root, "main.tex")
    assert r"\title{Seeds \& crabs: 50\% fewer}" in text


def test_an_existing_paper_is_never_overwritten():
    with tree({"p/main.tex": "mine\n"}) as root:
        proc = scaffold(root)
        assert proc.returncode == 2
        assert "never overwrites" in proc.stderr
        assert built(root, "main.tex") == "mine\n"
