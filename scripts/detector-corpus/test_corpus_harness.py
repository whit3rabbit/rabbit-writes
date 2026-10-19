#!/usr/bin/env python3
"""
The detector-corpus harness, tested over a synthetic corpus.

The real corpus is empty, which is the whole problem `PROOF.md` admits to. The
harness around it is not, and until now nothing exercised it: the code that will
publish a false-positive rate the day somebody populates it had never run over a
populated corpus. A harness whose first real run is the run that produces the
published number is a harness nobody should believe.

So everything here builds its own manifest and its own texts in a temporary
directory. Nothing touches the network: `fetch()` is the only function that
would, and the two tests that reach it substitute a stub. That is deliberate and
worth stating, because `fetch_samples.py` is the one script in this repository
that makes requests at all.

    python3 test_corpus_harness.py

Stdlib only, 3.9+.
"""

import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import corpus_io  # noqa: E402
import fetch_samples  # noqa: E402
import score  # noqa: E402

PAGE = ("<html><head><style>body{color:red}</style></head><body>"
        "<nav>Home | About</nav>"
        "<p>The cluster was retired on a Tuesday.</p>"
        "<p>Nobody outside the team noticed, which is the outcome you want.</p>"
        "<script>track()</script></body></html>")

failures = []


def check(name, condition, detail=""):
    if condition:
        print("  pass   %s" % name)
    else:
        print("  FAIL   %s  %s" % (name, detail))
        failures.append(name)


def sample(sid="human-0001", **overrides):
    entry = {
        "id": sid,
        "label": "human",
        "register": "technical-blog",
        "words": 20,
        "sha256": corpus_io.digest(corpus_io.extract_text(PAGE)),
        "provenance": {
            "source_url": "https://example.dev/posts/retired",
            "archive_url": "https://web.archive.org/web/20190304/https://example.dev/posts/retired",
            "published": "2019-03-04",
            "why_credible": "Wayback capture 2019-03-04",
            "extraction": corpus_io.EXTRACTION_AUTO,
        },
    }
    entry.update(overrides)
    return entry


def generated_sample(sid="gen-0001", **overrides):
    entry = {
        "id": sid,
        "label": "generated",
        "register": "technical-blog",
        "words": 20,
        "sha256": corpus_io.digest(corpus_io.extract_text(PAGE)),
        "provenance": {
            "model": "claude-sonnet-4-5",
            "prompt": "Write a 700-word blog post about distributed locking",
            "generated": "2026-08-11",
        },
    }
    entry.update(overrides)
    return entry


def test_extraction_is_deterministic():
    a, b = corpus_io.extract_text(PAGE), corpus_io.extract_text(PAGE)
    check("extraction is deterministic", a == b)
    check("navigation and script are dropped",
          "Home" not in a and "track()" not in a, repr(a))
    check("prose survives", "cluster was retired" in a, repr(a))


def test_a_fetch_that_matches_writes_the_text():
    directory = tempfile.mkdtemp(prefix="rabbit-corpus-")
    real = fetch_samples.fetch
    try:
        fetch_samples.fetch = lambda url, field=None, prov=None: (corpus_io.extract_text(PAGE), None)
        row = fetch_samples.process(sample(), False, False, texts_dir=directory)
        check("a matching fetch is recorded as fetched",
              row["action"] == "fetched", str(row))
        check("the text lands where score.py looks for it",
              os.path.exists(os.path.join(directory, "human-0001.txt")))
    finally:
        fetch_samples.fetch = real
        shutil.rmtree(directory, ignore_errors=True)


def test_a_mismatch_does_not_overwrite_a_good_copy():
    """"The source changed" and "our extractor changed" look identical from
    here, and only one of them means the sample is dead."""
    directory = tempfile.mkdtemp(prefix="rabbit-corpus-")
    real = fetch_samples.fetch
    try:
        entry = sample()
        good = os.path.join(directory, "human-0001.txt")
        with open(good, "w", encoding="utf-8") as fh:
            fh.write(corpus_io.extract_text(PAGE))
        fetch_samples.fetch = lambda url, field=None, prov=None: ("something else entirely\n", None)
        row = fetch_samples.process(entry, True, False, texts_dir=directory)
        check("a mismatch is reported as one", row["action"] == "mismatch", str(row))
        with open(good, encoding="utf-8") as fh:
            kept = fh.read()
        check("the good copy is untouched",
              corpus_io.digest(kept) == entry["sha256"])
        check("the fetched bytes are kept beside it for a human",
              os.path.exists(os.path.join(directory, "human-0001.fetched.txt")))
    finally:
        fetch_samples.fetch = real
        shutil.rmtree(directory, ignore_errors=True)


