# redbaronyyyyy-eng/humanizer-zh-academic

URL: https://github.com/redbaronyyyyy-eng/humanizer-zh-academic
Commit: 50e11af
License: MIT (per batch list, LICENSE file present but not opened)
Category: Writing Quality & De-AI
Language: Chinese (academic prose). Ideas that carry to English are listed separately below.

Note on coverage: `ours.md` lists pattern headers and the lexicon, not most pattern bodies. "Not new" means the header matches.

## What it is

A Chinese skill for rewriting thesis and journal prose. Its stated goal is to lower AIGC detector scores. It has a compact `SKILL.md` (~414 lines) and a full `SKILL_full.md` (~554 lines) with the same 16 patterns, more before and after examples, and one worked example. It has no scripts. A default flow asks for a risk report before rewriting, and it scores each paragraph on a 0 to 60 rubric.

## Worth borrowing

- **Adjacent-paragraph opener check.** SKILL.md Step 3 says that any three adjacent paragraphs should not share the same opening words or structure. Ours has nothing at paragraph level. Scanner: compare the first two words of each paragraph against its neighbors. Cheap and exact. Source: SKILL.md, Step 3.
- **Paragraph-opener concentration.** The hard limit says at most 20 percent of paragraphs may open with the same construction ("based on X theory"). Made-up example: 4 of 12 paragraphs open with "Drawing on". Scanner: count openers per document. Source: SKILL.md, hard-constraints table.
- **Per-document cap on recap sentences.** The "summary sentence after an analysis" pattern is capped at one per document. Ours tracks summary endings (#38) per sentence, not per document. A count cap is a different check. Source: SKILL.md, hard constraints and pattern 7.

Converging evidence: this repo (pattern 1) and cangtianhuang (item 2) both flag the "theory name opens the paragraph" tell. If we add one framework-first opener check, this is the strongest case for it in this batch.

## Anti-slop we are missing

- **Framework-first paragraph openers.** Made-up example: "Drawing on social constructivism, knowledge is built through talk." Scanner: paragraph-initial regex plus a count (see the opener concentration idea above). Only a model read separates a needed framing from a template. Source: SKILL_full.md, pattern 1. Also in cangtianhuang's SKILL.md, item 2.

Not new: "this case confirms" closers (#38), "first, second, third" enumerations (#51), summary markers such as "in summary" (probably #56 and #38), filler openers such as "it is worth noting that" (clarity phrases), vague attribution (#9, plus the `studies show` lexicon), and hedge stacks (#41). Chinese-only vocabulary tables are not for us.

## Scripts and resources

None.

## Leave behind

- **Invented research steps in the rewrite examples.** SKILL_full.md pattern 4 rewrites a methods sentence into a story of pilot analysis, outliers, and then interviews. The before text says none of that. The "authorial presence" section adds invented surprise ("出乎意料的是，访谈中没有一位受访者提到……"). The full worked example adds invented surprise ("让笔者意外", "差距比预期的大得多") and invented justification ("覆盖了中国网络政治信息传播的绝大多数用户", "爬取相对成熟"). rabbit-papers guardrail 1 forbids inventing results, numbers, or experiments. This content must not be copied. Do not adopt "authorial presence" as a rule.
- **Detector evasion as the goal.** The README and the rubric name the AIGC detector score as the target ("抗检测性" is one of six scoring dimensions). The "noise budget" section keeps 2 to 3 AI traits per thousand characters on purpose, so the text passes a detector. Our voice work does not serve that purpose. Rabbit-papers guardrail 5 says the venue's AI-use disclosure rules win. Do not adopt the detector framing or the noise budget.
- **Unsupported result.** The 11 percent figure from ">50%" is presented as proof of the skill. The full file says the 11 percent came from a human second revision of the AI draft, not from running this skill. No run of the skill is reported. The README's claim that the full version gives "better" results has no data.
- **Unverified citation in an example.** Pattern 8 says "根据Boulianne（2015）对38项研究的元分析". I did not check the author, year, or study count. Do not reuse this example as a citation model.
- **Internal inconsistency.** Hard constraints call the vocabulary table "模式10词表", but the table is pattern 11. Minor, but it shows the cross-references were not checked.
- **Rubric with no calibration.** Six 10-point scores with bands at 54, 42. No anchor, no test set, no proof the score tracks anything.
- **Chinese-only content.** Patterns 1 through 3, the 「依据XX理论」 and 「此案例印证了」 openers, and the vocabulary tables work only in Chinese.

## Red flags

- **Stated purpose: defeating an integrity check.** The skill exists to lower AIGC detector scores on academic text. Academic AI-use rules may treat this as misrepresentation. This is a purpose concern, not a prompt injection.
- **Fabricated research content taught as method.** The rewrite examples invent findings, interviews, pilot results, and justifications (see Leave behind). A model that learns from these examples will add them to real papers.
- **No injection text, telemetry, or network calls seen.** The install commands in the README are for people.

## Read

- README.md (full)
- SKILL.md (full)
- SKILL_full.md (full)

Verdict: low
