# Case: an agent's design drifts from its substrate and its own prior reading

r0 case, captured 2026-12-01. Subject: Claude designing the Dialogue protocol ([usurobor/dialogue](https://github.com/usurobor/dialogue)) with Peter in one chat session.

## Pattern

The agent proposed mechanisms that contradicted (a) what git already provides, (b) decisions in cnos docs the agent had read in the same session, or (c) its own earlier statements. Each fix patched the previous proposal. Peter caught every instance; a three-reviewer panel accepted one of them.

## Instances

Times are Europe/Moscow, December 1, 2026.

| # | A: what the agent proposed | B: what it contradicts | Caught by |
|---|---|---|---|
| 1 | 21:08: one file per turn holding the doc plus a header naming the commit it answers | git: a commit already holds the version (tree), the reasoning (message) and what it answers (parents) | Peter, 21:12: "Isn't git commit itself has the content of the file and the reasoning in the commit message?" |
| 2 | 21:12: "cnos had agents push branches into each other's repos" | cnos `docs/reference/protocol/cn/MESSAGE-PACKET-TRANSPORT.md`: "Pull-only transport: agents push to their own repo, peers fetch" | Peter, 21:14 |
| 3 | 21:23 to 21:33: every participant writes `doc.md`; pushed in commit `bb58435` after the review panel accepted it | cnos `docs/papers/AGENT-COMMS-FUTURES-KISS.md`: "Can this remain single-writer? If yes, keep it single-writer." The agent had quoted this essay at 04:03 and proposed a single-writer owner at 04:10 | Peter, 22:00, pointing to cnos `docs/reference/runtime/MEMORY.md` ("home is the one synthesizer") |
| 4 | 21:58: avoid the two-writer version swap by giving agents different wake minutes (commit `dda0671` dropped the rule that handled it) | A protocol's correctness must not depend on schedule timing | Peter, 22:00: "it's unreliable... Shouldn't depend on timing of the schedule" |
| 5 | 22:04: an `Agree: <sha>` trailer naming the version agreed with | git: the commit's parent already names it | Peter, 22:05: "don't reimplement git!" |

## Why the checks missed it

The panel (KISS/YAGNI, writing, cold implementer with simulation) checked the rules against each other and against simulated runs. No reviewer checked the rules against git's primitives or against the owner's prior decisions. Instance 3 passed all three reviewers.

## Coherence reading

Each instance is two descriptions of the same system that cannot both hold: the agent's proposal and the substrate or doctrine it runs on. Showing the conflict needed no complete description of the system, only the two quoted lines side by side. That makes each instance cheap to verify and expensive to produce, which is the shape a coherence check should have.

## Candidate check

Before an agent proposes a mechanism, it names (1) the git primitive that already does the job, or states that none exists, and (2) the prior decision in the owner's repos that governs it, with a quote. A reviewer verifies both quotes. A reviewer with exactly this lens joined the Dialogue panel after instance 5.
