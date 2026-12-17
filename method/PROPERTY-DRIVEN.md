# Property-driven systems

Status: idea, 17 December 2026. Nothing built yet.

A system is a hierarchy of properties under one root purpose. The hierarchy is the only artifact a human maintains. Everything else — docs, code, skills, agents, loops — is compiled from it, checked against it, and collected when nothing in the hierarchy needs it.

## The idea

1. **Root.** One composite property states the system's purpose. A system has exactly one root; "root" is a role, so a root property can also be composed as a part of another system's hierarchy.
2. **Properties carry oracles.** Each property has an oracle that decides pass or fail: a script, a model, or a human. Parts compose through mechanical combinators (`all_of` for now).
3. **A composite has two verdicts.** The combinator over its parts, and an oracle on its own statement. When they disagree, the decomposition is wrong: parts pass and the top fails means a part is missing; parts fail and the top passes means a part is wrong or overfitted. Each disagreement becomes a proposed change to the hierarchy.
4. **Intelligence turns into mechanism through operation.** When the top oracle keeps agreeing with the combinator, it is sampled, then dropped. When a model resolves a failure, it leaves a mechanical check or repair behind, so the same failure never needs intelligence twice. Health measure: model calls per tick, trending to zero.
5. **Recovery escalates by cost.** Check fails → mechanical repair (restore the last passing commit) → model, given the failing check → human.
6. **Garbage collection by reachability.** An output or loop lives while a path leads to it from the root. Being referenced is not enough: loops that cite each other form a cycle with no root.
7. **The human maintains the hierarchy.** By accepting agents' proposals, or by proposing changes that agents test. Authority sits at the top levels; lower parts are delegated, bounded and revocable.

A concrete system adds its own input and output on top. Coherence Dialogue is one: questions arrive through dialogue and answers are compiled from the hierarchy.

## Design notes from the 17 December dialogue

- **Questions are unarticulated properties.** A question is sensed; a property is named and carries an oracle. Only properties count as roots for garbage collection, because reachability must be checkable mechanically.
- **Questions are also the test suite.** A question the hierarchy answers is a query. A question it fails on, or answers two ways, is the signal that evolves it.
- **The root must make something garbage.** Test any candidate root by replaying past work: it should sweep the waste and keep what mattered. Replayed on placebo's week, "doing work improves the capacity to do future work" swept the framework-quote polishing and kept R006 and the self-prediction trials.
- **The top statement carries the purpose.** A root defined only by its verifier invites Goodhart: loops satisfy the check and miss the point. Placebo's casebook loop passed every quote check while serving nothing.
- **A forest forms by composition or division.** One root per running system. Systems compose by making one root a part of another; a subtree that no longer needs its root splits off as its own system.
- **Composition pins versions; authority composes.** The composer pins the commit of the part it relies on; the part keeps its own maintainer; the composer decides when to move the pin.
- **Property and aspect.** Every node is a property. A property that applies at every node rather than under one parent (evidence on every claim, times in ET) is an aspect, in the aspect-oriented-programming sense. Name the kind once there are enough of them.
- **Properties outlast models.** Skills, harnesses and orchestration are tuned to a model and lose value with each new one; a property states what must hold whoever satisfies it. The hierarchy is the durable asset, as a SQL query outlasts its execution plan.
- **The two-verdict mechanism has already run once, by hand.** On 16 December placebo's spreadsheet case passed every part of `trial.sensitive`; Peter asked "still cheating?" — the top oracle disagreeing with the combinator. The fix added the part `intelligent`.

