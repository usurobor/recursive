# Cambium design

Current state of the design, then the log of how it got there. Times are US Eastern. The reasoning trail and prior art are in [method/PROPERTY-DRIVEN.md](../method/PROPERTY-DRIVEN.md).

## What Cambium is

A system is a hierarchy of properties under one root purpose. The properties are the only thing a human maintains. Intelligence works where something new is being settled; what it settles becomes mechanism.

Three layers: **kernel** (nothing can be subtracted), **core**, and an **app**. The first app is `hello_world`, limited to the console. Nothing enters the kernel or core until the app needed it.

## The root property

`coherent`: **"{whole} is present as {a} and as {b}"**. The whole is the one thing; a and b are candidate ways it is present. The verdict is pass, fail or unknown.

The statement asserts three things, and each can fail:

| Asserts | Fails when |
|---|---|
| One whole | a and b present different wholes |
| Two ways | a and b are one way counted twice |
| Each is a way the whole is present | a or b contradicts the whole, or lacks what it requires |

A pass needs evidence for all three. Evidence missing for any gives unknown.

Every other property is `coherent` applied. A property is a whole; its statement, the thing it is about, its check as prose and its check as code are ways it is present.

## A property

One type, validated by [property.cue](property.cue) on every push.

- **File.** `property.yaml` holds `statement`, `why`, `parameters` and `cases`.
- **Cases teach; rules are absent.** A case is an input (one value per parameter, plus `evidence`) and an expected output (`verdict`, `reason`). Each kind of failure appears as a failing case and a passing case that differ in one input field. Cases come from several subjects, so what they share is the property.
- **Tests.** `tests.yaml` holds held-out tests of the same shape, in subjects the cases do not use. A judge never sees them.
- **Directory conventions.** A file is named for its role and its extension says who performs it: `check.py` is the check by script, `check.md` the same check by a reader. With neither, the default reader judges from the statement and cases. Subdirectories holding a `property.yaml` are the property's parts. The property's name is its path.
- **Mechanizing** adds `check.py` and leaves `property.yaml` unchanged.

## How it runs and evolves

Agreed in outline; none of it is built.

- **One loop.** Does the property hold; if not, make it hold; verify.
- **Two ways to restore coherence.** Repair: hold the property, change the thing. Learning: hold the thing, change the property. A change record says which was held.
- **Git is the log.** A change to a property carries a record of why, with evidence.
- **Self-hosting.** Cambium is defined in its own terms; the test is whether it can produce its own mechanisms.

## Decision log, 17 December 2026

| Time | Decision | Why | By |
|---|---|---|---|
| 1:37 PM | The seed is one property stating a purpose; it should become fully mechanical, with intelligence called only when mechanism fails | The smallest system that shows the shape | Peter |
| 2:43 PM | The root property is `coherent` | Every property is a coherence claim; it can define itself | Peter, Claude, GPT |
| 2:45 PM | Decompose by one-as-two, starting from the whole | A list of desirable properties was the wrong start; coherence supplies its own decomposition | Peter |
| 2:52 PM | One type, Property; composition and application are different relations; one loop; the framework is itself property-driven; git as the log | From the exchange with GPT | Peter agreed |
| 3:00 PM | Build the simplest nontrivial thing that works; first iteration is the console | Keep to pragmatic ground | Peter |
| 3:03 PM | The statement starts from the whole: "is present as a and as b" | "a and b are the same whole" composes two into one, which is integration | Peter |
| 3:08 PM | The name is Cambium | The living layer that lays down wood | Peter |
| 3:10 PM | "And" joins two assertions about the whole; a and b are candidates; unknown is a verdict; identity of the whole needs evidence | Matching content does not show one whole (a line printed by another program) | Peter, GPT |
| 3:11 PM | Cases in place of pass and fail rules | Established in placebo; rules had crept back in | Peter |
| 3:17 PM | The root's cases span subjects; cases live in the property file; a case separates input from expected output | Greeting-only cases teach greetings; the property's own case showed evidence must be an input | Peter, GPT |
| 3:22 PM | No gliders in the cases | Too esoteric, and the evidence did not settle continuity | Peter, GPT |
| 3:27 PM | Kinds of failure are unfolded from the statement; each has a fail and a matching pass | First principles; the unfolding found a kind no case covered | Peter |
| 3:45 PM | The "two ways" pair is two entries of one transaction; the pair about `coherent` itself rests on one recorded run | The backup pair changed two fields and its whole was doubtful | GPT, accepted by Peter |
| 3:47 PM | A CUE schema, checked on every push | Same discipline as placebo | Peter |
| 3:53 PM | `by` and `script` leave the schema; who settles a property is read from its directory | Convention over documentation | Peter |
| 3:59 PM | `check.md` and `check.py` | Knowing what a file is; name for role, extension for performer | Peter |
| 4:01 PM | Held-out tests that are not copies of the cases | A casebook is tested on what it has not shown | Peter |

## Rejected, with reasons

| What | Why |
|---|---|
| The name CPF, "coherent property framework" | "Framework" misdescribes it; the acronym is taken |
| "{a} and {b} are the same {whole}" | Starts from the two; demands sameness where each is the whole present differently |
| `fail_with` and `pass_with` rules in the definition | Rules where cases can show |
| Greeting cases in the root property | They teach the app's subject |
| The glider case | Esoteric; its evidence left identity open |
| The backup pair | Changed two fields; a database is doubtfully a way its backup is present |
| `prompt.md` | Names a technique, says nothing of the file's role |
| Any `.md` file as prose for the reader | Claude misread sarcasm as agreement and committed it; reverted the same hour |

## Open

1. `coherent` 0.0.9: accept or reject.
2. `casebook.faithful` 0.0.1 (coherent applied to a property's statement and cases): accept or reject.
3. A `next` branch that only reaches `main` when checks pass, so a bad commit is refused and not just marked.
4. The framework's own seed. GPT proposed six parts; Claude proposed one statement with no parts. Not ruled on.
5. The change record for a property: its fields, and enforcing it by trailer.
6. When a reader's check gives way to sampling; who may change the root; a stopping rule for inquiry that runs while everything passes.
7. Reification (the whole kept as a third thing beside a and b) has no place in the three kinds.
8. First results of the tests in `coherent/tests.yaml`.
