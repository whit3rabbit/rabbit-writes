# ysyecust/lecture-to-notes

URL: https://github.com/ysyecust/lecture-to-notes
Commit: 89efc5a
License: GPL-3.0 (LICENSE). Ideas only. We copy no text from it.
Category: Reading, Summarization & Q&A

## What it is

A Claude, Codex, and DeepSeek skill that turns a YouTube, Bilibili, or X lecture into a compiled Chinese LaTeX lecture note and a web reader. The repository is large (about 660 MB with course PDFs and built HTML). The part that matters to us is a post-compile gate, `scripts/verify_notes.py`, plus a numerical-claim ledger, `scripts/extract_claims.py`, and a writing guide, `skills/lecture-to-notes/references/reader-first-writing.md`.

## Worth borrowing

- Build the number list from the source, not from the draft. `extract_claims.py` pulls every number with a unit out of the subtitles into a TSV. The writer must discharge each row, and the checker fails any row that stays "no." The script's own docstring says the model should not decide which numbers exist in the source. For `rabbit-papers`, the equivalent reads the results tables from the `.tex` or `.md` source and lists every reported value, then checks each against the prose. Our `--against` guard catches numbers lost or added between two drafts, and the `paper_check.py` abstract-number rule compares the abstract with the body. Neither checks a number against the source tables. This closes that gap.
- Mechanical check for explained equations. `math_symbol_gate` in `verify_notes.py` flags any display equation with two or more symbols that has no list or cue phrase within 700 characters after it. `rabbit-papers` tells the writer to explain each key equation (`references/method.md`) but nothing checks it. Cue words in English would be "where", "denotes", "is the", and "let".
- Three-way source boundary. `reader-first-writing.md`, section 1, asks the writer to keep three things apart: established background, the speaker's interpretation, and the note writer's synthesis. It says to attribute only where the claim boundary needs it. This is sharper than our claim ladder, which grades strength but not who holds the claim. Useful for `rabbit-reads` cheatsheets.
- Rendered reading pass. Section 8, step 7, says to extract text from the compiled PDF and read it straight through. Our `paper_check.py` reads the source. A pass over the rendered output would catch layout and figure-caption problems that source reads miss.
- Calibrate tone with a few scored exemplars, not a longer word list. Section 9 gives one high and one low example with a score. The same file says an automated phrase search can find candidates but cannot pass the prose gate. Our engine ships a long phrase list, so this is a calibration method worth a test, not a replacement.

## Anti-slop we are missing

- Bare TODO, TBD, and FIXME left in prose. `LEAKAGE_RE` in `verify_notes.py` flags them, along with drafting notes such as "for the density gate." Our `placeholder` rule matches bracketed forms and HTML comments. I did not find a bare-word rule in the `rwlib` sources I searched. A script can detect this. Exclude table cells, since "TBD" there is sometimes a real value.
- Gate-gaming meta text. The same regex catches "to meet the density gate" and "padded to reach length." A model reading the draft can judge this. A script can only catch the phrases it names.

## Scripts and resources

- `scripts/verify_notes.py`: density, artifact, log, layout, figure, provenance, prose, math, and web gates, one PASS or FAIL line each. The figure gate checks that a caption's time footnote lands on the same PDF page. That needs LaTeX output, so it does not port.
- `scripts/extract_claims.py`: the numerical ledger described above. Its unit-equivalence table is Chinese-specific.
- `references/reader-first-writing.md`: sections 1, 4, and 8 carry over to English. Section 9 is the calibration method.

## Leave behind

- Chinese-only, and not portable: the CJK density floors, the 90-character sentence review threshold, the 首先/其次/最后 transition list, the list of unsupported adjectives (全面, 系统, 显著, 革命性, 鲁棒), the Chinese halves of the leakage and unit regexes, and the speaker-attribution phrasing (讲者认为).
- English carry-over, once the cue words change: the source-number ledger, the equation-explanation gate, the three-way boundary, the rendered reading pass, and the bare-TODO check.
- Density floors scale with video length. Papers have no runtime, so the idea would need a different basis, such as word count per section from our form bands.
- Copyright. The online library republishes course PDFs from Stanford, CMU, and Nanjing University, and it takes contributed PDFs. The contribution text asks for rights to share for education, and I did not check the source courses' terms. We should not copy any of that content.
- Install-time downloads. Setup docs pipe a Homebrew install script through `curl | bash` and fetch ffmpeg from a third-party host. The docs describe these as setup steps, not as risks.

## Red flags

None in the skill text. A grep of `skills/` and `scripts/` for common injection phrases found nothing. The network calls are yt-dlp downloads from YouTube, Bilibili, and X, plus setup downloads listed above. The `web_gate` in `verify_notes.py` runs conversion locally and does not call out.

## Read

- README.md (first 110 of 208 lines, Chinese)
- skills/lecture-to-notes/SKILL.md (first 130 of its lines)
- skills/lecture-to-notes/references/reader-first-writing.md (full, 155 lines)
- scripts/verify_notes.py (lines 1 to 90, 488 to 592)
- scripts/extract_claims.py (lines 1 to 60)
- CONTRIBUTING.md (full, 51 lines)
- grep only: injection, network, and install-download patterns across skills/ and scripts/

Not opened: most of `tests/`, the lecture-to-md skill tree, and the paper-to-html skill.

Verdict: medium. The numerical ledger and the equation-explanation gate are concrete additions for `rabbit-papers`. The rest is lower value for us, and the main README is in Chinese.