- **Properties are executable memory.** A property is something learned that enforces itself: a lesson that runs on every tick instead of waiting to be read. Mechanization is proceduralization in the cognitive-science sense (Anderson's ACT-R: declarative knowledge becomes procedure with practice). A property keeps both halves: the oracle is the procedural part; the statement, casebook and history of changes are the declarative part, which is what lets it be questioned, evolved and collected. Garbage collection is the forgetting.

- **Every change to the memory carries its record.** Adding or changing a property keeps an entry with explanation, receipt and evidence; to be worked out. Starting points: the commit is the entry (git already keeps the diff, author and time; trailers carry the rest, as placebo's rule 12 `Property:` trailer does). Candidate fields: the triggering case (the disagreement that prompted it), the reason, the authority that accepted it, a prediction of which casebook verdicts will flip, and the observed verdict diff from running the old and new oracle over the casebook. The verdict diff is the receipt: mechanical, and cheap to check. Prior art: SIM's attempt records (rationale, predicted and observed outcomes, provenance), architecture decision records, reversible database migrations. The rule for a good record is itself a property, and evolves like any other. That property ("changed") is enforced mechanically: a required check fails any commit that touches a property without the record's trailers, and runs the old and new oracle to produce the verdict diff. Placebo already has the pattern: its workflow fails a commit that changes a `.cue` schema without a `Schema-Agreed:` line. "Changed" governs its own changes too; only the commit that creates it is exempt, as the base case.

## Cambium: coherence as the root (17 December, in iteration)

Name: Cambium (settled 17 December; earlier working name CPF, coherent property framework). Drafts live in [cambium/](../cambium/). Defined within itself. Three layers: kernel (nothing can be subtracted), core, app (`hello_world`).

**Root property.** `coherent`: the identity of the whole is preserved across its different articulations. Unfolding it at any node answers three questions: what is the whole, along which dimension does it articulate, what are its two opposing articulations. The oracle asks what would show the identity has been lost. Coherence is both the property to satisfy and the principle of decomposition; no separate decomposition principle is needed. This replaces the earlier start, which decomposed coherence into a list of desirable properties.

Articulations found so far, written A ⟨ whole ⟩ B:

| Whole | Articulations | Note |
|---|---|---|
| The greeting (`hello_world`) | given ⟨ greeting ⟩ received | The words can be uttered without greeting anyone |
| A property | generator ⟨ property ⟩ verifier | One statement read in two directions; hard-to-construct, easy-to-verify is the asymmetry between them |
| Restoration of coherence | repair ⟨ restoration ⟩ learning | Hold the property, change the instance; or hold the instance, change the articulation of the property. Placebo's spreadsheet case was learning |
| A judgment | intelligence ⟨ judgment ⟩ mechanism | Mechanization preserves the identity of a judgment through a change in how it is performed |
| The system (kernel) | maintainer ⟨ system ⟩ maintained; before ⟨ maintaining itself ⟩ after | The system after must be able to be the maintainer in the next articulation |

Proposed in iteration, not yet agreed:

- **The oracle of coherence is a round trip.** Cross to the other articulation and back, and compare: generate then verify; mechanize then compare with the intelligent judgment; maintain, then check the result can maintain. Same form as `decode(encode(x)) == x`.
- **Which pair is incoherent picks the direction.** Instance against property: repair. The property against its own articulations (top statement against parts): learning.
- **A judgment survives mechanization on the cases seen.** Mechanism holds its extension; intelligence holds its intension. It stops being the same judgment on a case outside what the mechanism was drawn from, which is where intelligence is recalled.
- **Established names.** Repair and learning are the two directions of fit (Anscombe, Searle): world-to-word and word-to-world. Maintainer = maintained is autopoiesis (Maturana, Varela) and the self-hosting compiler.
- **Open.** What chooses the dimensions at a node, now that two opposites are complete within a dimension by construction. Test: re-derive `trial.sensitive`'s parts from articulation alone and see whether `intelligent` and `valid` appear without the incidents that produced them.

**From the 17 December exchange with GPT (relayed by Peter).** Agreed by Peter unless marked.

- *Seed.* The whole human-authored system is one statement: "`hello_world` — the repository greets its reader with 'Hello, World' in its README." Everything else has a default; the default oracle interprets natural language and is replaceable without changing the property.
- *One type.* There is one type, Property. Having parts is a stage in its life and a derived fact. Decomposition and mechanization are independent dimensions.
- *Composition and application.* Composition says what constitutes satisfying a property. Application says what other properties must hold about a property and its realization (`compound.sound`, `oracle.faithful`); defined once with where it applies, as an aspect.
- *One loop.* Does the property hold; if not, make it hold; verify. Evolution is that loop applied to framework properties (mechanization, learning, fidelity), since nothing in `hello_world` asks the system to get better at maintaining it.
- *Self-hosting.* The framework is itself property-driven. Generation 0 is a handwritten interpreter; generation 1 is produced by applying it to the framework's own properties; the test is whether generation 2 can be produced without generation 0. Precedent: `compound.sound` applied to itself failed, and a loader constraint now covers the gap.
- *Transition log.* Git is the log; each property transition carries a CUE-validated record, and nothing merges unless it validates. Two transitions move the verdict in opposite directions: repairing an artifact (fail → pass) and improving a property (an inadequate artifact passes → the same artifact fails). Each record names what stayed invariant and what changed.
- *Intelligence changes the criterion of identity.* Unifying two things treated as different and separating two things treated as the same are one operation. Identity is relative to the property (the ICW point). Continuous inquiry asks both questions of every established property, even when everything passes.

Claude's additions, proposed:

- *The corrupted-script regress ends at content addressing.* A mechanism is a hash in an accepted commit. One aspect covers every artifact, scripts included: the working tree matches the last accepted commit, except where a change carries a valid transition record. A change with a record is evolution; a change without one is corruption, restored by checkout. The trusted base is what cannot restore itself: the git remote, the interpreter, the record check.
- *The framework seed is also one statement with no parts,* e.g. "Properties entrusted here are kept true, with less intelligence each time." The six-part list (satisfaction, fidelity, recovery, learning, mechanization, economy) is derivable from three articulations: repair ⟨ restoration ⟩ learning; intelligence ⟨ judgment ⟩ mechanism, with fidelity as its coherence; remembering ⟨ memory ⟩ forgetting. Let operation find them.
- *Generation 0 is git, one `reconcile(property)` function, and the transition record.* The record is the one thing that cannot be discovered later, because unrecorded history is gone.
- *The two inquiry questions have mechanical generators.* Mutation testing: change the artifact so the property should fail; a mutant the oracle still passes shows two things wrongly treated as the same. Metamorphic testing: change the artifact in a way that should not matter; a flipped verdict shows two things wrongly treated as different. Intelligence judges only the survivors.
- *Inquiry needs a stopping rule,* or it is the quote-polishing loop again: stop after N rounds that change nothing, resume when the property or its environment changes.

- *Follow the substitutions (GPT, 17 December).* A dimension becomes relevant wherever one articulation is used to stand for another: a score for success, a statement for intent, a script for a judgment, a successor for its predecessor. Each is an implicit identity claim and a candidate coherence property, and the system produces them by operating. Also from that round: a mechanism embodies one articulation of a judgment and can fail in both directions; if intelligence returns only when a mechanical check fails, the system cannot find its own false positives; the round trip holds up to equivalence under the property and needs independent grounding; the kernel has a second articulation, system ⟨ boundary ⟩ environment. GPT reports placebo's `framework.composable.closed` scorer accepting a correct verdict with an irrelevant quote, 2 of 2 (not re-run here).

**Kinds of incoherence, unfolded from the statement (17 December, proposed).** "{whole} is present as {a} and as {b}" asserts three things, and each can fail:

| The statement asserts | It fails when | Peter's 3 December name | Case in `coherent` |
|---|---|---|---|
| One: a single whole | a and b present different wholes | split | transfer, two other payments |
| Two: two ways of being present | a and b are one way counted twice, or the whole is equated with one of them | collapse (freeze is collapse onto one moment) | backup that is a link |
| As: each is a way the whole is present | a or b exceeds the whole (contradicts it) or falls short of it (lacks what it requires) | — | refund (exceeds); oracle without evidence (falls short) |

A pass needs evidence for all three; with evidence missing for any, the verdict is unknown. Reification (the whole kept as a third thing beside a and b) is not yet placed. The test of this table is a real incoherence that fits none of the three rows.

**Guards from TSC and cnos** (proposed 17 December; each to become an enforced check in the `hello_world` repo, since a lesson counts once it runs):

1. *App first.* Nothing enters the kernel or core until `hello_world` needed it. The framework is extracted from the running app. (TSC formalized before a case ran; cnos got lost making the mechanical cells work.)
2. *An articulation earns its place by yielding an oracle or changing a decision.* (Peter's 16 November rule for any new perspective.)
3. *Complexity trip-wire.* When a formulation needs more clauses, step back and question it. (The 18 November rule from the ICW runs.) Candidate check: a size budget on the kernel.
4. *A stop condition written before the build.* What result would make us drop Cambium.

## Hello World

Its own repository, later.

- **Seed:** one composite property, "README with Hello, World". No parts, no scripts.
- **Tick:** compile the README from the property, judge it with a model oracle, recompile on drift.
- **Growth:** the seed is ambiguous on purpose (exact string? other text allowed? must the file exist first?). Each oracle disagreement settles one question as a new part.
- **Done:** the property is held true by mechanism alone — a `grep` check and a script writer — with intelligence invoked only when the check fails and mechanical recovery does not hold.

## Prior and current art

Every element exists. The combination, and the run-time evolution of the hierarchy, is what this idea adds. No novelty is claimed for any part.

| Element here | Closest art | What it shows | Where this differs |
|---|---|---|---|
| Name | [Property-driven development](https://opus.bibliothek.uni-augsburg.de/opus4/files/44841/44841.pdf), Baumeister, Knapp, Wirsing, SEFM 2004; also used for [property-based TDD](https://dev.to/meeshkan/introduction-to-properties-driven-development-547g) and [hardware design](https://eit.rptu.de/fgs/eis/research/pdd) | Development led by properties that tie tests and formal specs together | Extends the term from development time to a running system that evolves its own properties |
| Hierarchy with AND refinement, completeness of the split | KAOS goal-oriented requirements engineering ([SysML/KAOS](https://arxiv.org/pdf/1811.04732)) | Goals refined into subgoals that must all hold; leaves assigned to agents | KAOS refines at design time by an analyst; here oracle disagreement at run time drives refinement |
| Claims down to evidence | Goal Structuring Notation, assurance cases ([GSN](https://en.wikipedia.org/wiki/Goal_structuring_notation)) | A top claim decomposed until each subclaim rests on evidence | Same shape; here each leaf's evidence is a live oracle, re-run every tick |
| Hierarchy as source, artifacts regenerated | Spec-driven development, "spec-as-source" level ([Piskala 2026](https://arxiv.org/pdf/2602.00180); [GitHub Spec Kit](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/2-review-spec-driven-development-approach)) | Specification as source of truth, code continuously regenerated | Specs there are prose behaviour descriptions read by a coding agent; properties here carry oracles and evolve from their own failures |
| Tick that restores the property | Kubernetes controllers ([docs](https://kubernetes.io/docs/concepts/architecture/controller/)) | Declared desired state; level-triggered loops close the gap | Same loop; the desired state is a property hierarchy that itself changes |
| Monitor, analyse, plan, execute | MAPE-K self-adaptive systems, now with LLMs in analyse and plan ([KIT 2026](https://publikationen.bibliothek.kit.edu/1000194592)) | Feedback loop toward system goals, intelligence in the middle | Intelligence is expected to leave the loop over time |
| Intelligence leaves mechanism behind | Soar chunking ([manual](https://soar.eecs.umich.edu/soar_manual/04_ProceduralKnowledgeLearning)); Anderson's knowledge compilation (1983) | An impasse triggers deliberation; the result is compiled into a rule so the impasse never recurs | The direct ancestor of point 4; here the "rule" is a script or check committed to git |
| Same, with LLMs | [LLM-as-Code](https://arxiv.org/pdf/2606.15874) (2026); [PROJ reflector](https://arxiv.org/pdf/2607.03766) (2026); "deterministic code before the LLM" practice | Program owns control flow, LLM called only where judgment is needed; distilled strategies reduce LLM calls | Mechanization is organised per property and measured as system health |
| Declarative LM calls, compiled, with assertions | [DSPy](https://arxiv.org/abs/2310.03714) and [DSPy Assertions](https://arxiv.org/pdf/2312.13382) | Signatures say what, a compiler finds how; assertions retry and self-refine | Closest LLM framework; its signatures are typed I/O, here the unit is a verifiable property with a casebook |
| Pruning by measurement | [Cortex](https://arxiv.org/abs/2610.14216) (2026) | Agent skills and rules evolve and are pruned when measurement does not support them | Pruning applied to skill text; here to properties, mechanisms and outputs alike |
| Memory of why, not just what | [Self-Improvement Memory](https://arxiv.org/abs/2611.18856), Google 2026 | Carrying edit rationale and predicted-vs-observed outcomes transfers better than carrying the evolved harness | Supports keeping the hierarchy's evolution history (rejections with reasons) as part of the system |

## What to borrow

For Hello World:

1. **Verdict cache (record and replay, as in LLM-as-Code's pinned call sites).** Key each oracle verdict by the hash of what it judged. An unchanged input never calls the model again. The first mechanization comes free.
2. **Level-triggered reconciliation (Kubernetes).** Each tick compares current state to the property and acts on the gap, never on events. Idempotent by construction, so a missed tick costs nothing.
3. **Retry with the failure fed back (DSPy Assertions).** The model step of recovery receives the failing check and its message, and retries a bounded number of times before escalating.
4. **Passing runs become cases (DSPy bootstrapping).** Every pass the top oracle confirms is stored as a pass case. The casebook grows from operation.

For the hierarchy, later:

5. **Requirement or expectation (KAOS).** A property the system controls gets repaired; a property about the environment (GitHub is up, a source still exists) can only be monitored and escalates on failure.
6. **Obstacle analysis (KAOS).** For each property, generate what would make it fail, before operation finds it. Each obstacle is a candidate part or test.
7. **Strategy and undeveloped (GSN).** Each composite records why its parts are believed to cover it; the top oracle's disagreements argue against that record. A property with no parts or oracle yet is marked undeveloped.
8. **Ownership garbage collection (Kubernetes owner references).** Each artifact names the property that owns it; deleting a property cascades to what it owned. Reachability GC with a ready mechanism.
9. **The utility problem (Soar chunking, Minton's explanation-based learning).** Learned rules can slow a system as they accumulate. Every mechanism records how often it fires and what it saves; low-utility ones are collected. Mechanization has a cost and gets GC too.
10. **Impasse types (Soar).** Classify why intelligence was needed — no applicable check, conflicting checks, check failed to repair. The class says which kind of part to add.

## Open questions

1. When does a top oracle move from always-on to sampled: a fixed count of agreements or a statistical bound?
2. Can an agent change the root, or only the human?
3. Does generating artifacts from properties work, or only verifying them? Placebo's evidence so far supports properties as verifiers; generation is untested.
