# Cambium

The cambium is the thin living layer of a tree that lays down wood. Here: intelligence works at the growing edge, and what it settles becomes mechanism. Named 17 December 2026; earlier working name CPF (coherent property framework).

Design and decision log: [DESIGN.md](DESIGN.md). Background and prior art: [method/PROPERTY-DRIVEN.md](../method/PROPERTY-DRIVEN.md). Moves to its own repository once something runs.

- `kernel.py` is experiment 1's handwritten loop for the console: a runner and a kernel in one file, kept as a specimen (see DESIGN.md). `./cambium/cambium hello_world` runs one tick; `hello_world/` and `good_morning/` are entrusted properties, each one statement.
- `coherent/property.yaml` is the root property with its cases in the same file, 1.0.0, accepted 17 December. `coherent/tests.yaml` holds 11 held-out tests; `coherent/runs/` holds recorded runs and predictions.
- `hello_world/cases-draft/` holds the earlier greeting cases, kept for the `hello_world` property.

## A probe, not yet "runnable"

What runnable means is open (see DESIGN.md). Meanwhile: commit an input to `cambium/<property>/inputs/<name>.yaml` (one value per parameter, plus `evidence`). The verdict is committed to `cambium/<property>/verdicts/<name>.yaml`. Locally: `python3 cambium/run.py cambium/coherent <input.yaml>`, with `CLAUDE_CODE_OAUTH_TOKEN` set. Details: [DESIGN.md](DESIGN.md).

## Schema and checks

[property.cue](property.cue) is the one schema. [The workflow](../.github/workflows/cambium.yml) runs on every push that touches `cambium/`: each `property.yaml` must match the schema, a deliberately broken file must be rejected, [lint.py](lint.py) confirms placeholders match parameters and every failing case has a passing case differing in one input field, and a commit that changes the schema must carry a `Schema-Agreed:` trailer.

The schema follows placebo's `#Property` (statement, why) and adds `parameters` and inline `cases`. A case holds one value per parameter plus `evidence`, `verdict` (pass, fail or unknown) and `reason`.

## Conventions

A property is a directory. Nothing the directory already shows is written in the file. A file is named for its role, and its extension says who performs it.

| In the directory | Means |
|---|---|
| `property.yaml` | the statement, why, parameters and cases |
| `check.py` | the check, performed by a script |
| `check.md` | the same check, performed by a reader; used when there is no `check.py`, and when a reader is called back in |
| neither | the default reader settles it, given the statement and the cases |
| subdirectories with a `property.yaml` | its parts |

Later roles follow the same pattern (`make.md` and `make.py` for producing, `repair.py` for restoring).

Mechanizing a property adds `check.py` beside `check.md` and leaves `property.yaml` unchanged. The two are one check present as prose and as code, so `coherent` applies to the pair.

## Against placebo's schema (checked 17 December)

Placebo's `#Property` allows `statement`, `why`, `by` and, for a script, `script`. Cambium keeps the first two and reads who settles a property from its directory. It adds `parameters` and inline `cases`. Placebo's `#Case` is `subject, kind, article, verdict (pass or fail), mechanism, receipt`; a Cambium case is the property's parameters plus `evidence`, `verdict` (pass, fail or unknown) and `reason`.
