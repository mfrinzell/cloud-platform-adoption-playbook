# Risk & Dependency Matrix

**Build the integrated program plan around the risks and dependencies — not around the feature list.**

The most common cause of migration delays isn't technical complexity. It's dependencies that weren't surfaced until they were blocking, and risks that weren't assessed until they materialized. This framework structures both into a working artifact that drives program decisions throughout the migration lifecycle.

---

## Part 1: Dependency Mapping

### How to identify dependencies (don't just ask "what depends on this?")

The question "what depends on this platform?" returns the dependencies people know about. The dependencies that cause problems are usually the ones nobody remembered to list.

Better questions:
- "If this platform returned a 500 for 10 minutes, what would break?" (surfaces hard dependencies)
- "If this platform was 3x slower than normal, what would degrade?" (surfaces soft dependencies)
- "What consumes data from this platform in batch jobs, reports, or exports?" (surfaces async dependencies)
- "What internal tools does your team use that might call this platform's API?" (surfaces shadow dependencies)
- "Is there anything that monitors or alerts on this platform's health?" (surfaces observability dependencies)

### Dependency Register

| ID | Dependency Name | Type | Direction | Owner | Hard/Soft | Migration Impact | Status |
|----|----------------|------|-----------|-------|-----------|-----------------|--------|
| D-001 | | Service / Data / Infra | Upstream / Downstream / Bidirectional | | Hard / Soft | | Active / Resolved / Accepted |

**Types:**
- **Service** — another service calls or is called by this platform
- **Data** — another system reads from or writes to the same data store
- **Infra** — shared infrastructure (network, compute, storage, auth)

**Hard vs. Soft:**
- **Hard** — failure or unavailability of this dependency causes migration to fail or requires rollback
- **Soft** — failure of this dependency causes degradation but not migration failure

**Migration Impact options:**
- `Must be available during window` — hard dependency, owner must confirm availability
- `Must be migrated simultaneously` — cannot migrate one without the other
- `Must be migrated first` — this dependency must move before our migration begins
- `Must be migrated after` — this migration must complete before dependent migration begins
- `Monitor only` — soft dependency; monitor for impact but not a blocker

---

## Part 2: Risk Register

### Risk Rating

Rate each risk on two dimensions:
- **Likelihood** (1–4): How likely is this risk to materialize?
- **Impact** (1–4): If it materializes, how severely does it affect the migration?
- **Risk Score** = Likelihood × Impact (range: 1–16)

| Score | Priority |
|-------|---------|
| 12–16 | P1 — Active mitigation required; escalation path defined |
| 6–11  | P2 — Mitigation plan defined; monitor regularly |
| 1–5   | P3 — Accepted; monitor; escalate if score changes |

### Risk Register

| ID | Risk Description | Category | Likelihood (1-4) | Impact (1-4) | Score | Priority | Mitigation | Owner | Status |
|----|-----------------|----------|-----------------|--------------|-------|----------|-----------|-------|--------|
| R-001 | | | | | | | | | Open / Mitigated / Accepted / Closed |

**Categories:**
- `Technical` — platform stability, integration failures, performance under load
- `Data` — migration failures, integrity issues, rollback complexity
- `Dependency` — third-party or internal dependency unavailability
- `Adoption` — internal customer resistance, unclear ownership, workarounds
- `Operational` — runbook gaps, on-call readiness, support team capacity
- `Timeline` — schedule slippage, capacity constraints, competing priorities
- `Organizational` — team changes, priority shifts, executive alignment changes

### Common Risks (pre-populate and customize)

| ID | Risk | Category | Typical Likelihood | Typical Impact |
|----|------|----------|--------------------|----------------|
| R-001 | Load testing does not reflect production traffic patterns | Technical | 3 | 4 |
| R-002 | Shadow dependency discovered during migration window | Dependency | 3 | 3 |
| R-003 | Data migration rehearsal does not surface integrity issue present in edge-case records | Data | 2 | 4 |
| R-004 | Rollback takes longer than planned RTO | Operational | 2 | 4 |
| R-005 | Key engineering owner unavailable during migration window | Operational | 2 | 3 |
| R-006 | Internal customer teams build workarounds rather than migrate | Adoption | 3 | 3 |
| R-007 | Old platform decommission delayed by long-tail team with unclear ownership | Timeline | 3 | 2 |
| R-008 | Alert storm during migration window obscures root cause signal | Operational | 3 | 3 |
| R-009 | Third-party vendor unavailable during migration window | Dependency | 2 | 4 |
| R-010 | Post-migration performance regression not surfaced by monitoring | Technical | 2 | 3 |

---

## Part 3: Integrated Risk-Dependency View

Some risks are caused by specific dependencies. Tracking these together creates a cleaner picture of where the program is most exposed.

| Dependency ID | Dependency | Associated Risk ID | Risk | Combined Priority |
|--------------|------------|-------------------|------|-------------------|
| | | | | |

---

## Part 4: Program Decisions Required

Surface the decisions that only leadership can make — and track them explicitly. Undecided decisions are hidden risks.

| ID | Decision Required | Options | Owner | Needed By | Status |
|----|-----------------|---------|-------|-----------|--------|
| DC-001 | | | | | Open / Decided / Escalated |

**Common decisions in migration programs:**
- Accept vs. mitigate a P1 risk
- Adjust migration timeline based on readiness assessment
- Authorize rollback during migration window
- Extend or close rollback window post-migration
- Decommission schedule for old platform
- Priority trade-offs when two teams need the same migration window slot

---

## Using this register

**Update frequency:**
- P1 risks: reviewed at every program checkpoint
- P2 risks: reviewed weekly
- P3 risks: reviewed bi-weekly or when something changes

**The register is a decision tool, not a documentation exercise.** If an item in the register isn't informing a decision or action, it doesn't belong here. Keep it lean.

**Signal to escalate:** Any risk whose score increases between reviews, any dependency whose owner can't confirm availability for the migration window, any decision that has been "in progress" for more than two review cycles.
