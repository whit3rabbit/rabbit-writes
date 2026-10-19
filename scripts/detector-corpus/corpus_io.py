#!/usr/bin/env python3
"""
The labeled-corpus manifest: reading it, and checking a text against it.

PROOF.md says, in the file itself, that a two-sample calibration is the weakest
form of evidence a detector can offer. This is the machinery for replacing it
with a measurement.

The design constraint that shapes everything here: the corpus has to be
*checkable* by somebody who does not trust us, and it cannot be a pile of other
people's prose redistributed without asking. Those pull in opposite directions,
and the resolution is hash-only storage. The manifest records where each sample
came from, when it was published, why that date is credible, and the SHA-256 of
the normalized text. The text itself stays out of git. Anybody can refetch from
the recorded archive URL, run `score.py --verify`, and get the same hashes or
find out the sample moved.

Labels:

    human       prose with evidence it predates general availability of
                chat-based generators. The bar is an archive capture, not an
                author's word.
    generated   prose produced by a named model, with the prompt recorded.
                A dataset-generated sample is the second shape: prose from a
                pinned dataset row that carries the model's own attribution
                (a Claude Code footer in a pull-request body), where the
                prompt is unknowable and `why_credible` records the
                attribution basis instead. `model` names the basis rather
                than a model id, `generated` is the row's own date, and
                `collected` is the dataset snapshot date.

A sample with no provenance is not a sample. `problems()` rejects it, and
score.py refuses to publish a rate over a set that does not validate.

Two axes, not one. `label` says what the text *is* (`human` or `generated`).
`transformation` says how the text was *produced* when it is not what it
appears to be. The names match the categories in Van Vlasselaer et al. 2026
("Who wrote this?", Int J Educ Integ 22:16), which showed that GPTZero and
Copyleaks drop from near-100% true-positive on fully-AI text to 0-30% on
hybrid and humanised text (Turnitin to 50-60%), while the false-positive
rate on real human prose stayed at zero for three of the four tools
(GPTZero was the exception). A corpus that cannot
distinguish "rewritten to look human" from "written by a human" measures
the wrong number. The transformation axis is what lets score.py report
underestimation as underestimation rather than as detection rate.

    none         text written the way `label` says. Default when absent,
                 because every sample added before this field existed was.
    hybrid       parts of the text were replaced by AI-generated passages.
                 Requires `ground_truth_ai_fraction` so the underestimation
                 is measured against a number, not a vibe.
    humanised    AI-generated text was rewritten to look more human. Like
                 hybrid, requires `ground_truth_ai_fraction`.

Stdlib only, 3.9+.
"""

from decimal import Decimal
import hashlib
import json
import os
import re
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(HERE))
CORPUS_DIR = os.path.join(REPO_ROOT, "docs", "detector-corpus")
MANIFEST_PATH = os.path.join(CORPUS_DIR, "manifest.json")
# Where the actual text goes. Ignored by git: see the module docstring.
TEXTS_DIR = os.path.join(CORPUS_DIR, "texts")

LABELS = ("human", "generated")
TRANSFORMATIONS = ("none", "hybrid", "humanised")

# When the text is partly AI and partly something else, the fraction that is
# AI is the only thing a detector's score can be compared against. Required
# for hybrid and humanised samples, optional for the rest, and validated by
# problems() into the closed interval [0.0, 1.0]. Recorded as a string in the
# manifest rather than a JSON float, because JSON's floats lose precision at
# the 16th significant digit and a hybrid sample with a real ground truth
# (e.g. "exactly one of four sections was AI-generated") needs that digit.
# `parse_fraction` is the one place that string becomes a float.
GROUND_TRUTH_AI_FRACTION_RX = re.compile(r"^(?:0?\.[0-9]+|1(?:\.0+)?|0)$")

# The date general-purpose chat generation became something a blogger could
# plausibly have used. Anything captured by a web archive before this is prose
# nobody had the tools to generate, which is the only kind of "human" claim that
# does not rest on somebody's say-so.
PRE_GENERATION_CUTOFF = "2022-11-30"

