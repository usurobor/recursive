"""Checks on Cambium property files that the schema cannot express.

1. Every placeholder in the statement is a declared parameter, and every parameter is used.
2. Every failing case has a passing case that differs from it in exactly one input field.
3. tests.yaml beside a property, if present, holds tests of the same shape as a case, none repeating a case.
Usage: python3 cambium/lint.py cambium/coherent/property.yaml [more files]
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
    tests_path = path.replace("property.yaml", "tests.yaml")
    try:
        tests = yaml.safe_load(open(tests_path))
    except FileNotFoundError:
        tests = []
    want = sorted(fields + ["verdict", "reason"])
    seen = {tuple(c[f] for f in fields) for c in cases}
    for n, t in enumerate(tests, 1):
        if sorted(t) != want or t["verdict"] not in ("pass", "fail", "unknown"):
            print(f"::error file={tests_path}::test {n} must have exactly {want} and a verdict of pass, fail or unknown"); status = 1
        elif tuple(t[f] for f in fields) in seen:
            print(f"::error file={tests_path}::test {n} repeats a case"); status = 1
    print(f"{path}: {len(cases)} cases and {len(tests)} tests checked")
sys.exit(status)
