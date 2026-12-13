# yzy1996/english-writing

URL: https://github.com/yzy1996/english-writing
Commit: b84f1bc
License: none (no license file)
Category: Academic Writing & Drafting

## What it is

A phrase bank for English CS and ML papers. It lists vocabulary, connectors, and sentence templates by paper section (abstract, introduction, method, experiments, rebuttal), plus one Claude skill, `academic-paper-polish`, that points the agent at those files. The README and the section files are mostly Chinese notes around English examples. The section files are drafts with some typos.

## Worth borrowing

- Nothing structural. The skill's workflow (identify the section, diagnose, offer two or three alternatives, explain the nuance) is close to our `revise` and `audit` modes. Source: `skills/academic-paper-polish/SKILL.md`, "Workflow."
- The rebuttal response taxonomy (novelty, missing baselines, missing ablations, unclear writing, polite disagreement, efficiency, commitments to revise). It is the first thing an author needs for a rebuttal, which `rabbit-papers` defers. Keep it on the list for later. Source: `8-Rebuttal.md`.

## Anti-slop we are missing

Checked against the engine's lexicon with a substring search of `skills/rabbit-writes`. These phrases appear in this repo's bank and are absent from our lexicon and catalog:

- "tremendous" (as in "has enjoyed tremendous growth," `references/section-phrases.md`, Introduction paragraph 1). Candidate for tier 2 or a cluster rule, not tier 1.
- "phenomenal" and "seminal" (`references/vocabulary.md`, positive-evaluation tables). The author marks "phenomenal success" as "use sparingly." Candidates for tier 2.
- "wealth of" and "explosion of," as in "We are witnessing an explosion of neural implicit representations." This is a throat-clearing opener, a close relative of our pattern 21. Candidate for the opener regex.
- "rapid advancement of," as in "Despite the rapid advancement of semantic discovery." Throat-clearing opener.
- "one step closer" and "We hope that this work brings us one step closer." Check first whether our future-narrative closer pattern (#47) already matches it. I did not test the regex.
- Rebuttal flattery such as "We thank the reviewer for the thoughtful and constructive feedback" and "We appreciate the reviewer's insightful comments." Our sycophancy pattern (#2) covers chat praise, but not rebuttal openers. Rebuttal is deferred, so note it for later.

Already covered: "insightful" and "plethora" are in our lexicon.

## Scripts and resources

None. Everything in the repo is markdown, JSON for the plugin manifest, or a PDF.

## Leave behind

- The repo is a source of the tells we flag. "Recently, X has achieved great empirical success," "Despite the rapid advancement of," "We are witnessing an explosion of," and "Extensive experiments demonstrate that" are presented as models to copy. Do not add any of these to a default draft or template.
- The abstract closing template in `references/section-phrases.md` ("Experiments show that our proposed framework significantly outperforms SOTA methods") uses "significantly" with no number. Our `forms/abstract.md` already says the numbers and their uncertainty belong in the results slot.
- The `ai-polish.md` prompts ask an AI to make text more "academic" and "precise" without a source or a constraint. Our voice-profile approach is the opposite, so do not borrow the prompts.
- "Nature (2024) recommended template" is attributed to Nature's guidance. I did not check the source, so I do not rely on it.
- Typos in the section files ("dufficult," "realscenes," "photo- realistic") show the bank has not been proofread, which matters when the bank is meant as a model for prose.
- Named third-party tools (GPT Academic, a GPT Store assistant, a search engine) are advertised with no caveat on data handling.
- The vocabulary table recommends "leverage," "streamline," and "harness," which our tier 1 and tier 2 lists already flag. The repo's own notes say "use sparingly" only for a few entries.

## Red flags

None seen in the skill or the plugin manifest. The skill has no text addressed to an AI reader beyond its own workflow. The repo also ships a third-party PDF (`关于读论文/How to Read a Paper.pdf`). I did not open it, and we should not redistribute it.

## Read

- README.md (full)
- skills/academic-paper-polish/SKILL.md (full)
- skills/academic-paper-polish/references/ai-polish.md (full)
- skills/academic-paper-polish/references/vocabulary.md (full)
- skills/academic-paper-polish/references/section-phrases.md (full)
- 1-Abstract.md (full)
- 8-Rebuttal.md (full)
- .claude-plugin/plugin.json (full)

Verdict: low
