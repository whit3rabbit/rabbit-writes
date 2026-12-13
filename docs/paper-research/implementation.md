# What to implement from awesome-academic-skills

Source list: [O0000-code/awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills), read on 2026-12-13. It links 216 repositories. 214 cloned and 2 are gone (`snl-ucsb/paper-writing-skill`, `jaechang-hits/SciAgent-Skills`). One writeup per repository sits in [awesome-skills/](awesome-skills/INDEX.md).

## Status

- Done in 11570d9: steps 1 and 2 of the suggested order, the meaning drift guard.
- Done after it: every item below except three. The checks are calibrated on the 19-paper corpus, and `skills/rabbit-papers/CLAUDE.md` records the counts.
- The five vocabulary words are in lexicon 9. No corpus contains them, so they catch nothing measured yet.
- Not done, on purpose: a Chinese lexicon is a separate project.
- Built but not measured: the trigger cases under `evals/` have never had a full run, and the review pass is not part of the seeded benchmark.

## Bottom line

Most of the list is generic. The reviewers rated 7 repositories high, 62 medium, 134 low, and 11 none.

The best result is not a new word list. The probes that the reviews prompted show that our revision guard passes a reversed claim. Fix that first, then add the arithmetic and reference checks to `rabbit-papers`. Adding slop phrases comes last, because the candidates have almost no evidence behind them.

## How far to trust this

- 29 Haiku agents wrote the reviews. Each read about 8 files per repository, not the whole repository. Each writeup lists what it opened.
- I ran the probes in the next section against our code.
- I checked that the third-party files cited below exist and mention the idea. I did not run any of their code.
- Every other statement about a third-party repository is the reviewer's report.
- At least one reviewer claim about our own code was wrong: `--lookup` already compares title, year, and first author. Check a writeup's "we lack this" line before acting on it.

## Gaps measured in our code

| Probe | Result |
|---|---|
| `verify.py`: "may not reduce error in adults" to "reduces error" | passes |
| `verify.py`: "did not reduce" to "reduced" | passes |
| `verify.py`: "is associated with" to "causes" | passes |
| `paper_check.py --against` on the first pair, as `.tex` | 0 findings |
| `paper_check.py` on a `.tex` with `p = 0.000`, an odds ratio outside its own interval, a causal verb on a survey, undefined acronyms, and a hedge that the abstract has and the body drops | 0 findings |
| Academic scan of 64 lines of candidate slop | 1 phrase flagged |
| Bare `TODO` and `TBD`, `[derived: ...]`, a duplicated paragraph, "padded to reach length" | silent |

## P0: stop meaning drift

`rabbit-papers` guardrail 2 says claim strength and scope never change silently. Nothing enforces it. `check_against` counts citations, labels, equations, and numbers only.

The model rewrite path has the same hole. `gate()` in [rewrite.py](../../skills/rabbit-writes/scripts/rwlib/rewrite.py) relies on `verify.validate`, and `GUIDANCE["clarity"]` tells the model to "Cut the hedge". I read this from the code and did not run it with a model.

Build:

1. `rwlib/drift.py`, a pure function over two passages. Count negators, modal and hedge words, causal verbs, and restrictors such as "only" and "some".
2. In the rewrite gate, reject a candidate that changes those counts. Exempt words inside the flagged span, so that a `negation-runway` fix still passes.
3. In `--against`, pair changed sentences with `difflib` and report each drifted pair as P1 with both sentences. A whole-document count would miss two swaps that cancel.
4. In `verify.py`, report only. It decides whether `--apply-safe` writes at all, and voice conversion changes these words for good reasons.
5. Reword the `clarity` guidance to "Say it in fewer words. Keep every hedge and negation."

Test: the three `verify.py` probe pairs raise findings, and an existing negation-runway rewrite still passes.

Size: medium. Ideas from [paperspine](awesome-skills/wubing2023__paperspine.md) (drift counts that must read zero), [humanizer](awesome-skills/blader__humanizer.md) (count hedges before and after), and [academic-research-skills](awesome-skills/Imbad0202__academic-research-skills.md) (protected hedges, ideas only).

## P1: mechanical checks for `paper_check.py`

Each needs a calibration run on `docs/academic-corpus/` before it gets a priority. That corpus has no tables, so table checks need their own fixtures.

