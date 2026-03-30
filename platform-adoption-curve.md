# Platform Adoption Curve Framework

**Design the rollout sequence and internal customer strategy before the first team migrates.**

Platform migrations fail at adoption more often than they fail at technology. A platform that works but that engineering teams route around has not succeeded. This framework structures the adoption strategy from first pilot to full decommission of the old system.

---

## The Adoption Curve Model

```
Usage
  │
  │                                    ████████████████  Full adoption
  │                           █████████
  │                    ███████
  │             ███████
  │      ███████
  │ █████
  │
  └──────────────────────────────────────────────────── Time
     Pilot    Early      Expansion    Scale    Completion
```

Each phase has different goals, different risks, and different success metrics. Treating them the same is how programs stall in the middle.

---

## Phase 1: Pilot

**Goal:** Validate the platform works for a real team with real workloads. Identify friction before it becomes adoption debt.

**Who:** 1–2 teams maximum. Choose teams that are:
- Technically sophisticated (can articulate friction clearly)
- Friendly to the platform team (will tell you what's wrong, not just route around it)
- Representative of a common use case (learnings transfer to future teams)
- Not the most critical teams (some risk tolerance required)

**Success criteria for this phase:**
- [ ] Pilot teams fully operational on new platform with no dependency on old system
- [ ] Friction log maintained and reviewed weekly with pilot teams
- [ ] At least 3 friction items identified, escalated, and resolved
- [ ] Migration guide updated based on pilot learnings
- [ ] Pilot teams willing to serve as references for expansion phase teams

**Common failure modes at this phase:**
- Choosing a too-simple pilot team whose learnings don't transfer
- Skipping the friction log and losing institutional knowledge from the pilot
- Declaring pilot success before fully decommissioning old platform dependency

---

## Phase 2: Early Adoption

**Goal:** Expand to a broader set of teams while the platform team still has high bandwidth to support each migration.

**Who:** 3–8 teams. Prioritize:
- Teams with high visibility (their adoption signals to others that the platform is production-ready)
- Teams with simpler migration paths (builds momentum before complexity increases)
- Teams whose use cases will surface new friction categories not seen in pilot

**Success criteria for this phase:**
- [ ] All early adopter teams fully migrated, old system dependency gone
- [ ] Migration documentation comprehensive enough for teams to self-serve with minimal support
- [ ] Adoption metrics baseline established
- [ ] Platform team capacity model updated based on actual support load per migration

**Common failure modes at this phase:**
- Supporting early adopters so heavily that the approach doesn't scale to the expansion phase
- Not tracking time-to-migrate per team — this becomes the key metric for scaling
- Skipping the migration guide update between each cohort

---

## Phase 3: Expansion

**Goal:** Accelerate migration velocity. Move from high-touch to structured self-service.

**Who:** Next 20–40% of teams. The ones who've been watching from the sidelines.

**The shift that must happen at this phase:**
The platform team cannot maintain 1:1 support at this scale. The migration guide must be good enough for teams to migrate with light-touch support. Champions from pilot and early adoption phases become the peer support network.

**Success criteria for this phase:**
- [ ] Teams completing migrations with < X hours of platform team support (define X based on phases 1–2 data)
- [ ] Self-service migration guide completing 80%+ of migration steps without escalation
- [ ] Champion network active and handling first-line support questions
- [ ] Old platform usage declining on a measurable trajectory

**Common failure modes at this phase:**
- Expansion stalls because self-service documentation isn't ready and platform team is bottlenecked
- Teams who migrate in expansion phase don't fully decommission old system dependency (partial migration)

---

## Phase 4: Scale

**Goal:** Complete the long tail. Remove the old platform as a viable option.

**Who:** Remaining teams, including the hard ones — complex use cases, resistant teams, legacy systems nobody owns.

**The hard truths of the long tail:**
The last 20% of migrations takes longer than the first 80%. The remaining teams are remaining for a reason: technical complexity, team capacity, unclear ownership, or active resistance. Each one requires individual attention.

**Tools for the long tail:**
- **Deadlines with real consequences:** The old platform decommission date becomes the forcing function. Communicate it early and don't move it without executive approval.
- **Named owners:** Every un-migrated team has a named owner and a migration target date. "We're planning to migrate eventually" is not a plan.
- **Blockers as program issues:** Any team that can't migrate because of a platform gap gets that gap escalated as a P1 program issue, not left on a backlog.

**Success criteria for this phase:**
- [ ] All teams with active workloads migrated to new platform
- [ ] Old platform traffic at zero (or explicitly approved legacy users on documented timeline)
- [ ] Old platform decommission date confirmed with infrastructure team

---

## Phase 5: Completion

**Goal:** Formally close the migration. Capture learnings. Sunset the old system.

**Success criteria for this phase:**
- [ ] Old platform decommissioned (not just turned off — access removed, resources released)
- [ ] Post-migration review completed with all major stakeholder groups
- [ ] Adoption metrics vs. plan documented
- [ ] Migration guide archived and updated with final learnings
- [ ] Retrospective findings fed back into this playbook

---

## Adoption Metrics to Track Throughout

| Metric | What it tells you |
|--------|--------------------|
| % teams migrated (by phase) | Adoption progress |
| % teams fully decommissioned from old system | True migration completion (not "migrated but still using old") |
| Time-to-migrate per team | Support load projection for remaining teams |
| Support tickets per team per migration | Self-service documentation quality |
| Old platform usage (traffic, queries, API calls) | Whether adoption is real or nominal |
| Champion activity rate | Health of the peer support network |

---

## The Most Important Thing

Define "done" at the beginning, not the end.

"Done" is not the cutover date. It is not when the new platform is available. It is the moment when the old platform can be permanently decommissioned because every team that was using it is fully operational on the new one.

If you don't define this up front, programs linger. The old platform stays live for "just a few more teams." Months pass. The migration is technically complete and practically unfinished.

Know what done looks like before you start.
