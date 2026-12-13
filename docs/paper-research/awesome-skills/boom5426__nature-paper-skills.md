# boom5426/nature-paper-skills

URL: https://github.com/boom5426/nature-paper-skills
Commit: c5cfe02
License: Apache-2.0 for code (`LICENSE`, `LICENSE-APACHE`). `skills/core/anti-defensive-writing` is MIT upstream (`UPSTREAM.md`).
Category: Academic Writing & Drafting

## What it is

A large, multi-skill toolkit for Nature-style manuscripts, with about 25 core skills, a figure subsystem with Python and R audit scripts, venue playbooks, install scripts for several hosts, and an eval set. Most of the value for us is in the writing and checking skills under `skills/core/`. The repository is mostly in English with Chinese trigger words in the skill descriptions.

## Worth borrowing

- Claim-to-source verification with a skeptic. A proposer finds a source and quotes the sentence that carries the claim. A second context, which never sees the proposer's reasoning, tries to refute the pair. The default verdict is reject, and no verbatim sentence means no confirmation. The repo reports 55 of 139 proposed sources rejected, none fabricated, with most failures being "real paper, claim absent." Our `paper_check.py --lookup` only asks whether a record exists, and our `review.md` never checks a citation against its sentence. Source: `skills/core/claim-source-verification/SKILL.md`, `references/adversarial-protocol.md`, `references/rejection-taxonomy.md`. The rejection classes (wrong population, not primary but needed, paywalled and unverifiable) are a usable checklist for `related-work.md`.
- Map statistics both ways. Every test the Methods declares must match a reported result, and a declared but unused test comes out of Methods. Source: `skills/core/stats-reporting-audit/SKILL.md`, step 4. We have nothing on statistics.
- Unit of replication. The default `n` is the independent experimental unit, and cells, fields, and repeated readings do not count as independent. This belongs in `skills/rabbit-papers/references/evaluation.md`, which has uncertainty reporting but no unit-of-analysis rule.
- Spin rule for parity words. "Comparable", "matches", and "on par" need an interval narrow against the differences that matter, or the sentence says "no detectable difference" with the interval. Source: `skills/core/anti-defensive-writing/SKILL.md`, "Emphasis is chosen, the record is not."
- Trade-off reporting. A non-winning result is explained only when both sides are measured and reported together. Fits our guardrail 3.

## Anti-slop we are missing

- Elevation frames in scientific prose: "not only X but Y", "in its own right", "not merely". Example I made up: "Choosing experiments is not only a modelling task but a decision problem." Our `patterns.md` has nothing for these. Detectable by regex as candidates. A model must decide whether the sentence raises a point or states one. Source: `skills/core/scientific-prose-style/references/ai-tells.md`, family 2.
- Recap closers that announce significance in a paper. Example I made up: "Together, these results extend our understanding of the pathway." Our #38 covers "In conclusion" and "Ultimately" but not this form. Regex can catch the phrase. Keeping the closer when it adds a conclusion needs a model. Source: `ai-tells.md`, family 4.
- Audit voice in Results. Words such as "locked", "frozen", "hashed", "scored once", "sanity check", "post hoc", and "we first tried" tell a reader about the work's process. Example I made up: "The split was locked before the second run." Regex catches the words. Deciding whether the sentence is process or fact needs a model. Source: `skills/core/anti-defensive-writing/SKILL.md`, "Audit voice."
- Developer voice in a paper. File names, folder paths, and "regenerate and paste" leak the repository into the manuscript. Example I made up: "Results are in `results/`." Regex can flag path shapes. Source: same file, "Developer voice."
- Commitment voice. "Will be released upon acceptance" is a promise, not a fact. Example I made up: "Code will be made available upon publication." Regex can flag the phrases. The venue sometimes requires this wording, so a model has to read the venue rule. Source: same file, "Commitment voice."
- Verdict columns in tables. A "Status" or "Qualification" column that grades each row. Regex can flag the header names. Source: same file, "Self-critical voice."

## Scripts and resources

- `skills/figure/nature-figure/scripts/audit_figure_collisions.py`: checks rendered PDF figures for text collisions. Its exit codes separate PASS, FAIL, ERROR, NOT RUN, and NOT AUDITABLE, so an unchecked figure never reads as clean. Our `paper_check.py --check` exits 1 when a P0 is present and 2 for an unreadable voice file, with no state for a check that did not run. The exit contract is worth copying even if the collision geometry is not.
- `skills/core/citation-verifier/scripts/audit_bib.py`: offline BibTeX audit. It flags the same work under two keys, `% VERIFY` markers, and author concentration. We have no duplicate-key or self-citation check, and `paper_check.py` only flags duplicate labels.
- `skills/core/submission-audit/scripts/check_figure_refs.py`: checks that "Fig. 3a" and "Extended Data" panel references name panels that exist. Our checker resolves `\ref` labels but not panel letters.
- `skills/core/anti-defensive-writing/SKILL.md`, "Detection pass": grep families for each voice. Useful as a starting list for a regex set, after the false-positive work our own engine already did.

## Leave behind

- The Launch principles, V3 (the "发布会原则"). Useful as a checklist, but it is one author's standing instruction and reads as a slogan. Our `review.md` already covers the reader's first-pass test.
- Stacked skill chains that run six or more skills in a fixed order. We prefer one `paper_check.py` run and a gate.
- `install.sh` runs `curl ... | bash` from a raw GitHub URL and resolves the latest commit through the GitHub API. We should not copy this pattern.

## Red flags

No hidden instructions or injection text seen in the files read. Network use, all of it documented:

- `install.sh`: `curl | bash` from `raw.githubusercontent.com` and `api.github.com`, and a tarball download.
- `skills/figure/nature-figure/scripts/generate_openrouter_schematic.py`: sends figure prompts to OpenRouter and fetches returned image URLs. Opt-in, but it sends manuscript content to a third party.
- `skills/optional/reference-audit-guide/scripts/`: queries Crossref and Semantic Scholar with DOIs and titles. Our `--lookup` does the same and says so.

## Read

- `skills/core/anti-defensive-writing/SKILL.md` (full), `skills/core/scientific-prose-style/references/ai-tells.md` (full)
- `skills/core/claim-source-verification/` (SKILL.md first 90 lines, adversarial-protocol and rejection-taxonomy in part)
- `skills/core/stats-reporting-audit/SKILL.md`, `skills/core/data-availability/SKILL.md` (heads only), `skills/core/scientific-prose-style/SKILL.md` (head)
- `README.md` (first 60 lines), `install.sh` (grep for network calls only)
- Script docstrings only: `audit_figure_collisions.py`, `audit_bib.py`, plus the head of `check_figure_refs.py`

Not read: the other core skills, the rest of `anti-defensive-writing/references/worked-examples.md`, the evals, the website, the tests, and the venue templates.

Verdict: high
