# jamditis/claude-skills-journalism

URL: https://github.com/jamditis/claude-skills-journalism
Commit: a357198
License: MIT (LICENSE file, Copyright 2025 Joe Amditis)
Category: Discipline-Specific Packs

## What it is

A large plugin of skills for newsrooms and general tooling: fact checking, FOIA requests, source verification, newsletters, plus developer and security toolkits. Its de-AI content is one skill, `ai-writing-detox`, with a companion hook (`hooks/ai-slop-detector.md`) and a reference on what to do when polished output hides weak intent. The web-design guardrail file is a separate, design-only list.

## Worth borrowing

- Correction and incident writeups lead with what the audience received. The order is the published wrong wording, then the source record, then the correction, and only after that any cause. Speculative cause analysis stays separate from the correction. Why it helps us: `rabbit-writes` already names incident writeups as a target, and this is a concrete order for them. Source: `journalism-core/skills/ai-writing-detox/references/slop-era-principles.md` ("Report editorial observations before interpretations").
- Fix the source of a repeated defect rather than patching each instance. A recurring edit points at a template or style guide. Why: a defect repeated across many stories is cheaper to fix in the template, and our scans only see the file they are given. Source: same file, "Fix the source of repeated defects".
- Ask whether the reader can recover the intent before any style check. The file says polished wording can hide a missing purpose, so the first question is what decision the text supports. Why: our deletion test asks what a sentence adds, which is close, but nothing asks what decision the text supports. Source: same file, "Recover the intent".
- A severity policy for the warning hook. Only high and medium items are reported, and low items are mentioned only when several cluster. Why: we already have P0 to P2, so this is a confirmation, not a new idea. Source: `hooks/ai-slop-detector.md` ("Severity levels").

## Anti-slop we are missing

- Noun stacking in technical prose. Example I made up: "production-ready deployment system infrastructure." A regex can find a run of three or more hyphenated or unhyphenated modifiers before a noun. Needs a script, plus a model to judge whether the stack is ambiguous. Source: `journalism-core/skills/ai-writing-detox/SKILL.md` ("Red flags in technical/analysis writing").
- Circular definitions. Example I made up: "The system enables users to use the functionality." A model has to read the sentence, though a phrase list for "enables users to use" catches some cases. Source: same section.
- Inflated news adjectives. "Bombshell," "major milestone," and "groundbreaking investigation" in a news context. Our significance-inflation item covers the general pattern, but a journalism word list would add these exact terms. Source: same file, "Inflated claims in reporting".
- Sentence starters "So," "Well," "Basically," "Essentially," and sentence endings "right?" and "you know?" Our fake-candid openers item may cover the starters, so check before adding. Source: same file, "Banned structures".

## Scripts and resources

- `journalism-core/skills/ai-writing-detox/references/slop-era-principles.md`: the most useful file here. Read the correction-order section and the review questions.
- `journalism-core/skills/ai-writing-detox/SKILL.md`: a substitution table of plain replacements ("in order to" to "to", "prior to" to "before"). Most of these are in our clarity lists already.

## Leave behind

- Most banned words are outright bans with a "delete entirely" rule. Our approach scores density in tiers, which fits a voice profile better. A word such as "rich" is only bad as a modifier, and a ban cannot tell.
- The AP rule for "over" versus "more than" is a house style. It does not carry over to our general writing.
- The skill says the X-not-Y construction is "the dominant 2025-2026 ChatGPT/Claude rhetorical signature." That is an unsourced claim. We should not repeat it.
- The file recommends semicolons as a replacement for em dashes. Our voice rules forbid semicolons in repo prose, so that advice conflicts with our rules.
- The hook's output uses a warning emoji. Our rules forbid emojis in prose output.
- The web-design guardrail list is design-only. Its useful point is that an automated lint "will produce false positives," which our scan already says.
- The sources in `slop-era-principles.md` are blog posts. I did not open them, so I cannot confirm what they say.

## Red flags

None seen in the files I read. The examples name a fictional person, which is an example and not an instruction. The hook asks the writer to revise, and it does not ask the agent to act on content outside the task.

## Read

- `journalism-core/skills/ai-writing-detox/SKILL.md` (full)
- `journalism-core/skills/ai-writing-detox/references/slop-era-principles.md` (full)
- `hooks/ai-slop-detector.md` (full)
- `web-design-picker/references/anti-slop-guardrails.md` (full)
- A regex scan of all markdown for de-AI terms. `ai-writing-detox` had the most matches (14). The next hits were the hook, the design guardrail file, and the CHANGELOG

I did not open the other journalism skills or the security and developer toolkits.

Verdict: low
