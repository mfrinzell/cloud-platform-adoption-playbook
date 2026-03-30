# Executive Status Template

**Weekly / bi-weekly program communication to executive leadership.**

The goal of executive status communication is to enable decisions — not to document activity. Executives need to know three things: whether the program is on track, what decisions or actions are needed from them, and what risks they should be aware of.

Everything else is noise.

---

## Template

```
[PROGRAM NAME] — Status Update
[Date] | [Reporting period]

STATUS: [GREEN / YELLOW / RED]
```

**GREEN** — On track. No executive action required.  
**YELLOW** — At risk. Specific items need attention. Action may be required.  
**RED** — Off track. Executive action required. Escalation in progress.

---

```
SUMMARY  (2–3 sentences maximum)
[What happened this period that executives need to know. Not a list of activities — a narrative of what changed and what it means for the program.]
```

---

```
DECISIONS NEEDED
[List only items that require executive input, approval, or escalation. If none: "No decisions required this period."]

1. [Decision] — [What's being decided, who owns it, when needed]
2. 
```

---

```
MILESTONES
[Only the next 4–6 milestones. Not the full program plan.]

| Milestone | Target Date | Status | Notes |
|-----------|-------------|--------|-------|
| | | On Track / At Risk / Delayed | |
```

---

```
RISKS & ISSUES
[Active P1 and P2 risks only. Not the full risk register.]

| Risk / Issue | Impact | Mitigation | Owner |
|-------------|--------|-----------|-------|
| | | | |
```

---

```
LOOKING AHEAD
[What's happening next period. What executives should expect to hear about.]
```

---

## Guidance on status colors

**GREEN:**
All major milestones on track. No P1 risks open. No executive decisions pending. Program executing to plan.

Use GREEN when things are genuinely on track — not when you're hoping they'll get there. Optimistic greens erode credibility when yellow or red arrives.

**YELLOW:**
One or more milestones at risk, but recovery path exists and is being executed. P1 risks being actively mitigated. Decision or input needed from leadership.

YELLOW is the most important status. It's the early warning that creates options. A program that goes directly from GREEN to RED skipped a YELLOW that should have been communicated.

**RED:**
A milestone has been missed or will be missed without executive intervention. A P1 risk has materialized. Executive decisions required that cannot wait for the next scheduled update.

A RED status should never be a surprise to the executive receiving it. If RED is the first time they're hearing about a problem, the YELLOW communication was missing or unclear.

---

## Length guidance

The template above should produce a status update that fits on a single page or can be read in under 3 minutes. If it's running longer:

- The summary is too detailed → cut to what changed and what it means
- The milestones list is too long → show only the next 4–6; link to full plan
- The risk section has too many items → only P1 and P2 risks in executive comms; full register is for program team

Executive status is not program documentation. It's a decision-enabling communication. Optimize for clarity and brevity.

---

## Completed example

```
INFRASTRUCTURE PLATFORM MIGRATION — Status Update
March 28, 2026 | Week 6 of 12

STATUS: YELLOW

SUMMARY
Migration is progressing to plan for 8 of 10 workstreams. Two workstreams are at risk: 
the Auth service migration has surfaced an unanticipated dependency on a legacy API endpoint 
that requires a code change before migration can proceed (owner: Platform Eng, ETA: April 4). 
The Data Pipeline migration is 1 week behind schedule due to load testing results below 
threshold; remediation underway. Both are recoverable without adjusting the final go-live date 
if resolved by April 7.

DECISIONS NEEDED
1. Approve extended rollback window (72 hours vs. planned 48 hours) given data pipeline 
   complexity — needed by April 2. Owner: VP Engineering.

MILESTONES
| Milestone | Target | Status | Notes |
|-----------|--------|--------|-------|
| Auth service dependency resolved | Apr 4 | At Risk | Code change in progress |
| Data pipeline load test pass | Apr 7 | At Risk | Remediation underway |
| Pre-migration readiness review | Apr 10 | On Track | |
| Migration window #1 (Services 1-6) | Apr 14 | On Track | |
| Migration window #2 (Services 7-10) | Apr 21 | On Track | Contingent on Apr 14 |

RISKS & ISSUES
| Risk | Impact | Mitigation | Owner |
|------|--------|-----------|-------|
| Auth legacy API dependency | Delays Auth service migration | Code change by Apr 4 | Platform Eng |
| Data pipeline load test failure | Delays window #1 if unresolved by Apr 7 | Perf remediation; daily check-ins | Infra Team |

LOOKING AHEAD
Expect GREEN status next week if both at-risk items close by April 4. Will escalate to RED 
if either item is not resolved by April 7.
```
