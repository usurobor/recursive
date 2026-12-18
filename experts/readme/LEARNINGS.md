# What makes a good README

Working notes from writing two READMEs. They are raw material: later they become properties of a good README, each with pass and fail cases.

## The two examples

- **ICW**, an idea: [README at addff12](https://github.com/usurobor/icw/blob/addff12475484df9b9b5021de440ad565c3bb43d/README.md)
- **placebo**, a collection of results: [README at 322723b](https://github.com/usurobor/placebo/blob/322723b/README.md)

## The governing rule

Readers leave at every section. So each section gives the departing reader the most valuable thing not yet said, and each section stands alone.

## The sequence both examples follow

| Step | What the reader leaves with | ICW | placebo |
|---|---|---|---|
| Known | "This is about something I already hold or have met" | Cells emerge from molecules | You ask a model for something it can do and it gets it wrong |
| Claim | What this repository says or does | One changing whole, told two ways | Reproducible failures, and what makes the model get them right |
| Case | Proof on one example small enough to hold in the head | The glider on the grid | The "name ten tasks" table |
| Reach | Where else it applies | Cells, organisms, colonies | The four failures so far |
| Use | Something to do | Five labels for examining a claim | Take a fix, rerun a trial, add a failure |
| Open | What is unsettled and how it is tested | The research program | What is open, how a trial runs |
| Next | Where to read on | Three links | RESEARCH, FINDINGS, GLOSSARY |

## Statements, each a candidate property

1. The first paragraph states the purpose, and everything in the repository is coherent with it.
2. The purpose opens from something the reader already knows or has met.
3. The purpose is in plain words. A reader can say what the repository is about and what it gives them.
4. The purpose states what the repository does today. Write that narrowly first, then generalize: drop the counts and names that will change, and add the goal.
5. The purpose rules things out. A statement that stays true whatever is found gives no rule for what belongs.
6. One worked case follows the claim directly, before any list.
6a. The case leads with the outcome, the way a news report retells a paper. The study's design and its counts stay in the report. Two versions of the placebo case failed with Peter before the third:
    - A table of two arms: "super unclear for a new reader".
    - "Every copy named ten, and in the same reply rated 197 of those 200...": "confusingly written", with 10, 200 and "about one" competing.
    - Kept: "We asked a model for ten tasks it would fail. It gave us ten, then said it expected to pass almost all of them. When we added 'or none', it gave about one."
7. A limit sits beside the claim it limits. A limits section at the bottom reaches almost nobody.
8. The reader's benefit is carried by the opening and by the reach. Neither example has a "why you should care" section.
9. One section gives the reader something to do.
10. What is unsettled is said.

Statements 6 and 8 rest on these two examples only.

## Cases: the purpose of placebo, 18 December 2026

Seven versions in one evening. The verdicts are Peter's unless marked.

| # | Text | Verdict | Why |
|---|---|---|---|
| 1 | "placebo is a running inquiry into one question: when does what a language model is given change what it produces?" | Fail | "What does this mean": two stacked "what" clauses; a reader cannot parse it |
| 2 | "placebo studies how the context given to a language model changes its results." | Fail | Covers everything and rules nothing out; puts every failure in the context, so the model is never at fault |
| 3 | "placebo studies the gap between what a language model knows and what it uses." | Fail | Academic; no reader and no job in it |
| 4 | "placebo studies why a language model that can do a task well so often needs many rounds of correction... who often finds it easier to do the work themselves." | Fail | Overstated |
| 5 | "A language model that can do a task well will still sometimes get it wrong and need rounds of correction. placebo collects such failures..." | Fail | "Not sure"; accurate and flat, it could describe any project (the last clause is Claude's reading) |
| 6 | "placebo holds four failures of Claude Haiku that anyone can reproduce. In each, the model gets wrong a task it is able to do." | Step | The narrowest true statement of the repository that day; no goal yet |
| 7 | "placebo holds failures of language models that anyone can reproduce. In each, the model gets wrong a task it is able to do. The goal is to find, for each failure, what to add to the request so that the model gets it right." | Kept | Version 6 generalized, with the goal added |

What moved it from fail to kept: Peter stopped the search for a purpose and asked for the narrowest statement of what the repository does now, "not yesterday, not tomorrow". Generalizing came second.

The purpose is engineering, stated by what it does and what the reader gets. That was a correction to the writer and is not something a README says about itself.

## Open

- Two examples. The test is a third README written to this sequence without forcing.
- Whether the case belongs before the list was settled by ICW's order, with no readers measured.
- "Everything in the repository is coherent with the purpose" has no check yet.
