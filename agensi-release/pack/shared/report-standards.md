# Report Standards and Quality Metrics

## 1. Report skeleton (adapt; drop sections that do not apply)
1. Research question (and interpretation, stance, depth mode)
2. Executive summary: the answer and its confidence, in plain language
3. Scope and methodology: tools used, searches run, what was read vs only seen, stance disclosed
4. Key findings: each an atomic claim with date/number/name specifics and citations
5. Evidence supporting the findings
6. Contradictory and competing evidence: each rival view with its best evidence **and** the evidence against it
7. Source credibility and independence: tier spread, copies traced, root sources
8. Unresolved questions and gaps
9. Confidence and limitations: per-claim confidence plus what could not be checked
10. References: full source table (title, publisher/author, date, URL, retrieved, access level)
Optional: timeline, books and primary sources discovered (mark metadata-only honestly), evidence appendix (claim ledger).

Style: write about the **subject**, not the search process. Uncertainty is stated in domain terms ("the founding charter does not survive; the date rests on later tradition"), not as "the provided evidence is limited". Methodology and limitations sections are where the process belongs.

## 2. Narrative arcs by domain (use for long reports so they read as one study)
- **biography**: origins; formative years; rise; major period and works; controversies; decline and death; legacy and historiography
- **civilisation**: origins and chronology; phases and expansion; key sites and figures; society, economy, daily life; key debates; decline and transformation; legacy
- **event**: background; causes; course of events; key actors; consequences; interpretations
- **science**: the problem; history of discovery; how it works; debates and open questions; applications and outlook
- **legal**: background and parties; procedural history and filings; key evidence and arguments; ruling and reasoning; concurring and dissenting views; implications and current status; open questions
- **general**: background; development in order; key elements in depth; competing views; what remains

Quick mode: a lean answer, not a chapter. Longer modes may open with a concrete scene, then the arc, then the bottom line.

## 3. Depth guidance
Findings are structured prose with four parts: (1) the facts with specifics; (2) the evidence: which sources establish it and how strong; (3) what scholars disagree about; (4) what remains uncertain, flagged inline. Every tier 1-2 source you retrieved should be cited by at least one finding or explicitly set aside with a reason.

## 4. Evidence-quality metrics (computable by hand from a report)
Honesty rules: a rate with **no denominator is `null`, never 0**. Nothing is invented to improve a number. The audit names the **weakest link** (the actual shortfall), not a grade.

| Metric | Definition | Analogue |
|---|---|---|
| attributable-finding rate | findings with at least one citation / all findings | share of statements with citations |
| claim support rate | claims in `supported` or `strongly-supported` / all extracted claims | share of atomic facts supported |
| citation precision | cited sources that actually support or contradict some claim / distinct cited sources | are citations load-bearing? A source cited but backing no claim is decoration |
| citation recall | claim-linked sources that findings actually cite / all claim-linked sources | catches cherry-picking |
| independence-adjusted rate | claims whose support spans 2+ independent provenance groups / claims with known provenance | no published analogue |
| inspected-source rate | sources actually read / all sources | read vs skimmed |

Report counts, not just ratios (e.g. "5 of 8"), so readers can judge sample size.

## 5. Sixteen audit checks (adapted from the Evidence Researcher scorer)
The original scorer awards one point per check (a heuristic for traceability, not prose quality). Apply each as pass / fail / not applicable, and show evidence for each:

1. Has sources
2. Has claims extracted or claim-level findings
3. Every citation resolves to a listed source
4. No invented URLs (all URLs are well-formed http/https and appear in the source list)
5. Source diversity (3+ distinct domains where the topic allows)
6. Tier spread (authoritative plus general sources)
7. Claims have a state and a rationale
8. Contradictions or counter-evidence addressed
9. Uncertainty stated
10. Gaps stated
11. Source provenance / independence addressed
12. Books and papers: discovery vs inspection distinguished (and books found for deep reports)
13. Inspected vs metadata-only sources distinguished
14. Post-writing verification recorded
15. No global fake-precision confidence number
16. Evidence appendix or claim ledger covers the extracted claims

A pass count is a convenience, not a quality grade. Always list failed checks and which are not applicable. Never present "16/16" as proof of truth.

## 6. Final validation checklist before delivery
- [ ] Every finding has at least one citation, and the citation supports that exact finding
- [ ] Every citation id/URL exists in the source table; no orphans
- [ ] No invented sources, quotes, dates, page numbers
- [ ] Copies are not counted as independent confirmation
- [ ] Contradictory evidence is presented, not buried
- [ ] Uncertainty and gaps are explicit; absence of evidence is not presented as evidence of absence
- [ ] Capability level and any tools not used are disclosed
- [ ] Stance disclosed if not neutral
- [ ] Date-sensitive claims carry their dates