REQUIRED_FIELDS = ("id", "label", "register", "provenance", "sha256", "words")
# A sample id is a filename inside texts/, so it is a slug: lowercase ascii,
# digits, hyphens, and nothing else. Validated in problems() and enforced again
# as a path-containment bound in text_path(), because an id is the one field a
# manifest author types by hand and `../../x` would write outside the texts
# directory. The scheme check in fetch_samples follows the same reasoning: the
# manifest is trusted as code, and a trust boundary is checked everywhere it is
# crossed, not only at the front door.
ID_RX = re.compile(r"[a-z0-9][a-z0-9-]*")
REQUIRED_HUMAN_PROVENANCE = ("source_url", "archive_url", "published", "why_credible")
REQUIRED_GENERATED_PROVENANCE = ("model", "prompt", "generated")

# A human sample can prove its date two ways, and the second one is not a web
# archive at all.
#
# A published research corpus collected years before the cutoff is at least as
# good as a single Wayback capture, and in one way better: the collection date
# is documented, peer-reviewed, and citable, where a capture is one URL that one
# crawler happened to visit. What it needs instead of an archive URL is enough
# to identify the exact row again: the dataset, the revision it was pinned at,
# the split, and the row index. A dataset without a revision is not a citation,
# it is a name that will mean something different next year.
#
# `license` is required here and not for an archive sample, because a research
# corpus comes with terms and a blog post does not come with any. Several of the
# obvious candidates are non-commercial-research-only, which is fine for this and
# is exactly the sort of thing that has to be recorded rather than remembered.
REQUIRED_DATASET_PROVENANCE = ("dataset", "revision", "split", "row",
                               "collected", "license", "why_credible")

# The generated-label counterpart. A prompted sample records the prompt,
# which is the whole reproduction story for text somebody generated here. A
# dataset sample cannot: the prompt is whatever a stranger typed months ago
# and the corpus never saw it. What makes the label evidence instead is the
# row's own attribution, which `why_credible` carries, plus the same
# dataset/revision/split/row pinning a human dataset sample needs.
REQUIRED_GENERATED_DATASET_PROVENANCE = (REQUIRED_DATASET_PROVENANCE
                                         + ("model", "generated"))


def human_provenance_kind(provenance):
    """"archive", "dataset", or None when it is neither.

    Chosen on which identifying key is present rather than on a `kind` field the
    author has to remember to set, so a half-filled entry falls through to
    `problems()` and gets named rather than being silently read as the other
    shape.
    """
    if provenance.get("dataset"):
        return "dataset"
    if provenance.get("archive_url") or provenance.get("source_url"):
        return "archive"
    return None


def parse_fraction(value):
    """The fraction as a float, or None when the string is not one.

    Kept as a string in the manifest so the original precision survives a
    JSON round-trip. The regex is stricter than `float(value)` so values
    like "1.0e-2" or "NaN" or " 0.5 " do not get accepted: a ground-truth
    number that quietly reads as zero is exactly the failure the field
    exists to prevent.
    """
    if not isinstance(value, str) or not GROUND_TRUTH_AI_FRACTION_RX.fullmatch(value):
        return None
    return float(value)

# Sample sizes below this produce an interval so wide it says nothing. Published
# anyway, with the interval attached, because a wide interval is information and
# a suppressed one is not: what is refused is the *point estimate on its own*.
MIN_SAMPLES_FOR_RATE = 20


def normalize(text):
    """The bytes the hash is taken over.

    Line endings and trailing whitespace are normalized away, because a sample
    that fails its hash for having been saved on Windows tells nobody anything.
    Nothing else is touched: the whole point is that the text scored is the text
    hashed.
    """
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = "\n".join(line.rstrip() for line in text.split("\n"))
    return text.strip() + "\n"


def digest(text):
    return hashlib.sha256(normalize(text).encode("utf-8")).hexdigest()


