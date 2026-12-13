# yipng05-max/-skills

URL: https://github.com/yipng05-max/-skills
Commit: e85ec13
License: MIT
Category: Skill Suites (Chinese-language, social science)

## What it is

A set of about 35 Chinese-language skills from a co-founder of AcademicZhi (学术志), a Chinese academic-training group. They cover topic selection, research design, literature search and verification, literature review writing, argument review, a thematic-analysis workflow, and Word-document review with tracked changes. The most useful parts for us are the literature verifier and the argument auditor. Most files are prompts for a model, and the scripts are small HTTP clients.

## Worth borrowing

- Citation hallucination taxonomy, as a checklist. Twenty-seven named types in eight groups: DOI, author, venue, title, date and page, claim, URL, and integrity (retracted, predatory venue, preprint cited as published). Source: `literature-verifier/references/hallucination-patterns.md`. Our `--lookup` compares title and year against the registry record. It does not check DOI prefix against publisher, ISSN against journal, URL domain against publisher, retraction status, or preprint-as-published. The first three are string checks on the same record. Retraction and preprint status may be in Crossref metadata, which I did not verify.
- Circular-evidence test. Argument auditor asks whether the evidence is independent of the claim, or whether it restates it. Source: `argument-auditor/SKILL.md`, defect type 4. Our `argument.md` maps evidence to claims but does not ask whether the evidence is a paraphrase of the claim. Model-read.
- Irrelevant-citation check. Defect type 7 asks whether a cited source actually bears on the sentence it supports. Source: `argument-auditor/SKILL.md`, defect type 7. Our `reviewer` pass covers missing references and the comparison, but nothing asks whether a present citation supports its sentence. Model-read, and it pairs with the "cite only what somebody has read" rule we already have.
- Toulmin frame for a single paragraph. The auditor extracts claim, evidence, reasoning (the warrant), support for the reasoning, qualifier, and rebuttal, then asks for each. Source: `argument-auditor/SKILL.md` (skeleton and Toulmin paragraph). Our argument map has no warrant column, so an unstated bridge between evidence and claim is easy to miss. A "warrant" column in the claim-evidence table would hold it.
- Overgeneralization check tied to a strength word. Defect type 5 flags a claim whose scope is wider than its evidence, with words like "always" or "all." Source: `argument-auditor/SKILL.md`, defect type 5. Overlaps our strength ladder. The new part is the pairing of a universal word with a sample size.

## Anti-slop we are missing

Nothing new. I did not find an anti-slop lexicon or pattern list in the files read.

## Scripts and resources

- `literature-verifier/references/hallucination-patterns.md`: the citation hallucination taxonomy, one line.
- `literature-verifier/scripts/verify_doi.py`: DOI check against Crossref and doi.org, one line. Overlaps our `--lookup`.
- `argument-auditor/SKILL.md`: the seven argument defect types with a fix for each, one line.
- `literature-verifier/references/verification-checklist.md`: the English checklist, one line. Not read in full.

## Leave behind

- The Chinese database scrapers (`search_cnki.py`, the Baidu Xueshu and Wanfang queries in `verify_chinese.py`). They send titles to third-party search pages. We have no need for them, and the Chinese-only sources do not carry over.
- The browser-automation flow for CNKI in the literature verifier (CDP in its SKILL). It drives a logged-in browser. Not something to add.
- The statement that a skill installer runs a "skill-vetter" review before installing. The vetter is not in the repo, so the claim cannot be checked.
- The whole thematic-analysis and workflow stack. Coding and interview workflows are outside our scope.

## Red flags

- Personal local path in a committed file. `cnki-advanced-search/SKILL.md` embeds an absolute path under a personal home directory, pointing at a committed `qrcode.png`. The SKILL does not say what the image encodes. I did not open it, so its contents are unverified. Do not reuse the image, and do not commit one.
- Fetch-from-URL installer. `skill-installer/SKILL.md` installs skills from raw GitHub URLs and a third-party marketplace (skillsmp.com) with `curl`. The repo ships no vetting code for that. Treat it as a normal install path, not a safety control.
- Outbound queries to Chinese search services. The verifier sends titles to Baidu Xueshu, CNKI, Wanfang, and Crossref. These are expected for a verifier, and they are the same kind of call as our `--lookup`. Note it, since queries carry the title of an unpublished manuscript.
- No injection text seen in the files read.

## Read

- README.md (first 30 lines)
- literature-verifier/references/hallucination-patterns.md (first 5,500 characters, the whole file)
- literature-verifier/SKILL.md (headings only)
- literature-verifier/scripts/verify_doi.py (header and first 25 lines)
- literature-verifier/scripts/verify_chinese.py (URL search hits only)
- argument-auditor/SKILL.md (lines 1 to 40 and 60 to 150)
- paper-reviewer/SKILL.md (first 25 lines)
- skill-installer/SKILL.md (front matter and source table, search hits)
- cnki-advanced-search/SKILL.md (search hit for the QR image path)

Not read: the chinese-hallucination-patterns.md file (53 lines, Chinese), the writing and structure references, the TA workflow scripts, and the Word-formatting scripts.

Verdict: medium
