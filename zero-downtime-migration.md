# Zero-Downtime Migration Runbook

**A structured approach to live cutovers — for when the business cannot tolerate an outage window.**

Zero-downtime migrations are harder than maintenance-window migrations in every dimension: more complex to design, more expensive to test, more demanding to execute. They're also the right approach for most production platforms serving internal customers who work around the clock or in multiple time zones.

This runbook provides the structural pattern. The specific steps, thresholds, and timing must be filled in for your migration before the window opens.

---

## The Core Pattern: Expand, Migrate, Contract

Zero-downtime migration almost always follows the same three-phase pattern, regardless of the specific technology:

```
Phase 1 — EXPAND
Old platform serving 100% of traffic
New platform deployed, receiving shadow traffic or small canary %
Both systems operational; old system is authoritative

Phase 2 — MIGRATE  
Traffic progressively shifted from old to new
Both systems operational throughout
Defined rollback triggers monitored continuously
New system becomes authoritative at some threshold

Phase 3 — CONTRACT
New platform serving 100% of traffic
Old platform in standby (not decommissioned — rollback still possible)
Old platform decommissioned after defined observation period
```

The expand and contract phases create the safety margins. Skipping them to save time is how zero-downtime migrations become downtime migrations.

---

## Pre-Migration Checklist

Complete before opening the migration window. Every item must have a named owner and confirmed status.

### T-7 days
- [ ] Migration runbook reviewed and approved by engineering lead
- [ ] Rollback procedure reviewed, rehearsed, and timed
- [ ] Go/no-go criteria finalized (see [Go/No-Go Framework](../frameworks/go-nogo-criteria.md))
- [ ] All hard dependency teams notified and confirmed available
- [ ] Monitoring dashboards configured for migration window
- [ ] Alert thresholds reviewed; non-critical alerts suppressed for migration window

### T-2 days
- [ ] Shadow traffic or canary running on new platform with no incidents for ≥ 48 hours
- [ ] Data migration rehearsal completed (if applicable)
- [ ] On-call briefed on migration and escalation path
- [ ] Support team briefed on expected ticket patterns during migration
- [ ] War room channel created; all participants confirmed

### T-1 day
- [ ] Final readiness check with all team leads
- [ ] Go/no-go decision owner confirmed and reachable for full window
- [ ] Stakeholder notification sent: migration starts [time] tomorrow
- [ ] Rollback decision owner confirmed

### T-0 (Migration window opens)
- [ ] All participants in war room channel
- [ ] Monitoring dashboard live and reviewed
- [ ] Pre-cutover gate review completed (see [Go/No-Go Framework](../frameworks/go-nogo-criteria.md))
- [ ] **GO authorized by decision owner — time:** ___

---

## Phase 1: Expand

**Duration:** Running before migration window, ideally 48–72 hours prior  
**Status:** New platform deployed and receiving [shadow traffic / canary %]  
**Old platform:** 100% authoritative

Steps:
1. Deploy new platform to production environment (not yet serving primary traffic)
2. Begin shadow traffic or canary: route ___ % of traffic to new platform
3. Monitor for ___ hours with no automatic no-go triggers
4. Confirm: old platform fully operational, new platform handling canary load without incident
5. **Gate: Confirm all Phase 1 success criteria met before opening migration window**

Phase 1 success criteria:
- [ ] New platform handling canary traffic with error rate < ___ %
- [ ] New platform latency within ___ ms p99
- [ ] No data inconsistency detected between old and new platform
- [ ] Rollback from canary tested and confirmed functional

---

## Phase 2: Migrate

**Duration:** ___ hours (define before window opens)  
**Traffic shift:** Progressive, in increments defined below  
**Rollback:** Available throughout; triggers defined in go/no-go criteria

### Traffic shift schedule

| Time | Traffic to new platform | Decision point |
|------|------------------------|----------------|
| T+0  | ___ % (current canary) | Confirm baseline metrics |
| T+___ | ___ % | Review metrics, go/no-go |
| T+___ | ___ % | Review metrics, go/no-go |
| T+___ | ___ % | Review metrics, go/no-go |
| T+___ | 100% | Final go/no-go before full cutover |

At each decision point, review:
- Error rate on new platform vs. baseline: ___
- p50/p99 latency on new platform vs. baseline: ___
- Error rate on old platform (should be declining proportionally): ___
- Any open incidents: ___
- **GO / NO-GO:** ___

### If NO-GO is called at any traffic increment:
1. Do not shift additional traffic
2. Begin rollback: shift traffic back to ___ % on old platform
3. Follow [Rollback Playbook](./rollback-playbook.md) from Step 1
4. Notify stakeholders using no-go communication template

### Full cutover (new platform at 100%)

Before shifting the final traffic increment:
- [ ] All prior decision points passed with no no-go triggers
- [ ] Old platform in standby (not decommissioned — rollback still available)
- [ ] Monitoring confirmed active on new platform
- [ ] Decision owner confirms: **GO for full cutover**

**Full cutover time:** ___  
**Decision owner confirmation:** ___

---

## Phase 3: Contract

**Duration:** ___ hours / days of observation before old platform decommissioned

During observation period:
- [ ] Error rate on new platform within baseline range
- [ ] No escalated incidents related to migration
- [ ] Internal customer teams confirmed operational
- [ ] Old platform traffic at 0%

**Observation period start:** ___  
**Decommission authorized after:** ___ hours/days of clean metrics  
**Old platform decommission time:** ___  
**Authorized by:** ___

---

## Post-Migration Steps

- [ ] Stakeholder notification: migration complete, old platform decommissioned
- [ ] Monitoring dashboards updated (remove migration-specific views; add steady-state views)
- [ ] Alert thresholds restored to standard settings
- [ ] Documentation updated to reflect new platform as primary
- [ ] Retrospective scheduled within ___ days
- [ ] [Post-cutover gate review](../frameworks/go-nogo-criteria.md) completed

---

## Timing Guidance

| Migration complexity | Recommended canary period | Migration window duration | Observation before decommission |
|---------------------|--------------------------|--------------------------|-------------------------------|
| Low (single service, few dependencies) | 24 hours | 2–4 hours | 24–48 hours |
| Medium (multi-service, moderate dependencies) | 48 hours | 4–8 hours | 48–72 hours |
| High (platform-level, many dependencies) | 72+ hours | 8–24 hours | 7+ days |

These are minimums. When in doubt, more observation time is almost always the right call.
