# !/usr/bin/env python3
"""
Daily Reflection Tree — CLI Agent
===================================
Loads a reflection tree from JSON and walks the employee through a
deterministic end-of-day reflection. No LLM calls at runtime.

Usage:
    python agent.py
    python agent.py reflection-tree.json
    python agent.py --record  (saves a session transcript)
"""

import json
import os
import re
import sys
import time
from datetime import datetime
from typing import Optional


# ─────────────────────────────────────────────
#  Tree loading
# ─────────────────────────────────────────────

def load_tree(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# ─────────────────────────────────────────────
#  State helpers
# ─────────────────────────────────────────────

def fresh_state(tree: dict) -> dict:
    """Initialise an empty session state from the tree's axis definitions."""
    axes = tree.get("meta", {}).get("axes", [])
    signals = {}
    for axis in axes:
        signals[axis["id"]] = {pole: 0 for pole in axis["poles"]}
    return {"answers": {}, "signals": signals}


def apply_signal(state: dict, signal: Optional[str]):
    """Increment the named signal counter, e.g. 'axis1:internal'."""
    if not signal:
        return
    axis, pole = signal.split(":", 1)
    if axis in state["signals"] and pole in state["signals"][axis]:
        state["signals"][axis][pole] += 1


def get_dominant(state: dict, axis: str) -> Optional[str]:
    """Return the strictly dominant pole, or None on a tie / all-zero."""
    counts = state["signals"].get(axis, {})
    if not counts or max(counts.values()) == 0:
        return None
    top = max(counts.values())
    winners = [k for k, v in counts.items() if v == top]
    return winners[0] if len(winners) == 1 else None


# ─────────────────────────────────────────────
#  Routing engine
# ─────────────────────────────────────────────

def evaluate_routing(routing: list, state: dict) -> str:
    """
    Evaluate a list of routing rules in order; return the first match.
    Condition types:
      answer         — check state.answers[node] in a list of values
      signal_dominant — check get_dominant(state, axis) == value
      signal_count   — check state.signals[axis][pole] >= min
      default        — always matches (must be last)
    """
    for rule in routing:
        cond = rule["condition"]
        ctype = cond["type"]

        if ctype == "default":
            return rule["next"]

        elif ctype == "answer":
            answer = state["answers"].get(cond["node"])
            if answer in cond.get("in", []):
                return rule["next"]

        elif ctype == "signal_dominant":
            if get_dominant(state, cond["axis"]) == cond["value"]:
                return rule["next"]

        elif ctype == "signal_count":
            count = state["signals"].get(cond["axis"], {}).get(cond["pole"], 0)
            if count >= cond.get("min", 1):
                return rule["next"]

    # Safety net — should never reach here in a well-formed tree
    raise ValueError("No routing rule matched and no default was provided.")


# ─────────────────────────────────────────────
#  Text interpolation
# ─────────────────────────────────────────────

def interpolate(text: str, state: dict) -> str:
    """Replace {NODE_ID.answer} placeholders with the employee's earlier answers."""
    def _replace(match):
        node_id = match.group(1)
        return state["answers"].get(node_id, "[unknown]")
    return re.sub(r"\{([A-Z0-9_]+)\.answer\}", _replace, text)


def build_summary(node: dict, state: dict) -> str:
    """Assemble the summary text from pre-written templates keyed to signal tallies."""
    tmpl = node.get("summary_templates", {})

    axis1 = get_dominant(state, "axis1") or "external"
    axis2 = get_dominant(state, "axis2") or "entitlement"
    axis3 = get_dominant(state, "axis3") or "narrow"

    a1_text = tmpl.get("axis1", {}).get(axis1, "")
    a2_text = tmpl.get("axis2", {}).get(axis2, "")
    a3_text = tmpl.get("axis3", {}).get(axis3, "")

    key = f"{axis1}+{axis2}+{axis3}"
    closing = tmpl.get("closing", {}).get(key) or tmpl.get("closing", {}).get("default", "")

    text = node["text"]
    text = text.replace("{axis1.summary}", a1_text)
    text = text.replace("{axis2.summary}", a2_text)
    text = text.replace("{axis3.summary}", a3_text)
    text = text.replace("{closing}", closing)
    return text


# ─────────────────────────────────────────────
#  Terminal rendering
# ─────────────────────────────────────────────

COLS = 62

def hr():
    print("\n" + "─" * COLS + "\n")

def wrap(text: str, indent: int = 2) -> str:
    """Simple word-wrap at COLS characters."""
    pad = " " * indent
    words = text.split()
    lines, line = [], []
    for w in words:
        if sum(len(x) + 1 for x in line) + len(w) > COLS - indent:
            lines.append(pad + " ".join(line))
            line = [w]
        else:
            line.append(w)
    if line:
        lines.append(pad + " ".join(line))
    return "\n".join(lines)

def print_text(text: str, indent: int = 2):
    for para in text.split("\n"):
        if para.strip() == "":
            print()
        else:
            print(wrap(para, indent))

def wait_continue(record: list):
    try:
        input("\n  [ Press Enter to continue ] ")
        record.append("[ Enter ]")
    except (KeyboardInterrupt, EOFError):
        print("\n\n  Session ended early. See you tomorrow.\n")
        sys.exit(0)


# ─────────────────────────────────────────────
#  Node runners
# ─────────────────────────────────────────────

def run_question(node: dict, state: dict, record: list) -> str:
    """Render a question, collect a numbered choice, return the option value."""
    hr()
    print_text(interpolate(node["text"], state))
    print()
    options = node["options"]
    for i, opt in enumerate(options, 1):
        print(wrap(f"{i}.  {opt['text']}", 4))
    print()

    while True:
        try:
            raw = input("  Your choice: ").strip()
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                chosen = options[idx]
                apply_signal(state, chosen.get("signal"))
                record.append(f"Q [{node['id']}]: {chosen['text']}")
                return chosen["value"]
            print(f"  Please enter a number between 1 and {len(options)}.")
        except ValueError:
            print(f"  Please enter a number between 1 and {len(options)}.")
        except (KeyboardInterrupt, EOFError):
            print("\n\n  Session ended early. See you tomorrow.\n")
            sys.exit(0)


def run_node(node: dict, state: dict, record: list) -> Optional[str]:
    """Process one node; return the ID of the next node (or None to stop)."""
    ntype = node["type"]

    if ntype == "start":
        hr()
        print_text(node["text"])
        record.append(f"[START]")
        wait_continue(record)
        return node.get("next")

    elif ntype == "question":
        answer = run_question(node, state, record)
        state["answers"][node["id"]] = answer
        return node.get("next")

    elif ntype == "decision":
        target = evaluate_routing(node["routing"], state)
        record.append(f"[DECISION {node['id']}] → {target}")
        return target

    elif ntype == "reflection":
        hr()
        print("  💭")
        print()
        print_text(interpolate(node["text"], state))
        apply_signal(state, node.get("signal"))
        record.append(f"[REFLECTION {node['id']}]")
        wait_continue(record)
        return node.get("next")

    elif ntype == "bridge":
        hr()
        print(f"  ───  {node['text']}  ───")
        record.append(f"[BRIDGE {node['id']}]")
        time.sleep(0.8)
        return node.get("next")

    elif ntype == "summary":
        hr()
        print("  📋  TODAY'S REFLECTION")
        print()
        print_text(build_summary(node, state))
        record.append(f"[SUMMARY]")
        wait_continue(record)
        return node.get("next")

    elif ntype == "end":
        hr()
        print_text(node["text"])
        hr()
        record.append(f"[END]")
        return None

    return None


# ─────────────────────────────────────────────
#  Session runner
# ─────────────────────────────────────────────

def run_session(tree: dict, record: list):
    nodes = tree["nodes"]
    state = fresh_state(tree)
    current_id = tree["entrypoint"]

    while current_id is not None:
        node = nodes.get(current_id)
        if node is None:
            print(f"\n  ⚠  Node '{current_id}' not found in tree. Check the JSON.")
            break
        current_id = run_node(node, state, record)

    return state


# ─────────────────────────────────────────────
#  Transcript writer
# ─────────────────────────────────────────────

def save_transcript(record: list, state: dict, path: str):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [f"# Reflection Session — {ts}\n"]
    for line in record:
        lines.append(line)
    lines.append("\n## Final State")
    lines.append(json.dumps(state, indent=2))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"\n  Transcript saved to: {path}")


