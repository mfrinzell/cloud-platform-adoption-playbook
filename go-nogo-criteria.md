# Go / No-Go Decision Framework

**Define your cutover criteria before you open the migration window — not during it.**

The most expensive decision a migration team makes is the one made under pressure at 2am during a cutover window that's already running long. This framework exists to make that decision in advance, when everyone is calm and thinking clearly.

---

## The core principle

A go/no-go decision should never be a judgment call in the moment. It should be the application of pre-agreed criteria to observable conditions. If the criteria are met: go. If they aren't: no-go. The decision owner executes, not deliberates.

When criteria aren't defined in advance, "go" becomes the default because stopping feels like failure. It isn't. A well-executed no-go is a program management success.

---

## Who owns the decision

Identify this before the window opens. One person. Not "the team." Not "engineering leadership." One person who is:
- Available and reachable for the full duration of the migration window
- Empowered to call no-go without seeking approval
- Briefed on all criteria and the current state of each

**Decision owner:** ___  
**Backup (if primary unavailable):** ___

---

## Pre-Cutover Gate: Is the window authorized to open?

All items must be ✅ before the cutover window opens.

| Criteria | Owner | Status |
|----------|-------|--------|
| Readiness assessment score ≥ 20/24 (or all gaps formally accepted) | | |
| Rollback procedure rehearsed and timed within acceptable RTO | | |
| All hard dependency owners confirmed availability during window | | |
| Monitoring dashboards live and validated | | |
| On-call rotation updated and briefed | | |
| Migration coordination channel active, all participants confirmed | | |
| Executive stakeholder notified of window start time and communication plan | | |
| Support team briefed and staffed | | |
| "Stop migration" triggers defined and agreed by all leads | | |

**Pre-cutover gate: GO / NO-GO**  
**Decision owner signature / timestamp:** ___

---

## During Migration: Automatic No-Go Triggers

If any of the following conditions are observed during the migration window, the decision owner calls no-go immediately. No discussion required.

Define your specific thresholds before the window — the examples below are starting points, not universal values.

| Trigger | Threshold (define before window) | Example |
|---------|----------------------------------|---------|
| Error rate on new platform | > ___ % for > ___ minutes | > 2% for > 5 minutes |
| Latency on critical path | > ___ ms p99 sustained | > 500ms p99 for > 3 minutes |
| Data validation failure rate | > ___ % of migrated records | > 0.1% |
| Hard dependency unavailable | Any single hard dependency | Auth service, primary DB |
| Rollback window closing | Migration running > ___ % over time estimate | > 150% of planned window |
| On-call escalation unresolved | Incident open > ___ minutes without resolution path | > 20 minutes |

**Your thresholds:**

| Trigger | Your Threshold |
|---------|---------------|
| Error rate | |
| Latency | |
| Data validation failure | |
| Hard dependency unavailable | |
| Time overrun | |
| Unresolved incident | |

---

## Post-Cutover Gate: Is the migration complete?

All items must be ✅ before old platform decommission is authorized and migration declared complete.

| Criteria | Owner | Status |
|----------|-------|--------|
| Error rate on new platform within baseline range for ≥ ___ hours | | |
| Latency within acceptable range across all critical paths | | |
| Data validation completed; no open data integrity issues | | |
| All affected internal customer teams confirmed operational on new platform | | |
| Traffic to old platform at 0% (or only explicitly approved legacy users) | | |
| Rollback window formally closed (documented decision to end rollback availability) | | |
| Post-migration monitoring running for ≥ ___ days | | |
| Incident review / retrospective scheduled | | |

**Post-cutover gate: MIGRATION COMPLETE / ROLLBACK / EXTENDED OBSERVATION**  
**Decision owner signature / timestamp:** ___

---

## No-Go: What happens next

Calling no-go is not the end of the program. It's the beginning of the next phase.

When no-go is called:

1. **Rollback** — follow the [Rollback Playbook](../runbooks/rollback-playbook.md). Do not improvise.
2. **Stabilize** — confirm old platform is fully operational before ending the migration window
3. **Communicate** — notify all stakeholders using the pre-written no-go communication template (below)
4. **Document** — capture the trigger that caused no-go, the state of the migration at that point, and the rollback timeline
5. **Retrospect** — within 48 hours, identify root cause and what needs to change before the next window

**No-go communication template:**

> **[Platform] Migration Update — [Date/Time]**
>
> We have paused today's migration and are returning to [old platform]. [One sentence on trigger — e.g., "We observed elevated error rates above our defined threshold during the cutover window."]
>
> [Old platform] is fully operational. No user impact is expected.
>
> We are investigating the root cause and will communicate our revised timeline by [date/time].
>
> Questions: [contact]

---

## A note on "just a little longer"

The most dangerous moment in a migration is when the criteria aren't quite met, the window is closing, and the team is tired. The instinct is to push a little further — to give it 10 more minutes, to accept a metric that's "almost" within threshold.

This is how avoidable incidents become significant ones.

The criteria exist for this moment. Apply them.
