#!/usr/bin/env python3
"""
The direction guard: a rewrite that increases a fingerprint-band finding's
count is moving the AI signature the wrong way.

The test bed here is small but covers the three failure modes the guard
catches (added occurrences, increased occurrences, unchanged fingerprint
counts) and the one failure mode it deliberately does not catch (an
unchanged vocabulary count, where the rewording may legitimately leave the
tier-1 word in place).

Each test pins the table directly rather than reading the lexicon, because
the contract is "an unknown id is neutral" and a test that depends on the
current lexicon file cannot pin that contract: a future lexicon change
will not move the test. The fixture below names the same ids the live
engine uses; the live engine's ids and the table here diverge on purpose.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from helpers import ROOT  # noqa: E402

SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)
RWLIB = os.path.join(SCRIPTS, "rwlib")
if RWLIB not in sys.path:
    sys.path.insert(0, RWLIB)

from rwlib import direction  # noqa: E402


# A pinned direction table. Two fingerprint ids and one tier-1 word are
# enough to exercise all three branches. A neutral id is included so the
# test that exercises the comparator sees it ignored.
FINGERPRINT_IDS = {"chatbot-artifact", "throat-clearing"}
TIER1_WORDS = {"delve", "tapestry"}

# Findings shaped the way `findings.make` builds them, used as input.
def finding(fid, match="", band="fingerprint", priority="P0"):
    return {"id": fid, "label": fid, "band": band, "priority": priority,
            "line": 1, "match": match, "excerpt": ""}


failures = []


def check(name, condition, detail=""):
    if condition:
        print("  pass   %s" % name)
    else:
        print("  FAIL   %s  %s" % (name, detail))
        failures.append(name)


def test_direction_of_marks_fingerprint_band_down():
    """A fingerprint-band finding is `down`. The whole point of the guard."""
    f = finding("chatbot-artifact", band="fingerprint")
    d = direction.direction_of(f, FINGERPRINT_IDS, TIER1_WORDS)
    check("fingerprint-band is down", d == direction.DIRECTION_DOWN, d)


def test_direction_of_marks_tier_vocabulary_down():
    """The tier-1/tier-2/tier-3 vocabulary findings are `down`. These are
    the inflated-vocabulary marks the rewrite engine is designed to deflate,
    and a guard that did not catch them would miss most of what it exists
    to catch. The ids are the real ones scan.py emits: `tier2-cluster` and
    `tier3-density`, never the bare `tier2`/`tier3` a hardcoded typo would
    check for and never match in production."""
    for fid in ("tier1", "tier2-cluster", "tier3-density"):
        f = finding(fid, match="delve")
        d = direction.direction_of(f, FINGERPRINT_IDS, TIER1_WORDS)
        check("%s is down" % fid, d == direction.DIRECTION_DOWN, d)


def test_direction_of_marks_tier1_match_down():
    """A finding whose `match` is itself a tier-1 word is `down`, even when
    the finding id is a generic vocabulary id the lexicon does not name.
    This is how a craft-band finding about an inflated word still flags the
    direction guard: the word matters, the band is just a description of
    why the scanner emitted the finding."""
    f = finding("vocabulary-overuse", match="delve", band="craft")
    d = direction.direction_of(f, FINGERPRINT_IDS, TIER1_WORDS)
    check("a tier-1 word in the match is down",
          d == direction.DIRECTION_DOWN, d)


def test_direction_of_marks_burstiness_and_repetition_ids_down():
    """`uniformity`, `low-diversity`, `uniform-paragraphs`, and
    `trigram-repetition` are the synthetic ids scan.py emits for flat
    sentence/paragraph length and repeated phrasing, the burstiness and
    repetition signals the guard's docstring names alongside vocabulary.
    None of these carry a `fingerprint` band, so they need the explicit
    check `BURSTINESS_REPETITION_IDS` provides rather than a lookup
    against `fingerprint_ids`."""
    for fid in ("uniformity", "low-diversity", "uniform-paragraphs",
                "trigram-repetition"):
        f = finding(fid, band="craft")
        d = direction.direction_of(f, FINGERPRINT_IDS, TIER1_WORDS)
        check("%s is down" % fid, d == direction.DIRECTION_DOWN, d)


def test_direction_of_marks_unknown_id_neutral():
    """An id the lexicon does not name is `neutral`. The guard fails
    closed by default: an unrecognized rule is left out of the direction
    check rather than assumed to be `down` and tripped on by surprise."""
    f = finding("some-future-rule-not-in-lexicon", band="fingerprint")
    d = direction.direction_of(f, FINGERPRINT_IDS, TIER1_WORDS)
    check("an unknown id is neutral",
          d == direction.DIRECTION_NEUTRAL, d)


def test_direction_of_marks_voice_findings_neutral():
    """Voice findings are writer-specific rules, not AI signatures. The
    guard running without a profile (the verify.py path) treats them as
    neutral rather than inferring direction from the band."""
    f = finding("em_dash", band="voice", priority="P0")
    d = direction.direction_of(f, FINGERPRINT_IDS, TIER1_WORDS)
    check("a voice finding is neutral",
          d == direction.DIRECTION_NEUTRAL, d)


def test_compare_catches_an_added_fingerprint_rule():
    """The most concrete failure mode. A document with no `chatbot-artifact`
    finding that ends up with one has gained an AI signature. The guard
    must flag it."""
    before = []
    after = [finding("chatbot-artifact", band="fingerprint")]
    moves = direction.compare(before, after,
                              fingerprint_ids=FINGERPRINT_IDS,
                              tier1_words=TIER1_WORDS)
    check("an added fingerprint rule is caught", len(moves) == 1,
          str(moves))
    if moves:
        check("the move names the rule",
              moves[0]["rule_id"] == "chatbot-artifact", moves[0])
        check("the move is P0",
              moves[0]["priority"] == "P0", moves[0])
        check("the move is fingerprint band",
              moves[0]["band"] == "fingerprint", moves[0])


def test_compare_catches_an_increased_fingerprint_count():
    """Two occurrences to four. The rule was there, and the rewrite added
    more of it. The single-occurrence test above is the rule's first hit;
    this one is the case where a rewriter started rewriting and did not
    know when to stop."""
    before = [finding("chatbot-artifact", band="fingerprint")] * 2
    after = [finding("chatbot-artifact", band="fingerprint")] * 4
    moves = direction.compare(before, after,
                              fingerprint_ids=FINGERPRINT_IDS,
                              tier1_words=TIER1_WORDS)
    check("an increased count is caught", len(moves) == 1, str(moves))
    if moves:
        check("the count delta is reported",
              moves[0]["after"] == 4 and moves[0]["before"] == 2,
              str(moves[0]))


def test_compare_catches_an_unchanged_fingerprint_count():
    """Three occurrences to three. The rewrite touched the document but
    left the rule count flat, which means the rewrites were not on the
    spans the rule fires on. A fingerprint rule that does not move is a
    fingerprint rule that did not get rewritten."""
    before = [finding("chatbot-artifact", band="fingerprint")] * 3
    after = [finding("chatbot-artifact", band="fingerprint")] * 3
    moves = direction.compare(before, after,
                              fingerprint_ids=FINGERPRINT_IDS,
                              tier1_words=TIER1_WORDS)
    check("an unchanged fingerprint count is caught",
          len(moves) == 1, str(moves))
    if moves:
        check("the unchanged move names the count",
              moves[0]["before"] == 3 and moves[0]["after"] == 3,
              str(moves[0]))


def test_compare_does_not_flag_an_unchanged_vocabulary_count():
    """Three `tier1` findings to three. A pure vocabulary rule may
    legitimately stay flat: a rewrite that replaced `delve` with `look`
    on every occurrence would still leave the rule count at zero, but a
    rewrite that replaced `delve` with `explore` on two of three would
    keep it at one, and the comparator cannot tell which happened.
    Vocabulary stays silent. Fingerprint does not, because a fingerprint
    rule's phrasing is the rule."""
    before = [finding("tier1", match="delve")] * 3
    after = [finding("tier1", match="delve")] * 3
    moves = direction.compare(before, after,
                              fingerprint_ids=FINGERPRINT_IDS,
                              tier1_words=TIER1_WORDS)
    check("an unchanged vocabulary count is not flagged",
          moves == [], str(moves))


