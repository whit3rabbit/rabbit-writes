#!/usr/bin/env python3
"""Defects planted in a real published paper, and decoys that must not fire.

The host is a CC BY 4.0 PLOS paper from docs/academic-corpus, clean under every
check planted here. Each defect goes in alone, so one finding cannot stand in
for another, and then the decoys go in together. Only the checker is measured.
The review pass in references/review.md needs a model, and nothing here runs one.

The corpus is not shipped with the skill, so without it this prints a note and
passes, the way test_corpus.py in rabbit-readme-improver does.
"""

import os

from helpers import ROOT, check

HOST = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "docs",
                    "academic-corpus", "texts", "journal-pone-0351822.txt")
WATCHED = ("paper-p-value", "paper-ci-", "paper-duplicate", "paper-todo",
           "paper-process", "paper-float", "paper-abstract-no-result",
           "paper-abstract-hedge", "paper-acronym", "paper-table")

HEDGED = ("Buried seed pods may reduce crab predation on eelgrass seeds in "
          "shallow sheltered plots.")
FLAT = ("Buried seed pods reduce crab predation on eelgrass seeds in shallow "
        "sheltered plots.")
TABLE = ("Table 3: Seedling counts by plot.\n\n| Plot | Seedlings |\n|---|---|\n"
         "| A | 41.5 |\n| B | 37.2 |\n")

# (id expected, text after the abstract, paragraph early in the body,
#  paragraph at the end)
SEEDS = [
    ("paper-p-value", "", "", "Survival differed by depth (p = 0.000)."),
    ("paper-ci-estimate", "", "",
     "Predation was higher on bare plots (OR 2.4, 95% CI 1.1-1.9)."),
    ("paper-ci-null", "", "",
     "Survival was higher in pods (OR 1.6, 95% CI 0.8-2.9, p = 0.01)."),
    ("paper-duplicate-paragraph", "", "", None),
    ("paper-todo-marker", "", "", "TODO add the second season's counts."),
    ("paper-process-residue", "", "",
     "Verified: every count above against the field sheets."),
    ("paper-float-position", "", "", "The table below lists every plot."),
    ("paper-acronym-order", "", "The WRQ was filled in weekly.",
     "Divers kept a weekly recall questionnaire (WRQ) at each site."),
    ("paper-abstract-hedge", HEDGED, "", FLAT),
    ("paper-table-number", "", "",
     TABLE + "\nIn Table 3, plot A held 45.0 seedlings."),
]

DECOYS = ("Survival differed by depth (p < 0.001). Predation was higher on "
          "bare plots (OR 1.8, 95% CI 1.2-2.6). TK1 expression was not "
          "measured.\n\nNot applicable.\n\nNot applicable.\n\n" + TABLE +
          "\nIn Table 3, plot A held 41.5 seedlings, rounded to 42.")


def plant(text, after_abstract, early, end):
    head, rest = text.split("## Introduction\n\n", 1)
    if after_abstract:
        head = head.rstrip("\n") + " " + after_abstract + "\n\n"
    if early:
        rest = early + "\n\n" + rest
    if end is None:
        # The second Introduction paragraph, repeated word for word.
        end = rest.split("\n\n")[2 if early else 1]
    return head + "## Introduction\n\n" + rest.rstrip("\n") + "\n\n" + end + "\n"


def watched(text):
    return [f for f in check({"paper.md": text}, "paper.md")
            if f[0].startswith(WATCHED)]


def test_seeded_defects_in_a_real_paper_are_caught():
    if not os.path.isfile(HOST):
        print("    note: docs/academic-corpus is not present, so the seeded "
              "benchmark did not run")
        return
    with open(HOST, encoding="utf-8") as fh:
        clean = fh.read()
    assert watched(clean) == [], watched(clean)
    missed = []
    for want, after_abstract, early, end in SEEDS:
        found = [f[0] for f in watched(plant(clean, after_abstract, early, end))]
        if found != [want]:
            missed.append((want, found))
    print("    seeded: %d of %d caught alone, with nothing else reported"
          % (len(SEEDS) - len(missed), len(SEEDS)))
    assert not missed, missed
    assert watched(plant(clean, "", "", DECOYS)) == []