def test_a_generated_sample_is_not_refetched():
    row = fetch_samples.process(
        sample("gen-0001", label="generated",
               provenance={"model": "claude-sonnet-4-5", "prompt": "write",
                           "generated": "2026-08-11"}),
        False, True)
    check("a generated sample is skipped rather than fetched",
          row["action"] == "skipped", str(row))
    check("and says why", "regenerating" in row.get("note", ""), str(row))


def test_a_non_http_url_is_refused():
    """The manifest is a file in the repository, so it is as trusted as the
    code. Handing an arbitrary scheme to urllib is not a thing to do on the
    strength of that."""
    for bad in ("file:///etc/passwd", "ftp://example.dev/x", "javascript:x"):
        entry = sample()
        entry["provenance"]["archive_url"] = bad
        url, why, _prov = fetch_samples.fetchable(entry)
        check("refuses %s" % bad.split(":")[0], url is None and "scheme" in (why or ""),
              str((url, why)))


def test_a_runaway_response_is_refused_not_read_whole():
    """`response.read()` into memory with no cap is an out-of-memory exit on a
    broken or hostile archive URL. The cap turns it into a reported failure."""
    import urllib.request

    class RunawayHeaders:
        def get_content_charset(self):
            return "utf-8"

        def get_content_type(self):
            return "text/html"

    class RunawayResponse:
        headers = RunawayHeaders()

        def read(self, n=None):
            # Keep serving bytes forever; the cap has to be what stops this.
            return b"x" * (n or fetch_samples._READ_CHUNK)

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    real = urllib.request.urlopen
    try:
        urllib.request.urlopen = lambda *a, **k: RunawayResponse()
        text, err = fetch_samples.fetch("https://example.dev/x")
        check("an oversized response is refused",
              text is None and "cap" in (err or ""), str((text, err)))
    finally:
        urllib.request.urlopen = real