def test_compare_catches_an_added_uniformity_finding():
    """`uniformity` is a document-level synthetic id (present or absent
    per scan, not counted per occurrence the way a regex pattern is), so
    the guard's case 1 (0 to positive) is the shape this one actually
    takes in production: a rewrite flattened sentence-length variation
    into the mechanical range where it was not flat before."""
    before = []
    after = [finding("uniformity", band="craft")]
    moves = direction.compare(before, after,
                              fingerprint_ids=FINGERPRINT_IDS,
                              tier1_words=TIER1_WORDS)
    check("an added uniformity finding is caught", len(moves) == 1,
          str(moves))
    if moves:
        check("the move names uniformity",
              moves[0]["rule_id"] == "uniformity", moves[0])


def test_compare_does_not_flag_an_unchanged_trigram_repetition_count():
    """Same reasoning as the unchanged tier-1 vocabulary case: repetition,
    like vocabulary, is not fingerprint-band, so a flat count does not
    prove the rewrite left the same phrases untouched. Only an increase
    or a fresh occurrence is caught."""
    before = [finding("trigram-repetition", band="craft")] * 2
    after = [finding("trigram-repetition", band="craft")] * 2
    moves = direction.compare(before, after,
                              fingerprint_ids=FINGERPRINT_IDS,
                              tier1_words=TIER1_WORDS)
    check("an unchanged trigram-repetition count is not flagged",
          moves == [], str(moves))


