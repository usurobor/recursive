# Cambium design

Structure follows the Rust RFC template (summary, motivation, guide-level and reference-level explanation, drawbacks, rationale and alternatives, prior art, unresolved questions, future possibilities), with goals and non-goals from the Google design-doc convention and a decision log in the style of architecture decision records. Times are US Eastern.

Status: draft. The root property `coherent` is accepted at 1.0.0. Experiment 1 ran on 17 December: a handwritten loop interprets an entrusted property on the console. Peter has since separated runner from kernel; that loop is a specimen and the kernel is open again.

## Summary

Cambium is a way to build a system as a hierarchy of properties under one root purpose. A property is a statement that can be judged, taught by cases. The properties are the only thing a human maintains. Everything else (documents, scripts, checks) is produced to satisfy them, judged against them, and removed when no property needs it. Intelligence works where something is being settled for the first time; what it settles becomes mechanism.

## Motivation

Peter's aim is an engineer's point of view on how to build agentic systems properly. Three failures in his own work set the problem.

1. **Systems built as skills, agents and loops drift from their purpose.** Placebo ran eight scheduled loops from 14 to 17 December. They made about a third of the repository's commits and moved its question by one number. Each loop kept doing the job of the day it was written while the direction moved in chat; half of them maintained the other half; nothing could say which work to delete ([review](https://github.com/usurobor/placebo/blob/main/reviews/pause-2026-12-17.md)).
2. **Knowledge held as text does not act.** On 17 December Claude drafted this project's root property four times below what the same session had established, and each time a question from Peter that carried no new information fixed it ([case](../coherence/cases/2026-12-17-cambium-casebook-drift.md)). Lessons files, runbooks and saved preferences work only if someone reads them at the right moment.
3. **Skills and harnesses are tuned to one model.** Placebo's trials found that where a skill changed a result it mostly supplied what the scorer checks, and a study read on 17 December found the reasons behind harness edits carried to a new model better than the edited harness ([Self-Improvement Memory](https://arxiv.org/abs/2611.18856)). A statement of what must hold outlasts the model that satisfies it.

What is wanted: a system where doing work improves the capacity to do future work, where the human maintains purpose and judgment, and where every piece of the system can say what it is for.

## Goals

- The smallest hierarchy of properties that sustains itself: it holds its properties true and gets cheaper at doing so.
- Start from a seed (one statement) and let operation grow the rest.
- Define Cambium in its own terms, as a compiler compiles itself.
- Every verdict comes with evidence that is cheap to check.
- The human's work is accepting or proposing changes to properties.

## Non-goals

- An agent runtime, harness or orchestration layer. Model providers build those.
- Autonomy without a human. The human holds the root.
- A useful first app. `hello_world` is trivial on purpose, so the system's own evolution is visible.
- A new language or compiler. YAML, CUE, git and GitHub Actions are the substrate.
- Novelty for any single element. See prior art.

## How it is meant to work: `hello_world`

Intended behaviour. None of this has run.

1. **Seed.** A human writes one statement: the program greets its user with "Hello, World" on the console. No parts, no script.
2. **First tick.** There is no `check.py`, so a reader judges. The property fails: no program exists. Intelligence writes one. A recorded run shows the console line; the reader passes it, citing the run as what carries the greeting from source to console.
3. **Mechanism appears.** The judgment has now been made. A script that runs the program and compares the line is written as `check.py`, beside `check.md`. From here a tick costs no model call.
4. **Something breaks.** The source is corrupted. `check.py` fails. The first remedy is mechanical: restore the last commit that passed. Intelligence is called only if that does not hold.
5. **The check itself is wrong.** The program prints "Do not print Hello, World" and `check.py` passes it. A reader sampled as an audit disagrees. The thing has not changed; the property's articulation is inadequate. A new case, or a new part, is proposed, with the verdicts it flips as evidence. The human accepts or rejects.
6. **What the human sees.** A short queue of proposed changes to properties, each with its evidence. Not the scripts.

The claim under test: starting from step 1, the system reaches a state where its properties hold by mechanism, intelligence is called only at failures and audits, and the hierarchy it grew was written by nobody.

## Reference

### The root property

`coherent`: **"{whole} is present as {a} and as {b}"**. The whole is the one thing; a and b are candidate ways it is present. The verdict is pass, fail or unknown.

The statement asserts three things, and each can fail:

| Asserts | Fails when |
|---|---|
| One whole | a and b present different wholes |
| Two ways | a and b are one way counted twice |
| Each is a way the whole is present | a or b contradicts the whole, or lacks what it requires |

A pass needs evidence for all three. Evidence missing for any gives unknown.

Every other property is `coherent` applied. A property is a whole; its statement, the thing it is about, its check as prose and its check as code are ways it is present. The first attempt at an application, `casebook.faithful` (a property is present as its statement and as its cases), was rejected on 17 December; see Appendix B.

### A property

One type, validated by [property.cue](property.cue).

- **File.** `property.yaml` holds `statement`, `why`, `parameters` and `cases`.
- **Cases.** A case is an input (one value per parameter, plus `evidence`) and an expected output (`verdict`, `reason`). Each kind of failure appears as a failing case and a passing case that differ in one input field. Cases come from several subjects.
- **Tests.** `tests.yaml` holds held-out tests of the same shape, in subjects the cases do not use. A judge never sees them.
- **Directory conventions.** A file is named for its role and its extension says who performs it: `check.py` is the check by script, `check.md` the same check by a reader. With neither, the default reader judges from the statement and cases. Subdirectories holding a `property.yaml` are the property's parts. A property's name is its path.
- **Mechanizing** adds `check.py` and leaves `property.yaml` unchanged.

### Checks on every push

