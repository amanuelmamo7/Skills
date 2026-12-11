#!/usr/bin/env python3
"""Security scan of every third-party skill, compared against a reviewed baseline.

Runs the vendored scanner (skills/skill-scanner/scripts/scan_skill.py) over each
skill listed in manifest.json and compares the findings with
docs/scan-baseline.json. Findings already in the baseline were reviewed and
accepted (each carries a note saying why); only NEW findings are reported.

Usage (from repo root):
  python3 tools/scan_third_party.py            # check: report new findings
  python3 tools/scan_third_party.py --update   # rewrite the baseline from the current scan
                                               # (new entries get note "UNREVIEWED")
  python3 tools/scan_third_party.py --fail-on critical

Standard library only; reads files, no network.

Exit codes: 0 = no new findings at or above --fail-on and no UNREVIEWED notes,
1 = new findings or UNREVIEWED baseline entries, 2 = a skill could not be scanned.

The scanner is a pattern matcher. A clean result is not a review: the full read in
docs/INTAKE.md still applies to every third-party skill.
"""

import argparse
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCANNER = ROOT / "skills" / "skill-scanner" / "scripts" / "scan_skill.py"
BASELINE = ROOT / "docs" / "scan-baseline.json"
RANK = {"medium": 1, "high": 2, "critical": 3}
UNREVIEWED = "UNREVIEWED"


def load_scanner():
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("scan_skill", SCANNER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fingerprint(skill: str, finding: dict) -> tuple[str, str]:
    """Identity of a finding that survives line-number shifts."""
    file = str(finding.get("location", "")).rsplit(":", 1)[0] if ":" in str(finding.get("location", "")) else str(finding.get("location", ""))
    detail = finding.get("evidence") or finding.get("description") or ""
    digest = hashlib.sha1(f"{finding.get('type')}|{file}|{detail}".encode("utf-8")).hexdigest()[:12]
    return file, f"{skill}:{digest}"


def scan_all(scanner) -> tuple[dict[str, dict], list[str]]:
    manifest = json.loads((ROOT / "manifest.json").read_text())
    current: dict[str, dict] = {}
    errors: list[str] = []
    for entry in manifest.get("third_party_skills", []):
        skill = entry["skill"]
        result = scanner.scan_skill(ROOT / "skills" / skill)
        if "error" in result:
            errors.append(f"{skill}: {result['error']}")
            continue
        for f in result["findings"]:
            file, fp = fingerprint(skill, f)
            item = current.setdefault(fp, {
                "fingerprint": fp, "skill": skill, "severity": f.get("severity", "unknown"),
                "type": f.get("type", ""), "file": file, "count": 0,
            })
            item["count"] += 1
    return current, errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--update", action="store_true", help="rewrite docs/scan-baseline.json from the current scan")
    parser.add_argument("--fail-on", choices=["medium", "high", "critical"], default="high")
    args = parser.parse_args()

    scanner = load_scanner()
    current, errors = scan_all(scanner)
    old = {}
    if BASELINE.exists():
        old = {e["fingerprint"]: e for e in json.loads(BASELINE.read_text()).get("accepted", [])}

    if args.update:
        accepted = []
        for fp, item in sorted(current.items(), key=lambda kv: (kv[1]["skill"], kv[1]["file"], kv[1]["type"], kv[0])):
            item["note"] = old.get(fp, {}).get("note", UNREVIEWED)
            accepted.append(item)
        BASELINE.write_text(json.dumps({
            "description": "Scanner findings on third-party skills that were reviewed and accepted. "
                           "Written by tools/scan_third_party.py --update; edit only the 'note' fields by hand.",
            "accepted": accepted,
        }, indent=2, ensure_ascii=False) + "\n")
        todo = sum(1 for a in accepted if a["note"] == UNREVIEWED)
        print(f"baseline written: {len(accepted)} entries, {todo} UNREVIEWED")
        sys.exit(1 if todo else 0)

    new = []
    for fp, item in current.items():
        extra = item["count"] - old.get(fp, {}).get("count", 0)
        if extra > 0:
            new.append({**item, "count": extra})
    resolved = [e for fp, e in old.items() if fp not in current]
    unreviewed = [e for e in old.values() if e.get("note") == UNREVIEWED]
    threshold = RANK[args.fail_on]
    blocking = [n for n in new if RANK.get(n["severity"], 0) >= threshold]

    by_skill = Counter(e["skill"] for e in current.values())
    print(f"third-party scan: {sum(i['count'] for i in current.values())} findings in {len(by_skill)} skills; "
          f"{len(new)} new, {len(resolved)} no longer present, {len(unreviewed)} unreviewed in baseline")
    for n in sorted(new, key=lambda x: -RANK.get(x["severity"], 0)):
        print(f"  NEW {n['severity'].upper():8} {n['skill']}/{n['file']}  {n['type']} (x{n['count']})")
    for r in resolved:
        print(f"  gone         {r['skill']}/{r['file']}  {r['type']}  (run --update to drop it from the baseline)")
    for u in unreviewed:
        print(f"  UNREVIEWED   {u['skill']}/{u['file']}  {u['type']}  (add a note in docs/scan-baseline.json)")
    for e in errors:
        print(f"  ERROR        {e}")
    if errors:
        sys.exit(2)
    if blocking or unreviewed:
        print("third-party scan: BLOCKED")
        sys.exit(1)
    print("third-party scan: CLEAN")


if __name__ == "__main__":
    main()
