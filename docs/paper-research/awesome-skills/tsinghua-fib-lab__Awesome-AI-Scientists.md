# tsinghua-fib-lab/Awesome-AI-Scientists

URL: https://github.com/tsinghua-fib-lab/Awesome-AI-Scientists
Commit: 1409f56
License: MIT (`LICENSE`, first words checked against the batch list)
Category: Awesome Lists & Ecosystem Maps

## What it is

A curated list of AI scientist systems and papers, companion to a survey titled "A Comprehensive Survey of AI Scientists." Entries sit in tables under four headings: functional role (deep research, ideation, autonomous experiments, presentation, evaluation), human collaboration mode, research domain (physics, life, social, data), and broader impacts. Each row has a title, venue, year, and code link. The whole list is one README with images.

## Worth borrowing

Nothing new. The split into human-in-the-loop and human-out-of-the-loop is a way to classify tools. We do not lack a practice here. Our `rabbit-papers` skill already has a claim and evidence map and a separate reviewer pass.

## Anti-slop we are missing

Nothing new. The venue cells are inconsistent ("ArXiv 2025", "arxiv 2024", "Arxiv 2025"), and missing code is a dash. Those are list-maintenance problems that a human editor would fix, not a pattern for a checker.

## Scripts and resources

None worth reopening. The repo is one Markdown file and image assets.

## Leave behind

- Citation errors in the tables. Our tools could catch the first two if they were run on a bibliography built from this list.
  - The Proteus row links `arxiv.org/abs/2411.03743` but cites "arXiv:2504.12345" in the same row. The two identifiers disagree.
  - The YuLan-OneSim row links `arxiv.org/abs/2412.00000`, which looks like a placeholder. I did not check it against arXiv. `paper_check.py --lookup` would likely flag an identifier that does not resolve, but I did not run it.
  - The Virtual Lab nanobody paper appears under three headings, and the title case changes in two of them. The Coscientist paper appears twice, once with a trailing period.
- The Deepreview and CycleResearcher rows share one code link. The authors overlap, so this may be correct. Treat it as a question, not an error.
- `bib.py` already flags duplicate titles and DOIs, but only in `.bib` files. This list is Markdown, so the same check does not run here.

## Red flags

- A BibTeX entry sits inside an HTML comment. It cites "Understanding World or Predicting Future? A Comprehensive Survey of World Models," which is a different survey from the one the README names. Nothing renders it, and it is not an instruction. It is a wrong citation that would ship if someone uncommented it.
- The News and Contact blocks are also commented out. Not a risk.
- No text aimed at an AI reader seen.

## Read

- `README.md`: all 258 lines.
- Not read: `LICENSE` (first words from the batch list only), `asset/*` images.

Verdict: none