[The workflow](../.github/workflows/cambium.yml): every property file matches the schema; a deliberately broken file is rejected; [lint.py](lint.py) confirms placeholders match parameters, every failing case has a passing case differing in one field, and no test repeats a case. The linter checks form only: with the verdicts of a pair swapped it still passes, so whether the cases teach the statement needs a reader; a commit that changes the schema carries a `Schema-Agreed:` trailer.

### A probe: a reader judging described inputs

Not the agreed meaning of "runnable"; that is unresolved question 1. The reader here judges words about a and b. It never touches the things themselves, gathers no evidence, and repairs nothing.

[run.py](run.py) settles one input against a property and returns a verdict, a reason and who settled it. It follows the directory conventions: `check.py` if present, else a reader given the statement and cases (and `check.md` if present). The reader is one headless Claude Code call on Haiku in an empty directory, limited to one turn, on the subscription token.

[The workflow](../.github/workflows/cambium-run.yml) makes a commit the request:

- Commit `cambium/<property>/inputs/<name>.yaml`; the verdict is committed to `cambium/<property>/verdicts/<name>.yaml`.
- Change a property's `property.yaml`; each of its cases is settled with that case withheld, and the table is committed under `runs/`.
- A call that never reaches whoever settles it fails the run. It is never counted as a verdict.

First runs, 17 December: `coherent`'s nine cases each returned their own verdict when withheld (9 of 9); its eleven held-out tests matched 97% with the statement alone and 94% with the cases ([report](coherent/runs/tests-2026-12-17-1655/REPORT.md)).

### Agreed in outline, not built

- **One loop.** Does the property hold; if not, make it hold; verify. Evolution is the same loop applied to Cambium's own properties.
- **Two ways to restore coherence.** Repair holds the property and changes the thing. Learning holds the thing and changes the property. A change record says which was held.
- **Git is the log.** A change to a property carries its reason and evidence.
- **Removal by reachability.** A mechanism or output lives while a path leads to it from the root.

## In iteration: the two-property experiment (17 December, 5:41 PM ET)

Proposed in the exchange relayed by Peter; additions marked Claude. Nothing here is decided or built.

**The experiment.** Can the kernel run Hello World with two properties and nothing else: `coherent`, and `hello_world`, "On invocation, the system greets its user with Hello, World on the console"? No scripts, no cases for the app, no mechanization, no learning. The core stays empty; think of it as a standard library of properties available for composition.

**The property is the program.** `hello_world` is a program written in English and the kernel is its interpreter. First tick: observe (the console is empty), verify (fail), generate (intelligence proposes printing the greeting), act (the kernel writes it), observe, verify (pass), rest. The second invocation does the same and calls intelligence again. A standalone program would come later, as a consequence of a library property such as `economical`.

**The kernel's capacities,** as two articulations: observe ⟨ interaction with the environment ⟩ act; verify ⟨ interpretation of a property ⟩ generate. The environment supplies intelligence and the console.

**Is the kernel itself a property?** Candidate statement: "All properties entrusted to the system hold."

Claude's additions:

- *This is a definition of runnable.* A property is runnable when the kernel can interpret it: observe, verify, generate, act. `coherent` does not run by itself; it is how verify is done. Here: the whole is the greeting, a is the statement of `hello_world`, b is the observed console.
- *A fifth capacity follows from `coherent`: record.* A pass needs evidence that the observed line belongs to this invocation (the case of a line printed by another program). Without a record of its own acts the kernel can only return unknown and never rests.
- *Generate and verify are separate calls.* One call that proposes and approves is one way counted twice.
- *The kernel is a property and also a handwritten first realization,* as a self-hosting compiler still starts from a binary. `hello_world` passing is the evidence that the realization is a way the kernel property is present. "Entrusted" means the roots the system has committed to; `coherent` is applied, never entrusted.
- *What keeps the experiment from being trivial:* the kernel never mentions greetings. Change only the statement of `hello_world` and the behaviour changes; nothing else is edited.
- *The parameter question dissolves.* `hello_world` needs no parameters and there is no program source; the kernel binds the whole, a and b.

### Experiment 1, run on 17 December

Built at GPT's "yes" to the definition above, relayed by Peter. [kernel.py](kernel.py) is the first handwritten kernel: load, then observe, verify, generate, act and record until the entrusted property holds. It knows one action, `write(text)`, and contains no word about any property. `cambium <name>` runs one tick; a commit to `cambium/<name>/tick.yaml` requests one in the workflow.

| Tick | Console | Steps | Calls | Outcome |
|---|---|---|---|---|
| `hello_world`, first | Hello, World | fail, write, pass | 3 | rest |
| `good_morning` (only the statement differs) | Good morning | fail, write, pass | 3 | rest |
| `hello_world`, second | Hello, World | fail, write, then the verdict could not be read | 3 | not a result |
| `hello_world`, third | Hello, World | fail, write, pass | 3 | rest |

Records: `hello_world/ticks/`, `good_morning/ticks/`.

- **The swap test held.** With the kernel untouched, a different statement gave a different line on the console.
- **Each invocation calls intelligence again,** as expected with an empty core: nothing is kept between ticks.
- **Two faults, both in the handwritten parts, both fixed.** The verifier's reason quoted `write("Hello, World")` and broke strict JSON, so one tick ended as "not a result"; the reader of verdicts now tolerates that. One workflow run lost two tick records by pulling before committing.
- **Not shown:** anything beyond one action and one line; behaviour when the generated action is wrong; any learning.

## In iteration: runner and kernel are different things (17 December, 7:59 PM ET)

Peter's thoughts, captured at his request, then GPT's reply to them. Nothing here is decided.

**Peter.** What is wrong with experiment 1: there can be many runners (console, GitHub Action, web app, UI). A runner cannot have or know a `write` operation; its job is to execute the kernel. At first the only way to do that is probably to invoke intelligence and pass it the kernel property, because the system does not yet know what environment it is being instantiated in. That intelligence has to work out the environment and what "greet" means there. Since there are many possibilities it does some default, or captures it as a property ("greeted: written to console", "greeted: written to README"). Doing so evolves `hello_world` from a generic purpose to a more specific one, with the human able to accept or reject. Later, that intelligence can replace the loop the runner invokes with a mechanical thing that fits that runner (Python where it is Python).

