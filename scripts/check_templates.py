#!/usr/bin/env python3
"""Check soc-runbooks templates contain their required fields.

Stdlib only. Checks:
- each template file exists and contains its required headings/fields;
- each template contains a labelled SYNTHETIC worked example (the
  filled-in values are synthetic lab data, not a real incident).

Usage:
    python3 scripts/check_templates.py
Exit code 0 = all checks passed, 1 = at least one check failed.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

# file -> list of strings that must appear in the file
REQUIRED = {
    "templates/incident-ticket.md": [
        "# Incident Ticket",
        "## Title",
        "## Severity",
        "## Time detected",
        "## Source",
        "## Asset",
        "## IoCs",
        "## Timeline",
        "## Actions taken",
        "## Escalation",
        "## Status",
        "SYNTHETIC",
    ],
    "templates/shift-handover.md": [
        "# Shift Handover",
        "## Outgoing shift",
        "## Incoming shift",
        "## Open incidents",
        "## Watch items",
        "## Tuning requests",
        "## Handover checklist",
        "SYNTHETIC",
    ],
    "templates/tuning-request.md": [
        "# Tuning Request",
        "## Rule name",
        "## False-positive evidence",
        "## Proposed change",
        "## Risk",
        "## Approval",
        "SYNTHETIC",
    ],
    "runbooks/l1-triage-runbook.md": [
        "# L1 Triage Runbook",
        "read -> add context -> enrich -> decide -> escalate",
        "## 1. Read",
        "## 2. Add context",
        "## 3. Enrich",
        "## 4. Decide",
        "## 5. Escalate",
    ],
    "docs/severity-guide.md": [
        "# Severity Guide",
        "## Critical",
        "## High",
        "## Medium",
        "## Low",
    ],
    "docs/how-to-use.md": [
        "# How to use these runbooks",
    ],
}


def main():
    print("soc-runbooks template check")
    passed = 0
    failed = 0
    for rel, needles in REQUIRED.items():
        path = HERE / rel
        if not path.exists():
            print(f"[FAIL] {rel}: file missing")
            failed += 1
            continue
        text = path.read_text(encoding="utf-8")
        for needle in needles:
            if needle in text:
                print(f"[PASS] {rel}: contains {needle!r}")
                passed += 1
            else:
                print(f"[FAIL] {rel}: missing {needle!r}")
                failed += 1
    print()
    print(f"Result: {passed}/{passed + failed} checks passed.")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
