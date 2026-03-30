# Rollback Playbook

**For when the go/no-go says no-go.**

A rollback is not a failure. A rollback is the risk management system working. The migration failed to meet its criteria; the team executed a clean recovery; the business was protected. That's a successful program management outcome.

This playbook covers three rollback scenarios, ordered by complexity.

---

## Before you need this playbook

The most important thing in this document is this sentence:

**If you haven't rehearsed your specific rollback procedure and timed it, you don't have a rollback plan — you have a list of steps you'll improvise under pressure.**

Read this playbook. Adapt it to your migration. Rehearse it. Time it. Confirm the result fits within your RTO. Then put it away and hope you never need it.

---

## Rollback Decision Authority

The rollback decision is made by the pre-designated decision owner. No committee. No consensus. One person, executing pre-agreed criteria.

**Decision owner:** ___  
**Backup decision owner:** ___  
**Trigger for rollback:** Any automatic no-go trigger from the [Go/No-Go Framework](../frameworks/go-nogo-criteria.md), or decision owner judgment that recovery is unlikely within the acceptable window.

When rollback is called, the decision owner announces in the migration coordination channel:

> **[Time] — ROLLBACK CALLED**  
> Trigger: [what triggered the decision]  
> Initiating rollback procedure now. All teams stand by for instructions.

Then execute.

---

## Scenario 1: Pre-Cutover Rollback

**When:** Issue discovered during the canary/shadow phase, before traffic has shifted significantly.

**Complexity:** Low. The old platform has been authoritative throughout. No data has been committed exclusively to the new system.

**Steps:**

1. **Stop traffic shift** — halt any ongoing traffic increment. Freeze at current split.
2. **Route all traffic to old platform** — remove new platform from load balancer / traffic routing.
3. **Confirm old platform is handling 100% of traffic** — verify via monitoring dashboard.
4. **Preserve new platform state** — do not decommission. Preserve logs and state for root cause analysis.
5. **Confirm stability** — monitor old platform for 15 minutes post-rollback before declaring stable.
6. **Notify stakeholders:**

> **[Platform] Migration — Rollback Complete [Time]**  
> We paused today's migration and have returned all traffic to [old platform]. [Old platform] is fully operational.  
> No user impact. Root cause investigation underway. Updated timeline by [date].

7. **Document** — capture: trigger, state of migration at time of rollback, rollback duration, old platform status.

**Target RTO:** ___ minutes

---

## Scenario 2: Mid-Cutover Rollback (Stateless)

**When:** Issue discovered after significant traffic has shifted, but the migration is stateless — no data has been written exclusively to the new system that doesn't exist in the old system.

**Complexity:** Medium. Traffic routing must be reversed cleanly. Confirm no state divergence before declaring stable.

**Steps:**

1. **Call rollback in coordination channel** — decision owner announces trigger and initiates.
2. **Halt traffic shift immediately** — no further traffic increments.
3. **Shift traffic back to old platform** — execute in reverse increments of the forward plan, or shift 100% immediately if degradation is severe.
   - If gradual: ___ % → ___ % → ___ % → 100% on old platform
   - If immediate: route 100% of traffic to old platform now
4. **Confirm old platform is handling full load** — verify error rate, latency, throughput via monitoring.
5. **Verify no state divergence** — confirm old platform has current state for all users. If dual-write was active, confirm consistency.
6. **Disable new platform from receiving traffic** — remove from routing. Do not decommission.
7. **Monitor old platform for ___ minutes** — confirm stable before declaring rollback complete.
8. **Notify stakeholders** (use template from Scenario 1).
9. **Document** — state of migration, trigger, rollback duration, data consistency confirmation.

**Target RTO:** ___ minutes

---

## Scenario 3: Mid-Cutover Rollback (Stateful — Data Written to New System)

**When:** Migration involves data writes, and some data has been committed to the new system that may not exist in the old system. This is the most complex rollback scenario.

**Complexity:** High. Requires careful sequencing to avoid data loss or corruption.

⚠️ **If this scenario isn't pre-planned and rehearsed, do not improvise it.** Stopping at a partially migrated state and stabilizing in place is safer than an unplanned stateful rollback.

**Steps:**

1. **Call rollback in coordination channel.**
2. **Stop all writes to new system immediately** — halt migration pipeline; stop any dual-write or forwarding.
3. **Assess data state:**
   - What data exists in new system that does not exist in old system?
   - Is that data recoverable / re-creatable from old system state?
   - What is the risk of proceeding with rollback vs. stabilizing in place?
4. **Decision: full rollback vs. stabilize in place**
   - **Full rollback** (only if data can be cleanly reconciled): proceed to Step 5
   - **Stabilize in place** (if data cannot be cleanly reconciled): route writes back to old system, operate both systems in parallel until reconciliation plan is ready
5. **Execute data reconciliation** — sync data written to new system back to old system using pre-planned reconciliation procedure: ___
6. **Validate data integrity** — run automated integrity checks against old system before restoring traffic.
7. **Route traffic back to old platform** — only after data integrity confirmed.
8. **Monitor for ___ minutes** — confirm old platform stable.
9. **Notify stakeholders:**

> **[Platform] Migration — Rollback in Progress [Time]**  
> We have paused today's migration. Data reconciliation underway. We will confirm completion and operational status by [time].  
> [Current user impact description, if any].

10. **Document** — data state at time of rollback, reconciliation steps taken, integrity validation results, total rollback duration.

**Target RTO:** ___ hours (this scenario is measured in hours, not minutes)

---

## Post-Rollback: What Happens Next

### Immediate (within 1 hour of rollback complete)
- [ ] Confirm old platform fully operational — monitoring, support team, affected team leads
- [ ] Brief executive sponsor: what happened, current state, next communication
- [ ] Preserve all new platform logs, state, and monitoring data from migration window

### Within 24 hours
- [ ] Root cause identified (preliminary)
- [ ] Stakeholder communication with preliminary root cause and estimated revised timeline
- [ ] Rollback retrospective: what worked, what took longer than expected, what to change

### Within 1 week
- [ ] Root cause fully documented
- [ ] Migration plan updated to address root cause
- [ ] Revised migration timeline communicated
- [ ] Go/no-go criteria updated if the trigger identified a gap in criteria definition
- [ ] This rollback playbook updated with learnings

---

## The Retrospective Question That Matters Most

After every rollback, ask this question:

**"Was there a point before the migration window where we could have known this would happen — and if so, why didn't we?"**

Most rollbacks are preventable in hindsight. The goal of the retrospective isn't blame. It's to find the moment where a different decision, a more thorough test, or a question that wasn't asked would have surfaced the issue before the migration window opened.

Find that moment. Change the process so it doesn't happen again.
