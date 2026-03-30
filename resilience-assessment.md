# Resilience Assessment for Infrastructure Migrations

**Run this before any large-scale migration or platform cutover.**

Inspired by chaos engineering principles: if you haven't thought through how your migration fails, production will think through it for you.

The goal isn't to achieve a perfect score. It's to know exactly where the risks are before the cutover window opens — so your team has practiced the recovery, not improvising it.

---

## How to use this assessment

Work through each section with your engineering leads. For each item, mark:
- ✅ **Validated** — tested, documented, rehearsed
- ⚠️ **Partial** — defined but not tested, or tested but not at production scale
- ❌ **Gap** — not addressed; migration blocker or accepted risk

Any ❌ items must either be closed before migration or formally accepted as a risk with a named owner and mitigation plan.

---

## Section 1: Failure Isolation

*Can a failure in the migrating component be contained, or will it cascade?*

| Item | Status | Notes |
|------|--------|-------|
| Blast radius of migration failure is defined and documented | | |
| Circuit breakers or feature flags exist to isolate the new platform from dependent services | | |
| Dependent teams have been mapped and notified of potential impact | | |
| Traffic can be shifted away from the new platform without downtime (canary / traffic splitting) | | |
| Old platform remains fully operational and reachable during migration window | | |

---

## Section 2: Data Integrity Under Failure

*If something fails mid-migration, what happens to the data?*

| Item | Status | Notes |
|------|--------|-------|
| Data migration is idempotent — a failure and restart produces the same result | | |
| Migration checkpoints exist so a restart doesn't begin from zero | | |
| Data validation runs automatically after migration, before cutover is declared complete | | |
| A known-good snapshot of source data exists and is restorable within your RTO | | |
| Dual-write or read-from-both strategy in place during transition window | | |

---

## Section 3: Dependency Resilience

*What happens if a dependency fails during your migration window?*

| Item | Status | Notes |
|------|--------|-------|
| All hard dependencies identified (services that will cause migration failure if unavailable) | | |
| All soft dependencies identified (services that degrade but don't block migration) | | |
| Hard dependency owners notified of migration window; availability confirmed | | |
| Fallback behavior defined if a hard dependency becomes unavailable mid-migration | | |
| Third-party vendor SLAs reviewed for migration window; support contacts on standby | | |

---

## Section 4: Rollback Mechanics

*How fast can you get back to the last known good state?*

| Item | Status | Notes |
|------|--------|-------|
| Rollback procedure is documented step-by-step (not "restore from backup") | | |
| Rollback has been rehearsed end-to-end and timed | | |
| Rollback RTO is within acceptable business impact window | | |
| Rollback decision triggers are explicitly defined (not left to judgment in the moment) | | |
| Rollback decision owner is identified and available during the migration window | | |
| All team leads know how to initiate rollback without waiting for TPM | | |

---

## Section 5: Observability During Migration

*Will you know something is wrong before your users do?*

| Item | Status | Notes |
|------|--------|-------|
| Dashboards exist for the new platform's key health signals | | |
| Alerts are configured and routed to the right people for migration-specific failure modes | | |
| Baseline metrics captured from old platform for comparison during and after migration | | |
| Error rate, latency, and throughput are all monitored in real time during migration window | | |
| A "migration health" dashboard or war room view exists for the cutover window | | |
| Synthetic monitoring or health checks validate end-to-end user journeys post-cutover | | |

---

## Section 6: Communication Under Failure

*If something goes wrong, does everyone know what to do and who to call?*

| Item | Status | Notes |
|------|--------|-------|
| Incident bridge / war room channel pre-established for migration window | | |
| Escalation path documented: who gets called, in what order, with what contact info | | |
| Customer-facing communication template ready to send if user impact occurs | | |
| Executive communication template ready for significant incidents | | |
| Support team briefed on expected volume increase and known migration-related issues | | |

---

## Section 7: Chaos Scenarios — Have You Run These?

The following scenarios represent the most common failure modes in large-scale migrations. For each, note whether you've simulated it and what the outcome was.

| Scenario | Simulated? | Outcome / Learning |
|----------|------------|-------------------|
| Network partition between old and new system during migration | | |
| Database connection pool exhaustion on new platform under load | | |
| Third-party dependency (auth, DNS, external API) unavailable during cutover | | |
| Data validation failure discovered mid-migration (partial data in new system) | | |
| Rollback triggered mid-migration with data partially written to new system | | |
| On-call engineer unavailable when incident occurs during migration window | | |
| Cascading alert storm obscuring the root cause signal | | |
| New platform performs correctly but internal customer teams can't reach it (routing, DNS, auth) | | |

---

## Assessment Summary

| Section | ✅ Validated | ⚠️ Partial | ❌ Gap |
|---------|------------|----------|-------|
| Failure Isolation | | | |
| Data Integrity Under Failure | | | |
| Dependency Resilience | | | |
| Rollback Mechanics | | | |
| Observability During Migration | | | |
| Communication Under Failure | | | |

**❌ items to resolve before migration:**

1. ___
2. ___
3. ___

**❌ items formally accepted as risk:**

| Risk | Owner | Mitigation |
|------|-------|-----------|
| | | |

---

## A note on timing

This assessment should be run 4–6 weeks before your migration window — not the week before. The items that surface here often take 2–3 weeks to close properly. Running it the week before cutover turns findings into accepted risks by default, which is a choice, not a plan.

See also: [Failure Mode Catalog](./failure-mode-catalog.md) for detailed analysis of each scenario above.
