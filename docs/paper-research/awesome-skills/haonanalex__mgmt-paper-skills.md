# haonanalex/mgmt-paper-skills

URL: https://github.com/haonanalex/mgmt-paper-skills
Commit: 971d2f5
License: Apache-2.0 (LICENSE file)
Category: Skill Suites

## What it is

A bilingual (Chinese and English) suite of about two dozen skill directories for management and economics research. Some are writing skills and some are MCP adapters for local Python, Stata, SPSS, and academic search. Its writing skill targets Chinese economics and management journals and uses GB/T 7714 citations.

## Worth borrowing

- Cap contributions at two or three, and separate theory contributions from empirical ones. Source: `mgmt-paper-writing/references/common-mistakes.md`, section 1. A long contribution list dilutes the one that matters. Our `introduction.md` asks for checkable contributions but sets no count.
- State the identification strategy in one sentence in the introduction. Source: same file, section 1. A reader should not reach the method section to learn how the causal claim is earned. Our `introduction.md` has no slot for it. Most useful in an econ field pack, which we do not have.
- Split the simulated review into named roles (theory, methods, empirical, managerial relevance, skeptic), each with its own concerns, before the editor decides. Source: `mgmt-paper-reviewer-simulation/SKILL.md`, workflow steps 1 to 3. Our `review.md` runs one pass over six checks. The role split is the idea, and it is modest.
- For a large revision, order the passes: contribution and theory first, then method and evidence, then writing, tables, and the package. Source: same file, workflow step 5. Our `revise` mode runs one pass and then the guard.
- Pre-submission gate for anonymity: no author identifiers, no self-citation in the first person, and stable supplement labels. Source: `mgmt-paper-style-benchmark/references/formatting-gates.md`. Our `packs/cs-ml.md` tells the author to check for these, and says the checker does not look for them. `SOURCES.md` lists anonymity checks as deferred. This is a real gap.

## Anti-slop we are missing

- Generic policy closers with no object, tool, or magnitude. Example I made up: "Regulators should strengthen oversight and improve governance." A script can catch the stock verb and object pairs, but not whether a recommendation names a tool. Partly covered by pattern 47 (future-narrative closers), which does not target recommendations. Source: `mgmt-paper-writing/references/common-mistakes.md`, section 5.
- Findings stretched past the sample. Example I made up: "These results hold for all firms in the economy." Only a model reading can judge whether the sample supports the sentence. Source: same file, section 5, item 2.

## Scripts and resources

None that I opened. The README mentions `scripts/validate_workspace.py`, which I did not read.

## Leave behind

- The badge claims "22 suites passing." I did not run the tests, so this is unverified.
- Journal taste profiles (AMJ, ASQ, SMJ, and others) are stated from the model's own knowledge in `SKILL.md`. The file itself says to check the official guidelines. Our guardrail 5 already requires the venue's current rules.
- Chinese-only and not carried over to English: the GB/T 7714 citation format, the six-journal Chinese profile, and the policy-background and mechanism-channel conventions of Chinese economics papers.

## Red flags

None seen in the files I read. The README says `install.sh` symlinks every skill into `~/.codex/skills` and `~/.claude/skills` and installs MCP modules in editable mode. I did not open the script or the MCP adapters (`cn-academic-search`, `cn-finance-data`, `nsfc`), so their network behavior is unchecked.

## Read

- `README.md` (first 50 lines)
- `LICENSE` (first lines)
- `mgmt-paper-writing/SKILL.md`
- `mgmt-paper-writing/references/common-mistakes.md`
- `mgmt-paper-style-benchmark/SKILL.md`
- `mgmt-paper-style-benchmark/references/style-dimensions.md`
- `mgmt-paper-style-benchmark/references/formatting-gates.md`
- `mgmt-paper-reviewer-simulation/SKILL.md`

Verdict: low
