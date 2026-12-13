#!/usr/bin/env python3
"""quote_check.py: a quote is in the source or it is not."""

import json
import os
import subprocess
import sys

from helpers import SCRIPTS, tree

sys.path.insert(0, SCRIPTS)
import quote_check  # noqa: E402

SOURCE = ("Results\n\nIn adults over 65, weekly coaching reduced hospital "
          "readmis-\nsion by a fifth. The effect was not seen in younger "
          "patients, and it faded after one year of follow-up.\n")


def verdicts(*quotes):
    return [r["verdict"] for r in quote_check.check(SOURCE, list(quotes))]


def test_a_quote_in_the_source_is_found_through_extraction_noise():
    cases = [
        "weekly coaching reduced hospital readmission by a fifth",
        "\u201cThe effect was not seen in younger patients\u201d",
        "In adults over 65, weekly coaching ... by a fifth",
        "The effect was not seen [...] after one year of follow-up",
        "THE EFFECT WAS NOT SEEN IN YOUNGER PATIENTS",
    ]
    assert verdicts(*cases) == ["found"] * len(cases)


def test_a_changed_word_or_order_is_not_found():
    rows = quote_check.check(SOURCE, [
        "weekly coaching reduced hospital readmission by a third",
        "after one year of follow-up ... In adults over 65",
        "The effect was seen in younger patients",
    ])
    assert [r["verdict"] for r in rows] == ["not-found"] * 3, rows
    # The nearest passage is offered, so a misquote is easy to repair.
    assert "by a fifth" in rows[0]["closest"] and rows[0]["share"] > 0.5


def test_a_cut_word_is_not_found_and_a_split_compound_is():
    source = ("The rate increased in adults over the study period. This is a "
              "well-\nknown effect of training.")
    rows = quote_check.check(source, ["the rate increase",
                                      "rate increased in adult",
                                      "a well-known effect of training",
                                      "study period"])
    assert [r["verdict"] for r in rows] == [
        "not-found", "not-found", "found", "found"], rows


def test_ellipsis_parts_too_short_to_mean_anything():
    assert verdicts("In adults ... a fifth") == ["too-short"]


def test_cli_checks_a_quotes_file_and_refuses_a_pdf():
    files = {"source.txt": SOURCE, "q.txt": "# claims in section 2\n"
             "> weekly coaching reduced hospital readmission by a fifth\n"
             "it doubled readmission\n", "paper.pdf": "%PDF"}
    with tree(files) as root:
        script = os.path.join(SCRIPTS, "quote_check.py")
        proc = subprocess.run([sys.executable, script, "source.txt",
                               "--quotes", "q.txt", "--json", "--check"],
                              cwd=root, capture_output=True, text=True)
        refused = subprocess.run([sys.executable, script, "paper.pdf",
                                  "--quote", "x"], cwd=root,
                                 capture_output=True, text=True)
    assert proc.returncode == 1, proc.stderr
    payload = json.loads(proc.stdout)
    assert [r["verdict"] for r in payload["quotes"]] == ["found", "not-found"]
    assert len(payload["sha256"]) == 64
    assert refused.returncode == 2 and "extract_text.py" in refused.stderr
