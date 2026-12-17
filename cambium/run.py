"""Settle one input against a Cambium property.

Who settles it is read from the property's directory:
  check.py  a script. It receives the input as JSON on stdin and prints {"verdict": ..., "reason": ...}.
  check.md  a reader, given the statement, the cases and this file.
  neither   a reader, given the statement and the cases.
The reader is one headless Claude Code call (claude -p) in an empty directory, limited to one turn,
signed in with CLAUDE_CODE_OAUTH_TOKEN: a fresh context that holds only what is sent.

Usage:
  python3 cambium/run.py <property_dir> <input.yaml>    settle one input; prints the verdict as YAML
  python3 cambium/run.py <property_dir> --cases         settle each case with that case withheld; prints a table
Exit code 1 means a call never reached whoever settles it. A verdict that differs from a case's is reported, with exit code 0.
"""
import json, os, re, subprocess, sys, tempfile, yaml

VERDICTS = ("pass", "fail", "unknown")
MODEL = os.environ.get("CAMBIUM_MODEL", "haiku")

def dump(d):
    return yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=1000)

def ask_reader(text):
    with tempfile.TemporaryDirectory() as empty:
        r = subprocess.run(["claude", "-p", text, "--model", MODEL, "--max-turns", "1"],
                           cwd=empty, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).strip()[:300])
    return r.stdout.strip()

def read_verdict(reply):
    """The reader's verdict and reason. A reason that quotes something breaks strict JSON, so fall back to reading the two fields."""
    m = re.search(r"\{.*\}", reply, re.S)
    try:
        return json.loads(m.group(0))
    except (AttributeError, ValueError):
        v = re.search(r'"verdict"\s*:\s*"(pass|fail|unknown)"', reply)
        r = re.search(r'"reason"\s*:\s*"(.*)"\s*\}', reply, re.S)
        return {"verdict": v.group(1) if v else None, "reason": r.group(1) if r else ""}

def settle(prop_dir, given, withhold=None):
    prop = yaml.safe_load(open(os.path.join(prop_dir, "property.yaml")))
    fields = list(prop.get("parameters", {})) + ["evidence"]
    if sorted(given) != sorted(fields):
        raise ValueError(f"input must have exactly {fields}")
    check_py, check_md = os.path.join(prop_dir, "check.py"), os.path.join(prop_dir, "check.md")
    if os.path.exists(check_py):
        r = subprocess.run([sys.executable, check_py], input=json.dumps(given), capture_output=True, text=True, timeout=300)
        if r.returncode != 0:
            raise RuntimeError(r.stderr.strip()[:300])
        out, by = json.loads(r.stdout), "check.py"
    else:
        shown = {k: prop[k] for k in ("statement", "why", "parameters") if k in prop}
        cases = [c for i, c in enumerate(prop.get("cases", [])) if i != withhold]
        if cases:
            shown["cases"] = cases
        text = "Here is a property.\n\n" + dump(shown)
        by = "reader"
        if os.path.exists(check_md):
            text += "\nHow to check it:\n\n" + open(check_md).read().strip() + "\n"
            by = "check.md"
        text += ("\nJudge this input against the property.\n\n" + dump(given) +
                 '\nReply with JSON only: {"verdict": "pass" | "fail" | "unknown", "reason": "<one sentence>"}')
        reply = ask_reader(text)
        out = read_verdict(reply)
        by += f" ({MODEL})"
    if out.get("verdict") not in VERDICTS or not str(out.get("reason", "")).strip():
        raise ValueError(f"no usable verdict in: {str(out)[:200]}")
    return {"verdict": out["verdict"], "reason": out["reason"].strip(), "settled_by": by}

if __name__ == "__main__":
    prop_dir, arg = sys.argv[1], sys.argv[2]
    if arg != "--cases":
        try:
            print(dump({**yaml.safe_load(open(arg)), **settle(prop_dir, yaml.safe_load(open(arg)))}), end="")
        except Exception as e:
            print(f"not settled: {type(e).__name__}: {e}", file=sys.stderr); sys.exit(1)
        sys.exit(0)
    prop = yaml.safe_load(open(os.path.join(prop_dir, "property.yaml")))
    fields = list(prop.get("parameters", {})) + ["evidence"]
    errors = same = 0
    print("| Case | Expected | Returned | Reason given |\n|---|---|---|---|")
    for i, c in enumerate(prop.get("cases", [])):
        try:
            v = settle(prop_dir, {f: c[f] for f in fields}, withhold=i)
            same += v["verdict"] == c["verdict"]
            print(f"| {i + 1}. {c[fields[0]]} | {c['verdict']} | {v['verdict']} | {v['reason']} |")
        except Exception as e:
            errors += 1
            print(f"| {i + 1}. {c[fields[0]]} | {c['verdict']} | not settled | {type(e).__name__}: {str(e)[:120]} |")
    n = len(prop.get("cases", []))
    print(f"\n{same} of {n - errors} settled cases returned the case's verdict, each judged with that case withheld." +
          (f" {errors} of {n} were not settled; this run is incomplete." if errors else ""))
    sys.exit(1 if errors else 0)
