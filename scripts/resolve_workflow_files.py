#!/usr/bin/env python3
"""Resolve which reference files must be loaded for a CUMCM paper workflow.

Usage:
    python scripts/resolve_workflow_files.py <workflow_id>
    python scripts/resolve_workflow_files.py <workflow_id> --include-conditional --include-postcheck
    python scripts/resolve_workflow_files.py --list

The script only prints the file list for the current workflow. It does not read
the paper, does not modify any document, and never replaces the model's reading.
Exit codes: 0 ok, 2 unknown workflow id, 3 listed file missing on disk.
"""
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "workflow-files.json"
GROUPS = ("mandatory", "conditional", "postcheck")


def load_manifest():
    if not MANIFEST.exists():
        print("Manifest not found: " + str(MANIFEST), file=sys.stderr)
        raise SystemExit(3)
    try:
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print("Manifest is not valid JSON: " + str(exc), file=sys.stderr)
        raise SystemExit(3)


def main():
    ap = argparse.ArgumentParser(
        description="Resolve files that must be loaded for a CUMCM paper workflow."
    )
    ap.add_argument("workflow_id", nargs="?", help="workflow id defined in workflow-files.json")
    ap.add_argument("--include-conditional", action="store_true", help="also print conditional files")
    ap.add_argument("--include-postcheck", action="store_true", help="also print postcheck files")
    ap.add_argument("--list", action="store_true", help="list all workflow ids and labels")
    args = ap.parse_args()

    data = load_manifest()
    workflows = data.get("workflows", {})

    if args.list:
        for wid in sorted(workflows):
            print(f"{wid}\t{workflows[wid].get('label', '')}")
        return 0

    if not args.workflow_id:
        print("A workflow_id is required (or use --list).", file=sys.stderr)
        print("Available: " + ", ".join(sorted(workflows)), file=sys.stderr)
        return 2

    wf = workflows.get(args.workflow_id)
    if wf is None:
        print("Unknown workflow_id: " + args.workflow_id, file=sys.stderr)
        print("Available: " + ", ".join(sorted(workflows)), file=sys.stderr)
        return 2

    groups = [("mandatory", wf.get("mandatory", []))]
    if args.include_conditional:
        groups.append(("conditional", wf.get("conditional", [])))
    if args.include_postcheck:
        groups.append(("postcheck", wf.get("postcheck", [])))

    missing = []
    print(f"# workflow: {args.workflow_id} — {wf.get('label', '')}")
    for label, files in groups:
        if not files:
            continue
        print(f"[{label}]")
        for rel in files:
            path = ROOT / rel
            flag = "" if path.exists() else "  <-- MISSING"
            print(rel + flag)
            if not path.exists():
                missing.append(rel)

    if missing:
        print("Missing files: " + ", ".join(missing), file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
