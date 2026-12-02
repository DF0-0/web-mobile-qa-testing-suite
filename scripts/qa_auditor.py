"""
QA Suite Integrity Auditor & Release-Gate CLI
Validates test-case/bug traceability, computes pass rates per module & severity counts,
and evaluates automated GO / NO-GO release readiness.
"""
import argparse
import json
import os
from collections import Counter

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_suite(data_dir=None):
    data_dir = data_dir or os.path.join(BASE_DIR, "data")
    with open(os.path.join(data_dir, "test_cases.json"), "r", encoding="utf-8") as f:
        test_cases = json.load(f)
    with open(os.path.join(data_dir, "bug_reports.json"), "r", encoding="utf-8") as f:
        bugs = json.load(f)
    return test_cases, bugs


def audit_suite(test_cases, bugs):
    bug_ids = {b["bug_id"] for b in bugs}
    tc_ids = [t["tc_id"] for t in test_cases]
    duplicate_tcs = [k for k, v in Counter(tc_ids).items() if v > 1]
    duplicate_bugs = [k for k, v in Counter(b["bug_id"] for b in bugs).items() if v > 1]

    broken_links = []
    unlinked_failures = []
    for tc in test_cases:
        status = tc["status"]
        linked = tc.get("linked_bug", "-")
        if status in ("Fail", "Blocked"):
            if linked == "-" or not linked:
                unlinked_failures.append(tc["tc_id"])
            elif linked not in bug_ids:
                broken_links.append((tc["tc_id"], linked))

    total = len(test_cases)
    status_counts = Counter(tc["status"] for tc in test_cases)
    sev_counts = Counter(b["severity"] for b in bugs)
    pass_rate = round(status_counts["Pass"] / total * 100, 1) if total else 0.0

    # Module breakdown
    modules = {}
    for tc in test_cases:
        m = tc["module"]
        modules.setdefault(m, {"Total": 0, "Pass": 0, "Fail": 0, "Blocked": 0})
        modules[m]["Total"] += 1
        modules[m][tc["status"]] += 1

    critical_open = sum(1 for b in bugs if b["severity"] == "Critical" and b["status"] != "Closed")
    high_open = sum(1 for b in bugs if b["severity"] == "High" and b["status"] != "Closed")
    verdict = "NO-GO" if (critical_open > 0 or pass_rate < 85.0) else "GO"

    return {
        "total_test_cases": total,
        "status_counts": dict(status_counts),
        "pass_rate_pct": pass_rate,
        "total_bugs": len(bugs),
        "severity_counts": dict(sev_counts),
        "critical_open": critical_open,
        "high_open": high_open,
        "release_verdict": verdict,
        "duplicate_test_cases": duplicate_tcs,
        "duplicate_bugs": duplicate_bugs,
        "broken_bug_links": broken_links,
        "unlinked_failures": unlinked_failures,
        "modules": modules,
    }


def main():
    parser = argparse.ArgumentParser(description="Audit QA test cases and bug reports for release readiness.")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    tcs, bugs = load_suite()
    report = audit_suite(tcs, bugs)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"QA Suite Audit: {report['total_test_cases']} cases | Pass Rate: {report['pass_rate_pct']}% | "
              f"Bugs: {report['total_bugs']} (Critical: {report['critical_open']}, High: {report['high_open']}) | "
              f"Verdict: {report['release_verdict']}")


if __name__ == "__main__":
    main()
