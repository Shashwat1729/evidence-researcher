# Changelog

## 1.0.0 (2026-11-18)
Initial release of the Evidence Research Suite pack.

- Four skills: Evidence-First Deep Researcher, Claim-Level Fact Checker, Contradiction & Provenance Tracer, Research Report Auditor.
- Five shared rubrics (evidence evaluation, contradiction taxonomy, citation standards, research method, report standards) and five output templates.
- Capability levels A to D so each skill degrades honestly without browsing.
- Revisions made after the first nine test runs (see `tests/evaluation_report.md`): level D must not name authors or titles from memory; unattributed hearsay is `unsupported`; as-of date handling; Quick-depth template guidance; tiers for catalogue records and an organisation's own publications; true-but-misleading claim handling; user caps override depth budgets; audit template gained a capability declaration and self-check.
- Build is deterministic: double-build SHA-256 equality, independent ZIP validation.
