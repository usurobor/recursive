# First run of coherent's held-out tests

17 December 2026, 4:55 PM ET. Judge: Haiku, one headless call per judgment in an empty directory, one turn. 11 tests x 3 repeats x 2 arms = 66 calls; all 66 answered. Raw prompts and replies: [runs.jsonl](runs.jsonl). Table: [RESULTS.md](RESULTS.md).

## Result

The judge matched the tests 97% of the time with the statement alone (32 of 33) and 94% with the nine cases added (31 of 33). The cases made no measurable difference: minus one judgment of 33, well inside what three repeats can resolve.

The tests cannot show what the cases contribute. With the statement, why and parameters alone, a cheap model already sits at the ceiling. In placebo's terms the task fails `open`.

## What it does establish

- **The statement is enough for a cheap reader.** It judged eleven unseen situations in ten subjects, traps included: different words that pass (translation), a large change that passes (river), matching content that is unknown (installer name, look-alike faces), one opinion counted twice.
- **The run path works end to end.** A commit to `request.yaml` started the run; each judgment had a fresh context; results were committed back. No call failed.

## The three misses

| Arm | Test | Expected | Returned | The judge's reason, shortened |
|---|---|---|---|---|
| statement | 10, look-alike faces | unknown | pass | The features survive across both images, "though resemblance alone does not prove they show the same person" |
| cases | 1, translated lease | pass | unknown | The certificate links the two, but does not confirm the signed French lease is the document translated |
| cases | 2, finding in results and abstract | pass | unknown | Nothing establishes that the 12% drop is the study's main finding |

With the cases, every miss is a pass turned into unknown, and the one unknown that the statement arm passed is corrected. The cases appear to make the judge ask for more evidence of identity. Three judgments cannot carry that claim. The reason given on test 2 is fair: the test's evidence does not say the 12% drop is the main finding.

## Predictions ([PREDICTIONS.md](../PREDICTIONS.md))

| Prediction | Outcome |
|---|---|
| statement arm 70% | Wrong: 97% |
| cases arm 85% | Wrong: 94% |
| Unknown tests are answered pass or fail more often with the statement alone | Right in direction, by one judgment of six |
| The second-opinion test improves most with the cases | Wrong: 3 of 3 in both arms |
| The abstract test is the most often wrong in both arms | Wrong: right 3 of 3 with the statement, 2 of 3 with the cases |
| A test every run gets wrong is likely badly written | No such test |

The author of the tests overestimated their difficulty by 27 points.

## Limits

One model, three repeats, eleven tests written by one author. The tests and the cases were written in the same session, so the tests may be easy in ways the author cannot see.

## What follows

1. `coherent` 1.0.0 stands: nothing here contradicts it.
2. Whether cases teach better than the statement alone is still untested. It needs tests where the statement-alone judge fails, found by search and not by guess, or a weaker judge.
3. Test 2's evidence should state that the 12% drop is the main finding, or its verdict should be unknown.
