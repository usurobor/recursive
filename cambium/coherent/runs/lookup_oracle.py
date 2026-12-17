"""A lookup oracle on the three transfer cases of coherent, in every order.

It stores each case's verdict under the inputs it is allowed to see, and answers
unknown when those inputs match more than one stored verdict.
Usage: python3 -I lookup_oracle.py ../property.yaml
"""
import itertools, sys, yaml

cases = [c for c in yaml.safe_load(open(sys.argv[1]))["cases"]
         if c["whole"] == "a transfer of $100 from Alice to Bob"]
assert len(cases) == 3
expected = [c["verdict"] for c in cases]

def run(fields, order):
    table = {}
    for i in order:
        table.setdefault(tuple(cases[i][f] for f in fields), set()).add(cases[i]["verdict"])
    out = []
    for c in cases:
        seen = table[tuple(c[f] for f in fields)]
        out.append(next(iter(seen)) if len(seen) == 1 else "unknown")
    return out

for name, fields in (("whole, a, b", ["whole", "a", "b"]),
                     ("whole, a, b, evidence", ["whole", "a", "b", "evidence"])):
    results = [run(fields, order) for order in itertools.permutations(range(3))]
    hits = sum(r == expected for r in results)
    print(f"{name}: {results[0]} ; matches the cases in {hits} of {len(results)} orders")