def load(path=MANIFEST_PATH):
    if not os.path.exists(path):
        return {"version": 1, "samples": []}
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def save(manifest, path=MANIFEST_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    manifest["samples"].sort(key=lambda s: (s["label"], s["id"]))
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)
        fh.write("\n")


def text_path(sample, texts_dir=None):
    # Resolved at call time, not bound as a default. A default argument freezes
    # the module global at import, so a caller that points TEXTS_DIR somewhere
    # else keeps reading the old directory and every sample reports as missing.
    # That is not hypothetical: it silently emptied the first run of this
    # module's own test, which then passed by reporting an empty corpus.
    base = texts_dir or TEXTS_DIR
    path = os.path.join(base, sample["id"] + ".txt")
    # Defense in depth alongside the slug check in problems(). An id that
    # reached here without validation, an old manifest or a hand edit, must not
    # read or write outside the texts directory. realpath collapses `..` and
    # symlinks, so the file's real parent has to be the real base.
    if os.path.realpath(os.path.dirname(path)) != os.path.realpath(base):
        raise ValueError("sample id %r resolves outside the texts directory"
                         % sample["id"])
    return path


def read_text(sample, texts_dir=None):
    """The sample's text, or None when this checkout does not have it."""
    path = text_path(sample, texts_dir)
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        return normalize(fh.read())


# How a sample's text was produced from its source. Recorded per sample, because
# it decides whether a hash is reproducible by anybody else.
#
#   fetch_samples   extract_text() below, over the bytes at archive_url. Anybody
#                   can rerun fetch_samples.py and get the same hash.
#   manual          somebody pasted the prose in by hand. Perfectly valid, and
#                   not reproducible: two people trimming the same page's
#                   navigation by eye do not agree to the byte.
#
# Absent means manual, because every sample added before this key existed was.
EXTRACTION_AUTO = "fetch_samples"


class _TextExtractor(HTMLParser):
    """HTML to plain text, deterministically.

    Deterministic is the whole requirement, and it is why this is 30 lines of
    stdlib rather than a real readability implementation. The hash in the
    manifest is a claim that a named URL produces named bytes, and a smarter
    extractor that improves next year turns every committed hash into a
    mismatch. This one is dumb and frozen: drop the non-prose elements, keep the
    text, put a blank line after each block element.
    """

    DROP = {"script", "style", "head", "noscript", "svg", "template", "nav",
            "form", "button", "select", "textarea", "iframe"}
    BLOCK = {"p", "div", "br", "li", "tr", "section", "article", "header",
             "footer", "blockquote", "pre", "h1", "h2", "h3", "h4", "h5", "h6"}

    def __init__(self):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.parts = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.DROP:
            self._skip += 1
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.DROP:
            self._skip = max(0, self._skip - 1)
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)


