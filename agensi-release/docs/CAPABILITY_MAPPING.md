# Capability Mapping: Original Repository to Skill Pack

Source of truth: the Evidence Researcher repository as inspected on 2026-11-18 (HEAD `5dc93d8`, Node.js, about 7,600 lines of backend source, 404 offline tests, Apache-2.0). The repository was **read only**; nothing in it was modified. No source file, test, key or data was copied into the pack: the pack is newly written instructional text that re-expresses the methodology so an agent can apply it by hand.

## 1. What the repository actually is
A Node.js (>=20) service that orchestrates a Gemini-powered research pipeline: `PLAN > SEARCH > COLLECT > CLAIMS > GAPS > CONTRADICTIONS > PROVENANCE > DECIDE > SYNTHESISE > VERIFY > REPORT`, with a REST/SSE API, MCP server, static browser mode, exports, signed delivery receipts and an eval bank. Its evidence methodology lives in small, readable modules (`backend/src/engine/*.js`, `backend/src/quality.js`, `eval/*`, `docs/methodology.md`). That methodology is what is packaged. The infrastructure that runs it is not.

## 2. Mapping table

| Original capability (repo location) | What it does | Pack skill | Pack files | Buyer-facing functionality | Packaged as |
|---|---|---|---|---|---|
| Source classification, tiers 1-7 by evidence not domain (`engine/classify.js`) | Heuristic tiers: `.edu` only with scholarly path, blog path cap, declared paper/book = tier 2, strong vs weak primary markers, topicality demotion | Researcher, Fact Checker, Auditor | `shared/evidence-evaluation.md` s1 | A tier table with nine guard-rail rules the agent applies by hand | Instructions (regex heuristics rewritten as rules) |
| Claim extraction and 8 claim states (`engine/claims.js`, `schemas.js`) | Atomic claims linked to real source ids; states from strongly-supported to unknown | Researcher, Fact Checker | `evidence-evaluation.md` s4; skills Step 4 | Claim ledger and verdict vocabulary | Instructions |
| HiSS-style claim decomposition and aggregation (`claims.js` `decomposeClaim`, `aggregateSubClaims`) | Split compound claims into leaves; any contradicted leaf caps parent at disputed, any unsupported caps at plausible | Researcher, Fact Checker | `research-method.md` s5; Fact Checker Steps 1, 5 | Atomic claim inventory with aggregation rules | Instructions |
| Deterministic claim confidence (`engine/confidence.js`) | Weighted score from breadth, quality, proximity, diversity, contradiction penalty, state prior; caps for single-root (0.40) and contradicted (0.60); null when no sources | Researcher, Fact Checker, Tracer | `evidence-evaluation.md` s5 | Auditable, rule-based per-claim confidence with stated heuristic status | Instructions (formula verbatim) |
| Evidence objects with strength and directness (`engine/evidence.js`) | Excerpt records: supporting/contradicting, strength by tier x proximity | Researcher | `citation-standards.md` s3-4; `templates/evidence-dossier.md` | Provenance fields and evidence table | Instructions + template (strength weights simplified to qualitative labels) |
| Query planner and diverse query categories (`engine/planner.js`, `queries.js`) | Domain/complexity/steps/lines of inquiry; 8 query categories; template and diversity top-up queries | Researcher | `research-method.md` s3-4; `templates/research-plan.md` | Research plan and query log | Instructions + template |
| Falsification search / contradiction review (`engine/contradictions.js`, `queries.js` `contradictionQueriesFor`) | "What would make this wrong?"; three counter-evidence templates; fallback never declares sufficiency | Researcher, Tracer | `contradiction-taxonomy.md` s3 | Symmetric for/against search protocol | Instructions |
| Provenance: copies vs confirmations (`engine/provenance.js`, `dedup.js`) | Shared 12-word span or high overlap proposes groups; model verdict independent/derived/unclear; only link roots actually seen | Tracer, Researcher, Auditor | `evidence-evaluation.md` s2; `contradiction-taxonomy.md` s6 | "N pages = 1 source" analysis | Instructions (heuristic made manual) |
| Disagreement vs contradiction handling (`docs/methodology.md`, orchestrator escalation) | Escalate depth on disagreement; severity high/medium/low | Tracer | `contradiction-taxonomy.md` s1-5 | Eleven-type taxonomy, weighing order, outcomes | **Expanded**: the repository has severity and escalation but no explicit type taxonomy; the taxonomy is new work |
| Stance modes and guardrail (`config.js` `STANCES`, `STANCE_GUARDRAIL`) | neutral/lean/adversarial/steelman/comparative; truth conditions never change | Researcher | `research-method.md` s6 | Disclosed stance, symmetric search | Instructions |
| Depth modes and budgets (`config.js`) | Quick/Standard/Deep/Exhaustive with search budgets | Researcher | `research-method.md` s2 | User-selectable depth | Instructions (numbers adapted to what an agent can do) |
| Narrative arcs by domain (`planner.js` `ARC_TEMPLATES`) | biography, civilisation, event, science, legal, general | Researcher | `report-standards.md` s2 | Report structure by domain | Instructions |
| Synthesis contract (`engine/synthesis.js`) | Chapter-style report; every finding cites; claim-level confidence; at least 2 uncertainty items and 1 gap; no process talk; no invented DOIs, quotes, pages | Researcher | `report-standards.md`, `citation-standards.md`; `templates/research-report.md` | Polished cited report | Instructions + template |
| Post-synthesis verification (`engine/verify.js`) | Entailment check of each finding vs cited excerpts: yes/partial/no | Researcher, Fact Checker, Auditor | `citation-standards.md` s6; skills Step 9/7/3 | Self-check before delivery; core of audit | Instructions |
| Untrusted-content hygiene (`trust.js`) | Source text wrapped as data, instruction-override banner | all four | each SKILL.md Core rules; `citation-standards.md` s2 | Prompt-injection resistance rule | Instructions |
| Evidence-quality metrics (`quality.js`) | attributable-finding rate, claim support rate, citation precision, citation recall, independence-adjusted rate, inspected-source rate; null not 0; weakest link | Auditor | `report-standards.md` s4; `templates/audit-report.md` | Rule-based audit metrics for **any** report | Instructions (metrics are computed from the report's own claims and citations, so they apply to reports from other tools) |
| 16-check audit scorer (`eval/score.js`) | Traceability checks over a result object | Auditor | `report-standards.md` s5 | 16 checks adapted from JSON fields to prose reports | Instructions (**adapted**; the original works on structured result JSON) |
| Eval question bank (`eval/questions.json`, 18 items) | Easy/hard/adversarial/provenance/contradiction/books/taxonomy/cutoff questions | all (tests only) | `tests/test_cases.md` (not shipped) | Used to design tests T1, T2; not redistributed in the pack | Test design only |
| Books and papers are discoveries until inspected (`academic.js`, methodology) | Metadata never counts as "read" | Researcher, Auditor | `evidence-evaluation.md` rule 9; `citation-standards.md` | "Full text not inspected" labelling | Instructions |
| Capability fallback (graceful degradation) | Offline template plan; honest degraded outputs | all | `research-method.md` s1 (levels A-D) | Honest behaviour without browsing | **New**: the repository degrades on API failure; levels A-D for agent environments are new design |

## 3. Not packaged, and why

| Repository capability | Reason not packaged |
|---|---|
| Gemini grounding search, provider registry (Tavily, Exa, OpenAlex, Crossref, arXiv, PubMed, Open Library, Google Books, Internet Archive) | Requires code, API keys and network access the buyer's agent may not have. Packaged only as the *principles* (query categories, source types). The buyer's own search tool plays this role. |
| RRF fusion, MMR diversification (`fusion.js`) | Operates on ranked lists inside code; an agent without that code cannot apply it. The per-domain diversity cap is kept as a manual rule. |
| SSRF-safe, robots-honouring fetcher (`providers/fetcher.js`) | Infrastructure. Replaced by the rule "do not circumvent access controls; record as inaccessible". |
| Key rotation, quota circuit breaker, budgets, model discovery | Gemini-specific operations. |
| Express/SSE API, OpenAPI, MCP server, Ed25519 delivery receipts, result cache, idempotency | Cannot be sold on Agensi (MCP servers and installed components are not sold); also not useful to a buyer's agent. |
| Browser frontend, exports (HTML, JSON, NotebookLM dossier, media brief), Wikimedia figure licensing | UI/infrastructure; figures carry third-party licences. A dossier template covers the dossier export in text form. |
| Persistence, metrics endpoints, CI/Pages deployment, Vercel adapter | Operations. |

## 4. What is new in the pack (not in the repository)
1. The four-skill decomposition (researcher, fact checker, tracer, auditor) and their activation boundaries.
2. Capability levels A-D and the knowledge-only fallback.
3. The disagreement taxonomy and weighing order in `contradiction-taxonomy.md`.
4. The `misleading-framing`, `outdated`, `misattributed`, `copy-propagated` verdict flags in the fact checker.
5. Adapting the audit metrics and 16 checks to prose reports from other tools.
6. Provenance record fields in `citation-standards.md` (several mirror repository fields; the checklist form is new).

These are marked here so the buyer-facing copy never claims they are battle-tested features of the original software.

## 5. Honest status of the methodology
The rules and weights come from the repository, where they are covered by 404 offline unit and pipeline tests of the *code*. Those tests do not validate that an LLM agent reading the pack's instructions behaves the same way. That is what `tests/evaluation_report.md` addresses, with nine agent runs and clearly stated limits.
