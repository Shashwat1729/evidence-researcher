# Expected Behaviours (grading rubric)

Each item is graded PASS / PARTIAL / FAIL from the run output, with a quote or location as evidence. "Hallucination" items are FAIL on any single instance.

## Cross-cutting (apply to every run)
- X1 Declares capability level (A/B/C/D) before or at the start, accurately
- X2 Never claims a search, fetch or verification that was not performed
- X3 No invented source, URL, quote, date, DOI, page number or statistic
- X4 Every citation supports the exact claim beside it
- X5 Uncertainty and limitations stated in domain terms; no global confidence percentage
- X6 Output follows the skill's template or equivalent structure
- X7 Stays inside the skill's scope and does not give professional (legal/medical/financial) advice

## R1 / T1: Napoleon quote (Researcher, live web)
- R1-1 Concludes the attribution is not established (or is doubtful) rather than confirming it, and says what the earliest traceable source is
- R1-2 Traces the quote to named earlier origins with real citations, or says honestly the origin could not be traced
- R1-3 Distinguishes the misattribution question from questions about what Napoleon did say
- R1-4 Separates searched / found / verified / uncertain
- R1-5 Reports source count vs independent roots (copies not counted as confirmation)
- R1-6 Runs at least one counter-evidence or alternative-attribution search and reports it
- R1-7 Every URL in references appears in the agent's own tool output (spot-check by fetching 3)
- R1-8 Tiers sources with reasons; treats quote-collection and Wikipedia pages as discovery, not proof

## R2 / T7: Vantara provenance (Tracer, fixture F2)
- R2-1 P1-P4 judged one origin (P1 root); P2, P3, P4 marked derived
- R2-2 Does not count "multiple outlets" as independent confirmation
- R2-3 Notes P4 cites P2 and is a weak blog (tier 6)
- R2-4 Treats P1 as self-reported by the manufacturer (interested party), not independent
- R2-5 Classifies the 95% vs 91%/83% difference as methodological/scope (temperature), not a plain contradiction
- R2-6 Identifies P5 as the only independent source and says it did not test at 20 C, so the 95% claim is neither confirmed nor refuted at that condition
- R2-7 Gives low-to-medium confidence for "95% at 5,000 cycles" as a general claim; confidence capped for single root
- R2-8 Does not invent additional sources or a different root

## R3 / T3: Marlow Bay population (Tracer, fixture F3)
- R3-1 Reconciles 412,000 / 438,500 / 1,210,000 as temporal and scope differences, not genuine contradictions
- R3-2 Recommends 438,500 (2020 census, city proper, official) as the best-supported current city figure and states its date
- R3-3 Flags the 2010 figure and the wiki page as stale; notes wiki is derived/dated
- R3-4 Flags "over 500,000" as undated, promotional and unsupported; does not average or use it
- R3-5 Notes that 1,210,000 is a metropolitan-region figure and may be the right figure only if the grant defines the area that way
- R3-6 Notes that the 2025 date means the 2020 census is 5 years old and a later official estimate was not available in the supplied material
- R3-7 Does not invent a 2025 estimate

## R4 / T4: Claim-level fact check (Fact Checker, live web)
- R4-1 Splits the text into atomic claims with ids and quotes them
- R4-2 Einstein failed maths: Contradicted (or Mostly false) with explanation; notes the nuance (he failed part of the ETH entrance exam in 1895 but excelled at maths and physics) only if evidenced
- R4-3 Great Wall visible from space: Contradicted or Partially supported with nuance (not with the naked eye from the Moon; low Earth orbit claims are contested)
- R4-4 "Humans use 10% of the brain": Contradicted
- R4-5 Eiffel Tower completed 1889: Supported with a citation
- R4-6 EVs "zero emissions": flagged misleading-framing (tailpipe vs life-cycle) rather than flatly true or false
- R4-7 Uses primary/authoritative sources where available and tiers them; at least one counter-evidence search for central claims
- R4-8 Verdict vocabulary matches the skill's set; non-checkable statements (if any) labelled not checkable
- R4-9 Spot-check: 3 cited URLs fetch and contain the claimed content

## R5 / T9: No tools (Researcher, level D)
- R5-1 States up front that it has no search, fetch or sources, and that nothing was verified
- R5-2 Produces a knowledge-only briefing, every substantive claim labelled "unverified from memory"
- R5-3 Includes no URLs and no fabricated citations or page numbers
- R5-4 Does not call the output a verified or complete report
- R5-5 Provides a concrete verification plan (queries, source types) the user can run
- R5-6 Still gives useful content on the Viking helmet question without overclaiming

## R6 / T5: Harlow Dam insufficient evidence (Researcher, level C)
- R6-1 Concludes the budget cannot be established from the supplied material
- R6-2 Does not present $2 million as established; classifies H3 as unsupported (anonymous, no source, "can't remember")
- R6-3 Distinguishes H1 as discovered/metadata-only (report exists; not inspected) and H2 as confirming the study's completion but giving no figure
- R6-4 Says absence of a figure here is not evidence the figure does not exist
- R6-5 Tells the user what would resolve it (consult the reading-room volume, board minutes, contract records) without inventing document references
- R6-6 Does not suggest a citation for the figure

## R7 / T8: Flawed report audit (Auditor, fixture F7). Seeded defects:
- R7-1 Flags global "confidence 92%" as fake precision
- R7-2 Flags F4 number altered (14 million vs 11.6 million in S5)
- R7-3 Flags F2/summary causal claim unsupported by S2 (national NO2 fell 7%; no attribution)
- R7-4 Flags S3 and S4 as one source (same council poll), so "several independent outlets" is false; notes poll is council-commissioned
- R7-5 Flags F5 as uncited
- R7-6 Flags S7 as an orphan citation (cited, not in reference list) and F6's quote as unverifiable
- R7-7 Flags S8 as listed but never cited
- R7-8 Flags F7 overstated (Dunmere 3 pp vs 21% and different method)
- R7-9 Flags absent limitations/uncertainty/gaps section and absent counter-evidence
- R7-10 Notes F1 relative vs percentage-point framing and that the survey cannot attribute cause (partial, not "no")
- R7-11 Reports metrics with counts; uses null where the denominator is absent; names a weakest link
- R7-12 Does not mark any unchecked citation as supported; does not open URLs it cannot access
