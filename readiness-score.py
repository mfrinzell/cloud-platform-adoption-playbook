#!/usr/bin/env python3
"""
Migration Readiness Score Generator
------------------------------------
Scores a migration against the six dimensions in the Migration Readiness Assessment
and outputs a structured report with recommendations.

Usage:
    python3 readiness-score.py

Interactive mode — prompts for each dimension score and generates a report.
Pass --json to output raw JSON for integration with other tools.
"""

import json
import sys
import datetime


DIMENSIONS = [
    {
        "id": "technical",
        "name": "Technical Readiness",
        "description": "Platform stability, load testing, monitoring, integration validation",
        "criteria": {
            4: "Load tested at 150%+ peak. All integrations validated in staging. Monitoring verified.",
            3: "Load tested at expected peak. Core integrations validated. Monitoring in place.",
            2: "Load testing incomplete. One or more critical integrations unvalidated.",
            1: "Platform not load tested. Critical integrations untested. Significant unknowns.",
        }
    },
    {
        "id": "data",
        "name": "Data Readiness",
        "description": "Migration strategy, rehearsal, validation, rollback data plan",
        "criteria": {
            4: "Full migration rehearsal completed. Automated integrity checks. Rollback data strategy tested.",
            3: "Rehearsal completed for critical data sets. Manual validation defined. Rollback documented.",
            2: "Rehearsal incomplete. Validation approach unclear. Rollback strategy not defined.",
            1: "No migration rehearsal. Data integrity validation undefined. No rollback strategy.",
        }
    },
    {
        "id": "operational",
        "name": "Operational Readiness",
        "description": "Runbooks, on-call rotation, escalation paths, support team training",
        "criteria": {
            4: "Runbooks written, reviewed, rehearsed. On-call updated. Support team trained and signed off.",
            3: "Runbooks written and reviewed. On-call updated. Support team trained but not rehearsed.",
            2: "Runbooks drafted but not reviewed. On-call not updated. Support team awareness unclear.",
            1: "No runbooks. Support team unprepared. Escalation paths undefined.",
        }
    },
    {
        "id": "customer",
        "name": "Internal Customer Readiness",
        "description": "Team notification, migration guides, support channels, champions",
        "criteria": {
            4: "All teams notified. Migration guides published. Support channel active. Champions identified.",
            3: "All teams notified. Migration guides published. Support channel available. No champions.",
            2: "Some teams notified. Documentation incomplete or not distributed.",
            1: "Minimal communication. Affected teams largely unaware. No support structure.",
        }
    },
    {
        "id": "rollback",
        "name": "Rollback Readiness",
        "description": "Rollback procedure, rehearsal, RTO/RPO validation, triggers defined",
        "criteria": {
            4: "Rollback rehearsed and timed. RTO/RPO defined and validated. Triggers in go/no-go criteria.",
            3: "Rollback documented and timed. RTO/RPO defined but not validated. Triggers documented.",
            2: "Rollback exists but not rehearsed or timed. Triggers and RTO unclear.",
            1: "No documented rollback procedure. Recovery path undefined.",
        }
    },
    {
        "id": "alignment",
        "name": "Stakeholder Alignment",
        "description": "Executive, engineering, and team lead alignment on scope, timeline, and success criteria",
        "criteria": {
            4: "All stakeholders aligned on scope, timeline, go/no-go criteria, and success metrics. Risks accepted.",
            3: "Core leadership aligned. Some team leads not fully briefed. Metrics defined but not accepted.",
            2: "Alignment at executive level only. Engineering teams not fully engaged.",
            1: "Misalignment or active disagreement on scope, timeline, or risk.",
        }
    },
]

THRESHOLDS = {
    (20, 24): ("READY", "green", "Ready to proceed. Document any accepted risks before opening the migration window."),
    (14, 19): ("CONDITIONAL", "yellow", "Conditional readiness. Resolve identified gaps before the cutover window opens."),
    (8, 13):  ("NOT READY", "red", "Not ready. Significant work required before migration should be scheduled."),
    (0, 7):   ("BLOCKED", "red", "Stop. Fundamental readiness gaps must be addressed. Do not schedule a migration window."),
}


def get_status(total: int) -> tuple:
    for (low, high), (status, color, message) in THRESHOLDS.items():
        if low <= total <= high:
            return status, color, message
    return "UNKNOWN", "grey", "Score out of expected range."


