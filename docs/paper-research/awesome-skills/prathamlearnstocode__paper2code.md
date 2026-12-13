# prathamlearnstocode/paper2code

URL: https://github.com/prathamlearnstocode/paper2code
Commit: 96ba079
License: MIT
Category: Reading, Summarization & Q&A

## What it is

A Claude Code skill that turns an arXiv paper into a small Python implementation. It runs a fixed pipeline (fetch, identify the contribution, audit every detail, generate code, write a notebook), and every choice it makes must be tagged as specified, partially specified, or unspecified. Two worked examples (Transformer and DDPM) show the output and a human review of it.

## Worth borrowing

- Classify every reproduction-relevant detail as SPECIFIED, PARTIALLY_SPECIFIED, or UNSPECIFIED before any writing starts. Each item gets the quote and section for SPECIFIED, and the common choices for UNSPECIFIED. Our `rabbit-papers` `method.md` asks for choices to be reported, but has no pass that sorts a paper's details this way. Source: `skills/paper2code/pipeline/03_ambiguity_audit.md`, "The complete checklist".
- Keep a per-domain checklist of items papers usually leave out: normalization placement, Adam epsilon, warmup steps, batch size per GPU or total, and weight decay on biases. Source: the same file, the architecture, training, and data tables.
- Figure and text disagree: trust the text, implement it, and flag the figure. Equation and prose disagree: trust the equation. Our `review.md` compares abstract, results, and conclusion, but nothing compares a figure with the text. Source: `skills/paper2code/guardrails/badly_written_papers.md`, the section on papers that contradict themselves.
- A stub for a component the paper does not describe, with a docstring that lists what is known, what is not, and where to look. Our `[MISSING: ...]` marker names the gap but says nothing about what is known. Source: `skills/paper2code/guardrails/badly_written_papers.md`, "Missing architecture details".
- Notation traps that change numbers without an error. Dropout written as keep probability and as drop probability, and BatchNorm momentum counted from the opposite end in PyTorch and TensorFlow. A reader can spot these, and a reviewer will. Source: `skills/paper2code/knowledge/paper_to_code_mistakes.md`, "Notation mismatches". Only relevant to our `cs-ml` pack.

## Anti-slop we are missing

- "Standard", "default", and "following prior work" used as a method specification. Made-up example: "We train with standard hyperparameters following prior work." It names no value and no source. A regex can flag the words after "standard", "default", or "following", and a model has to decide whether a value is given nearby. Our catalog has nothing for this in a method section. Source: `skills/paper2code/guardrails/hallucination_prevention.md`, "The 'standard' trap", and `hallucination_prevention.md` table of phrases that do not count as specified.

## Scripts and resources

- `skills/paper2code/pipeline/03_ambiguity_audit.md`: the audit checklist. The best source for a method-section check.
- `skills/paper2code/guardrails/hallucination_prevention.md`: the list of phrases that do not count as specification. Short and worth reading again.
- `skills/paper2code/worked/attention_is_all_you_need/review.md`: a human review of the output. A good model of what a reviewer checks.

## Leave behind

- The worked examples are mostly code. Our repository has no use for them.
- The skill installs Python packages at runtime with `pip install`. Our house rule asks first for dependencies, so the same rule should apply to any skill of ours that does this.
- The pipeline is strict and long. The main file tells the agent not to skip or merge stages, and that rule costs tokens on every run.

## Red flags

- The README and the scaffold README template both link to a commercial site with a referral parameter (`?ref=paper2code`). `skills/paper2code/scaffolds/readme_template.md` line 64 writes that link into every generated repository. That is a sales link and a tracking parameter in output the user did not ask for.
- `fetch_paper.py` calls the arXiv API and HTML and PDF endpoints, and `ar5iv.labs.arxiv.org` as a fallback. Those are the expected hosts for the task. I did not trace each request.
- One worked example downloads data from `www.statmt.org`. That is a training data download in an example, not something the skill runs by default.
- No prompt-injection phrasing found in the search.

## Read

- `skills/paper2code/SKILL.md` (full)
- `skills/paper2code/guardrails/badly_written_papers.md` (first 150 lines)
- `skills/paper2code/guardrails/hallucination_prevention.md` (first 140 lines)
- `skills/paper2code/pipeline/03_ambiguity_audit.md` (first 90 lines)
- `skills/paper2code/knowledge/paper_to_code_mistakes.md` (first 60 lines)
- `skills/paper2code/worked/attention_is_all_you_need/review.md` (first 70 lines)
- Searched the whole tree for injection phrases, network calls, and hosts

Verdict: medium
