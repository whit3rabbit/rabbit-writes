# ai4s-research/awesome-ai-for-science

URL: https://github.com/ai4s-research/awesome-ai-for-science
Commit: 9b5359e
License: MIT (LICENSE)
Category: Awesome Lists & Ecosystem Maps

## What it is
A curated link list of AI tools, papers, datasets, and frameworks for science, about 840 entries across more than a dozen sections. Most entries are one-line descriptions of other projects. It contains no skill or prompt text of its own. I read the writing and review sections and the descriptions of the entries that look closest to our work. I did not open any of the linked projects.

## Worth borrowing
Every idea below comes from a one-line description in the list. I did not open the linked repositories, so treat each as a lead to check, not a finding.
- Replication check with a verdict scale. One project (celsus) reads a paper's LaTeX, extracts each reported number into a typed spec, rebuilds the analysis from public data, and returns "holds up," "partly," "does not," or "could not check." The fourth value matches our `unknown` status and is worth keeping. Source: README, "Domain-Specific Research Agents," entry for celsus.
- Staged editorial audit passes. One skill (SciWrite) runs five sequential passes on clarity, voice, structure, and related concerns, distilled from a university writing course. Our `audit` mode reads the argument first and the sentences last, so the staged approach is already close. Source: README, "Scientific Writing & Collaboration," entry for SciWrite.
- Premise split for review comments. One tool (PremiseCheck) turns each review comment into explicit premises, then checks each premise against the source. Our `review` mode asks for a finding per claim but does not split a reviewer's objection into testable premises. Source: README, "Academic Review & Evaluation," entry for PremiseCheck.

## Anti-slop we are missing
Nothing new. The list has no writing-quality rules, and its writing entries are descriptions of other tools.

## Scripts and resources
None opened.

## Leave behind
- Most entries are funding-stage projects, press-release claims ("achieves 84%," "11K+ stars," "unprecedented scale"), or products. The list does not check any of them. Do not cite a description as evidence of what a tool does.
- The writing-tool entries (Notion AI, Obsidian plugins, Research Rabbit) are product pointers, not methods.
- Several "2026" entries have no linked paper or code I could check here.

## Red flags
- No injection text, telemetry, or install pipes in the README text I read.
- Network: none in this repo, which only holds a list. The linked projects may make network calls, and I did not check them.
- Fabricated claims: the descriptions carry benchmark numbers and star counts that I could not verify. Treat them as the list's claims, not ours.

## Read
- `README.md` (the table of contents, the writing section, the review section, and the entries for celsus, SciWrite, and PremiseCheck, about 1,200 lines total)
- Not read: `CONTRIBUTING.md` (7 KB) and the `assets/` folder (one banner image).

Verdict: low
