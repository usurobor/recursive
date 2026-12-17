"""Checks on Cambium property files that the schema cannot express.

1. Every placeholder in the statement is a declared parameter, and every parameter is used.
2. Every failing case has a passing case that differs from it in exactly one input field.
Usage: python3 cambium/check.py cambium/coherent/property.yaml [more files]
"""
import re, sys, yaml

status = 0
for path in sys.argv[1:]:
    p = yaml.safe_load(open(path))
    params = list(p.get("parameters", {}))
    used = re.findall(r"\{([a-z_]+)\}", p["statement"])
    if sorted(set(used)) != sorted(params):
        print(f"::error file={path}::statement uses {sorted(set(used))}, parameters declare {sorted(params)}"); status = 1
    fields = params + ["evidence"]
    cases = p.get("cases", [])
    passes = [c for c in cases if c["verdict"] == "pass"]
    for n, c in enumerate(cases, 1):
        if c["verdict"] != "fail":
            continue
        if not any(sum(q[f] != c[f] for f in fields) == 1 for q in passes):
            print(f"::error file={path}::failing case {n} has no passing case that differs in exactly one input field"); status = 1
    print(f"{path}: {len(cases)} cases checked")
sys.exit(status)