| Check | Priority | Size | Idea from |
|---|---|---|---|
| `p = 0.000`, or `p` above 1 | P1 | small | [ai-research-army](awesome-skills/terryfyl__ai-research-army.md) |
| Ratio estimate outside its own interval | P1 | small | same |
| Interval crosses the null while `p` is below 0.05 | P2 | small | same |
| Duplicated paragraph, by exact hash | P1 | small | [skill-deslop](awesome-skills/stephenturner__skill-deslop.md) |
| Bare `TODO`, `TBD`, `TK` in prose, outside tables | P1 | small | [lecture-to-notes](awesome-skills/ysyecust__lecture-to-notes.md) |
| Acronym used before definition, defined twice, or given two expansions | P2 | medium | [ageaf](awesome-skills/onireimu__ageaf.md) |
| Hedge present in an abstract claim and absent from the matching body claim, and the reverse | P2 | medium | [academic-research-skills](awesome-skills/Imbad0202__academic-research-skills.md) |
| Numbers in prose against table cells | P2 | medium | [flonat-research](awesome-skills/flonat__flonat-research.md) |

## P1: make `--lookup` catch bad references

The current lookup compares title, year, and first author. It has no retraction check, so a retracted paper reads as `found`.

- **Retraction:** Query Crossref with `filter=updates:{doi}` and look for `update-to` entries of type `retraction`. The Crossref docs describe both. This costs one request per DOI and sends nothing new. A failed request stays `unknown`. Idea from [alterlab](awesome-skills/alterlab-ieu__alterlab-academic-skills.md).
- **Author list:** Compare the author count and order, not only the first name. Idea from [nature-skills](awesome-skills/Yuan1z0825__nature-skills.md).
- **Preprint with a published version:** Report it for the author to decide. Idea from [flonat-research](awesome-skills/flonat__flonat-research.md).

Size: small to medium.

## P1: check the claim against the source

`found` says a record exists. It never says the source supports the sentence. This is the largest gap, and a script settles only part of it.

- In `review.md`, add a procedure: for each citation that a claim depends on, quote the source sentence that carries the claim. No quote means not confirmed. The default verdict is reject. See [nature-paper-skills](awesome-skills/boom5426__nature-paper-skills.md).
- Keep three verdicts apart: contradicted, not supported, and could not read the source. See [claude-code-my-workflow](awesome-skills/pedrohcgs__claude-code-my-workflow.md).
- Add a script step that confirms each quote appears in the extracted source text. `rabbit-reads` already extracts text. See [diogenes](awesome-skills/diogenes-project__diogenes.md) (GPL, ideas only).
- After the review, reopen the paper and drop any finding that the text does not confirm. See [AI-research-feedback](awesome-skills/claesbackman__AI-research-feedback.md).
- Give each major objection a "what would change my mind" line. See [econ-phd workflow](awesome-skills/saptarsibhowmick__claude-workflow-for-econ-phd.md).

Size: small for the prose, medium for the quote check.

## P2: additions to the paper references

These are prose edits, one or two lines each.

| File | Add | Idea from |
|---|---|---|
| `evaluation.md` | A floor baseline: random, majority class, or a simple statistic | [academic-skills](awesome-skills/voidful__academic-skills.md) |
| `evaluation.md` | Name the unit of replication. Repeated readings are not independent samples | [nature-paper-skills](awesome-skills/boom5426__nature-paper-skills.md) |
| `evaluation.md` | Never mix numbers from different splits or protocols in one table | [gaussian-skills](awesome-skills/jaccen__awesome-gaussian-skills.md) |
| `argument.md` | Ground truth caps the claim: real data, proxy, or simulation | [nano-scientist](awesome-skills/ai4scientist__nano-scientist.md) |
| `argument.md` | A "verified by, on date" column that a model cannot fill alone | [claude-scientific-writer](awesome-skills/k-dense-ai__claude-scientific-writer.md) |
| `method.md` | "Standard settings" and "following prior work" do not specify a value | [paper2code](awesome-skills/prathamlearnstocode__paper2code.md) |
| `packs/cs-ml.md` | A double-blind leak list: author fields, home paths, "our previous work", PDF metadata | [scholar-kit](awesome-skills/yy__scholar-kit.md), [automcm-pro](awesome-skills/realseaberry__automcm-pro.md) |

The leak list can become a check behind an explicit anonymity flag. For rebuttal letters, which we defer, start from [dr-cook](awesome-skills/wen-chen__dr-cook.md) (accept, partly accept, or rebut each point).

## Anti-slop: what we miss and what to leave alone

I counted candidates in our two human corpora: 19 published papers and 100 READMEs.

**Do not add these.** Human writers use them.

