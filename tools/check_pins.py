#!/usr/bin/env python3
"""Manifest pin check: every third-party skill is pinned to a reviewed commit.

Fails when:
  - a skill marked third-party in index.json has no entry in manifest.json
  - a manifest entry has no skill in index.json (stale entry)
  - a manifest entry's pinned_commit is missing or is not a commit hash

Usage (from repo root):
  python3 tools/check_pins.py

Standard library only; reads two files, no network. Exit 0 = all pinned, 1 = problems.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = re.compile(r"[0-9a-f]{7,40}")


def main() -> int:
    index = json.loads((ROOT / "index.json").read_text())
    manifest = json.loads((ROOT / "manifest.json").read_text())

    third_party = {
        n["id"] for n in index["nodes"]
        if n["type"] == "skill" and "third-party" in n.get("risk", "")
    }
    entries = {e["skill"]: e for e in manifest.get("third_party_skills", [])}

    problems = []
    for skill in sorted(third_party - set(entries)):
        problems.append(f"{skill}: third-party in index.json but has no manifest.json entry")
    for skill in sorted(set(entries) - third_party):
        problems.append(f"{skill}: in manifest.json but not a third-party skill in index.json")
    for skill, entry in sorted(entries.items()):
        pin = str(entry.get("pinned_commit", ""))
        if not COMMIT.fullmatch(pin):
            problems.append(f"{skill}: pinned_commit is missing or not a commit hash ({pin!r})")

    if problems:
        print("pin check: FAILED")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"pin check: CLEAN ({len(entries)} third-party skills pinned)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
