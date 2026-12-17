# Cambium

The cambium is the thin living layer of a tree that lays down wood. Here: intelligence works at the growing edge, and what it settles becomes mechanism. Named 17 December 2026; earlier working name CPF (coherent property framework).

Drafts only. Background and open points: [method/PROPERTY-DRIVEN.md](../method/PROPERTY-DRIVEN.md). Moves to its own repository once something runs.

- `coherent/property.yaml` is the root property with its cases in the same file, draft 0.0.9.
- `hello_world/cases-draft/` holds the earlier greeting cases, kept for the `hello_world` property.
- `casebook/faithful/property.yaml` is `coherent` applied to a property's own statement and cases, draft 0.0.1. Its cases are the four drafting failures of 17 December and their fixes.

## Against placebo's schema (checked 17 December)

Placebo's `#Property` in `properties/library.cue` allows `statement`, `why`, `by` and, for a script, `script`. These drafts keep those four and differ in three ways, none yet agreed as schema:

1. `parameters`: placebo's properties take none.
2. `cases` inside the property file: placebo keeps cases in a `cases/` directory beside it.
3. The case: placebo's `#Case` is `subject, kind, article, verdict (pass or fail), mechanism, receipt`. Here a case is the property's parameters plus `evidence`, `verdict` (pass, fail or unknown) and `reason`.

Cambium has no CUE schema yet. One is due before `hello_world` runs.