def test_a_verified_sample_is_not_refetched_without_all():
    directory = tempfile.mkdtemp(prefix="rabbit-corpus-")
    try:
        entry = sample()
        with open(os.path.join(directory, "human-0001.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(corpus_io.extract_text(PAGE))
        row = fetch_samples.process(entry, False, True, texts_dir=directory)
        check("an already-verified sample is left alone",
              row["action"] == "kept", str(row))
    finally:
        shutil.rmtree(directory, ignore_errors=True)


def test_the_manifest_validator_still_rejects_a_late_human():
    entry = sample()
    entry["provenance"]["published"] = "2024-01-01"
    issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
    check("a human sample after the cutoff is rejected",
          any("cutoff" in i for i in issues), str(issues))


def test_problems_rejects_an_id_that_is_not_a_slug():
    """An id is a filename inside texts/, so a slash, a `..`, or a space is a
    path-traversal vector rather than a naming quirk. Slug-only, the same trust
    boundary the URL-scheme check holds."""
    for bad in ("../../etc/passwd", "a/b", "Upper", "has space"):
        entry = sample(bad)
        issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
        check("rejects id %r" % bad, any("slug" in i for i in issues), str(issues))
    clean = corpus_io.problems({"samples": [sample("human-0001")]},
                               ("technical-blog",))
    check("a slug id raises no slug problem",
          not any("slug" in i for i in clean), str(clean))


def test_text_path_refuses_to_escape_the_texts_directory():
    """Defense in depth behind the slug check: an id that reached text_path
    without validation must not read or write outside the texts directory."""
    directory = tempfile.mkdtemp(prefix="rabbit-corpus-")
    try:
        for bad in ("../../etc/passwd", "sub/x", "/abs"):
            raised = False
            try:
                corpus_io.text_path({"id": bad}, texts_dir=directory)
            except ValueError:
                raised = True
            check("refuses id %r" % bad, raised, "no ValueError raised")
        legit = corpus_io.text_path({"id": "human-0001"}, texts_dir=directory)
        check("a slug id resolves inside the texts dir",
              legit == os.path.join(directory, "human-0001.txt"), legit)
    finally:
        shutil.rmtree(directory, ignore_errors=True)


def test_wilson_does_not_collapse_on_zero():
    """"0 of 20 flagged" is not "a 0% false-positive rate". It is "somewhere
    under 17%", and the interval is the honest half of the claim."""
    rate, lo, hi = corpus_io.wilson(0, 20)
    check("zero successes gives a zero point estimate", rate == 0.0)
    check("and an interval that is not zero", hi > 0.15, str((lo, hi)))
    # Pinned against the real numbers, not the round ones. Fifty samples is
    # 7.14%, not "under 7%", and 52 is where it crosses. A test asserting the
    # rounder claim would have left the docstring wrong, which it was.
    _, _, hi50 = corpus_io.wilson(0, 50)
    check("fifty samples gives 7.1 percent, not under 7",
          0.071 < hi50 < 0.072, str(hi50))
    check("fifty-one is still above 7 percent",
          corpus_io.wilson(0, 51)[2] > 0.07, str(corpus_io.wilson(0, 51)[2]))
    check("fifty-two is where it crosses",
          corpus_io.wilson(0, 52)[2] < 0.07, str(corpus_io.wilson(0, 52)[2]))


# --------------------------------------------------------------------------
# dataset-sourced samples
# --------------------------------------------------------------------------
#
# A published research corpus collected years before the cutoff proves a date at
# least as well as a single Wayback capture, and is easier to cite. What it
# needs instead of an archive URL is enough to find the exact row again.

def dataset_sample(**overrides):
    entry = {
        "id": "human-ds-0001",
        "label": "human",
        "register": "chat",
        "words": 400,
        "sha256": "0" * 64,
        "provenance": {
            "dataset": "example/corpus",
            "config": "default",
            "split": "train",
            "row": 17,
            "revision": "abc1234",
            "field": "text",
            "collected": "2018-06-01",
            "license": "MIT",
            "why_credible": "Published corpus, collection date in the paper",
        },
    }
    entry.update(overrides)
    return entry


def test_a_dataset_sample_is_recognised_as_provenance():
    kind = corpus_io.human_provenance_kind(dataset_sample()["provenance"])
    check("a dataset row counts as provenance", kind == "dataset", str(kind))
    issues = corpus_io.problems({"samples": [dataset_sample()]}, ("chat",))
    check("and validates without an archive_url", not issues, str(issues))


def test_a_dataset_sample_still_has_to_predate_the_cutoff():
    """`collected` bounds when the text could have been written, so it is
    compared the same way `published` is. A corpus gathered in 2024 proves
    nothing about whether a generator wrote its rows."""
    late = dataset_sample()
    late["provenance"]["collected"] = "2024-05-01"
    issues = corpus_io.problems({"samples": [late]}, ("chat",))
    check("a corpus collected after the cutoff is rejected",
          any("cutoff" in i for i in issues), str(issues))


def test_a_dataset_sample_without_a_revision_is_rejected():
    """A dataset name with no revision is a name, not a citation: the rows move
    and the hash stops meaning anything."""
    loose = dataset_sample()
    del loose["provenance"]["revision"]
    issues = corpus_io.problems({"samples": [loose]}, ("chat",))
    check("a missing revision is a problem",
          any("revision" in i for i in issues), str(issues))
    url, why, _prov = fetch_samples.fetchable(loose)
    check("and it is not fetchable", url is None and "revision" in (why or ""),
          str((url, why)))


def test_a_sample_with_neither_kind_of_provenance_is_named():
    bare = dataset_sample()
    bare["provenance"] = {"why_credible": "trust me"}
    issues = corpus_io.problems({"samples": [bare]}, ("chat",))
    check("a human label with no evidence at all is rejected",
          any("neither" in i for i in issues), str(issues))


def test_the_row_url_pins_the_revision():
    url = fetch_samples.dataset_row_url(dataset_sample()["provenance"])
    for part in ("revision=abc1234", "offset=17", "split=train",
                 "dataset=example%2Fcorpus"):
        check("row URL carries %s" % part.split("=")[0], part in url, url)


def test_a_viewer_response_is_read_as_json_not_as_html():
    """Running the HTML extractor over a JSON payload would hash the payload
    rather than the prose."""
    import json as _json
    import urllib.request

    payload = _json.dumps({"rows": [{"row": {"text": "Real prose here.",
                                             "label": 1}}]}).encode("utf-8")

    class FakeHeaders:
        def get_content_charset(self):
            return "utf-8"

        def get_content_type(self):
            return "application/json"

    class FakeResponse:
        headers = FakeHeaders()

        def __init__(self):
            self.rest = payload

        def read(self, n=None):
            # A stream, not one whole-body read: `fetch` reads through
            # `_read_bounded` in chunks, and a fake that ignores `n` and returns
            # the body forever would never terminate.
            take, self.rest = self.rest[:n], self.rest[n:]
            return take

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    real = urllib.request.urlopen
    try:
        urllib.request.urlopen = lambda *a, **k: FakeResponse()
        text, err = fetch_samples.fetch(fetch_samples.DATASETS_SERVER + "?x=1", "text")
        check("the named column is what gets hashed",
              err is None and text.strip() == "Real prose here.", str((text, err)))
        _, err2 = fetch_samples.fetch(fetch_samples.DATASETS_SERVER + "?x=1", "nope")
        check("a column that is not there is an error, not a guess",
              err2 is not None and "nope" in err2, str(err2))
    finally:
        urllib.request.urlopen = real



def generated_dataset_sample(**overrides):
    """The attributed shape: a pinned github-jsonl row whose body carries the
    model's own signature. `prompt` is absent on purpose, because a scraped
    pull request never saw one."""
    entry = {
        "id": "gen-lb-20260824-r4",
        "label": "generated",
        "register": "docs",
        "words": 300,
        "sha256": "0" * 64,
        "provenance": {
            "dataset": "louisabraham/load-bearing",
            "revision": "2a233f653fd72b431850b957b2d28c5c4dbdbaa6",
            "loader": "github-jsonl",
            "path": "data/days/2026-08-24.jsonl",
            "split": "2026-08-24",
            "row": 4,
            "field": "body",
            "collected": "2026-08-27",
            "license": "MIT (author-confirmed, no LICENSE file at pinning time)",
            "why_credible": "the body carries the literal Claude Code footer",
            "model": "claude (self-attributed: Claude Code footer in the body)",
            "generated": "2026-08-24",
        },
    }
    entry.update(overrides)
    return entry


def test_an_attributed_generated_dataset_sample_validates():
    issues = corpus_io.problems({"samples": [generated_dataset_sample()]},
                                ("chat", "docs"))
    check("a footer-attributed row validates as generated",
          not issues, str(issues))
    no_footer = generated_dataset_sample()
    del no_footer["provenance"]["why_credible"]
    issues = corpus_io.problems({"samples": [no_footer]}, ("chat", "docs"))
    check("the attribution basis is required, not optional",
          any("why_credible" in i for i in issues), str(issues))


def test_a_prompted_generated_sample_still_requires_the_prompt():
    prompted = generated_dataset_sample()
    prompted["provenance"] = {"model": "claude-sonnet-4-5",
                              "generated": "2026-08-11"}
    issues = corpus_io.problems({"samples": [prompted]}, ("chat",))
    check("a prompted sample without its prompt is rejected",
          any("prompt" in i for i in issues), str(issues))


def test_the_github_jsonl_url_pins_commit_and_path():
    url = fetch_samples.github_jsonl_url(generated_dataset_sample()["provenance"])
    expected = ("https://raw.githubusercontent.com/louisabraham/load-bearing/"
                "2a233f653fd72b431850b957b2d28c5c4dbdbaa6/"
                "data/days/2026-08-24.jsonl")
    check("the URL is repo, commit, path, in that order", url == expected, url)


def test_a_dataset_generated_sample_is_refetchable_a_prompted_one_is_not():
    url, why, _prov = fetch_samples.fetchable(generated_dataset_sample())
    check("an attributed dataset row is refetchable, not regenerated",
          url == fetch_samples.github_jsonl_url(
              generated_dataset_sample()["provenance"]) and why is None,
          str((url, why)))
    row = fetch_samples.process(
        sample("gen-0001", label="generated",
               provenance={"model": "claude-sonnet-4-5", "prompt": "write",
                           "generated": "2026-08-11"}),
        False, True)
    check("a prompted generated sample is still skipped",
          row["action"] == "skipped" and "regenerating" in row.get("note", ""),
          str(row))


def test_a_github_jsonl_response_is_read_as_one_row():
    """raw.githubusercontent serves text/plain, so the row cannot be picked by
    content type: the loader key decides, the named line is decoded, and the
    named column is the text that gets hashed."""
    import json as _json
    import urllib.request

    lines = [_json.dumps({"ts": "2026-08-24T05:45:00Z", "repo": "a/b",
                          "author": "who", "body": "First body."}),
             _json.dumps({"ts": "2026-08-24T06:00:00Z", "repo": "c/d",
                          "author": "who", "body": "The second body."})]
    payload = ("\n".join(lines) + "\n").encode("utf-8")

    class FakeHeaders:
        def get_content_charset(self):
            return "utf-8"

        def get_content_type(self):
            return "text/plain"

    class FakeResponse:
        headers = FakeHeaders()

        def __init__(self):
            self.rest = payload

        def read(self, n=None):
            take, self.rest = self.rest[:n], self.rest[n:]
            return take

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    prov = generated_dataset_sample()["provenance"]
    real = urllib.request.urlopen
    try:
        urllib.request.urlopen = lambda *a, **k: FakeResponse()
        first = dict(prov, row=0)
        text, err = fetch_samples.fetch(
            fetch_samples.github_jsonl_url(first), first.get("field"), first)
        check("the named line is the text that gets hashed",
              err is None and text.strip() == "First body.", str((text, err)))
        second = dict(prov, row=1)
        text, err = fetch_samples.fetch(
            fetch_samples.github_jsonl_url(second), second.get("field"),
            second)
        check("and the pin selects the row, not the first line always",
              err is None and text.strip() == "The second body.",
              str((text, err)))
        past = dict(prov, row=9)
        _, err = fetch_samples.fetch(
            fetch_samples.github_jsonl_url(past), past.get("field"), past)
        check("a row past the end of the file is an error",
              err is not None and "outside" in err, str(err))
        nofield = dict(prov, row=0)
        del nofield["field"]
        _, err = fetch_samples.fetch(
            fetch_samples.github_jsonl_url(nofield), None, nofield)
        check("a github-jsonl row with no named column is an error",
              err is not None and "field" in err, str(err))
    finally:
        urllib.request.urlopen = real


# --------------------------------------------------------------------------
# transformation axis (Van Vlasselaer et al. 2026)
# --------------------------------------------------------------------------
# The corpus used to be a single binary: human or generated. The paper's
# finding is that the meaningful question is "what fraction is AI", and the
# interesting inputs are the adversarial ones (hybrid, humanised) where
# detectors systematically underestimate. These tests pin the schema for
# that second axis and pin the rejections against the failure modes that
# would otherwise slip through: a typo on `transformation`, a fraction
# without a sample to attach it to, a label/transformation combo that is
# nonsense on its face.

def test_a_human_sample_with_no_transformation_still_validates():
    """Every existing sample was added before `transformation` existed, and
    they have to keep validating. Absent means `none`, not error."""
    issues = corpus_io.problems({"samples": [sample()]}, ("technical-blog",))
    check("an absent transformation raises no problem", not issues, str(issues))


def test_an_explicit_transformation_none_is_accepted():
    """The explicit `none` is the documented default. A reader who has to
    guess what absence means gets it wrong, and a writer who prefers the
    explicit form should not be punished."""
    entry = sample(transformation="none")
    issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
    check("transformation=none raises no problem", not issues, str(issues))


def test_an_unknown_transformation_value_is_rejected():
    """`hybridised`, `humanized` (US spelling), `paraphrased`: all are
    plausibly-named categories that are not in the paper's protocol. The
    schema is the place they get rejected, not the score report."""
    entry = sample(transformation="hybridised")
    issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
    check("an unknown transformation value is rejected",
          any("transformation" in i and "hybridised" in i for i in issues),
          str(issues))


def test_a_human_label_cannot_carry_a_transformation():
    """A human-written text cannot be humanised; the transformation axis
    applies only to adversarial inputs. A `human + hybrid` row is a label
    error, and a sample that says human + humanised is the failure mode
    the paper's false-positive numbers are trying to keep at zero."""
    for t in ("hybrid", "humanised"):
        entry = sample(transformation=t,
                       ground_truth_ai_fraction="0.5")
        issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
        check("a human label with transformation %r is rejected" % t,
              any("transformation" in i and "labeled human" in i
                  for i in issues),
              str(issues))


def test_hybrid_without_ground_truth_fraction_is_rejected():
    """The whole point of the transformation axis is to compare a detector's
    score against a known fraction. A hybrid sample without the fraction is
    the same evidence a generated sample is, and lands in the same bucket."""
    entry = generated_sample(transformation="hybrid")
    issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
    check("a hybrid sample without ground_truth_ai_fraction is rejected",
          any("ground_truth_ai_fraction" in i for i in issues), str(issues))


def test_humanised_without_ground_truth_fraction_is_rejected():
    """Same rejection as hybrid, for the other adversarial shape. The paper
    uses a 'humanising prompt' to take AI text and make it look student-like;
    the only number that lets us score a detector on the result is the
    fraction that was AI to begin with."""
    entry = generated_sample(transformation="humanised")
    issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
    check("a humanised sample without ground_truth_ai_fraction is rejected",
          any("ground_truth_ai_fraction" in i for i in issues), str(issues))


def test_a_fraction_in_a_valid_shape_is_accepted():
    """Strings, not floats, in the manifest: precision survives a JSON
    round-trip. The regex is the contract. Boundary values 0 and 1 are
    rejected by a separate check (the boundary tests below), so this
    one stays in (0, 1)."""
    for value in ("0.5", "0.473", "0.001", "0.999", "0.4375"):
        entry = generated_sample(transformation="hybrid",
                                 ground_truth_ai_fraction=value)
        issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
        check("fraction %r is accepted" % value, not issues, str(issues))


def test_a_malformed_fraction_is_rejected():
    """A fraction that quietly reads as zero is the failure the field
    exists to prevent. `50%`, `1.0e-2`, `NaN`, ` 0.5`, and trailing
    whitespace all read as a number through `float()` but not as a fraction
    through this regex."""
    for value in ("50%", "1.0e-2", "NaN", " 0.5", "0.5 ", "1.5", "-0.1",
                  "abc", "0,5", ""):
        entry = generated_sample(transformation="hybrid",
                                 ground_truth_ai_fraction=value)
        issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
        check("fraction %r is rejected" % value,
              any("ground_truth_ai_fraction" in i for i in issues), str(issues))


def test_a_fraction_of_one_with_a_transformation_is_rejected():
    """A `hybrid` sample at fraction 1.0 is just a generated sample;
    `humanised` at 1.0 is the same. The schema refuses the redundant
    label rather than letting it skew the report."""
    for t in ("hybrid", "humanised"):
        entry = generated_sample(transformation=t,
                                 ground_truth_ai_fraction="1.0")
        issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
        # Checks the disposition word too, not just "1.0": a substring match
        # on the fraction alone would still pass if the disposition logic
        # were flipped and the message named "human" instead of "generated".
        check("transformation %r at fraction 1.0 is rejected" % t,
              any("ground_truth_ai_fraction" in i and "1.0" in i
                  and "plain generated sample" in i
                  for i in issues),
              str(issues))


def test_a_fraction_of_zero_with_a_transformation_is_rejected():
    """The other end: a hybrid sample with no AI in it is a human sample.
    A humanised sample rewritten to nothing AI is also a human sample by
    the time it reaches the manifest. The schema catches both."""
    for t in ("hybrid", "humanised"):
        entry = generated_sample(transformation=t,
                                 ground_truth_ai_fraction="0")
        issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
        # Checks "plain human sample" rather than a bare "0": the sample id
        # this fixture defaults to is "gen-0001", which contains a "0" of
        # its own and would satisfy a substring check on "0" regardless of
        # what the message actually says about the fraction.
        check("transformation %r at fraction 0 is rejected" % t,
              any("ground_truth_ai_fraction" in i
                  and "plain human sample" in i
                  for i in issues),
              str(issues))


def test_a_fraction_without_a_transformation_is_rejected():
    """Pure samples by definition have no fraction to record. Catching the
    typo at validation stops it becoming a confusing column in the score
    report."""
    entry = generated_sample(ground_truth_ai_fraction="0.5")
    issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
    check("a fraction on a pure sample is rejected",
          any("ground_truth_ai_fraction" in i and "transformation" in i
              for i in issues),
          str(issues))


def test_parse_fraction_round_trips_a_decimal_string():
    """The whole reason the fraction is stored as a string. JSON's float
    type drops precision past the 16th significant digit, and a hybrid
    sample with a real ground truth (e.g. 'exactly one of four sections
    was AI-generated' -> 0.4375 to four places, 0.43749999... in float)
    needs the digit."""
    check("an exact decimal parses",
          corpus_io.parse_fraction("0.4375") == 0.4375,
          str(corpus_io.parse_fraction("0.4375")))
    check("0 parses to 0.0",
          corpus_io.parse_fraction("0") == 0.0,
          str(corpus_io.parse_fraction("0")))
    check("1.0 parses to 1.0",
          corpus_io.parse_fraction("1.0") == 1.0,
          str(corpus_io.parse_fraction("1.0")))


def test_parse_fraction_rejects_a_non_string():
    """JSON happily holds a number. A manifest that came back from a
    different tool with the field as a float would otherwise parse
    correctly and silently lose the precision the string was guarding."""
    for bad in (0.5, 1, None, True, ["0.5"]):
        check("rejects %r" % (bad,),
              corpus_io.parse_fraction(bad) is None,
              str(corpus_io.parse_fraction(bad)))


def test_a_fraction_that_floats_to_one_is_not_treated_as_the_boundary():
    """`float("0.99999999999999999999")` rounds to exactly 1.0 (IEEE-754),
    but the string is a legal, non-boundary value under
    GROUND_TRUTH_AI_FRACTION_RX. The boundary check has to read the string
    exactly (Decimal), not the float parse_fraction() already lost the
    precision on, or a hybrid sample authored a hair below 1.0 gets
    rejected as if it were the redundant fraction=1.0 case."""
    entry = generated_sample(transformation="hybrid",
                             ground_truth_ai_fraction="0.99999999999999999999")
    issues = corpus_io.problems({"samples": [entry]}, ("technical-blog",))
    check("a value that only floats to 1.0 is accepted, not rejected as a "
          "boundary", not issues, str(issues))


def test_by_transformation_reports_flagged_rate_and_mean_ground_truth():
    """The whole point of the transformation axis: a hybrid/humanised
    sample carries a ground-truth AI fraction, and the report has to use
    it, not just repeat the same binary flagged count the label axis
    already gets. Two samples, one the engine flags and one it does not,
    average to a mean ground truth of 0.5 regardless of which one fired."""
    directory = tempfile.mkdtemp(prefix="rabbit-corpus-")
    real_texts_dir = corpus_io.TEXTS_DIR
    corpus_io.TEXTS_DIR = directory
    try:
        flagged_text = ("That's a great question about the rollout that "
                        "happened on 14 March, and here is the answer you "
                        "were looking for.\n")
        clean_text = ("The cluster was retired on a Tuesday. Nobody "
                      "outside the team noticed, which is the outcome "
                      "you want.\n")
        with open(os.path.join(directory, "hybrid-0001.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(flagged_text)
        with open(os.path.join(directory, "hybrid-0002.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(clean_text)
        samples = [
            generated_sample(sid="hybrid-0001", transformation="hybrid",
                             ground_truth_ai_fraction="0.8",
                             sha256=corpus_io.digest(flagged_text)),
            generated_sample(sid="hybrid-0002", transformation="hybrid",
                             ground_truth_ai_fraction="0.2",
                             sha256=corpus_io.digest(clean_text)),
        ]
        out = score.by_transformation(samples, "P0")
        row = out["hybrid"]["generated"]
        check("both hybrid samples are counted", row["n"] == 2, str(row))
        check("only the one carrying a P0 tell is counted flagged",
              row["flagged"] == 1, str(row))
        check("the mean ground truth is the average of the two fractions",
              row["mean_ground_truth"] is not None
              and abs(row["mean_ground_truth"] - 0.5) < 1e-9, str(row))
    finally:
        corpus_io.TEXTS_DIR = real_texts_dir
        shutil.rmtree(directory, ignore_errors=True)


# --------------------------------------------------------------------------
# Runner. Stays at the bottom: main() collects tests off globals(), so anything
# defined below it is invisible to a stdlib run and only pytest would find it.
# Six tests sat under the guard that way.

def main():
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            print(name)
            fn()
    print("\n%d check(s) failed" % len(failures) if failures else "\nall checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