def test_compare_ignores_a_rule_that_disappeared():
    """The whole point of a rewrite. Three to zero is not a failure; it is
    the success case. The comparator only fires on regressions."""
    before = [finding("chatbot-artifact", band="fingerprint")] * 3
    after = []
    moves = direction.compare(before, after,
                              fingerprint_ids=FINGERPRINT_IDS,
                              tier1_words=TIER1_WORDS)
    check("a rule that disappeared is not flagged",
          moves == [], str(moves))


def test_compare_ignores_neutral_findings():
    """A rewrite can legitimately rebalance craft findings. The guard
    does not look at them."""
    before = [finding("oxford_comma", band="craft")] * 5
    after = [finding("oxford_comma", band="craft")] * 7
    moves = direction.compare(before, after,
                              fingerprint_ids=FINGERPRINT_IDS,
                              tier1_words=TIER1_WORDS)
    check("a craft finding going up is not flagged",
          moves == [], str(moves))


def test_compare_handles_a_mixed_pass():
    """One rule gained, one rule unchanged, one rule removed, one
    vocabulary rule gained. Three findings should come out: the gained
    fingerprint, the unchanged fingerprint, and the gained vocabulary.
    The removed rule and the rebalanced neutral are not in the result."""
    before = [
        finding("chatbot-artifact", band="fingerprint"),
        finding("throat-clearing", band="fingerprint"),
        finding("oxford_comma", band="craft"),
    ]
    after = [
        finding("chatbot-artifact", band="fingerprint"),
        finding("chatbot-artifact", band="fingerprint"),  # gained one
        finding("throat-clearing", band="fingerprint"),  # unchanged
        finding("tier1", match="delve"),                  # added
        finding("oxford_comma", band="craft"),
        finding("oxford_comma", band="craft"),
    ]
    moves = direction.compare(before, after,
                              fingerprint_ids=FINGERPRINT_IDS,
                              tier1_words=TIER1_WORDS)
    rule_ids = sorted(m["rule_id"] for m in moves)
    check("the mixed pass surfaces three moves",
          rule_ids == ["chatbot-artifact", "throat-clearing", "tier1"],
          str(rule_ids))


def test_direction_loads_from_the_lexicon_when_not_pinned():
    """The default path reads the live lexicon. The point of this test is
    that the function does not crash on the live read and that the
    fingerprint ids it picks up are the same ones the lexicon lists."""
    loaded = direction._load_lexicon()
    # The lexicon is not loaded as part of test setup; load it the same way
    # direction.py does and compare ids. If the schema ever moves, this
    # is the test that catches the change.
    from rwlib import lexicon as lexicon_mod
    lex = lexicon_mod.load()
    expected = {p["id"] for p in lex.get("patterns", [])
                if p.get("band") == "fingerprint"}
    check("the live read picks up the same fingerprint ids",
          loaded["fingerprint_ids"] == expected,
          str(loaded["fingerprint_ids"]) + " vs " + str(expected))


def main():
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            print(name)
            fn()
    print("\n%d check(s) failed" % len(failures) if failures
          else "\nall checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())