def extract_text(html):
    """Readable text out of an HTML page, the same way every time.

    Not markup-aware beyond the tag list above, and not trying to be. See
    _TextExtractor on why a better extractor would be a worse one here.
    """
    parser = _TextExtractor()
    parser.feed(html)
    text = "".join(parser.parts)
    # Collapse horizontal runs, keep paragraph breaks. Done after extraction
    # rather than during, so the block-element newlines above survive. The class
    # includes \xa0 (NO-BREAK SPACE), written as an escape never a literal: a
    # literal invisible is normalized to a plain space by some editors, which
    # would silently move every committed hash without a visible diff.
    text = re.sub(r"[ \t\xa0]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return normalize(text)


def problems(manifest, registers=()):
    """Everything wrong with the manifest, as messages.

    Strict on purpose. A corpus is evidence, and evidence with a missing
    provenance field is an assertion wearing evidence's clothes.
    """
    out = []
    seen = set()
    for sample in manifest.get("samples", []):
        sid = sample.get("id", "<no id>")
        missing = [f for f in REQUIRED_FIELDS if not sample.get(f)]
        if missing:
            out.append("%s is missing %s" % (sid, ", ".join(missing)))
            continue
        if sid in seen:
            out.append("%s appears twice" % sid)
        seen.add(sid)
        if not ID_RX.fullmatch(sid):
            out.append("%s is not a slug. An id is a filename in texts/, so it "
                       "is lowercase ascii, digits, and hyphens only: anything "
                       "else is a path-traversal vector" % sid)
        if sample["label"] not in LABELS:
            out.append("%s has label %r, not one of %s"
                       % (sid, sample["label"], ", ".join(LABELS)))
            continue
        if registers and sample["register"] not in registers:
            out.append("%s names register %r, which the engine does not have"
                       % (sid, sample["register"]))
        if not re.fullmatch(r"[0-9a-f]{64}", sample["sha256"]):
            out.append("%s has a sha256 that is not a sha256" % sid)

        # Transformation axis. Absent means `none`, the safe default that
        # every pre-existing sample was added under. Anything else is checked
        # here, before the provenance walk, because a typo on the
        # transformation is the kind of problem the corpus exists to measure
        # rather than to silently absorb.
        transformation = sample.get("transformation", "none")
        if transformation not in TRANSFORMATIONS:
            out.append("%s has transformation %r, not one of %s"
                       % (sid, transformation, ", ".join(TRANSFORMATIONS)))
        elif (transformation != "none"
              and sample["label"] == "human"):
            # A human label cannot be humanised. The transformation axis is
            # about adversarial inputs to the detector, and "looks human but
            # the writer did not" is a `generated` sample by definition. A
            # sample that says human + hybrid is a label error, not a sample.
            out.append("%s is labeled human with transformation %r. The "
                       "transformation axis only applies to non-pure samples: "
                       "a text written by a person is human, regardless of "
                       "what was done to it afterwards" % (sid, transformation))
        elif transformation != "none":
            # Hybrid and humanised both require the ground-truth fraction:
            # without it, the only claim the corpus can publish is "this
            # detector said AI on this text", which is the claim a manifest
            # entry is supposed to ground, not to make.
            if "ground_truth_ai_fraction" not in sample:
                out.append("%s has transformation %r but no "
                           "ground_truth_ai_fraction. A detector's score "
                           "cannot be compared against unknown ground truth"
                           % (sid, transformation))
            else:
                fraction = parse_fraction(sample["ground_truth_ai_fraction"])
                if fraction is None:
                    out.append("%s ground_truth_ai_fraction is %r, which is "
                               "not a number in [0.0, 1.0]. Write it as a "
                               "decimal: '0.5', '1.0', '0', never '50%%'"
                               % (sid, sample["ground_truth_ai_fraction"]))
                # Decimal, not the already-parsed float: a string like
                # "0.99999999999999999999" (a legal, non-boundary value
                # under GROUND_TRUTH_AI_FRACTION_RX) rounds through float()
                # to exactly 1.0, and comparing `fraction` here would reject
                # it as the boundary case it is not. Decimal reads the
                # string exactly, the same precision it is stored as a
                # string to keep.
                elif Decimal(sample["ground_truth_ai_fraction"]) in (
                        Decimal(0), Decimal(1)):
                    # The fraction that says everything or nothing is the
                    # signal that this should not be in the transformation
                    # axis: it belongs in `label`. A `hybrid` sample with
                    # zero AI in it is a human sample; a `humanised` sample
                    # that was rewritten to nothing AI in it is also a
                    # human sample by the time it reaches the manifest.
                    is_one = Decimal(sample["ground_truth_ai_fraction"]) == 1
                    out.append("%s has transformation %r but "
                               "ground_truth_ai_fraction is %s, which makes "
                               "the sample a plain %s sample under "
                               "`label`. Move it there and drop the "
                               "transformation" % (sid, transformation,
                                                    sample["ground_truth_ai_fraction"],
                                                    "generated" if is_one
                                                    else "human"))
        elif "ground_truth_ai_fraction" in sample:
            # Pure samples by definition have no fraction to record. The
            # only reason this can land here is a typo on `transformation`
            # upstream, and rejecting it in problems() is what catches that
            # before it becomes a confusing column in the score report.
            out.append("%s has ground_truth_ai_fraction but transformation "
                       "is %r. The fraction is only meaningful with "
                       "transformation hybrid or humanised"
                       % (sid, transformation))

        prov = sample["provenance"]
        if sample["label"] != "human":
            # A generated sample from a pinned dataset row swaps the prompt
            # for the row pinning plus the attribution basis, the same trade
            # the human dataset shape makes for its archive capture.
            required = (REQUIRED_GENERATED_DATASET_PROVENANCE
                        if human_provenance_kind(prov) == "dataset"
                        else REQUIRED_GENERATED_PROVENANCE)
        else:
            kind = human_provenance_kind(prov)
            if kind is None:
                out.append("%s is labeled human and its provenance names "
                           "neither an archive capture (source_url, "
                           "archive_url) nor a dataset. One or the other is "
                           "what makes the label evidence rather than a claim"
                           % sid)
                continue
            required = (REQUIRED_DATASET_PROVENANCE if kind == "dataset"
                        else REQUIRED_HUMAN_PROVENANCE)
        for field in required:
            if not prov.get(field):
                out.append("%s provenance is missing %s" % (sid, field))

        # Whichever field carries the date, it is compared against the cutoff
        # the same way. `collected` is when the corpus was gathered, which is
        # the date that bounds when its text could have been written.
        dated = prov.get("published") or prov.get("collected")
        if sample["label"] == "human" and dated:
            prov = dict(prov, published=dated)
        if sample["label"] == "human" and prov.get("published"):
            # The cutoff below is a string comparison, which is exactly right
            # for zero-padded ISO dates and silently wrong for anything else:
            # "3/4/2019" sorts after "2022-11-30" and a 2019 sample would be
            # rejected for being too recent. Checked rather than trusted,
            # because add_sample.py only names the format in its help text.
            # isinstance first. JSON happily holds `"published": 2019`, and both
            # re.fullmatch and the `>=` below raise TypeError on an int, out of
            # a function whose whole job is to return problems rather than throw
            # them at score.py.
            if (not isinstance(prov["published"], str)
                    or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", prov["published"])):
                out.append("%s provenance.published is %r, which is not "
                           "YYYY-MM-DD. The cutoff is compared as a string, so "
                           "any other shape compares wrong"
                           % (sid, prov["published"]))
            elif prov["published"] >= PRE_GENERATION_CUTOFF:
                out.append("%s is labeled human but was published %s, after the "
                           "%s cutoff. A human label after that date rests on "
                           "somebody's word, which is what this corpus exists "
                           "to avoid" % (sid, prov["published"],
                                         PRE_GENERATION_CUTOFF))
    return out


def wilson(successes, trials, z=1.96):
    """The Wilson score interval for a proportion, at 95% by default.

    Not the normal approximation. At the rates this corpus is measuring, a
    detector's false-positive rate near zero over fifty samples, the normal
    interval runs below zero and reports a lower bound that cannot happen. The
    Wilson interval stays inside [0, 1] and does not collapse to a point when
    the count is zero, which is exactly the case that matters here: "0 of 50
    flagged" is not "a 0% false-positive rate", it is "somewhere under 7.2%".

    The upper bound is what to size a sampling round against, and it falls
    slowly: 16.1% at 20 samples, 8.8% at 40, 7.1% at 50, 6.0% at 60, 3.7% at
    100. Fifty-two is where it crosses 7%. Those come from this function rather
    than from the round numbers an earlier version of this docstring quoted.
    """
    if trials == 0:
        return (0.0, 0.0, 1.0)
    p = successes / trials
    denominator = 1 + z * z / trials
    center = (p + z * z / (2 * trials)) / denominator
    spread = (z / denominator) * ((p * (1 - p) / trials
                                   + z * z / (4 * trials * trials)) ** 0.5)
    return (p, max(0.0, center - spread), min(1.0, center + spread))
