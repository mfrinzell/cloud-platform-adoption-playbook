# Migration Readiness Assessment

**Use before committing to a migration timeline.**

The goal of a readiness assessment isn't to find reasons not to migrate. It's to surface the gaps early enough to close them — and to give engineering leadership an honest picture of what's actually ready versus what's being optimistically assumed.

---

## Assessment Dimensions

Score each dimension 1–4 using the criteria below. A dimension scored 1 or 2 is a migration blocker until resolved or explicitly accepted as a risk.

---

### 1. Technical Readiness

**What we're evaluating:** Is the target platform stable, tested, and capable of handling production load from day one?

| Score | Criteria |
|-------|----------|
| 4 | Platform has completed load testing at 150%+ of expected peak. All critical integrations validated in staging. Monitoring and alerting in place and verified. |
| 3 | Load testing complete at expected peak. Core integrations validated. Monitoring in place but not fully verified under load. |
| 2 | Load testing incomplete or below expected peak. One or more critical integrations unvalidated in staging. |
| 1 | Platform not load tested. Critical integrations untested. Significant unknowns remain. |

**Current score:** ___  
**Gaps identified:** ___  
**Owner / target close date:** ___

---

### 2. Data Readiness

**What we're evaluating:** Is the data migration strategy defined, tested, and reversible?

| Score | Criteria |
|-------|----------|
| 4 | Full data migration rehearsal completed. Data validation framework in place with automated integrity checks. Rollback data strategy defined and tested. |
| 3 | Migration rehearsal completed for critical data sets. Manual validation process defined. Rollback strategy documented but not rehearsed. |
| 2 | Migration rehearsal incomplete. Validation approach unclear. Rollback data strategy not defined. |
| 1 | No migration rehearsal. Data integrity validation undefined. No rollback strategy. |

**Current score:** ___  
**Gaps identified:** ___  
**Owner / target close date:** ___

---

### 3. Operational Readiness

**What we're evaluating:** Do the teams who will operate and support the new platform know how to do so?

| Score | Criteria |
|-------|----------|
| 4 | Runbooks written, reviewed, and rehearsed. On-call rotation updated. Escalation paths defined and communicated. Support team trained and signed off. |
| 3 | Runbooks written and reviewed. On-call rotation updated. Support team trained but not rehearsed in failure scenarios. |
| 2 | Runbooks drafted but not reviewed. On-call rotation not updated. Support team awareness unclear. |
| 1 | No runbooks. Support team unprepared. Escalation paths undefined. |

**Current score:** ___  
**Gaps identified:** ___  
**Owner / target close date:** ___

---

### 4. Internal Customer Readiness

**What we're evaluating:** Are the engineering teams and practitioners who depend on this platform prepared for the change?

| Score | Criteria |
|-------|----------|
| 4 | All affected teams notified with sufficient lead time. Migration guides published. Office hours or support channel active. Champions identified in each major team. Feedback loop in place. |
| 3 | All teams notified. Migration guides published. Support channel available. No embedded champions. |
| 2 | Some teams notified. Documentation incomplete or not yet distributed. |
| 1 | Minimal communication. Affected teams largely unaware. No support structure in place. |

**Current score:** ___  
**Gaps identified:** ___  
**Owner / target close date:** ___

---

### 5. Rollback Readiness

**What we're evaluating:** If the migration fails, can we recover cleanly and quickly?

| Score | Criteria |
|-------|----------|
| 4 | Rollback procedure documented, rehearsed, and timed. RTO and RPO defined and validated. Rollback triggers explicitly defined in go/no-go criteria. Decision owner identified. |
| 3 | Rollback procedure documented and timed. RTO/RPO defined but not validated. Rollback triggers documented. |
| 2 | Rollback procedure exists but has not been rehearsed or timed. Triggers and RTO unclear. |
| 1 | No documented rollback procedure. Recovery path undefined. |

**Current score:** ___  
**Gaps identified:** ___  
**Owner / target close date:** ___

---

### 6. Stakeholder Alignment

**What we're evaluating:** Are the right leaders aligned on scope, timeline, risk, and success criteria?

| Score | Criteria |
|-------|----------|
| 4 | Executive sponsor, engineering leadership, and affected team leads aligned on scope, timeline, go/no-go criteria, and success metrics. Risks formally accepted. |
| 3 | Core leadership aligned. Some team leads not yet fully briefed. Success metrics defined but not formally accepted. |
| 2 | Alignment at executive level only. Engineering teams and downstream owners not fully engaged. |
| 1 | Misalignment or active disagreement on scope, timeline, or risk. No formal acceptance. |

**Current score:** ___  
**Gaps identified:** ___  
**Owner / target close date:** ___

---

## Scoring Summary

| Dimension | Score (1–4) | Blocker? |
|-----------|-------------|----------|
| Technical Readiness | | |
| Data Readiness | | |
| Operational Readiness | | |
| Internal Customer Readiness | | |
| Rollback Readiness | | |
| Stakeholder Alignment | | |
| **Total** | **/24** | |

**Score interpretation:**
- **20–24:** Ready to proceed. Document any accepted risks.
- **14–19:** Conditional. Resolve identified gaps before cutover window opens.
- **8–13:** Not ready. Significant work required before migration should be scheduled.
- **7 or below:** Stop. Fundamental readiness gaps must be addressed.

**Any single dimension scored 1 is a migration blocker regardless of total score.**

---

## Using this assessment

Run the assessment 6–8 weeks before the planned cutover window. Re-run at 2 weeks out. Any dimension that drops between assessments is an escalation item.

The assessment should be completed collaboratively with engineering leads — not filled out by the TPM alone. The conversation it generates is as valuable as the scores.

See [readiness-score.py](../tools/readiness-score.py) to generate a scored report from command line inputs.
