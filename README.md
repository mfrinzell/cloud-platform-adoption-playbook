# Cloud Platform Adoption Playbook

**A practical framework for TPMs leading large-scale infrastructure platform migrations and adoption programs.**

---

## Philosophy

The hardest part of infrastructure platform programs isn't the technology. It's the humans — the engineering teams who depend on your platform, the executives who need confidence in the rollout, the internal customers who will quietly work around your new system if adoption isn't earned.

This playbook is built on three principles:

**Minimal process. Maximum clarity.**
Every artifact here exists to remove ambiguity, not add bureaucracy. If a framework isn't helping a team make a decision or move faster, it shouldn't exist.

**Adoption is the outcome. Launch is a milestone.**
A platform migration isn't done when the old system is turned off. It's done when the new platform is the path of least resistance for the teams who depend on it.

**Resilience is designed, not discovered.**
Failure modes in infrastructure programs are predictable. The teams that find them in a runbook recover faster than the teams that find them in production.

---

## What's in this playbook

### Frameworks
Structured approaches for the program phases where ambiguity is highest.

| Framework | Use when |
|-----------|----------|
| [Migration Readiness Assessment](./migration-readiness-assessment.md) | Before committing to a migration timeline |
| [Platform Adoption Curve](./platform-adoption-curve.md) | Designing the rollout sequence and internal customer strategy |
| [Risk & Dependency Matrix](./risk-dependency-matrix.md) | Building the integrated program plan |
| [Go/No-Go Decision Framework](./go-nogo-criteria.md) | Gate reviews, cutover decisions, and rollback triggers |

### Runbooks
Operational guides for the moments that matter most.

| Runbook | Use when |
|---------|----------|
| [Zero-Downtime Migration](./zero-downtime-migration.md) | Planning and executing live cutovers |
| [Rollback Playbook](./rollback-playbook.md) | When the go/no-go says no-go |

### Chaos Readiness
Pre-migration resilience assessment and failure mode catalog — built on chaos engineering principles.

| Document | Purpose |
|----------|---------|
| [Resilience Assessment](./resilience-assessment.md) | Evaluate platform and migration plan resilience before go-live |
| [Failure Mode Catalog](./failure-mode-catalog.md) | Common failure patterns in large-scale migrations and how to design against them |

### Templates
Lightweight artifacts for stakeholder alignment and program communication.

| Template | Purpose |
|----------|---------|
| [Executive Status](./executive-status-template.md) | Weekly/bi-weekly executive communication |

### Tools
Simple Python utilities for program tracking and readiness scoring.

| Tool | Purpose |
|------|---------|
| [readiness-score.py](./readiness-score.py) | Generate a quantified migration readiness score from assessment inputs |

---

## Who this is for

TPMs leading:
- Cloud infrastructure migrations (on-prem → cloud, cloud → cloud, service modernization)
- Internal platform adoption programs (new tools, new infrastructure layers, new developer platforms)
- AI/ML platform rollouts requiring engineering team adoption
- 0→1 programs where no prior playbook exists

---

## Background

This framework was developed from direct experience leading large-scale infrastructure programs across colocation facility deployments, enterprise-wide AWS migrations, ML platform transformations, and 0→1 platform builds. The failure modes in the chaos readiness section are real. So are the go/no-go criteria — they were written after watching programs fail at cutover because the criteria weren't defined in advance.

---

## Contributing

Issues and PRs welcome. The most useful contributions are real failure modes, adoption patterns, and go/no-go criteria drawn from programs you've actually run.

---

## License

MIT