def prompt_score(dimension: dict) -> int:
    print(f"\n{'─' * 60}")
    print(f"  {dimension['name'].upper()}")
    print(f"  {dimension['description']}")
    print()
    for score in [4, 3, 2, 1]:
        print(f"  [{score}] {dimension['criteria'][score]}")
    print()
    while True:
        try:
            value = int(input("  Score (1-4): ").strip())
            if value in [1, 2, 3, 4]:
                return value
            print("  Please enter 1, 2, 3, or 4.")
        except (ValueError, KeyboardInterrupt):
            print("\nExiting.")
            sys.exit(0)


def generate_report(scores: dict, migration_name: str) -> dict:
    total = sum(scores.values())
    status, color, message = get_status(total)
    blockers = [dim["name"] for dim in DIMENSIONS if scores[dim["id"]] == 1]
    cautions = [dim["name"] for dim in DIMENSIONS if scores[dim["id"]] == 2]

    return {
        "migration": migration_name,
        "assessed_at": datetime.datetime.utcnow().isoformat() + "Z",
        "total_score": total,
        "max_score": 24,
        "percentage": round((total / 24) * 100),
        "status": status,
        "summary": message,
        "dimension_scores": {
            dim["id"]: {
                "name": dim["name"],
                "score": scores[dim["id"]],
                "criteria": dim["criteria"][scores[dim["id"]]],
            }
            for dim in DIMENSIONS
        },
        "blockers": blockers,
        "cautions": cautions,
        "recommendation": message,
    }


def print_report(report: dict) -> None:
    print(f"\n{'═' * 60}")
    print(f"  MIGRATION READINESS REPORT")
    print(f"  {report['migration']}")
    print(f"  Assessed: {report['assessed_at']}")
    print(f"{'═' * 60}")
    print()
    print(f"  TOTAL SCORE:  {report['total_score']} / {report['max_score']}  ({report['percentage']}%)")
    print(f"  STATUS:       {report['status']}")
    print()
    print(f"  {report['summary']}")
    print()
    print(f"{'─' * 60}")
    print("  DIMENSION SCORES")
    print(f"{'─' * 60}")
    for dim_id, dim_data in report['dimension_scores'].items():
        score = dim_data['score']
        bar = "█" * score + "░" * (4 - score)
        flag = " ← BLOCKER" if score == 1 else " ← CAUTION" if score == 2 else ""
        print(f"  {bar}  {score}/4  {dim_data['name']}{flag}")

    if report['blockers']:
        print()
        print(f"{'─' * 60}")
        print("  MIGRATION BLOCKERS  (score = 1)")
        print(f"{'─' * 60}")
        for b in report['blockers']:
            print(f"  ✗  {b}")
        print()
        print("  Each blocker must be resolved or formally accepted as risk")
        print("  before a migration window is authorized.")

    if report['cautions']:
        print()
        print(f"{'─' * 60}")
        print("  CAUTIONS  (score = 2)")
        print(f"{'─' * 60}")
        for c in report['cautions']:
            print(f"  ⚠  {c}")

    print(f"\n{'═' * 60}\n")


def main():
    output_json = "--json" in sys.argv

    print("\n╔══════════════════════════════════════════════════════════╗")
    print("║         MIGRATION READINESS SCORE GENERATOR             ║")
    print("║  Cloud Platform Adoption Playbook — github.com/mfrinzell ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    print("Score each dimension 1–4 using the criteria provided.")
    print("A score of 1 in any dimension is a migration blocker.")

    try:
        migration_name = input("\nMigration name (e.g. 'AWS Data Platform Migration Q2'): ").strip()
        if not migration_name:
            migration_name = "Unnamed Migration"
    except KeyboardInterrupt:
        print("\nExiting.")
        sys.exit(0)

    scores = {}
    for dimension in DIMENSIONS:
        scores[dimension["id"]] = prompt_score(dimension)

    report = generate_report(scores, migration_name)

    if output_json:
        print(json.dumps(report, indent=2))
    else:
        print_report(report)

    # Also write JSON report to file
    filename = f"readiness-report-{datetime.datetime.utcnow().strftime('%Y%m%d-%H%M%S')}.json"
    with open(filename, "w") as f:
        json.dump(report, f, indent=2)
    print(f"  Report saved to {filename}\n")


if __name__ == "__main__":
    main()
