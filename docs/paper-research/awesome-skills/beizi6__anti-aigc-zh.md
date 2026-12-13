# beizi6/anti-aigc-zh

URL: https://github.com/beizi6/anti-aigc-zh
Commit: 1a7ae25
License: MIT (from the batch list, LICENSE not opened)
Category: Writing Quality & De-AI

## What it is

A Claude Code skill (v2.0.1, in Chinese) that rewrites Chinese academic text to lower AIGC detector scores. It names eight detector families and builds five rewrite layers against them. It also covers AI-image provenance metadata and a sub-skill for writing long files without truncation.

## Worth borrowing

- Paragraph shape variety: across any five consecutive paragraphs, use at least three development patterns (example-first, objection-then-reply, build-up, open question). Our rhythm checks (#52) work at sentence level, not paragraph level. Only worth it as a model-read check. The numeric target in the file (variance above 30 percent) is invented, so do not copy it. Source: SKILL.md, 第五层 维度 A.
- Verify long writes: after a large write, check the file size and read the tail to confirm nothing was cut. Source: skills/chunked-file-writer/SKILL.md, rules 3 and 5. Check whether rabbit-rewrites or rabbit-reads already do this before adding anything.

## Anti-slop we are missing

- A Chinese tell lexicon for formal register: words like 赋能 (empower), 助力 (help along), 旨在 (aims to), 致力于 (committed to), 彰显 (shows off), 见证了 (witnessed), 标志着 (marks). A word match catches them. This works only in Chinese. Our lexicon is English-only, so this is a language gap, not a method gap. Source: SKILL.md, 第三层 blacklist.
- Discourse connectors in Chinese that pile up: 此外, 值得一提的是, 综上所述. Same shape as our Chinese-only gap above. Our English analogs (#56 transitions, #24 signposting) already exist.
- False range and negated parallel constructions (从……到……, 不仅……更是……). English versions are already covered by #39 (false breadth) and #43 (false concession).

Net: the English lexicon is already covered. The Chinese lexicon is the only real gap, and it belongs to a Chinese register profile, not to the English engine.

## Scripts and resources

- skills/chunked-file-writer/SKILL.md: write long files in pieces and verify the tail. Operational, not writing advice.

## Leave behind

- The stated goal is to get academic theses past named detectors (CNKI, VIP, Wanfang, PaperPass, Turnitin). We should not adopt that goal, and our voice work should not be sold as beating detectors.
- The numeric targets have no source and no measurement behind them: sentence-length variance above 5, one inverted sentence per 300 characters, 3 to 5 "discipline jargon" items per 1,000 characters, 20 to 30 percent hard cuts between paragraphs, 40 percent non-standard citation forms. Under our PROOF standard, unmeasured numbers do not belong in a rule.
- Several targets push prose toward worse. Non-standard citation integration breaks the consistency that academic readers expect. Deliberate hard topic cuts and planted "human noise" make the text harder to follow. None of that is clarity.
- Detector facts are stated as settled with no citation: a SynthID watermark breaks at 30 to 40 percent token replacement, C2PA "officially admits" metadata is not proof, and Raidar is attributed to "Shi et al. 2024, USC". I did not verify any of these. I recall Raidar coming from a Columbia group, so the attribution looks wrong to me, but I did not check it. Do not cite these claims in our docs.
- Image side: strip EXIF and C2PA data, add noise, and cycle through JPEG to defeat AI-image detectors. Provenance removal is out of scope for us.

## Red flags

None seen for injection, telemetry, or network calls in the files read. Scope concern only: the triggers include removing image watermarks and clearing AI metadata, and the README sets a goal of "确保通过检测" (make sure it passes detection).

## Read

- SKILL.md (full)
- README.md (full)
- skills/chunked-file-writer/SKILL.md (full)

Verdict: low
