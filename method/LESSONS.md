# Lessons

Process lessons, newest first. Each states the rule and the incident that taught it.

## 2026-12-17: Every loop answers to a root

**Rule.** A scheduled loop reads the system's root property first and keeps its schedule only while a path leads from the root to its output. A loop is started by hand, scheduled only after its output has been used, and the reachability check runs before the work loops.

**Incident.** Placebo ran eight loops for four days (14–17 Dec). They made about a third of its commits and moved its question by one number; every finding came from hand-run trials in chat. Each loop kept executing the goal of the day it was written while the direction moved in chat, half of them maintained the other half, and the weekly review meant to stop them never fired. Paused 17 Dec; review in `usurobor/placebo` at `reviews/pause-2026-12-17.md`. The idea this led to is in [PROPERTY-DRIVEN.md](PROPERTY-DRIVEN.md).

## 2026-11-26: Review is a queue of small packets

**Rule.** Work comes to the human as a queue. Each item is one small packet with one decision: accept or reject. A reject carries a reason. Chat is the UI for now; no GitHub PRs.

**A packet holds only what the decision needs:**
- the decision asked
- claim (A): short quote, link, date
- evidence (B): short quote, link, date
- finding: short quote, link
- checks already done, and by whom (builder, validator, Claude)
- the one open point, if any

Everything else (full tables, build logs, validation reports) stays in git for whoever wants to dig.

**Incident.** The first source-map pass arrived as one PR carrying a 50-column table, build log and three validation reports, with three real decisions buried inside. Verifying it meant digging, which is exactly what Coherence Clearance exists to remove. Recurring tendency: dumping one huge artifact on the human. Hard to build, easy to verify applies to the review itself.
