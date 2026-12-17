# Case: an agent applies what it knows only after the owner asks

r0 case, captured 2026-12-17. Subject: Claude drafting the root property `coherent` for Cambium ([cambium/coherent/property.yaml](../../cambium/coherent/property.yaml)) with Peter in one chat session. Second case of the pattern in [2026-12-01-dialogue-design-drift.md](2026-12-01-dialogue-design-drift.md).

## Pattern

Given the task (I1), the agent produced a draft (O1) that contradicted or fell short of something it had stated or agreed earlier in the same session. A short prompt from Peter (S) produced the better draft (O2). No S carried new information; each pointed at something the agent already had. The agent agreed each time that O2 was better.

## Instances

Times are US Eastern, December 17, 2026.

| # | O1: what the agent drafted | What it already had | S: Peter's prompt | O2 |
|---|---|---|---|---|
| 1 | 3:11 PM: a `fail_with` list of three rules in the definition | Placebo's design principle, discussed that morning and the day before: show pass and fail cases instead of stating rules | 3:11 PM: "didn't we establish instead of a rule we should show fail / pass cases instead?" | 0.0.4: rules removed, cases carry them |
| 2 | Drafts 0.0.1 to 0.0.4: every case of the root property is about a greeting | Its own statement that `coherent` is the root of every property, and Peter's rule that a property's cases teach the property | 3:17 PM: "maintain the proper level of abstraction" | 0.0.5: cases across domains; greeting cases moved to `hello_world` |
| 3 | 0.0.6: six cases collected from the discussion | The triadic principle, agreed at 2:45 PM: coherence supplies its own decomposition | 3:25 PM: "can we unfold those from its definition?" | 0.0.7: three kinds derived from the statement; one uncovered kind found and given a case |
| 4 | 0.0.7: kinds listed, two without a pass | Peter's 14 December design: an exemplar paired with its opposite | 3:27 PM: "an example for each? Incoherent as fail and the opposite as pass?" | 0.0.8: a matching pass for each kind |

Peter's reading, 3:31 PM: the agent knows how to do it right and agrees O2 is better, yet does it only given I1 + S.

## Coherence reading

Each S is one question: is the draft coherent with what we already established? In Cambium's terms the established decision and the draft are two candidate ways one design is present; instances 1 and 4 contradict it, 2 and 3 fall short of it. Peter ran the root property by hand four times.

## What it suggests

- For placebo: a candidate task where S changes the result through judgment. S states no answer and the solver already holds the knowledge. Limits: one session, one solver, the solver not blind, the scoring done after the fact.
- For Cambium: knowledge held in context did not fire; a question from a verifier did. The check "the draft is coherent with the established decisions" applies to every draft, and three of the four prompts are checkable cheaply (rules present where cases exist; cases from one domain; a kind without a pair).
- Measure: four corrections, of which instance 1 repeats a decision already given. The owner's saved instruction to check proposals against his prior decisions did not prevent any of the four.
