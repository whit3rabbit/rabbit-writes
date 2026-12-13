# kangning-huang/science_narrative_skills

URL: https://github.com/kangning-huang/science_narrative_skills
Commit: db67295
License: none. No license file, so default copyright applies and nothing here is copied.
Category: Writing Quality & De-AI

## What it is

Two critique skills, English and Chinese, that apply Randy Olson's And-But-Therefore (ABT) framework to the introductions and abstracts of research proposals and papers in environmental and urban climate science. Each skill grades issues as fatal, significant, or minor, checks citations through web search, and critiques without rewriting. The repo also ships platform configs for a dozen hosts. It is a review tool, not a de-AI tool.

## Worth borrowing

- A method swap test. references/proposal-criteria.md asks whether the proposed methods would answer a different question equally well, and says yes means the alignment is weak. Our argument.md has a claim and evidence map and a portability test for paragraphs, but no test that asks whether a method is tied to its gap. Fits as a check in method.md or argument.md.
- A one-sentence contract for plan mode. The same file asks the author to complete "Because [GAP], we will [METHOD], which will reveal [OUTCOME]". If it cannot be completed, the plan has a missing link. Fits rabbit-papers plan step 2.
- A gap that is too weak. references/paper-criteria.md marks "Few studies have examined X" as weak and says quantity is not a gap. The Chinese SKILL.md flags the same thing as "研究较少" (few studies). Scriptable as a P2 surface for the introduction. Fits introduction.md, next to the gap sentence check.
- A test for the lit review. SKILL.md asks whether the gap could have been stated before the literature review. If yes, the review is not earning its place. Fits introduction.md, which already has the reverse chain.
- Over-reliance on the author's own work. proposal-criteria.md lists over-citing the PI's own work without broader context as a fatal flaw. Our review.md has no self-citation check. A count of self-citations against the bib file would be scriptable, but I would keep it a reviewer question.

## Anti-slop we are missing

Nothing new. The repo does not address generated prose. Its problems are structural and about argument quality.

## Scripts and resources

- None in the repo.
- The ABT check lists in references/paper-criteria.md and proposal-criteria.md are the useful part. The Chinese versions carry the same checks.

## Leave behind

- Venue citation counts stated as numbers with no source: "Nature/Science: 5-8", "NSFC proposals: 15-25 references". Our rule is never to answer venue rules from memory (rabbit-papers guardrail 5). Drop these.
- Field calibration names works as essential (Oke, and Stewart and Oke on local climate zones) and says common fatal flaws without citation. Opinion, not a finding.
- README says the skills are "tested with" LLaMA, Mistral, Phi, DeepSeek, and Yi. The repo holds no test artifacts for that claim.
- The Chinese version's NSFC section layout (立项依据 and similar) is venue-specific. Venue rules outrank the skill anyway.

## Red flags

None seen in the files I read. Install steps are curl commands that write skill files into ~/.claude/skills and ~/.codex/skills from raw GitHub URLs with no checksum. They run nothing. The .skill files are archives I did not open, per the rule against reading downloads as code. Their contents are not verified.

## Read

- README.md
- abt-narrative-critique/SKILL.md
- abt-narrative-critique/references/paper-criteria.md
- abt-narrative-critique/references/proposal-criteria.md
- platforms/generic/system-prompt.md
- abt-narrative-critique-zh/SKILL.md

Not read: the Chinese criteria files, the platform configs for ChatGPT, Gemini, Copilot, Cursor, Windsurf, and Qwen, MARKETPLACE.md, the plugin manifests, and the two .skill archives (not opened).

Verdict: low

Best single idea: a method swap test, asking whether the methods would answer a different question equally well, added to the paper argument checks.
