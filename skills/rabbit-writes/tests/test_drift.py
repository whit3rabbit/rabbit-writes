#!/usr/bin/env python3
"""
The meaning drift guard: a rewrite that keeps every fact and changes the claim.

Stdlib only, 3.9+.
"""

import helpers
from rwlib import drift

# Each pair keeps every number, name and quotation, so verify.py passes it.
CHANGED = [
    ("The method may not reduce error in adults.",
     "The method reduces error in adults.", {"negation", "hedge"}),
    ("The drug did not reduce blood pressure.",
     "The drug reduced blood pressure.", {"negation"}),
    ("Screen time is associated with poor sleep.",
     "Screen time causes poor sleep.", {"association", "causal"}),
    ("Some patients improved.", "All patients improved.",
     {"limiter", "universal"}),
    ("The gain holds only for small inputs.",
     "The gain holds for small inputs.", {"limiter"}),
    ("The model can fail on long inputs.",
     "The model fails on long inputs.", {"hedge"}),
]

KEPT = [
    ("The method may not reduce error.", "The method might not reduce error."),
    ("We cannot rule it out.", "We can't rule it out."),
    ("The cache isn't warm.", "The cache is not warm."),
    ("We were unable to load it.", "We cannot load it."),
    ("It failed due to the fact that memory ran out.",
     "It failed because memory ran out."),
    ("A data-driven design.", "A design built from data."),
    ("Measured in May 2020.", "Measured during 2020."),
    ("Run `do-not-ship --all` first.", "First run `do-not-ship --all`."),
]


def test_a_changed_claim_is_reported():
    for before, after, expected in CHANGED:
        found = {c["class"] for c in drift.compare(before, after)}
        assert found == expected, (before, after, found)


def test_a_plain_rewording_is_not_reported():
    for before, after in KEPT:
        assert drift.compare(before, after) == [], (before, after)


def test_words_inside_the_flagged_phrase_may_go():
    before = "It's not just a cache, it's a ledger."
    after = "It is a ledger as well as a cache."
    assert drift.compare(before, after)
    assert drift.compare(before, after,
                         exempt=["It's not just a cache, it's"]) == []


def test_a_stacked_hedge_may_lose_one_and_not_both():
    before = "This could potentially reduce error."
    phrase = ["could potentially"]
    assert drift.compare(before, "This could reduce error.", phrase) == []
    assert drift.compare(before, "This reduces error.", phrase)


def test_an_exempt_phrase_never_licenses_an_added_word():
    assert drift.compare("It is worth noting the run passed.",
                         "The run never passed.",
                         exempt=["It is worth noting"])


def test_changed_pairs_catches_two_swaps_that_cancel():
    before = ["The drug did not work.", "Sleep improved.", "Diet improved."]
    after = ["The drug did work.", "Sleep improved.", "Diet never improved."]
    assert drift.compare(" ".join(before), " ".join(after)) == []
    assert [p["index"] for p in drift.changed_pairs(before, after)] == [0, 2]


def test_a_split_sentence_is_compared_as_a_run():
    before = ["The test passed but it may not pass again."]
    after = ["The test passed.", "It may not pass again."]
    assert drift.changed_pairs(before, after) == []


def test_units_keep_line_numbers_and_ignore_reflow():
    text = "One sentence\nover two lines.\n\nAnother here."
    assert drift.units(text) == [("One sentence over two lines.", 1),
                                 ("Another here.", 4)]


def test_verify_reports_and_does_not_fail():
    result = helpers.verify_module().validate(*CHANGED[1][:2])
    assert result["ok"]
    assert result["meaning_changes"]


def test_the_rewrite_gate_refuses_a_changed_claim():
    from rwlib import rewrite
    scan = helpers.scan_module()
    unit = {"kind": "span",
            "text": "We delve into why the drug did not work.",
            "findings": [{"id": "tier1", "match": "delve into"}]}

    def gate(candidate):
        return rewrite.gate(unit, candidate, lambda t: scan.scan(t)[0],
                            helpers.verify_module().validate)

    assert gate("We study why the drug did not work.") == []
    reasons = gate("We study why the drug did work.")
    assert reasons and "negation lost" in reasons[0], reasons