**GPT.** The runner was conflated with the kernel. The runner's responsibility can be as small as instantiating Cambium in an environment: invoke intelligence with the kernel property, the entrusted properties, and access to the environment through whatever capabilities it provides.

- *The first tick is already evolution.* With the app as "The user is greeted with Hello, World", intelligence discovers where it is and what a greeting is there: a line in a terminal, a line in a README, a landing page, a Telegram message. The first thing Cambium generates may be a property. It is a hypothesis until the human accepts it; the original property is unchanged.
- *Two independent dimensions.* Meaning: a generic purpose becomes more specific properties. Execution: intelligent interpretation becomes mechanical implementation.
- *The kernel too.* Intelligent interpreter ⟨ kernel ⟩ mechanical interpreter; the kernel property stays the same.
- *The correction.* We were preparing to handwrite the very thing we wanted the system to discover.

**What this makes of experiment 1.** `kernel.py` is a console runner and a kernel in one file, with `write` and the console written in by hand. It stands as a specimen of the mechanical interpreter a system might arrive at for one environment, and as something to compare against. It is not the kernel.

**Claude's notes for the next round.**

- A runner that only instantiates is close to what an agent command line already is: one call with tools in a directory. That fits the non-goal of building no runtime. What Cambium adds is what the call leaves behind: properties and mechanisms.
- Peter, 8:06 PM ET: a runner can be a shell that takes a root property and invokes a model, but it is probably more than an agent command line. Claude's candidate list of what a runner does beyond one model call: choose mechanism before intelligence (run the mechanical interpreter if one exists for this environment, else invoke the model: the `check.py` before `check.md` rule applied to the kernel itself); keep verify and generate in separate contexts; tell the model what environment and capabilities it has; keep the record; carry proposals to the human. The agent command line supplies one leg of that, the call to intelligence.
- Peter, 8:07 PM ET: so somewhere the running system starts accumulating "wood". Claude's candidate for where: in the property's own directory tree, which git already keeps. An accepted reading for an environment is a part (a subdirectory, e.g. `hello_world/console/`); the mechanism that performs or checks it sits beside that part (`make.py`, `check.py`); the tick records are the rings. The runner looks in the tree first and calls the model only where the tree has nothing.
- Peter, 8:35 PM ET: the wood should probably be a different tree. And: we seed the system and it starts evolving; is the initial seed preserved somewhere? Claude's candidate: split by who authored a thing and whether it can be regrown. (1) Seed: the human's statements, changed only by the human; fixed by a git tag, so its hash names the lineage and every record can cite the seed it grew from. (2) Accepted readings: proposed by the system, accepted by the human; lost if deleted, since the human would have to decide again. (3) Wood: scripts and records, one tree per environment the seed is instantiated in; deletable, because the system can regrow it from (1) and (2). Kubernetes keeps the same line between `spec`, written by the user, and `status`, written by the system. A test follows: delete the wood, run again, and see whether the properties come to hold again.
- The runner still fixes something: the capabilities it exposes. Those are the deterministic executors of Peter's 7 December principle; intelligence proposes and acts only through them.
- Verification stays a separate fresh call, or the instantiating intelligence grades its own work.
- An environment reading acted on before acceptance should be reversible; a durable change (editing a README) is proposed first.
- A next experiment could instantiate the same two statements in two environments and compare what "greeted" becomes in each, and whether the reading is recorded as a property.

## In iteration: a trail of failures, with git as its log (18 December, 4:37 PM ET)

Built in placebo in one evening, outside Cambium's machinery. Recorded here because it does what Cambium's properties were meant to do, with far less.

**What it is.** Three things, each in the place the substrate already gives it:

