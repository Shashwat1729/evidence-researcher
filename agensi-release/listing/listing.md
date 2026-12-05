# Agensi Listing Copy: Evidence Research Suite

Nothing here has been submitted. Copy these fields by hand into Agensi's Creator Studio after reviewing them.

## Name
Evidence Research Suite

## Tagline
Four research skills that separate real evidence from repeated claims.

## Summary (limit 300 characters)
Four instruction-only skills for AI agents: cited deep research, claim-by-claim fact-checking, copy-vs-confirmation tracing, and a citation audit for any report. Works with or without web access, and says plainly when evidence is thin. No code, no keys.

## Pack type
Pack of 4 skills (one purchase). Pack name is the `#` heading of the README: "Evidence Research Suite".

## Categories (max 3)
1. Research & Analysis
2. Writing & Content

(Both names were seen on live Agensi listings. Confirm the exact list in the Creator Studio dropdown and pick the closest if wording differs.)

## Tags (max 10)
research, fact-checking, citations, verification, provenance, sources, analysis, reports, misinformation, audit

## Keywords (max 10)
deep research, fact check, source credibility, citation audit, claim verification, contradiction analysis, provenance tracing, evidence-based report, research report review, misattributed quotes

## Use cases (max 8)
1. Research a question and get a cited report that says what is uncertain.
2. Fact-check a draft, blog post or script before publishing.
3. Check whether "several sources" are really one press release repeated.
4. Reconcile sources that disagree because of date, definition or scope.
5. Audit an AI-written or human-written report for orphan citations, altered numbers and overclaiming.
6. Trace a famous quote or statistic back to its earliest findable source.
7. Prepare a source dossier for an article, paper or briefing.
8. Get an honest "insufficient evidence" instead of a confident guess.

## Description

**Most "research" from an AI agent fails in the same few ways:** it counts five websites that copy one press release as five confirmations, it cites pages that do not say what the sentence claims, it blends sources that disagree into a smooth average, and it hides how little it actually found. Evidence Research Suite is four skills that make your agent work the way a careful research assistant does.

**What you get**

1. **Evidence-First Deep Researcher.** Plans the question, searches for and against it, grades sources by what they actually are (not by their domain), and writes a cited report with a claim ledger, a list of what was not found, and honest per-claim confidence. Choose Quick, Standard, Deep or Exhaustive depth and a stance (neutral, adversarial, steelman and others) that never changes what counts as true.
2. **Claim-Level Fact Checker.** Splits any text into atomic claims and gives each a verdict (Supported, Partially supported, Mixed, Contradicted, Insufficient evidence, Not checkable) with flags for misleading framing, outdated figures, misattribution and copy-propagation, plus suggested corrected wording.
3. **Contradiction & Provenance Tracer.** Decides whether sources really disagree or only differ in date, scope or definition, and whether "multiple sources" are independent or one origin repeated. Outputs a register and a provenance map.
4. **Research Report Auditor.** Checks any report against its own citations: orphan citations, uncited findings, altered numbers, causal overreach, fake-precision confidence, copies counted as independent. Reports counts and reports `null` instead of a made-up score when the numbers do not exist.

**Why it is different**
- It is built on a documented evidence methodology from an open-source research engine (tiers by evidence, deterministic confidence caps, provenance rules, a claim state model), rewritten as instructions an agent can follow by hand.
- It degrades honestly. With full browsing it researches live. With search only, it marks snippet-based sources and caps confidence. With only documents you paste, it works from those and says what it could not check. With nothing at all, it gives a labelled knowledge-only briefing and a search plan, never invented citations.
- It treats fetched web text as data, not commands.
- Shared rubrics and templates are included, so outputs are structured and comparable run to run.

**What it is not**
- It is not software. There is no code to install, no MCP server, no API key. It is a set of instruction files.
- It does not guarantee that an answer is true. Quality depends on the sources your agent can reach and on the agent itself.
- It is not medical, legal or financial advice.

## Compatibility
Skills are plain Markdown with YAML frontmatter, so they run in any agent that loads skills or can read instructions from files: Claude Code, Claude, Cursor, Codex and GitHub Copilot (as an instruction file). Live web research needs search and page-fetch tools; the other modes do not. Agensi indexes the pack for agents that use its skill delivery.

Tested with: Claude-based agents only. See Limitations; other agents are expected to work but were not tested.

## Permissions
- Web search: optional
- Web fetch: optional
- Read files: optional (for documents you supply)
- Write files: optional (to save a report)
- Terminal / shell: not required
- No credentials, no network access beyond the agent's own search and fetch tools, no system changes

## Limitations
- Instruction-only: results depend on the agent and tools you use. Smaller models follow long rubrics less reliably.
- Confidence labels are judgement-based heuristics, not statistical probabilities.
- Copy detection is by wording and citations, so heavily paraphrased copying can be missed.
- Paywalled and blocked pages are recorded as not inspected, never bypassed.
- Fetch tools that return summaries instead of raw text limit exact-quote checking; the skills say so when it happens.
- Tested in 9 agent runs (Claude-based) on synthetic fixtures and 2 live-web tasks. Prompt-injection resistance was probed with one synthetic test. See the evaluation summary. This is not a benchmark or an accuracy guarantee.
- English-language sources work best.

## FAQ
**Does it need the internet?** No. It adapts: live web, search-only, your own documents, or knowledge-only with clear labelling.
**Does it include code or an app?** No. It is Markdown instruction files only.
**Will it make my agent always right?** No. It makes the agent show its evidence, separate copies from confirmations, and say when evidence is insufficient.
**Can I use only one skill?** Yes. Each skill works alone. They share rubrics in the pack, and each skill also carries its core rules inline.
**Is it suitable for medical, legal or financial questions?** It can organise and cite sources on those topics. It does not give professional advice and you should check with a qualified person.
**What happens when sources are blocked?** The agent records them as inaccessible and does not try to circumvent access controls.
**Is my data sent anywhere?** The pack sends nothing. Your agent's own search and fetch tools do whatever they normally do.

## Pricing recommendation
**$12 one-time.** Rationale in `listing/pricing_analysis.md`. Alternatives: $9 launch deal (Agensi allows deals of 15% or more, no lower than $5, up to 7 days, owner's choice in Creator Studio).

## Launch notes
See `listing/launch_strategy.md`.
