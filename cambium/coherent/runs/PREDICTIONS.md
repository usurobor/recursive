# Predictions for the first run of coherent's tests

Committed 17 December 2026, 4:05 PM ET, before any run. By Claude, who wrote the tests.

Judge: a Claude Haiku subagent, one test per fresh context, three repeats. Share of verdicts matching tests.yaml, over 11 tests x 3 repeats:

| Arm | What the judge is given | Predicted match |
|---|---|---|
| statement | the statement, why and parameters | 70% |
| cases | the same plus the nine cases | 85% |

- Both unknown tests are answered fail or pass more often with the statement alone than with the cases.
- The second-opinion test (one opinion counted twice) improves most with the cases.
- The abstract test (pass despite leaving things out) is the most often wrong in both arms.
- A test that every run in both arms gets wrong is more likely a badly written test than a judge error.
