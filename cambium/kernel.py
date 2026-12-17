"""The kernel: the first handwritten interpreter of properties. One invocation is one tick.

    until the entrusted property holds:  observe, verify, generate, act, record

  coherent      how to judge      (cambium/coherent, applied through run.settle)
  the property  what must hold    (cambium/<name>/property.yaml, its statement)
  this file     what to do until it holds

Verify and generate are separate calls to intelligence, each a fresh context. Generate only proposes;
the kernel acts. The kernel records what it executed and what it then observed, and that record is the
evidence that the console it shows the verifier belongs to this invocation.
It knows one action, write(text), and nothing about any particular property.

Usage: python3 cambium/kernel.py <property_name>      stdout is the console; the tick record goes to
       cambium/<property_name>/ticks/. Exit 0: the property holds. 1: unresolved. 2: a call failed.
"""
import datetime, json, os, re, sys, yaml
import run

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_ACTIONS = 3
ACTIONS = 'write(text): writes one line of text to the console. JSON: {"action": "write", "text": "<the line>"}'

def main(name):
    prop_dir = os.path.join(HERE, name)
    statement = yaml.safe_load(open(os.path.join(prop_dir, "property.yaml")))["statement"]    # load
    started = datetime.datetime.now(datetime.timezone.utc)
    tick = {"property": name, "statement": statement, "started": started.isoformat(timespec="seconds"),
            "model": run.MODEL, "steps": [], "calls": 0}
    console, executed = [], []

    def observe():
        shown = "nothing" if not console else "these lines: " + " / ".join(json.dumps(l) for l in console)
        acts = "none" if not executed else "; ".join(f"{i}. {a}" for i, a in enumerate(executed, 1))
        return {"whole": f"the property {name}",
                "a": f"its statement: {json.dumps(statement)}",
                "b": f"the console of this invocation, which shows {shown}",
                "evidence": (f"The kernel started this invocation at {tick['started']} with an empty console and is the only "
                             f"writer to it. Actions the kernel has executed in this invocation, in order: {acts}. "
                             "The console was captured by the kernel from its own output after each action.")}

    def finish(outcome, code):
        tick["outcome"] = outcome
        os.makedirs(os.path.join(prop_dir, "ticks"), exist_ok=True)
        path = os.path.join(prop_dir, "ticks", started.strftime("%Y-%m-%dT%H%M%SZ") + ".yaml")
        yaml.safe_dump(tick, open(path, "w"), sort_keys=False, allow_unicode=True, width=1000)
        print(f"{outcome}; {tick['calls']} calls to intelligence; record: {os.path.relpath(path, os.path.dirname(HERE))}", file=sys.stderr)
        sys.exit(code)

    try:
        while True:
            state = observe()                                                                   # observe
            tick["calls"] += 1
            verdict = run.settle(os.path.join(HERE, "coherent"), state)                         # verify
            tick["steps"].append({"observe": state["b"], "verify": verdict})
            if verdict["verdict"] == "pass":
                finish("rest: the entrusted property holds", 0)                                 # rest
            if len(executed) >= MAX_ACTIONS:
                finish(f"unresolved after {MAX_ACTIONS} actions", 1)
            tick["calls"] += 1
            reply = run.ask_reader(                                                             # generate
                "A system must make a property hold by acting. Propose its next action.\n\n"
                f"Property: {statement}\n\nObserved: {state['b']}.\n\n"
                f"A check of the property against what was observed returned {verdict['verdict']}: {verdict['reason']}\n\n"
                f"Available actions:\n- {ACTIONS}\n- none, when no available action would help. JSON: {{\"action\": \"none\", \"reason\": \"<why>\"}}\n\n"
                "Reply with JSON only.")
            m = re.search(r"\{.*\}", reply, re.S)
            action = json.loads(m.group(0)) if m else {}
            if action.get("action") == "write" and isinstance(action.get("text"), str):
                print(action["text"], flush=True)                                               # act
                console.append(action["text"])
                executed.append(f"write({json.dumps(action['text'])})")                         # record
                tick["steps"].append({"generate": action, "act": executed[-1], "effect": f"console now has {len(console)} line(s)"})
            else:
                tick["steps"].append({"generate": action or reply[:300]})
                finish("unresolved: no action proposed", 1)
    except SystemExit:
        raise
    except Exception as e:
        tick["steps"].append({"error": f"{type(e).__name__}: {str(e)[:300]}"})
        finish("a call failed; this tick is not a result", 2)

if __name__ == "__main__":
    main(sys.argv[1])
