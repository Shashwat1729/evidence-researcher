# Research Method: Capabilities, Depth, Queries, Stance

## 1. Detect capabilities before you start
Check what you can really do in this environment, then tell the user in two or three lines before researching:

| Level | You have | What you do | What you must say |
|---|---|---|---|
| A. Live | Web search **and** page fetch | Full workflow | Nothing special; list tools used |
| B. Search-only | Search with snippets but no page fetch | Work from snippets and mark every source `from-snippet-only` | Claims rest on snippets, not full reading; confidence capped at medium |
| C. Supplied-sources | No browsing; user pastes or attaches documents | Treat user material as the corpus; label each `user-supplied` | Findings cover only what was supplied; say what could not be checked |
| D. No tools, no sources | Model knowledge only | Give a **knowledge-only briefing**: no URLs, no citations to documents you did not see, every claim labelled `unverified from memory`; propose a search plan the user can run | State clearly that nothing was searched or verified; do not produce a "verified" report |

Level D naming rule: name only kinds of sources to check (for example "the excavation report and museum record for the find"). Do not name specific authors, titles, years or catalogue numbers from memory unless the user supplied them, because a remembered reference can be wrong and looks like a citation.

Dates: if the user's material states a task or as-of date, use it and say so. Otherwise use today's date from the environment. If the two differ, flag the difference once and note that older figures are staler if the later date is real.

Quick depth with a template: keep the template's headings but make each section one to three lines, and drop sections with nothing to report instead of padding them.

Rules: never say you searched, fetched or verified something you did not. Never fabricate URLs to make a level-D answer look cited. If the user asks for something the level cannot deliver (e.g. "verify with primary sources" at level D), say so and offer what you can do.

## 2. Depth modes
Choose with the user, or default to Standard. If the user or the environment sets a lower cap than the budget, the cap wins and the shortfall is stated in the limits. Budgets are guides; stop early when evidence is sufficient and escalate when sources disagree.

| Mode | Searches | Intent |
|---|---|---|
| Quick | about 2-3 | Fast check of a simple fact |
| Standard | about 10, plus scholarly/books lookup | Cross-checked answer |
| Deep | about 20-25 incl. books, scholarly, primary, provenance | Thorough study |
| Exhaustive | about 40-50 | Documentary-grade; rarely warranted |

Where your tools cannot reach those numbers, do fewer and say so in the report's limitations.

## 3. Pipeline
`PLAN > SEARCH > COLLECT > CLAIMS > GAPS > CONTRADICTIONS > PROVENANCE > DECIDE > SYNTHESISE > VERIFY > REPORT`

1. **Plan**: classify domain (history, science, law, finance/business, medicine, policy, technology, biography, general); judge complexity; write 4-8 steps and 3-6 lines of inquiry; check the question is answerable (if too vague, ask one clarifying question or state your interpretation).
2. **Search**: generate diverse queries across the categories below. Never run one generic query.
3. **Collect**: deduplicate URLs (strip tracking parameters, merge near-identical pages), tier each source, cap per-domain share (about 3 per domain per round) so one site cannot dominate.
4. **Fetch/read** the best candidates per tier; record inaccessible ones honestly.
5. **Extract claims**: atomic, verifiable, linked only to real source ids.
6. **Gaps and review**: for each major claim ask what would make it wrong; list gaps as searched / found / verified / uncertain; decide sufficiency.
7. **Contradiction and provenance pass** (see `contradiction-taxonomy.md`).
8. **Decide**: assign claim state and confidence per claim.
9. **Synthesise** the report, **verify** each finding against its excerpts, then deliver.

## 4. Query categories (cover as many as the question warrants)
`general`, `scholarly`, `primary-evidence`, `books`, `alternative-explanations`, `counter-evidence`, `disagreement`, `institutional`.

Template starters (replace `<Q>` with the question's key terms, 120 characters at most):
- `<Q>` (baseline)
- `<Q> scholarly research`
- `<Q> primary sources evidence`
- `<Q> university press book`
- `<Q> alternative explanations`
- `<Q> evidence against`
- `<Q> scholars disagree criticism`

Diversity top-ups when results cluster on too few domains: `<Q> book historian university press`, `<Q> primary source archive document`, `<Q> journal research study paper`.

Prefer the user's own key terms in order; drop filler ("tell me about", "what is") for keyword-style catalogues. Deduplicate queries case-insensitively. When a question is about a specific field, add field-specific primary venues (court dockets, filings, trial registries, statistical agencies, standards bodies, official gazettes).

## 5. Atomic claim decomposition
Compound claims hide several verifiable facts. Split on strong coordinators (`;`, "and ... " before a new clause, "while", "whereas", "which"), keep fragments that stand alone as a checkable statement, and cap around 4 leaves. Verify the leaves, then aggregate:
- any contradicted leaf caps the parent at **disputed**
- any unsupported leaf caps the parent at **plausible**
- an unknown leaf with the rest supported leaves the parent at **supported**
- all leaves in one state: the parent takes it

## 6. Stance
Stances: **neutral** (default), **lean**, **adversarial**, **steelman**, **comparative**. A stance changes the research objective, never the truth conditions. Always disclose it in the methodology. Never manufacture, exaggerate or suppress evidence to fit a requested conclusion. Always hunt for counter-evidence. A neutral run gives symmetric for/against searches with equal effort and includes a steelmanned counter-position. Swapping the stance must not flip the verdicts.

## 7. Source diversity and stopping
- Aim for 3+ distinct domains and a tier spread (some tier 1-3 plus background), where the topic allows.
- If grounding or search clusters on too few domains, run diversity top-ups.
- Stop when the sufficiency test passes; do not pad with extra pages.
