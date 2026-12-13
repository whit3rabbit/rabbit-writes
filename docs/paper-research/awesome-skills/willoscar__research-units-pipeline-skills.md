# willoscar/research-units-pipeline-skills

URL: https://github.com/willoscar/research-units-pipeline-skills
Commit: c92912a
License: none (no LICENSE file in the repository)
Category: Autonomous Research Systems

## What it is

"Research Harness": a Python CLI (`rh`) and about 120 Codex skills that turn a research goal into a file-first Run. It keeps units, decisions, evidence, and hash-checked attempts in a workspace. Its survey-writing chain (outline, section writers, openers, merge, post-merge voice gate, citation verifier) is the part relevant to us. The README says it is not an autonomous-scientist claim. The repository has 324 markdown files. I read about a dozen and searched the rest.

## Worth borrowing

- Leaked harness vocabulary in reader-facing prose. The forbidden-stems list names tokens that must never reach a paper: "this run," "evidence pack," "writer context pack," "stage C2," and unit or checkpoint ids such as "U017" or "C3." A made-up example: "Unit U017 covers the evaluation evidence pack." Scriptable: yes, a regex for id patterns and harness nouns. Our catalog has no entry for tool-internal words in prose. Source: `.codex/skills/front-matter-writer/references/forbidden_stems.md`, pipeline section.
- Opener repetition across sections. Many subsections starting with the same shape reads as generated. The fix is a set of opener modes (tension, contrast, protocol, failure, decision, lens) chosen per section. The check is scriptable: take the first three words of each section and count repeats. This is related to the per-section cap on "While X, Y" openers in `sunnnybala__rstack`, but it works across sections rather than inside one. Source: `.codex/skills/opener-variator/SKILL.md` and `.codex/skills/subsection-writer/references/opener_catalog.md`.
- A number needs its protocol in the same sentence. If a sentence has fewer than two of task, metric, and constraint stated, it becomes a qualitative claim instead of guessing the missing context. This belongs in `paper_check.py` for an evaluation section. Source: `.codex/skills/evaluation-anchor-checker/references/numeric_hygiene.md`.
- Citation status with more than a yes or no. The verifier writes `offline_generated`, `verified_online`, `verify_failed`, and `needs_manual_verification`. "Failed" means a network error or a title mismatch. "Needs manual" means a missing field. Our `--lookup` has found and unknown. A title mismatch that is separate from a network failure is worth adding. Source: `.codex/skills/citation-verifier/SKILL.md`.
- A gate marker bound to a content hash. The opener step refuses to write a pass marker while the self-loop report still names flagged files, and it records the SHA-256 of the section tree. Any later edit makes the pass stale. Our verify guard checks facts, not whether the reviewed text is the text being shipped. Source: `.codex/skills/opener-variator/SKILL.md`, Outputs.
- A pass that says what it checked. The README asks what a PASS actually verified. Each gate should print its scope, not only the verdict. Source: `README.md`, opening section.
- Planner talk and axis labels in prose. The post-merge gate flags "To keep the chapter...," "The remaining uncertainty is...," "as the comparison lens," and slash lists used as prose ("mechanism / architecture / data"). These are regex-detectable. Source: `.codex/skills/post-merge-voice-gate/SKILL.md`.

## Anti-slop we are missing

- Slot phrases repeated across paragraphs: "Two limitations," "Three takeaways," "Notable lines of work include," and "Taken together," used as the paragraph's main shape. Our boilerplate-cluster item (60) may cover these. Check whether it counts repeats across paragraphs, not only one occurrence. Scriptable: yes.
- Self-narration as a section opener: "This survey," "In this section, we," "This paper provides an overview." Our signposting and throat-clearing items likely cover these. Check the list before adding.

## Scripts and resources

- `.codex/skills/front-matter-writer/references/forbidden_stems.md`: the stem list with categories. Short and worth opening again.
- `.codex/skills/opener-variator/SKILL.md`: the opener modes and the hash-bound pass. The modes are named by the job of the first paragraph, not by a sentence template.
- `.codex/skills/citation-verifier/SKILL.md`: the verification status values and the rule that offline records are to-dos, not verified.

## Leave behind

- The Run, Unit, Checkpoint, and Attempt vocabulary. It is workflow overhead for us, and the same words must not reach the prose (see above).
- Example sentences built on invented topics that read like a generated style guide ("memory improves long-horizon coherence, but ..."). Copying the shape would produce the same voice.
- The directory-per-skill layout with `overview.md` in most folders. About 120 skills is more than the task needs.
- Bibliography generation that escapes LaTeX and rewrites superscripts with regexes. Our LaTeX text module is a better place for that.

## Red flags

- `scripts/clawhub_sync_daemon.py` is an unattended publisher. It runs `clawhub sync --all` in a retry loop, bumps the version, and publishes skills to the public ClawHub registry. After a rate-limit error it sleeps for about an hour and tries again, until everything is published. I did not run it. Anyone who starts it publishes to a public registry without a per-run check.
- A pattern search of the non-asset files for curl, wget, urlopen, "ignore previous," and key names found nothing. I did not audit the Python scripts for other subprocess use.
- The repository has no license. Default copyright applies, so we cannot copy its text. Ideas only.
- I did not open the citation scripts, so I cannot confirm what network calls they make.

## Read

- `README.md` (first 70 lines)
- `.codex/skills/front-matter-writer/references/forbidden_stems.md`
- `.codex/skills/evaluation-anchor-checker/references/numeric_hygiene.md`
- `.codex/skills/citation-verifier/SKILL.md`
- `.codex/skills/post-merge-voice-gate/SKILL.md`
- `.codex/skills/opener-variator/SKILL.md`
- `.codex/skills/subsection-writer/references/opener_catalog.md` (first 120 lines)

Not read: the other roughly 300 markdown files, the Python scripts, the tests, the examples, the Chinese README.

Verdict: medium