| Part | Where it lives | What it holds |
|---|---|---|
| The summary | [`TRAIL.md`](https://github.com/usurobor/placebo/blob/f783117/TRAIL.md) | One row per property: a word or two, and one sentence showing a real failure of it |
| The current state | [`AUDIT.md`](https://github.com/usurobor/placebo/blob/f783117/AUDIT.md) | The latest audit's findings; each run replaces the file |
| The log | `git log` | One commit per audit, with one `Trail: <property>` line per finding |

A fresh model [audits](https://github.com/usurobor/placebo/blob/f783117/.github/workflows/audit.yml) the repository against the trail. A [script](https://github.com/usurobor/placebo/blob/f783117/tools/audit_trailers.py) turns its findings into the commit's trailer lines, so no agent has to remember to. `git log --format='%(trailers:key=Trail,valueonly)' | sort | uniq -c` counts how often each property was found broken. [`AGENTS.md`](https://github.com/usurobor/placebo/blob/f783117/AGENTS.md) tells any agent to read the trail first and to name the rows that bear on its task.

**What it suggests for Cambium.**

1. **A property needs a word and one real failure, and no definition.** The model already knows what "fair" or "consistent" means. What it lacks is the prompt to ask the question in the right place. The row points; the model supplies the meaning.
2. **The file is its own schema.** A `Trail:` line is valid when its word is in the trail's first column. Adding a row makes a word valid; no separate schema says so.
3. **The log is written by the checker.** A convention that asks an agent to label its own fixes will be skipped. The audit that finds the failure writes the record.
4. **Nothing accumulates in the tree.** The table is overwritten and history keeps the records. This is the seed-and-wood split with git as the wood.
5. **Properties come from failures.** Each row was added after something broke, with the instance as its sentence. None was designed ahead.
6. **The shape of a loop** (added 18 December, 5:21 PM ET, after the log broke). Intelligence returns data in a fixed shape; a schema checks it; everything after that is mechanical: the document, the commit message, the counts. The audit first returned prose and a script read property names out of it. The third audit wrote the line differently and every finding was logged under the wrong label, with no error ([the commit](https://github.com/usurobor/placebo/commit/ff81d30)). The trial runner already had the right shape: calls are stored as records and the report is generated from them. So the rule splits by reader. Text a model reads needs no schema. Text a model writes for a machine to read needs one, enforced, failing loudly.

7. **One loop at every level** (Peter's reading, 18 December, 5:55 PM ET; not yet tested). Each operation has the shape generate < do > verify: a model generates, something is done with the result, a check verifies it. A run of the repository is the next level up, do < system > update, in the sense of Friston's free energy principle: act, then revise the model by the error. Placebo has the literal form of that already, with predictions committed before a run and the result read against them. The claim is that the loop, once defined, unfolds into the concrete operations. The evidence so far runs both ways. Against: the three operations were built by hand first and the shared shape was noticed afterwards. For: once the shape was written as a table (what the model returns, what scripts verify, what gets rendered), the design of a fourth operation, a change request, came from filling in the same columns. The test is to derive the next operation from the loop alone and see whether anything has to be invented.

**What it showed on its first day.** Two audits by one fresh Sonnet copy each, about $0.70 a run, found about 30 confirmed problems in files written that evening. The second audit's findings fell on consistent (8), checked (4), complete (2), and current, linked and measured (1 each). Rows repeated before and after the trail existed.

**Not shown.** That reading the trail prevents a failure. The audits catch failures afterwards. Whether findings per audit fall over time is the test, and it has not run long enough to say.

## In iteration: the model's reply is user input (18 December, 8:22 PM ET)

The current best statement of how to build a system with a language model inside it. It comes from one evening of rebuilding [placebo](https://github.com/usurobor/placebo), where every rule below was added after something broke. Peter's observation at the end: the result looks like model, view, controller.

**The rule.** Treat a model's reply the way a web application treats a submitted form: never trusted, checked for form, checked against what is already known, and sent back with the error when it fails. Everything else is ordinary code.

**The parts, in the words of that pattern.**

| Part | In placebo | What it must never do |
|---|---|---|
| Model: the stored data | JSON records in the run folder, each kind with a CUE schema | Be edited by hand, or hold text a script has to parse |
| View: the renderer | A script that writes the report from the records | Compute a result, call a model, or render a partial report when a field is missing |
| Controller: the loop | One file, [`tools/step.py`](https://github.com/usurobor/placebo/blob/2671afb/tools/step.py): build the input, call the model, validate, check, render, commit | Name any one operation, or let a second file call a model |
| The user at the form | The language model | Write a file, a commit message or a document directly |

**An operation is a folder of four files** beside that loop: the instruction the model reads, the schema its reply must fit, a script that checks the reply's facts by running something, and a script that renders it. placebo has five: audit, change, solve, judge, interpret. A new one costs four files and no change to the loop.

**What the evening showed, each with its case.**

1. **A document a model writes freely will drift from any agreed shape.** Trial reports had an agreed shape in prose; 21 of 22 had no chart and no test noticed. The fix was to stop the model writing the document: it returns five fields, and the renderer builds the one report.
2. **The fact check earns its place.** The model wrote the figure 240 into a "measured" cell three times in three runs; it had copied it from the predictions. A script that looks each figure up in the computed results rejected it every time ([record](https://github.com/usurobor/placebo/blob/6cae372e104df1f92a41b92b9934a8057cf8a59f/trials/prime/runs/2026-12-18-2001/interpret.jsonl)).
3. **Send a rejected reply back once, with the reason.** Without that, two runs lost their interpretation to a single wrong figure. With it, the third run was rejected, corrected and passed, for 7 cents.
4. **Text a model reads needs no schema. Text a script reads needs one.** The instruction stays prose. The reply, the trial's settings and each call record have schemas, checked on every push.
5. **The check that finds a problem writes the log entry.** An audit's commit message is built from its validated findings, so the history can be counted by a one-line git command and no agent has to remember a convention.
6. **Removing a tool removes what only it could do.** Replacing the old runner with the loop left five of six trials unable to run, because the reply's schema knew one kind of answer. The guard is a test that runs every trial dry.

**Where it goes past the pattern.** A web application sends a bad form back and stays the same. Here a script that crashes leads to a failing test, and a failing test leads to a fix. The first version did this through a special path and was replaced the same evening; the next section has the design that stands.

**What this does not give.** Form and verified figures. A report can pass every check and still say something dull or misleading. That judgment stays with the maintainer and with an audit that reads for meaning.

**Open.**

- Whether the auditor moves here as a reusable workflow that each repository calls at a pinned commit, bringing only its own trail of failures and a list of what to read. Untested on a second repository, and untested with an empty trail.
- The cost in code: placebo's tools and operations went from about 1,100 to about 1,900 lines in the evening, roughly a third of the growth being tests.

## In iteration: git is the communication layer (18 December, 8:47 PM ET)

Peter's realization at the end of the same evening, and his remark on it: "Again we arrive to this." The earlier designs (cnos, Dialogue) reached the same place from the top down; this time it came from one bug.

**Where it came from.** A script crashed during a run. The first fix was a special path: a failure file, a script that built a request, and a call from one operation into another. Peter's questions took it apart one at a time: a failing test is already a complete request for a fix; a push is already an event; a hook already runs on a push, on whatever machine pushes; a branch already holds an attempt that did not work.

**The design, in three rules.**

1. **Operations never invoke each other.** Each one reads the repository, does its work and pushes. It has no knowledge of which operation comes next.
2. **To ask for a fix, push a failing test.** Nothing else is needed to say what is broken.
3. **One pre-push hook is the whole bus.** Green goes through. Red runs the code operation, which may change code and may not change tests, and the push is made again. After two failed rounds the failing test and the attempts go to a branch named `failed/…`, main stays as it was, and the run fails with the branch named. A person or an agent picks the branch up from there.

**What git supplies, so nothing has to be built.** The state is the tree. The message is a commit. "What happened since I last looked" is a diff. The trigger is a hook. An unanswered escalation is a branch, and the list of them is one command. GitHub supplies a computer and a wake-up, and can be swapped for any machine that can run the hook.

**The resemblance to Erlang** (Peter's, same evening). Small isolated workers that share nothing and talk only by messages; a worker that hits a problem fails loudly instead of defending itself; a supervisor notices the failure and restarts or repairs; what the supervisor cannot handle goes up a level. Here the workers are operations, the message is a commit, the supervisor is the hook with the code operation, and the level above is the `failed/` branch and the maintainer. One difference: an Erlang worker has a private mailbox, and here every worker reads one shared history. That is closer to what the field calls a blackboard: everyone reads and writes one public record.

**Git is also the state of the work, so resuming needs no operation of its own** (GPT's review, relayed by Peter, 9:40 PM ET). The repair above fixed the renderer and stopped; the run that had crashed kept its fallback report. The first idea was a "resume" step. The simpler reading: each operation, whenever it is woken, asks one question of the repository: is anything entrusted to me still unfinished? A run with recorded calls and no full report is unfinished, whoever or whatever caused that. The repair knows nothing about the trial and the trial knows nothing about the repair; both read the repository. Engineers call this a reconciliation loop, or level-triggered as against edge-triggered: act on the state you find, not on the event that woke you. It is the tick of the `hello_world` experiment earlier in this document, arrived at from the other side. The mark of unfinished work is the cheapest one available: a run that has its calls and no report is unfinished (Peter, who rejected rendering every report again on every push as wasted compute). A crash therefore writes no report at all, and the failure record beside the calls says why. Built in placebo on 19 December; its first pass on a real unfinished run has not happened yet. Two conditions make it safe: every action can be repeated without harm, and a step that costs money records its attempts so a wake-up cannot retry it forever.

**Two levels, which the first write-up of this section mixed up** (Peter's correction, 8:57 PM ET). placebo has three operations: audit, trial and code. Borrowing from microservices, they are micro-agents: each is started by a request in the repository, works alone and pushes. Solve, judge and interpret are steps inside the trial operation: one model call each, with a form to fill. A step is called by its own operation, as any function is. Rule 1 is about operations. In placebo today both kinds sit side by side in one `ops/` folder, which is how the mix-up arose; the folder layout should show the two levels.

**Status: shown to work once, on a planted bug (18 December, 9:02 PM ET).** A real run crashed in the report renderer. A step wrote [a failing test](https://github.com/usurobor/placebo/commit/817b97b) and pushed it; the hook held the push, ran the code operation, and the [fix](https://github.com/usurobor/placebo/commit/9cd70b9) landed on main with the test, with no person or outside agent involved. Peter: "first example of self-repairing system. As rudimental as it is." What this run does and does not show: the bug was one missing table entry, planted by us; the system noticed only because the script crashed; the `failed/` branch has run in tests only. It did not remove more code than it added (2,484 lines to 2,544), and it needs a small push command beside the hook, because git fixes a push's contents before the hook runs.

## Proposed: intelligent operations, driven by requests in git (19 December, 8:16 AM ET)

Not built. It answers Peter's question after two days of the work above: an agent was still being handed long prose orders outside the repository to write the code, while trials start from a line appended to a file, audits from a touched file, and fixes from a failing test. What single design covers all of it?

**Three kinds of content.** Everything in the repository is one of these:

| Kind | What it is | Who writes it | Examples in placebo |
|---|---|---|---|
| Request | What someone wants | A person, an agent, or an operation one level up | A line in `trials/RUN`; a failing test |
| Record | What happened | The operation that did the work; never edited afterwards | A run folder's calls; a step's record; a commit and its trailers |
| View | Records, rendered | A script | A trial report, `AUDIT.md`, the list of findings |

Git already gives the tables: a file of requests that only grows, folders of records, and views whose history is the log.

**One rule for every operation.** When woken, find the requests that have no record, do them, commit the records. Views are rendered again from what changed. Who woke the operation, and why, does not matter. This is the reconciliation loop of the section above, applied to all work and not only to resuming.

**How each operation is asked.**

| Operation | A request is | It is finished when |
|---|---|---|
| Trial | A line in the requests file naming the trial and its size | The run folder has its report |
| Code | A branch with failing tests and a few lines of intent | The tests pass and the change is on main; the branch is cleared |
| Audit | A change to main since the last audit, or an explicit ask | Its findings are recorded |

Writing code by the code operation follows from the rule already in force: to ask for code, push failing tests. For a fix that is one test. For a feature it is the tests that say what done means. The operation works on the branch with read tools and as many turns as it needs, and its output is still edits judged by those tests. A branch left red after its attempts is the escalation. So the `failed/` branch of the hook and a request branch are one thing: an open branch with red tests is the code operation's unfinished work.

**The level above.** A goal is a request to a planner, for example "find evidence that a written skill raises the level of a coding agent's work". The planner reads the goal, the findings and the list of ideas, and writes trial requests, each with its plan and its predictions as data. The trial operation runs them. The planner wakes again, reads the results against the goal, and either asks for the next trial or records that the goal is answered. The shape is the one below it: generate, act, verify. The lists of ideas and of system work that placebo keeps by hand are request tables for the planner and for the code operation.

**What the person and the assistant do.** The person writes goals, reads views and picks up escalations. The assistant writes requests and reads views; it stops being the one who does the work.

**Cautions.**

- Design does not go away. A large build becomes an ordered list of tests, and writing them is the design work. It moves into the repository, where it can be read and checked.
- Prose has no tests. A change of wording cannot be asked for as a failing test; the audit remains the check on documents.
- The planner is the piece most like the earlier general frameworks: built before a need. The record of this work says to leave goal generation alone for now.
- Operations still clear their own finished state (the code operation deletes its resolved branches). A separate collector would take that from them; it is in placebo's backlog as design, not needed yet.

**Order of building, if it is built.** First, requests as red branches for the code operation: small, and it replaces the prose orders. Second, a few weeks of real work done that way. Third, the planner, only when writing trial requests by hand has become the slow part.

## Proposed: the unit of work is an operation that carries what it has learned (19 December, 8:38 AM ET)

Peter's design, given as "my human thing": "I feel we simply went from properties to intelligent operations. There's still hierarchy." Not built. It refines the section above and answers a question the two days left open: where do instructions to a model live, and what makes them hold?

**The unit.** An operation is a package with everything it needs to do one kind of work: its instruction, the shapes of what it reads and returns, its checks, and its trail, the record of how this kind of work has failed here. The trail is an asset handed to the model with the instruction. Nothing about the work lives outside the package, so an agent reads what bears on the task in front of it and no more. This is the code rule "related things are together" applied to instructions; a single instruction file for a whole repository breaks it.

**The hierarchy.** There is one operation per kind of work, and it may have sub-operations.

- **Code** is the top level for engineering. Depending on the task it hands the work to design, to code, or to test.
- **Writing** is the same: a top level that hands the work on by what is being written (a README, the findings, a trial report).
- **Trial** and **audit** as they are today; a trial's solve, judge and interpret are its sub-operations already.

Handing work down is a call inside one package, the way a trial calls its steps. Between top-level operations nothing is called: they read and write the repository, as in the sections above. Choosing the sub-operation is itself a small judgment a model returns as one of a fixed set of choices, which code then matches on.

**How the hierarchy grows.** A sub-operation emerges when a trail appears. Nothing is split in advance. When failures of one distinct kind collect in an operation's trail, that kind of work gets its own package and takes those rows with it. Structure is then a record of where the work has gone wrong, and the amount of it is bounded by experience. By this rule placebo has already earned a writing operation: most rows of its one trail are failures of writing.

**The general principle.** Failure results in learning, and the learning is captured in the operation.

**One amendment from the evidence of these two days.** How the learning is captured matters. In placebo, in order of what held:

1. A mechanism: a type, a test, a schema, the hook. Held every time.
2. The message of a check at the moment it rejects. Fixed the reply on the retry.
3. A case with its receipt, the trail row. Helped a reader find the same failure; did not stop it recurring (the row `consistent` has the highest count in the log).
4. A stated property. Set the direction; was broken whenever keeping it cost effort.

So a failure is captured in the strongest form it allows. If a check can hold it, the operation gains the check and the trail row points at it. If only a reader can judge it, it stays a row, and the operation names who judges. The property words of the earlier framework survive as the labels of trail rows.

**One instruction file for the whole repository is not the solution** (Peter, 10:32 AM ET, after the assistant cited placebo's `AGENTS.md` as a rule binding itself: "Agents.md are not for you, they're for operations. Which once again suggests agents.md is actually not a solution."). The file is read by agents sent in from outside to do work by hand, and by nobody else: an operation reads its own instruction, and the assistant talking with the maintainer is governed by him. In this design nobody works from outside, so the file has no reader. Each of its rules has one of two homes. A rule a mechanism can hold becomes the mechanism (the tests before a push, the form of a commit message, records never changed). A rule only judgment can hold goes into the operation that does that kind of work, with its trail (how Python is written here belongs to the code operation; how a report reads belongs to writing). The file is a holdover from the time before the operations existed, and it shrinks as they take over the work.

**Open.**

- Whether a trail handed to the model changes its output, compared with the same instruction and no trail. Untested; placebo is the place to test it.
- Whether a split helps or only moves text around. The first real split will show.
- The cost. placebo's tools went from about 1,100 lines to about 3,700 in two days; a hierarchy adds structure, and the rule that it grows only from a trail is the guard.

## Review of the three proposals above, and what it changes (19 December, 11:38 AM ET)

GPT read the sections above against placebo's code and the seven `prime` runs of the day. Two of its claims of fact were checked on the repository and hold. Where it and the sections above disagree, it is right.

**1. Properties are the fundamental thing; they did not shrink into labels.** The section on operations says the property words "survive as the labels of trail rows". The code says more. placebo's check for unfinished runs is an executable property of a trial. Its list of rule functions for a commit message and for a push is the property framework again, reached through implementation: each rule is a named condition with its own evaluator. Three things, kept apart:

| | What it is |
|---|---|
| Property | What must hold |
| Operation | The capacity to bring it about, or to restore it |
| Trail | The history of finding out what holding it takes |

An operation exists because there is something to maintain. Properties and operations each have a hierarchy, and the two need not match. The ladder of how a failure is captured (mechanism, message, case, statement) is then a ladder of how far a property has been made executable.

**2. "Requests with no record" is not the test of finished work.** A failed attempt also leaves a record, and a finished result can later stop being valid. placebo shows it: of the seven runs, four had the model's prose rejected, and each of those four reports lost its table of prediction verdicts, although a script computes those verdicts and no model is involved ([one of them](https://github.com/usurobor/placebo/blob/af871dc/trials/prime/runs/2026-12-19-1150/RESULTS.md) holds its `predictions.yaml` and has no Predictions section). The renderer writes the table only inside the branch for an accepted interpretation. The check for unfinished runs calls such a run finished, because a report exists. So the rule becomes: an operation, when woken, restores the properties entrusted to it that do not hold. "Has a report" is one such property and a weak one; "the report shows every part a script computed, whatever happened to the prose" is another, and nothing stated it.

**3. Shared properties need a home.** Moving each instruction into its operation is right, and some conditions belong to no single operation: records do not change, every claim has its source, a model is used only where a mechanism cannot do the job, what generates is not what accepts. That shared set is what the earlier work called the kernel. In placebo it is the shared package and the push rules. The migration is also less far along than the proposal reads: three of placebo's instructions still tell their model to start from the one instruction file.

**4. An amendment to "a sub-operation emerges when a trail appears".** A cluster of failures of one kind is a candidate for a split. Whether the split works better is found by trying it.

**The whole, as GPT put it.**

| | |
|---|---|
| Git | Persistent state and history |
| Properties | Conditions of coherence |
| Operations | Capacities to restore coherence |
| Intelligence | Judgment where mechanisms are insufficient |
| Mechanisms | Judgments already settled |
| Trail | Accumulated experience |
| Evolution | Changes to any of these that come from experience |

Self-repair changes the implementation so that an existing property holds. Self-improvement changes the system's capacity to recognize and satisfy properties. Evolution can change the properties. placebo has shown the first once, on a planted bug. The second and third have so far been done by Peter with an assistant, from outside.

**The next experiment.** Move one small case of the second into placebo. The missing prediction tables are the case, and they are being left unfixed for it: can the repository find the fault itself, state the property (what a script computed is shown whatever happens to the prose), and keep it, with nobody telling it where to look? That would count for more than another planted crash.

## As built: what of the proposals above exists in placebo (19 December, 4:22 PM ET)

The description of the running system has one home, in the repository it describes: [placebo's ARCHITECTURE.md](https://github.com/usurobor/placebo/blob/main/ARCHITECTURE.md). It follows the common practice for such a document: the whole in a paragraph, the parts and how each is asked, where a model is used, what guards the main line, where things are, and what is known to be weak. This section only says which of the proposals above have been built.

| Proposal | State on 19 December |
|---|---|
| The model's reply is user input: a form, a check, a renderer | Built. Seven steps share one shape and one loop |
| A model never computes | Built for trial reports: figures, verdicts and the title come from a script |
| Git as the communication layer; operations never call each other | Built. Three operations: trial, audit, eng |
| A failing test asks for a fix; a hook is the bus | Built, and used on real failures. One limit of three attempts, then a branch that stands |
| Code written by an operation, from a request in git | Built as eng, with design, test and code. Two requests have landed with nobody writing code by hand |
| Code < design > test: a disagreement goes back to the design | Built, and it happened once for real: the design found its own wording had misled the test |
| One rule for all operations: restore what does not hold | Not built. A trial is asked by a line in a file, an audit by a line in another, eng by a commit on a branch |
| A planner that turns a goal into trials | Not built |
| A writing operation | Not built. People and assistants write the documents; the audit checks them |
| A prune operation that proposes removals to eng | Not built. The code went from about 1,100 lines to about 5,150 in three days |
| Replacing a test that pins how something is built, with independent acceptance | Not built. It is what the prune operation needs first |
| The trail handed to a model as an asset | Done for eng's steps. Whether it changes anything is untested |

## Minimality, and the first case for pruning (19 December, 5:26 PM ET)

From GPT's review of eng's first requests, checked against placebo's records.

**A definition that can be worked with.** Everything necessary is present, and everything present is necessary. The first half produces engineering work: find what has to exist for a request to be met. The second produces pruning work: find what came to exist without the request needing it. Eng and prune are two readings of one property, judged against the same purpose, and both take judgment.

**What prune looks for.** Lines saved is the wrong ranking, because the worst case below added none.

| Kind | Question |
|---|---|
| Redundancy | Is this already done elsewhere? |
| Obsolescence | Does the reason it was added still hold? |
| Accidental constraint | Did something become required only because another change needed it? |

**The first case, an accidental constraint.** The request was that one attempt cost one model call. The design wrote one behaviour as "`Settings().rounds` is still 2". The test step took that literally and built the settings with no arguments, which could not run, because a model had to be named. The code step was not allowed to touch that file. The redesign allowed it, and the code gave every step a default model so the test could pass ([commit](https://github.com/usurobor/placebo/commit/08011d2)). Nobody asked for a default model. An incidental phrase in a design was frozen into a test, and production behaviour was widened to satisfy the test. Every check passed.

**Two kinds of change to itself.** A system can change itself to satisfy its existing tests; placebo has done that several times now, once on a failure nobody planted. It can also find that a test protects nothing any more, or blocks a simplification, and argue for replacing it with a test of what was meant to be protected. placebo cannot do that yet: its first request to shrink a package removed 14 lines of 260, because a test pins the names of eleven functions and the code may not edit tests. A mechanism that once protected the system then keeps it from getting simpler. Replacing such a test needs acceptance from outside the operation that proposes it.

## Rationale and alternatives

| Choice | Why | Alternative, and why not |
|---|---|---|
| Properties as the unit | A property says what must hold and can be judged; it survives a change of model or mechanism | Skills, agents and loops as units: they describe how, drift from why, and gave no rule for deletion in placebo |
| One root | Something has to unify, or it is several systems in one repository | A forest of roots: easier to run, and nothing checks the lines of work fit together. Roots still compose: a root is a role |
| `coherent` as the root, decomposed by one-as-two | It supplies its own way of finding parts, and it can be applied to itself | A list of desirable properties: where TSC began; nothing says when the list is complete |
| The statement starts from the whole | Two things can each be the whole and differ in every other respect | "a and b are the same whole": demands sameness and composes two into one |
| Cases, no rules | A property is taught by what passes and fails; in placebo's self-prediction trials past data moved a model where assertions did not | Stated criteria: shorter, and the drafts of 17 December show them creeping back and going unread |
| Evidence is an input; unknown is a verdict | Three cases with identical whole, a and b have three verdicts; a recorded run shows no judge can separate them without the evidence | Two verdicts: forces a guess where identity is not established |
| Who settles a property is read from its directory | Mechanizing should not edit the property; convention over documentation | `by` and `script` fields, as in placebo: the property changes whenever its mechanism does |
| Git, YAML, CUE, Actions | Already there, already trusted; git gives history, identity by hash and recovery | A purpose-built runtime: cnos went that way and stalled on making the mechanical cells work |

## Drawbacks and risks

- **This has the shape of TSC and cnos:** a self-defining framework with a triad at its root, designed before an app runs. The guard is app-first: nothing enters the kernel until `hello_world` needed it.
- **The three kinds of failure were derived after the cases existed.** The derivation predicted one new kind. Its test is a real incoherence that fits none of the three.
- **That cases teach better than rules is a design principle, not a result.** Placebo's first casebook trial was inconclusive.
- **Producing things from properties is untested.** The evidence so far supports properties as verifiers.
- **The default reader is a language model.** Its verdicts vary; a mechanized check cannot see its own false passes. Audits by sampling are planned, not designed.
- **Mechanisms have a cost.** Learned rules slowed earlier systems (the utility problem in Soar). Model calls falling to zero needs a counterweight.
- **Inquiry while everything passes can become busywork,** which is what paused placebo's loops.
- **One author.** The cases and tests were written by the same sessions that will be judged on them.

## Success and stop conditions

Iteration 1 succeeds when: `hello_world` runs on the console from its seed; a `check.py` exists that no human wrote; model calls per tick fall after it appears; and a judge given `coherent`'s cases matches its held-out tests more often than a judge given the statement alone.

Stop condition: not yet written. Owner: Peter. It states what result would make us drop Cambium, before the build.

## Prior art

Every element exists; the combination and the evolution of the hierarchy at run time are what Cambium adds. Table, links and what is borrowed from each: [method/PROPERTY-DRIVEN.md](../method/PROPERTY-DRIVEN.md). Closest: goal refinement in KAOS, assurance cases in GSN, reconciliation in Kubernetes, chunking in Soar, spec-as-source development, DSPy.

## Unresolved questions

1. What "runnable" means for a property: run on what (descriptions, or the things themselves), who gathers the evidence, what a run returns (a verdict, or the loop of check, restore, verify), and whether `coherent` runs by itself or only through an application.
1. What a case of `hello_world` is made of. Claude proposed two parameters (the program's source, what the console shows) with the run record as evidence. Peter, 17 December: not yet.
2. Cambium's own seed. GPT proposed six parts; Claude proposed one statement with no parts. Not ruled on.
3. The change record for a property: its fields, and enforcing it by commit trailer.
4. A `next` branch that reaches `main` only when checks pass.
5. When a reader's check gives way to sampling; who may change the root; a stopping rule for inquiry.
6. Where reification (the whole kept as a third thing beside a and b) falls among the three kinds.
7. What the kernel is, exactly. Earned so far by the app: a runner that records a run.

8. Raised by Peter after experiment 1 (17 December, 6:12 PM ET): can a real system be decomposed into a property hierarchy and glued back together? Experiment 1 has one property, one action and no shared state, so it says nothing about the glue. And how does the system know "greet" means "write"? There, the model's prior and a one-item action list settled it, and the verifier shares that prior. Candidate answers, untested: the tick record names each such substitution once, as a proposed property for the human to accept or change; an accepted reading is pinned as a case. A second experiment needs two properties that meet in shared state.
9. Peter, 17 December, 6:19 PM ET, to sleep on: "greet" held a hidden decision, to perform a write. A developer would make it explicit ("greet is underspecified, so I wrote a line"), which lets the user say "no, I wanted a popup". Somewhere lies the translation from what a property says to what needs to be done. Could those translations be properties too, executed first by agents and then converted to code? Claude's reading, as a candidate: the translation is a property's parts. "A greeting is one line written to the console" is a part of `hello_world`: a "how" for the property above it and a "what" for whatever lies below. The hierarchy grows downward by recording such decisions, and it reaches code where a statement names an available action directly. Requirements engineering calls this step operationalization.

## Future possibilities

- A queue that takes a case from a conversation and runs it in placebo ([backlog](../BACKLOG.md)), as a second app.
- Dialogue between models with accept or reject from the human, as the interface to a Cambium system.
- Placebo composed under a larger root.

## Appendix A: decision log, 17 December 2026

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
| 4:23 PM | `coherent` 0.0.9 frozen; `casebook.faithful` 0.0.1 withdrawn; a test run where calls fail to reach the judge is marked incomplete and fails; proceed to `hello_world` and let it earn the next property | GPT's review of main at `c28549b`, relayed by Peter | GPT; Claude agreed |
| 4:29 PM | `coherent` is accepted as 1.0.0 | GPT's review found both objections to 0.0.8 resolved and reran the checks; Peter: "Accept" | Peter |
| 5:05 PM | Claude built `run.py` and a workflow and called `coherent` runnable | Peter had named making it runnable as the next step; what "runnable" means had not been discussed. Not a decision of Peter's | Claude, unasked |
| 5:09 PM | What "runnable" means for a property is open; `run.py` stands as a probe, not as the answer | "We haven't defined yet or even thought through what runnable means" | Peter |
| 5:55 PM | Experiment 1 is defined: two properties, a handwritten runner as the first kernel, one tick, three calls, `cambium hello_world` prints the greeting | The outcome is a working interpreter of properties | GPT, relayed by Peter; Peter's own word not recorded |

## Appendix B: rejected, with reasons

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
| `casebook.faithful` 0.0.1 | All eight cases were about `coherent`, the fault its own first case names. Each failure matched every pass, since the whole difference sat in `evidence`. Its cases described the casebook's structure, where the property asks whether statement and cases present the same property. The case to start a second attempt from: two casebooks of identical structure, one with a pair's verdicts and reasons swapped, which the linter passes and which teach opposite things (GPT) |
