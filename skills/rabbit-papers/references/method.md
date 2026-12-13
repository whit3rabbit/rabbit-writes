# Method

Written so a reader with the same access can repeat the work, and can find the flaw if there is one.

## Order

1. **Setting.** Inputs, outputs, assumptions, and notation. Each symbol is defined once and keeps its meaning.
2. **Overview.** The whole approach in a paragraph, with the figure that shows it and a map to the subsections.
3. **Parts.** One subsection each, in the order data or logic flows.

## Each part

- Open with the need it meets. A component with no stated need reads as decoration, and the ablation for it will be asked about.
- Give the design in execution order: what goes in, what happens, what comes out.
- Say why the design meets the need, and no more than the evidence later shows.
- Give each key equation one sentence saying what it means.
- Where the part changes a known method, state the change. A reader should not have to diff two papers.

## Decisions

Report sample sizes, versions, exclusions, and every choice made where the plan met something it did not cover. A choice left out is found by whoever tries to reproduce it.

"Standard settings", "default parameters", and "following prior work" do not state a value. Give the value, or cite the exact place it comes from.

Name who did what. "Outliers were removed" hides the rule that removed them.
