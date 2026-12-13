# Field pack: computer science, machine learning, and systems

These conventions sit on top of the general section files. The venue outranks them. Read its current call for papers and submission checklist before relying on anything written here, because both change from year to year and an old requirement can cost the submission.

## Introduction

- An explicit contribution list is expected, usually two to four items, each pointing at its section.
- A first figure near the top often carries the idea. Choose it by the motivation. For a failure of existing methods, show the failure and its cause. For a cost, draw the two approaches side by side with the cost marked.

## Method

- Give the algorithm or system diagram with the same stage names the text uses.
- Claiming efficiency? State complexity or resource use.

## Experiments

- Seeds or repeated runs, with the spread.
- Data splits, and how the test split was kept out of tuning.
- Hyperparameter search space and budget, for your method and for each baseline.
- Hardware, software versions, and compute used.
- For systems: workload, load level, warm-up, and tail latency beside the mean.
- For models: what was trained, on what, and any overlap between training and evaluation data.

## Around the paper

- Code and data availability, stated even when the answer is no.
- Under double-blind review, cite your own earlier work in the third person. Before submitting, check each of these for names, and the checker looks for none of them:
  - author and affiliation fields, including those in the class options and `\thanks`
  - home directory paths in code listings, figure files, and error output
  - "our previous work", "as we showed in", and acknowledgments
  - links to personal or lab repositories, and their commit history
  - PDF metadata, figure file metadata, and the source files of an arXiv upload
- Appendices hold detail, and the main text has to stand without them.