| Phrase | Papers with a hit | READMEs with a hit |
|---|---|---|
| "future research should" | 6 of 19 | 0 |
| "highlight the importance" | 5 of 19 | 0 |
| "in the context of" | 4 of 19 | 0 |
| "taken together" | 3 of 19 | 0 |
| "curated" | 0 | 22 of 100 |

**Cheap to add, unproven as a slop signal.** These had zero hits in both human corpora. They also had zero hits in our 30 generated samples, so nothing shows that they catch machine text.

- Wordiness, for `clarity_phrases`: "for the purpose of", "at the present time", "in spite of the fact that", "it should be noted", "it can be seen that", "in this regard". Add these as plain editing wins.
- Light verb plus noun: "performed an analysis of", "conducted an evaluation of". One regex.
- Vocabulary: "groundbreaking", "commendable", "intricately", "tremendous", "phenomenal". Wait for a generated sample that contains them.

**Worth prototyping as checks, not phrases.**

- **Process residue in a deliverable:** "Verified:", "[derived: ...]", "per the supplied notes", "Unit U017", "padded to reach length". This is close to a fingerprint and probably the best anti-slop find. From [life-sciences](awesome-skills/anthropics__life-sciences.md) (no license), [paperspine](awesome-skills/wubing2023__paperspine.md), and [research-units](awesome-skills/willoscar__research-units-pipeline-skills.md).
- **Abstract with no result statement:** No "we found" or "we show" anywhere. From [sciwrite](awesome-skills/labarba__sciwrite.md).
- **Narrating the document:** "The table below presents". From [humanizer](awesome-skills/blader__humanizer.md).

**Two edits to the rewrite path.**

- Add a never-inject list: no invented experience, stakes, contrarian takes, or specifics. From [avoid-ai-writing](awesome-skills/conorbronsdon__avoid-ai-writing.md).
- Change the `transition-stack` guidance. Cutting an opener must keep the logical link. From [humanizer_academic](awesome-skills/matsuikentaro1__humanizer_academic.md).

Several Chinese repositories show one real gap: we have no Chinese lexicon. That is a separate product decision.

## Testing and process

- **Seed defects into a real paper** and measure what the checker and the review pass catch, with decoys that must not fire. We already do this for `validate.py`. From [sciwrite](awesome-skills/labarba__sciwrite.md) and [claude-code-my-workflow](awesome-skills/pedrohcgs__claude-code-my-workflow.md).
- **Near-miss trigger prompts** for our skills, each naming the skill that should load instead. From [fiftyone-skills](awesome-skills/voxel51__fiftyone-skills.md).
- **Put a file hash in `--json` output**, so that an old pass cannot stand for an edited paper. From [deeppapernote](awesome-skills/917dhj__deeppapernote.md) and [mathmodel-skill](awesome-skills/yushui2022__mathmodel-skill.md).

## Do not copy

- Detector evasion. Several "humanizer" repositories aim at lowering detector scores.
- [mean-reviewer-skill](awesome-skills/xz-liu__mean-reviewer-skill.md). Its `SKILL.md` tells the model to invent a plausible paper and to plant hidden markers. I read those lines. Its license also forbids reuse.
- [ai-peer-review-skill](awesome-skills/alexwortega__ai-peer-review-skill.md). `spawn_reviewers.py` uses `--dangerously-skip-permissions` for reviewers that read untrusted papers.
- Installers that pipe `curl` into a shell, Sci-Hub fallbacks, simulated review panels with scores, and pipelines that load thousands of lines on every run.

## Licenses

Take ideas and write our own text and code. Copy nothing from a repository with no license, a GPL license, or a NonCommercial license.

| Terms | Cited repositories |
|---|---|
| Ideas only | Imbad0202 (CC BY-NC), diogenes and lecture-to-notes (GPL), mean-reviewer (all rights reserved), anthropics/life-sciences (no license file) |
| Permissive, notice required if copied | the MIT and Apache-2.0 repositories above, sciwrite (CC BY) |

Commits and license files for every repository are in each writeup and the [index](awesome-skills/INDEX.md).

## Suggested order

1. Commit the current `rabbit-papers` work, so that each change below diffs cleanly.
2. Meaning drift guard.
3. Retraction check in `--lookup`.
4. The small `paper_check.py` checks, each calibrated.
5. Claim-to-source procedure in `review.md`, then the quote check.
6. Reference file lines.
7. Lexicon additions last. Each one bumps the lexicon version, so update `PROOF.md` and run `scripts/validate.py`.