# ─────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────

def main():
    save_record = "--record" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]

    # Locate the tree file
    if args:
        tree_path = args[0]
    else:
        tree_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "reflection-tree.json"
        )

    if not os.path.exists(tree_path):
        print(f"\n  ⚠  Tree file not found: {tree_path}")
        print("  Usage: python agent.py [path/to/reflection-tree.json] [--record]\n")
        sys.exit(1)

    try:
        tree = load_tree(tree_path)
    except json.JSONDecodeError as e:
        print(f"\n  ⚠  Invalid JSON in tree file: {e}\n")
        sys.exit(1)

    os.system("clear" if os.name == "posix" else "cls")
    print()
    print("  ╔══════════════════════════════════════════════╗")
    print("  ║   Daily Reflection Tree                      ║")
    print("  ║   End-of-Day Check-In                        ║")
    print("  ╚══════════════════════════════════════════════╝")

    # ✅ NEW: Employee ID input
    emp_id = input("\n  Enter your Employee ID: ").strip()

    record = []
    state = run_session(tree, record)

    if save_record:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),"transcripts")
        os.makedirs(out_dir, exist_ok=True)
        # save_transcript(record, state, os.path.join(out_dir, f"session_{ts}.md"))
        filename = f"{emp_id}_{ts}.md"
        save_transcript(record, state, os.path.join(out_dir, filename))


if __name__ == "__main__":
    main()
