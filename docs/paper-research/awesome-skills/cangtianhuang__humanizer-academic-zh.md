# cangtianhuang/humanizer-academic-zh

URL: https://github.com/cangtianhuang/humanizer-academic-zh
Commit: 9a30ac3
License: MIT (per batch list, LICENSE file present but not opened)
Category: Writing Quality & De-AI
Language: Chinese (thesis body text)

## What it is

A Chinese-language rule set for polishing graduate thesis prose. It holds 25 numbered patterns, grouped as expression, language, style, filler, and chat residue. The same rules ship twice: `SKILL.md` with Claude Code frontmatter and `SYSTEM_PROMPT.md` as a plain system prompt. There are no scripts, checker, or test data.

## Worth borrowing

- **Keep-if-natural exit on each vocabulary hit.** SKILL.md section 10 says a word hit is not a replacement, and the phrase stays when it is accurate in context. We could put this line in the rewrite prompt in `rabbit-rewrites`, so the model does not swap every flagged word. Our scanner already scores tier-3 words only at density, so this is a prompt-side rule, not a scanner change.
- **Do not cut connectives that carry logic.** SKILL.md "表达质感" and item 21 warn that a mechanical deletion pass leaves text stiff and that particles, modifiers, and linking words can carry meaning. For the rewrite path this is a guard against over-deletion. Our deletion test may already cover it, but I could not see the pattern text in `ours.md`, only the headers, so check before adding.
- **Framework-first paragraph openers (item 2).** Paragraphs that open with "based on [theory]" are a template. Moving the theory name later and leading with the object is a concrete fix. See the first missing item below.

## Anti-slop we are missing

- **Framework-first paragraph openers.** A paragraph that starts "Drawing on institutional theory, ..." or "Grounded in X, ..." on most paragraphs. Made-up example: "Drawing on diffusion theory, the section examines three adopters." Scanner: a regex on paragraph-initial words such as "Drawing on", "Grounded in", "Building on", "Informed by", plus "theory" or "framework" in the same sentence. Only a model reading tells a real framework opener from a needed one. Source: SKILL.md item 2.
- **False range.** "From the basics to the cutting edge" where the two ends do not sit on one scale. Made-up example: "from data collection to the future of AI." Scanner: the shape is detectable, the mismatch is not. Needs a model read. Source: item 16. Not in our 63-entry list.
- **Fake-depth reporting verbs.** Sentences whose main verb is "highlights", "reflects", or "demonstrates" and that repeat the previous sentence's content. Source: item 6, Chinese equivalents. Our tier lists have "showcase" but not "highlight" or "reflect". Scanner: density only, since these are common words and would false-positive alone.

Not new: summary endings (our #38), template problem framing (probably #22, check the text), rule of three (#51), filler phrases (clarity phrases), and hedge stacks (#41).

## Scripts and resources

None.

## Leave behind

- Most of the content is Chinese-only: the vocabulary tables (item 10), the 「依据XX理论」 opener, and the 「此案例印证了」 closer. These carry no meaning in English. Chinese-only, not for us.
- Two items are unsupported. The README says the rules come from "AIGC detector statistical logic" and that the set is "fast and token-cheap." The repo has no data, no measurement, and no detector run behind either claim.
- SKILL.md and SYSTEM_PROMPT.md are the same rules in two copies. They will drift.
- Advice conflicts. Item 22 cuts hedges, while the academic-caution line keeps them. The rules give no way to choose.
- No way to check a result. Prompt-only, no before and after text, no regression set.

## Red flags

None seen. The README gives human installer commands (`npx skills add`, a `curl` to a raw GitHub file). Those are for people, not an AI reader, and the files contain no text that addresses a model.

## Read

- README.md (full)
- SKILL.md (full)
- SYSTEM_PROMPT.md (full)

Verdict: low
