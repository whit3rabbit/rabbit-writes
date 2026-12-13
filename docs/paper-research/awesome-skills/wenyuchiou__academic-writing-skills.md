# wenyuchiou/academic-writing-skills

URL: https://github.com/wenyuchiou/academic-writing-skills
Commit: dda8923
License: MIT
Category: Academic Writing & Drafting

## What it is

A large skill set for manuscripts: `academic-writing-skills` (drafting, revision, and cross-file alignment), `paper-review` (reviewer-style critique with optional domain overlays), plus Traditional and Simplified Chinese versions. The English core has about 15 reference files and roughly 30 deterministic audit scripts. I read the English core and `paper-review`. I did not read the Chinese variants, the docs, or the scripts.

## Worth borrowing

- Separate severity, evidence, and status for each issue. Each finding gets scope, severity S0 to S4, evidence (confirmed, probable, unverified), status (open, resolved, waived), and the authority needed. Our review output ranks findings but does not split evidence strength from severity. Source: `references/reviewer-red-team-and-release.md`, "Issue Classification".
- A release gate with a hard rule. Mark a manuscript ready only when open S3 and S4 blockers equal zero and every required source is verified or its limit is stated. A waived issue is reported as waived, never as passed. Source: `references/reviewer-red-team-and-release.md`, "Release Gate".
- A negative-space pass. Ask what the paper fails to show: a question with no answer, a result with no method, a conclusion that leans on absent evidence, a pattern that sampling or measurement could produce. Source: `references/reviewer-red-team-and-release.md`, "Negative-Space Review".
- Claim-citation splitting. Split each sentence into checkable claims. A citation group at the end must support every clause it covers, or the sentence gets split. Script can flag a sentence with two or more clauses and one trailing citation group. Source: `references/prose-and-citation-editing.md`, "Claim-Citation Alignment".
- The comment-scoped rule. A selection limits what may be edited, not what must be read. Verify the exact candidate after the last edit, and invalidate that check if any word changes. Our `revise` mode should use the same rule. Source: `references/comment-scoped-revision.md` and the "Exact-Candidate Procedure" in `prose-and-citation-editing.md`.

## Anti-slop we are missing

- A significant result in one group and not in another, reported as a significant difference. Example: "The effect is significant for men (p < 0.05) but not for women, so the sex gap is significant." Model-judged, but a script can flag "significant" and "not significant" in one paragraph for a model to check. Source: `references/reviewer-red-team-and-release.md`, negative-space list.
- Overclaim verb swaps for inferred findings. "Confirms" to "is consistent with", "proves" to "suggests", "ensures" to "tends to". Check first whether our confidence rules already cover these. Source: `references/banned_words.md`, section 6.
- Mechanistic trigger phrases that invite reviewer pushback. "Isolates the effect", "explains away", "systematic bias", "must, necessarily, invariably". These are a short list a regex can match. Source: `references/banned_words.md`, section 7.
- Weak demonstrative openers: "This ensures", "This enables", "This allows", with no antecedent. Script can match them. Source: `references/banned_words.md`, section 3. I found no bare-"this" rule in our lexicon.
- Procedural "We first / We then / We next" runs. Three in one paragraph is a cue. Script can count them. Source: `references/prose-and-citation-editing.md`, "Sentence-pattern variety".
- Colon lists in prose such as "Three factors: (a)...". Script can match a colon followed by a pattern of enumerators. Source: `references/banned_words.md`, "Colon Lists Inside Prose".

## Scripts and resources

- `references/banned_words.md`: the stock-word list with replacements. Most entries overlap our lexicon. Diff it against `lexicon.json` before adopting anything.
- `references/reviewer-red-team-and-release.md`: short and usable. The issue classification and release gate are the parts to copy.
- `scripts/` (not opened): about 30 audits, including `audit_citations.py` and `audit_prose_patterns.py`. The README lists them. I did not open any.

## Leave behind

- Ceremony. Every check ends with a "functional-completeness retrospective," a "ten-point anti-miss ledger," and a dimension matrix. I saw no test in the files I read that shows these steps change the output. Keep the release gate. Drop the rest.
- The reference files repeat each other. The same rules on comments, claims, and stock phrases appear in three files with different section numbers.
- "Field-native exemptions" for water and hydrology words like "robust" are a good idea for an overlay, not for the base engine. Do not put them in the default lexicon.
- The English core reads well. The Chinese files add language-specific buzzword lists that do not apply to us.

## Red flags

None seen in the files I read. Nothing in them is addressed to an AI reader in a way that asks for action outside the task. The skills say never to infer AI authorship from style, which is the right caution. The paper-review skill runs cross-agent passes through external CLIs (`agy`, `codex`, `claude`, and a `command` runner), which is a real execution surface. I did not read those scripts.

## Read

- skills/academic-writing-skills/SKILL.md
- skills/academic-writing-skills/references/banned_words.md
- skills/academic-writing-skills/references/universal-integrity.md
- skills/academic-writing-skills/references/prose-and-citation-editing.md
- skills/academic-writing-skills/references/reviewer-red-team-and-release.md
- skills/academic-writing-skills/references/comment-scoped-revision.md
- skills/paper-review/SKILL.md

Verdict: medium
