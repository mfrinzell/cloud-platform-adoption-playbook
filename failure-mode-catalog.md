# Failure Mode Catalog

**Common failure patterns in large-scale infrastructure migrations — and how to design against them.**

These aren't hypothetical. Each entry represents a pattern observed in real migration programs. The "design against it" section describes the structural choices that prevent or contain the failure.

---

## FM-001: The Optimistic Cutover

**What happens:**
The migration appears successful in staging. The cutover window opens. Load hits the new platform and a failure mode that staging never surfaced — queue depth, connection pool limits, a dependency that behaves differently under production traffic patterns — causes degradation. By the time it's detected, rollback is more complex than anticipated.

**Why it happens:**
Staging environments rarely reflect production in three critical ways: data volume, traffic patterns, and the full dependency graph. Teams test what they know to test. What they don't know to test is what fails.

**Design against it:**
- Load test at 150% of expected peak, not expected peak
- Run a traffic shadow (mirror production traffic to new platform) for at least 48 hours before cutover
- Define explicit cutover abort criteria before the window opens, not during it
- Keep rollback available for at least 24 hours post-cutover

---

## FM-002: The Dependency Surprise

**What happens:**
The migration plan accounts for all known dependencies. During the cutover window, an unaccounted dependency — a service that queries the old platform's API directly, a batch job with a hardcoded endpoint, an internal tool nobody remembered — fails or starts failing downstream.

**Why it happens:**
Dependency mapping is rarely complete. Teams document what they built. They don't always document what other teams built on top of what they built. In large organizations, the full dependency graph of any significant platform is never fully known until something breaks.

**Design against it:**
- Treat your dependency map as a living document, not a pre-migration deliverable
- Ask dependent teams: "What queries or calls this platform that we might not know about?"
- Monitor traffic to the old platform endpoint for 2–4 weeks before cutover — anything still calling it that isn't on the migration plan is a surprise dependency
- Leave old platform endpoints resolvable (returning clear deprecation errors, not silent failures) for at least 30 days post-migration

---

## FM-003: Rollback That Can't Roll Back

**What happens:**
Something goes wrong mid-cutover. The decision is made to roll back. The rollback procedure exists — but it was never practiced. The team discovers that data written to the new system during the migration window can't be cleanly reversed. The rollback takes 3x longer than expected. The "safe" fallback isn't safe.

**Why it happens:**
Rollback procedures are written during planning, when the focus is on the forward path. They're rarely rehearsed because rehearsing failure feels pessimistic. Data migration in particular creates asymmetric complexity: migrating forward is designed and tested; migrating back is an afterthought.

**Design against it:**
- Rehearse the rollback. Time it. If it takes longer than your RTO allows, you don't have a rollback — you have a plan to make a different set of decisions under pressure
- For data migrations: define the rollback data strategy before the migration strategy. If you can't roll back data cleanly, that's a constraint that should shape the forward plan
- Dual-write windows (writing to both old and new systems simultaneously) increase complexity but enable clean rollback for a defined period

---

## FM-004: Adoption Theater

**What happens:**
The platform migration completes successfully by every technical metric. Months later, adoption is below plan. Engineering teams have built workarounds to avoid the new platform, or are using only the subset of capabilities that map to the old system's behavior. The migration "succeeded" but the outcome — teams actually using the new platform effectively — was never achieved.

**Why it happens:**
Technical success metrics (uptime, latency, error rate) and adoption success metrics (active users, feature utilization, teams migrated off the old platform) are often tracked separately, or the latter aren't tracked at all. Teams optimize for what's measured.

**Design against it:**
- Define adoption success metrics before cutover, not after: which teams, using which features, by when
- Identify platform champions in each major consumer team before migration — someone who is invested in the new platform's success and can surface friction to the program team early
- Build a feedback loop: a Slack channel, office hours, or lightweight survey that gives internal customers a low-friction way to report pain points. Friction that isn't reported becomes a workaround
- Track the old platform's usage actively — teams still using the old system are adoption failures, not historical data points

---

## FM-005: The Alert Storm

**What happens:**
Something goes wrong during the migration window. Alerts begin firing across multiple systems — some related to the failure, some triggered by monitoring thresholds crossed during the load spike of cutover, some pre-existing conditions now visible because someone is watching. The on-call team is flooded. The signal is buried in noise. Time to identify the actual root cause is 3–5x longer than it should be.

**Why it happens:**
Monitoring systems are calibrated for steady-state operations. Migration windows are not steady state. Alert thresholds that work fine in normal operations become noise generators during the elevated load and change velocity of a cutover.

**Design against it:**
- Before the migration window, audit existing alerts and suppress or raise thresholds for known non-issues that will fire during cutover
- Create a migration-specific dashboard that shows only the signals that matter during the window — error rate, latency, rollback triggers
- Designate one person as "alert triage" during the window whose only job is to filter noise from signal for the engineering team
- Pre-write a "known issues during migration window" document and share with on-call before cutover

---

## FM-006: The Silent Data Corruption

**What happens:**
The migration completes. Validation passes. The new platform is declared live. Weeks later, a team discovers that a subset of their data migrated incorrectly — records with an edge-case format, a character encoding issue, a null value that was handled differently by the old system. The corruption is subtle enough that automated validation didn't catch it, but significant enough that manual remediation is required.

**Why it happens:**
Data validation frameworks test for what we expect. Real-world data contains years of edge cases, legacy formats, and corner cases that were never formally documented. The further data gets from its canonical schema, the more likely migration tooling is to handle it incorrectly.

**Design against it:**
- Validate a statistically significant sample of migrated data manually, not just through automated schema checks
- Pay special attention to: null values, special characters, very old records (often different format than recent records), and records that have been modified by multiple systems over time
- Run a "most unusual records" query against the source data before migration — the weirdest 0.1% of your data is likely where migration tooling will fail
- Build a post-migration data quality monitoring job that runs for 30+ days, not just at cutover

---

## FM-007: The Coordination Failure

**What happens:**
The migration requires coordination across multiple teams. All teams are aligned going into the cutover window. During the window, a team takes an action out of sequence — or waits for a signal that isn't coming — or interprets ambiguous instructions differently than intended. The error cascades before anyone realizes what happened.

**Why it happens:**
Cutover runbooks are written by one team and executed by many. The instructions that seem unambiguous to the author contain assumptions that aren't obvious to everyone. Under time pressure, teams fill ambiguity with action rather than asking for clarification.

**Design against it:**
- Have at least one team other than the authors execute a dry run of the cutover runbook and flag every step where they weren't sure what to do
- Use explicit go/no-go gates between runbook phases — no team moves to the next phase without a named coordinator's explicit "go"
- Define a single coordination channel for the window. Not email. Not multiple Slack channels. One place where the authoritative state of the migration is always current
- Over-communicate. During a migration window, "stating the obvious" is the job.

---

## Using this catalog

These failure modes aren't inevitable. They're predictable — which means they're preventable. The [Resilience Assessment](./resilience-assessment.md) operationalizes the design-against guidance from this catalog into a structured pre-migration checklist.

The most useful thing a program team can do with this catalog is to read it together, pick the two or three failure modes most likely to affect their specific migration, and run a tabletop exercise: *"If this happens during our window, what do we do?"*

The answer to that question should be in your runbook before cutover opens.
