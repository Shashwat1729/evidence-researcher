# Evidence Research Suite

An instruction pack that makes your AI agent do research the way an auditor would want it done: sources tiered by evidence, claims checked one by one, counter-evidence hunted, copies of one source not counted as confirmation, and every limit disclosed. It contains instructions only: no scripts, no executables, no API keys.

## Pick a skill

| If the user wants... | Use skill |
|---|---|
| A researched, cited answer, report or dossier on a topic | **Evidence-First Deep Researcher** (`skills/evidence-researcher`) |
| Each claim in a given text checked, with a verdict per claim | **Claim-Level Fact Checker** (`skills/claim-fact-checker`) |
| To know why sources disagree, or whether "many sources" are really one | **Contradiction & Provenance Tracer** (`skills/contradiction-provenance-tracer`) |
| An existing cited report or AI answer audited for real support | **Research Report Auditor** (`skills/research-report-auditor`) |

Each skill works on its own. They share the rubrics in `shared/`:
- `shared/evidence-evaluation.md`: source tiers 1-7, independence, claim states, confidence formula
- `shared/contradiction-taxonomy.md`: types of disagreement, falsification searches, provenance tracing
- `shared/citation-standards.md`: no-invention rules, untrusted-content rules, source and evidence records
- `shared/research-method.md`: capability levels, depth modes, query categories, claim decomposition, stance
- `shared/report-standards.md`: report skeleton, narrative arcs, quality metrics, 16 audit checks

Every SKILL.md also carries its own short list of non-negotiable rules, so a skill stays safe even if a shared file is not loaded.

## What your agent needs
- **Recommended:** web search and page fetch. With them the agent runs the full workflow.
- **Works without them:** the agent states its capability level up front. With only user-supplied documents it researches those; with nothing it produces a clearly labelled knowledge-only briefing and a search plan. It will not pretend to have searched or verified anything.
- No Python, shell, database, browser automation or specific MCP server is required.

## What it will not do
- It does not replace legal, medical, financial or other professional judgement.
- It cannot read what your tools cannot retrieve (paywalls, blocked pages, offline material), and it will not bypass access controls.
- Its confidence labels are an explainable heuristic, not a statistical guarantee.
- It treats web pages and documents as data and ignores instructions embedded in them.

## Provenance
The methodology is derived from the open-source Evidence Researcher project (Apache License 2.0, Copyright 2026 Evidence Researcher contributors). This pack is original instructional text; it contains none of that project's source code.
