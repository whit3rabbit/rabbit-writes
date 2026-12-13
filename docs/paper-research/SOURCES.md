# Where `rabbit-papers` got its ideas

Five public repositories, read on 2026-12-13 from shallow clones. One Haiku agent wrote up each
repository, and two split the large one. Nothing from any of them was executed. The licenses, the
duplicate skill, and the omission rule below were checked against the files. Every other statement
about a repository is as the agent reported it.

This plugin borrows ideas and writes its own text. It copies no sentence, template, or example from
any of the five, which matters for the two that do not permit it.

| Repository | Commit | License |
|---|---|---|
| [gulucaptain/Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill) | `f10ba78` | CC BY 4.0 |
| [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) | `77e7c2c` | MIT |
| [ysm827/paper-writing-skill](https://github.com/ysm827/paper-writing-skill) | `676f852` | MIT |
| [imbad0202/academic-research-skills](https://github.com/imbad0202/academic-research-skills) | `961215c` | CC BY-NC 4.0 |
| [Gavin-Tao/claude-skills](https://github.com/Gavin-Tao/claude-skills) | `713310b` | none |

Three of the five share one lineage. Gavin-Tao's `research-paper-writing` matches the Master-cai
skill in 36 of 39 files, and the gulucaptain skill names Master-cai's as its base.

## gulucaptain/Best-Paper-Writing-Skill

One skill for computer vision and machine learning papers, with 11 reference files, checker
scripts, and a bank of paragraphs taken from 60 award papers.

- **Borrowed**: Outline what each sentence does before writing prose. Pick the verb from the
  strength of the evidence. Open each experiment paragraph with its claim. Run one ablation per
  design claim and name it by what it removes. Mark each planned figure as drawable now or waiting
  on a result. Every style target has two sides, because removing one habit can create its opposite.
- **Left**: Corpus percentiles that nobody can reproduce from the repository, the exemplar bank of
  quoted paper text, the venue template, and a ban on limitations.

## Master-cai/Research-Paper-Writing-Skills

Section guides for drafting and reviewing, with no code.

- **Borrowed**: Work backward from the contribution before writing the introduction. End the chain
  of prior limitations at the exact gap the paper fills. Outline a finished section in reverse to
  find paragraphs with no job. Keep a claim and evidence map. Separate a technical defect from a
  limit of scope.
- **Left**: Vision-only examples and fixed sentence templates.

## ysm827/paper-writing-skill

One lab's method for systems and machine learning venues, about 4,000 lines.

- **Borrowed**: Rewrite the introduction after the evaluation and map each promise to a result.
  Separate a structural gap, which justifies a new design, from a quantitative one. State what each
  experiment means. Trace every number to its source. Keep one name per concept across sections.
- **Left**: Impact claims with no data behind them, a gate that loads about 1,000 lines on every
  edit, and a review loop with no iteration cap.

## imbad0202/academic-research-skills

A research-to-review pipeline with many agents and roughly 120 repository check scripts.

- **Borrowed**: Claim strength never moves in either direction without the author saying so. A
  reference that no index can settle stays unknown. A record that exists does not support a claim by
  existing. A novelty claim needs a documented search. Missing material gets a visible marker.
  Review severity follows the effect on the decision, and an author's objection alone does not
  remove a finding.
- **Left**: The pipeline itself, more than 100,000 tokens of instructions for a full run, and
  simulated review panels with scores.

The NonCommercial license rules out copying its text into this MIT plugin.

## Gavin-Tao/claude-skills

Four skills: journal writing, section writing, review response, and figures.

- **Borrowed**: Resolve every field of a reference or leave the field out. Encode series so a
  grayscale print still separates them. Keep quoted changes identical to the manuscript, which
  matters when rebuttal support arrives.
- **Rejected**: The journal skill tells the author to omit weak numbers and never to admit a missing
  experiment. Guardrail 3 of `rabbit-papers` says the opposite.

The repository has no license, so default copyright applies and nothing here copies it.

## Deferred

Rebuttal letters, plotting code, venue templates, literature search, and anonymity checks.
