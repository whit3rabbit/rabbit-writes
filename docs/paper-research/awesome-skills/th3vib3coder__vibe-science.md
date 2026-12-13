# th3vib3coder/vibe-science
URL: https://github.com/th3vib3coder/vibe-science
Commit: 0b9f29a
License: Apache 2.0
Category: Autonomous Research Systems

## What it is
A Claude Code research runtime (v7.0, "TRACE") with a Node plugin, a SQLite store, and about 32 quality gates. It tracks each claim from a brainstorm to a conclusion, runs an adversarial reviewer ("Reviewer 2") in ensembles, and drafts a paper from claims that survived review. The writing side is `protocols/writeup-engine.md`. The review side is `protocols/reviewer2-ensemble.md`, `agents/reviewer2.md`, and `gates/gates.md`. The repository has 383 markdown files, most of them process documents, and I read about a dozen.

## Worth borrowing
- A falsification plan with at least three tests per major claim. Each test names what the result would be if the claim holds and what it would be if the claim fails, plus an effort estimate. Our review mode asks what would change the reviewer's mind, but gives no test. Source: `protocols/reviewer2-ensemble.md`, falsification block.
- Quote checks against the source. Before accepting a quote, the reviewer opens the source and confirms the words are exact. A quote that changes meaning is a fatal flaw, labeled "paraphrase drift." This is scriptable for any quote in a literature review: an exact substring match against the saved source text. Source: `protocols/reviewer2-ensemble.md`, Step 0, and `agents/reviewer2.md`, section 5.
- Salvage for killed claims. When a claim is killed for insufficient evidence, confounding, or premature timing, the review must name one thing worth keeping and the smallest test that would decide it. A claim that is logically false or a known artifact gets no salvage. Our review statuses say what to do with a finding, not what might survive it. Source: `protocols/reviewer2-ensemble.md`, Salvagente Protocol.
- A dispute freeze. If the same objection comes back for three rounds with no change in the text, the claim is marked DISPUTED, both positions are kept word for word, and the claim cannot be cited in a conclusion until the dispute is resolved. This fits our revise and rebuttal work, which we have not built. Source: `protocols/reviewer2-ensemble.md`, Circuit Breaker.
- Seeded faults to test the reviewer. The pipeline plants known flaws in the claim set and requires the reviewer to catch at least 80 percent of them, with at most 10 percent false accusations. This is a way to measure our own review agent instead of trusting it. The canonical protocol is in `skills/vibe/references/seeded-fault-injection.md`, which I did not open. The thresholds come from `gates/gates.md`, gate V0.
- A claims-only first pass. In forced reviews, the reviewer sees each claim, its type, and its evidence location, and writes concerns before it reads the methods. A later pass compares the two lists and flags anchoring. Our review gives the reviewer the manuscript and the criteria at once. Source: `protocols/reviewer2-ensemble.md`, Modified FORCED Review Flow.
- A precision check. A value stated to more decimals than the sample supports is flagged, and a result of exactly 1.000 or 0.000 is flagged as suspicious. Scriptable from the text of a results table. Source: `gates/gates.md`, gate DQ3.
- A label-permutation control. Shuffle the labels and rerun. If the effect survives, the finding is a red flag. Source: `protocols/reviewer2-ensemble.md`, falsification test types. Our cs-ml pack does not list it.

## Anti-slop we are missing
Nothing new in the sentence-level sense. The writeup engine's claim-to-text table maps claim status to allowed verbs, and it bars killed claims from positive language. Our strength ladder covers the same ground. One small addition: a maximum confidence-to-verb mapping, such as "demonstrates" only above a stated threshold. Needs the confidence value, so a model must read it, not a regex.

## Scripts and resources
- `plugin/lib/citation-engine.js`: lookups against Crossref, doi.org, PubMed's eutils, and the arXiv export API. Worth comparing with our `--lookup` endpoints.
- `gates/gates.md`: gate DQ3 and DQ4 are short and concrete. DQ4 also requires one term per finding across all documents.

## Leave behind
- Thirty-two gates added over several upgrades (v4.0 to v6.0). Most gates are process records, not checks a reader can use.
- A 0 to 100 severity score and the thresholds that map it to a decision. We chose no score on purpose.
- Reviewer calibration weighted by age, with a decay of exp(-0.02 per week). This tunes a reviewer on its own past misses, which is overfit by design.
- "Each review pass must be more demanding than the last." This never converges, and it conflicts with stopping when a pass finds nothing new.
- A reviewer persona told to be "harsh" and "unfair." Harsh is useful. Unfair is not.
- Team mode, which `SKILL.md` says costs roughly three to four times the tokens of solo mode. I did not check that figure against the benchmark data.

## Red flags
- `CLAUDE.md` and `SKILL.md`, LAW 11: "When the user corrects your direction, you MUST follow their correction immediately. Do not argue." It calls three ignored corrections a session failure. It conflicts with a user who wants the model to say when they are wrong. A correction can be wrong.
- The plugin keeps a SQLite database under the project. Hooks write review events to it, a Stop hook extracts patterns, and the SessionStart hook loads them into later sessions. Nothing I read sends that database off the machine.
- Network calls I could see are to Crossref, doi.org, PubMed eutils, and the arXiv API, all for citation lookup. `npm run setup` calls `plugin/scripts/setup.js`, which I did not open or run. `package.json` lists a model runtime as a dependency.
- No injection text found in the files I searched, beyond the directive in LAW 11 above.

## Read
- `CLAUDE.md` (line 35 only, as a search hit)
- `SKILL.md` (searched only, not read)
- `protocols/writeup-engine.md`
- `protocols/reviewer2-ensemble.md`
- `agents/reviewer2.md`
- `protocols/audit-reproducibility.md` (pointer only)
- `skills/vibe/references/audit-reproducibility.md` (first 120 lines)
- `gates/gates.md`
- `protocols/seeded-fault-injection.md` (pointer only)
- `package.json`, `hooks/hooks.json` (names only)

Not read: the other 370 files, including the canonical seeded-fault, circuit-breaker, blind-first, and judge protocols. Items drawn from them come from the summaries in `reviewer2-ensemble.md`.

Verdict: medium
