"""Run coherent's held-out tests against a judge with no memory and no tools.

Each call is one headless Claude Code run (claude -p) in an empty directory, limited to one turn:
a fresh context holding only what is sent, with no project files and no chance to use a tool result.
It signs in with the subscription token in CLAUDE_CODE_OAUTH_TOKEN. Untested until that token exists.
Arms: "statement" (statement, why, parameters) and "cases" (the same plus every case).
Usage: CLAUDE_CODE_OAUTH_TOKEN=... python3 judge.py <property.yaml> <tests.yaml> <out_dir> [repeats] [model]
"""
import json, os, re, subprocess, sys, tempfile, yaml

prop_path, tests_path, out_dir = sys.argv[1:4]
repeats = int(sys.argv[4]) if len(sys.argv) > 4 else 3
model = sys.argv[5] if len(sys.argv) > 5 else "haiku"
prop, tests = yaml.safe_load(open(prop_path)), yaml.safe_load(open(tests_path))
params = list(prop["parameters"])
os.makedirs(out_dir, exist_ok=True)

def material(arm):
    d = {k: prop[k] for k in ("statement", "why", "parameters")}
    if arm == "cases":
        d["cases"] = prop["cases"]
    return yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=1000)

def prompt(arm, t):
    given = yaml.safe_dump({k: t[k] for k in params + ["evidence"]}, sort_keys=False, allow_unicode=True, width=1000)
    return ("Here is a property.\n\n" + material(arm) + "\nJudge this input against the property.\n\n" + given +
            '\nReply with JSON only: {"verdict": "pass" | "fail" | "unknown", "reason": "<one sentence>"}')

def ask(text):
    with tempfile.TemporaryDirectory() as empty:
        r = subprocess.run(["claude", "-p", text, "--model", model, "--max-turns", "1"],
                           cwd=empty, capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).strip()[:300])
    return r.stdout.strip()

rows = []
for arm in ("statement", "cases"):
    for n, t in enumerate(tests, 1):
        for rep in range(1, repeats + 1):
            text = prompt(arm, t)
            try:
                reply = ask(text)
                m = re.search(r'"verdict"\s*:\s*"(pass|fail|unknown)"', reply)
                returned = m.group(1) if m else "malformed"  # the judge answered; an unreadable answer is a wrong one
            except Exception as e:  # the judge never answered: no observation, never a wrong verdict
                reply, returned = f"{type(e).__name__}: {e}", "error"
            rows.append({"arm": arm, "test": n, "repeat": rep, "expected": t["verdict"],
                         "returned": returned, "prompt": text, "reply": reply})
with open(os.path.join(out_dir, "runs.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

errors = sum(r["returned"] == "error" for r in rows)
lines = [f"# Results\n\nModel: {model}. {len(tests)} tests x {repeats} repeats per arm.\n"]
if errors:
    lines.append(f"**{errors} of {len(rows)} calls failed to reach the judge. This run is incomplete and is not a result.** Shares below count answered calls only.\n")
lines += ["| Arm | Answered | Matched | Share of answered |", "|---|---|---|---|"]
for arm in ("statement", "cases"):
    a = [r for r in rows if r["arm"] == arm and r["returned"] != "error"]
    hit = sum(r["expected"] == r["returned"] for r in a)
    lines.append(f"| {arm} | {len(a)} | {hit} | {hit / len(a):.0%} |" if a else f"| {arm} | 0 | - | - |")
lines += ["", "| Test | Expected | statement | cases |", "|---|---|---|---|"]
for n, t in enumerate(tests, 1):
    got = {arm: " ".join(r["returned"] for r in rows if r["arm"] == arm and r["test"] == n) for arm in ("statement", "cases")}
    lines.append(f"| {n}. {t['whole']} | {t['verdict']} | {got['statement']} | {got['cases']} |")
open(os.path.join(out_dir, "RESULTS.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
sys.exit(1 if errors else 0)
