#!/usr/bin/env python3
"""
Direction guard: did a rewrite make the document more machine-written?

A scanner finding is direction-tagged. Fingerprint-band findings, lexicon
tier-1/2/3 vocabulary, and the burstiness/repetition synthetic findings
(`uniformity`, `low-diversity`, `uniform-paragraphs`, `trigram-repetition`)
are "down": the goal is to remove them, so a rewrite that increases their
count, or fails to reduce it when one of them was present, has moved the
wrong way. Craft-band findings are "neutral": a rewrite may legitimately
rebalance them. Voice findings are "down" relative to the writer's own
rules but the comparator runs without a profile, so voice findings are
neutral here.

The comparator is what motivated this guard. Van Vlasselaer et al. 2026
("Who wrote this?", Int J Educ Integ 22:16) tested GPTZero, Pangram,
Copyleaks, and Turnitin over 160 papers and showed three of the four
detectors routinely **underestimate** AI content on hybrid and humanised
inputs: GPTZero classified all 40 hybrid papers as False Negatives,
Copyleaks missed 70%, and the humanising prompt (add modest hedges, vary
sentence structure) dropped Turnitin's hybrid accuracy from 60% to 50%.
Pangram was the outlier, essentially unbiased on both categories. A
detector's underestimation is the same shape as a rewrite that fails
to move the signature down: both look like "the AI markers went away"
when the writing did not change.

The guard does not replace a real detector. It replaces the silent
acceptance that "no tell was added" is the same as "the tell was
removed". A document that started with one "delve into" and now has
two still passes a tell-count check; it does not pass this one.

The paper's discussion of how the tools it tested actually work
(perplexity, burstiness, repetition, generic writing) names four signals.
This guard covers three of them: generic writing through the fingerprint
and tier-vocabulary ids, burstiness through `uniformity`/`low-diversity`/
`uniform-paragraphs` (a rewrite that flattens sentence or paragraph
variation is moving toward the mechanical range those ids measure), and
repetition through `trigram-repetition`. Perplexity is deliberately not
attempted: it is a token-probability measure that requires a language
model to compute, and this engine is lexicon- and statistics-only by
design (see `Stdlib only` below). Nothing here approximates it.

The fingerprint-band ids are read from `lexicon.json` so the guard
moves with the lexicon: a new pattern id is automatically picked up
the next time `compare()` is called. Same for the tier-1 vocabulary
list. A pattern id that is not in `lexicon.json` is treated as neutral
rather than assumed to be "down": unknown ids should fail closed by
default, and the guard has to be conservative here, so an unrecognized
id is left out of the direction check entirely.

Stdlib only, 3.9+.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


# Direction tags. The label is part of the violation string, so the words
# here are what a writer reads when they fail this guard. They have to
# describe the failure, not name the implementation.
DIRECTION_DOWN = "down"
DIRECTION_NEUTRAL = "neutral"

# The synthetic burstiness/repetition ids scan.py emits (see rwlib/lexicon.py
# SYNTHETIC_FINDING_IDS). None of these carry a `band` of `fingerprint`, so
# they need the same explicit-id treatment as the tier-vocabulary ids below
# rather than a lookup against `fingerprint_ids`. `uniformity` is the sd/mean
# of sentence length (flat sentence length is the mechanical range the paper
# calls low burstiness); `low-diversity` is MATTR/type-token ratio;
# `uniform-paragraphs` is the same flatness measured at paragraph length;
# `trigram-repetition` is repeated 3-word phrases. All four move `down` for
# the same reason tier vocabulary does: a rewrite exists to move them toward
# the human range, not to leave them flat or push them further into it.
BURSTINESS_REPETITION_IDS = frozenset(
    {"uniformity", "low-diversity", "uniform-paragraphs", "trigram-repetition"})


def _load_lexicon():
    # Lazy import: the lexicon module pulls in everything else and this
    # module is imported by tests that do not need it. The fallback shape
    # is empty lists rather than None, so a misconfigured run returns
    # `no direction checks` rather than `a crash`.
    #
    # The try covers parsing the loaded lexicon too, not only reading it: a
    # structurally malformed but validly-parsed lexicon.json (a pattern entry
    # that is not a dict, say) raised AttributeError/KeyError out of the shape
    # walk below when only the load() call itself was guarded, which broke the
    # "fail closed" promise this function's docstring makes.
    from rwlib import lexicon as lexicon_mod  # noqa: E402
    try:
        lex = lexicon_mod.load()
        fingerprint_ids = {p["id"] for p in lex.get("patterns", [])
                           if p.get("band") == "fingerprint" and "id" in p}
        tier1 = lex.get("tier1", [])
        return {"fingerprint_ids": fingerprint_ids,
                "tier1_words": set(tier1)}
    except (OSError, ValueError, AttributeError, KeyError, TypeError):
        return {"fingerprint_ids": set(), "tier1_words": set()}


def direction_of(finding, fingerprint_ids, tier1_words):
    """The finding's direction, given the current lexicon.

    A fingerprint-band pattern id is `down`. A match that is itself a
    tier-1 vocabulary word is `down`. A burstiness or repetition synthetic
    id (`BURSTINESS_REPETITION_IDS`) is `down`. Voice, craft, structure,
    safety, anything else is `neutral`: a rewrite may legitimately move
    them without the guard reading the move as a regression.

    The check on `match` exists because tier-1 words do not produce
    findings of their own: they show up as findings under the `tier1`
    id when the lexicon match is for a single word. The match string
    is the actual word, lowercased, and any lowercase token equal to a
    tier-1 entry is `down`.
    """
    fid = finding.get("id", "")
    if fid in fingerprint_ids:
        return DIRECTION_DOWN
    # The tier-1 vocabulary. The scanner emits a single finding per
    # pattern run rather than one per word, but the match string carries
    # the offending word for the `tier1` id. `tier2-cluster` and
    # `tier3-density` (scan.py's actual ids for tier-2/tier-3 vocabulary,
    # band `craft`, never `tier2`/`tier3`) are also down: those describe
    # inflated vocabulary and the goal of a rewrite is to deflate them.
    if fid in ("tier1", "tier2-cluster", "tier3-density"):
        return DIRECTION_DOWN
    if fid in BURSTINESS_REPETITION_IDS:
        return DIRECTION_DOWN
    match = (finding.get("match") or "").strip().lower()
    if match and match in tier1_words:
        return DIRECTION_DOWN
    return DIRECTION_NEUTRAL


def _count_by_id(findings, fingerprint_ids, tier1_words):
    """{direction: {id: count}} across a single scan's findings.

    Voice and craft findings collapse to the neutral bucket and are not
    tracked here, because the guard does not care whether a rewrite
    moved them. Returns a dict that can be merged with another scan's
    dict by subtraction.
    """
    out = {DIRECTION_DOWN: {}, DIRECTION_NEUTRAL: {}}
    for f in findings:
        d = direction_of(f, fingerprint_ids, tier1_words)
        out[d][f.get("id", "")] = out[d].get(f.get("id", ""), 0) + 1
    return out


def compare(original_findings, rewritten_findings,
            fingerprint_ids=None, tier1_words=None):
    """The findings a rewrite moved the wrong way, as a list.

    Each entry is a dict shaped like a normal finding (so a report
    writer that already iterates findings can append these without a
    branch), with `id` always set to `direction-failed` and `match`
    naming the rule whose count went up. The `excerpt` carries the
    before and after counts.

    Three failure modes, in priority order:

      1. A direction=down rule went from 0 to any positive count. The
         rule was absent and now it is present. The most concrete
         failure mode: a writer starts with no "delve" and ends with
         one. A single occurrence is enough; we do not need two to
         know it moved wrong.

      2. A direction=down rule went from N to M with M > N. The rule
         was there and the rewrite added more of it.

      3. A direction=down rule went from N to M with M == N, **only
         when the rule is fingerprint-band and the original was
         non-zero**. A pure vocabulary rule at 3 -> 3 may be a
         rewording the scanner no longer matches, and the comparator
         cannot tell, so it does not flag it.

    A rule that disappeared (N -> 0) is not a failure: it is the
    reason a rewrite is being written. A neutral rule is not a
    failure: a craft fix can legitimately rebalance prose.

    The lexicon is read through `lexicon.load()`, which caches by path, so
    repeated calls in a test suite do not re-read the file. Passing
    `fingerprint_ids` and `tier1_words` overrides the lookup, which is how
    tests pin the direction table without writing to the lexicon file.
    """
    if fingerprint_ids is None or tier1_words is None:
        loaded = _load_lexicon()
        if fingerprint_ids is None:
            fingerprint_ids = loaded["fingerprint_ids"]
        if tier1_words is None:
            tier1_words = loaded["tier1_words"]

    before = _count_by_id(original_findings, fingerprint_ids, tier1_words)
    after = _count_by_id(rewritten_findings, fingerprint_ids, tier1_words)

    findings = []
    # The set of rule ids to check is the union: a rule that appears only
    # in `after` is the "added a fingerprint-band finding" case (the test
    # test_compare_catches_an_added_fingerprint_rule pins this), and a rule
    # only in `before` is the success case ("the rewrite removed it").
    # Iterating over `before` alone misses both: the test fixture that
    # surfaced this is the mixed-pass test, which added a tier1 vocabulary
    # finding in `after` and expected it reported.
    #
    # Sorted rather than iterated straight off the set: Python randomizes
    # string hashing per process, so an unsorted set union iterates in a
    # different order every run, and the order here is the order the
    # returned findings list comes back in.
    rule_ids = sorted(set(before[DIRECTION_DOWN]) | set(after[DIRECTION_DOWN]))
    for fid in rule_ids:
        before_count = before[DIRECTION_DOWN].get(fid, 0)
        after_count = after[DIRECTION_DOWN].get(fid, 0)
        if after_count > before_count:
            # Added new occurrences of a down rule.
            delta = after_count - before_count
            findings.append({
                "id": "direction-failed",
                "label": "Direction guard: rule count increased",
                "band": "fingerprint",
                "priority": "P0",
                "line": 0,
                "match": "%s (x%d)" % (fid, after_count),
                "excerpt": ("rule %r appeared %d more time(s) after the "
                            "rewrite (%d -> %d). A rewrite that increases "
                            "a fingerprint-band rule's count is moving the "
                            "AI signature the wrong way, not removing it"
                            % (fid, delta, before_count, after_count)),
                "rule_id": fid,
                "before": before_count,
                "after": after_count,
            })
        elif (after_count == before_count and before_count > 0
              and fid in fingerprint_ids):
            # Stayed flat on a fingerprint rule that was already there.
            # The vocabulary case is left alone because a rewrite can
            # legitimately replace "robust" with "solid" without
            # changing the count, and the comparator cannot tell those
            # apart. The fingerprint case has no such excuse: a
            # rule that fires on a specific phrasing should not fire
            # the same number of times after a rewrite that was meant
            # to remove it.
            findings.append({
                "id": "direction-failed",
                "label": "Direction guard: rule count unchanged",
                "band": "fingerprint",
                "priority": "P0",
                "line": 0,
                "match": "%s (x%d)" % (fid, after_count),
                "excerpt": ("fingerprint rule %r fired %d time(s) before "
                            "and %d time(s) after. A rewrite that touches "
                            "the same phrasing the same number of times "
                            "is not rewriting it"
                            % (fid, before_count, after_count)),
                "rule_id": fid,
                "before": before_count,
                "after": after_count,
            })
    return findings