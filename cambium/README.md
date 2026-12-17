# Cambium

The cambium is the thin living layer of a tree that lays down wood. Here: intelligence works at the growing edge, and what it settles becomes mechanism. Named 17 December 2026; earlier working name CPF (coherent property framework).

Drafts only. Background and open points: [method/PROPERTY-DRIVEN.md](../method/PROPERTY-DRIVEN.md). Moves to its own repository once something runs.

- `coherent/property.yaml` is the root property with its cases in the same file, draft 0.0.9.
- `hello_world/cases-draft/` holds the earlier greeting cases, kept for the `hello_world` property.
- `casebook/faithful/property.yaml` is `coherent` applied to a property's own statement and cases, draft 0.0.1. Its cases are the four drafting failures of 17 December and their fixes.

## Schema and checks

[property.cue](property.cue) is the one schema. [The workflow](../.github/workflows/cambium.yml) runs on every push that touches `cambium/`: each `property.yaml` must match the schema, a deliberately broken file must be rejected, [check.py](check.py) confirms placeholders match parameters and every failing case has a passing case differing in one input field, and a commit that changes the schema must carry a `Schema-Agreed:` trailer.

The schema follows placebo's `#Property` (statement, why, by, script) and adds `parameters` and inline `cases`. A case holds one value per parameter plus `evidence`, `verdict` (pass, fail or unknown) and `reason`.
