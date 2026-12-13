# zsyggg/paper-craft-skills

URL: https://github.com/zsyggg/paper-craft-skills
Commit: 3be47a2
License: none (no license file, so default copyright applies and nothing here is copied)
Category: Figures & Visualization

## What it is

Three skills that turn one paper into output: `paper-comic` (method figures and sketchnotes), `paper-deck` (an image-based slide deck with PPTX and PDF export), and `paper-analyzer` (a long HTML article with formulas and a code cross-reference). Styles are chosen per run. The README is bilingual and most skill text is in Chinese.

## Worth borrowing

- Provenance for every figure taken from a paper. The deck quality gate says that any PDF screenshot or paper figure must record its source page, figure number, and crop range. Our `figures-tables.md` covers how to caption and place figures but says nothing about where a reused figure came from. Source: `skills/paper-deck/references/quality-gate.md`, "Content Accuracy".
- Check every code path the write-up cites. The article workflow says a cited file, path, or function must exist in the cloned repo, and it gives a three-state rule for code: released, pending, or none. Our `packs/cs-ml.md` asks for code availability "even when the answer is no", but it does not ask the author to verify the cited paths. Source: `skills/paper-analyzer/SKILL.md`, "Round 2".
- A delivery checklist that counts artifacts against the outline. The deck gate checks that one image exists per outline page and that a revised image did not replace the old one without a record. Our `revise` mode keeps a copy, which covers the same risk. Source: `skills/paper-deck/references/quality-gate.md`, "Delivery".

## Anti-slop we are missing

Nothing new. The repository asks for the opposite of our prose rules in its storytelling style (rhetorical openers such as "did you ever think", a forced closing quote, and a minimum paragraph count). Our catalog already flags those patterns (items 23, 33, 38).

## Scripts and resources

- `skills/paper-deck/references/quality-gate.md`: the checklist above. Worth opening again when we write a figure delivery check.
- `skills/paper-analyzer/styles/academic.md`: a short academic style note. Its advice (keep key terms in both languages, avoid colloquial phrasing and metaphor) matches our `academic` register and adds nothing we lack.
- `skills/paper-deck/scripts/merge_deck.py`, `skills/paper-analyzer/scripts/*.py`: not opened.

## Leave behind

- The storytelling style gives hard word, paragraph, and quote minimums. A minimum count makes the text longer, not better, and our register should not inherit it.
- The "production-grade" instruction and the "internal, not shown" reasoning round make the output hard to audit. The user cannot see what was checked.
- Visual style rules are taste-based ("looks like a human designer made it"). There is nothing to test them against.
- The article workflow clones any repository linked from the paper into `/tmp` and reads it. That is a reasonable research step, but it runs on untrusted code and our plugin should not copy the habit without a warning.

## Red flags

None seen in the files I opened. No injection text, telemetry, or fabricated claims. The README says "no API keys, no accounts", which I did not verify beyond the README text.

## Read

- `README.md` (first 80 lines)
- `skills/paper-analyzer/SKILL.md` (first 130 lines)
- `skills/paper-analyzer/styles/academic.md` (whole file)
- `skills/paper-deck/references/quality-gate.md` (whole file)

Not opened: `README.zh.md`, `skills/paper-comic/*`, `skills/paper-deck/SKILL.md` and its other references, the example outputs, the remaining analyzer styles.

Verdict: low

Best single idea: a figure provenance record (source page, figure number, crop) for any figure reused from a paper.
