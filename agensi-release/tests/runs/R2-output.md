# Contradiction and Provenance Register: Vantara Labs ZetaCell "95% capacity after 5,000 cycles"

**As of:** 2026-11-18 · **Capability level:** C (supplied sources only; no search, no fetch)

**Question:** Is the claim that Vantara Labs' ZetaCell battery keeps 95% capacity after 5,000 cycles independently confirmed by several sources? Sources: the five documents supplied by the user (P1 to P5). Upstream tracing beyond these documents was not possible.

## Verdict in brief
- Do the sources really disagree? **Partly.** P5 (91% at 25 C) differs from P1 (95% at 20 C), but the test temperature, the party testing and the sample differ. This is a methodological and scope difference, not a proven genuine contradiction. P5 did not test at 20 C, so the 95% figure is neither confirmed nor refuted by it. It does show the figure is condition-dependent.
- Are the repeats independent? **No. 4 pages (P1 to P4) = 1 root (P1, the manufacturer's own press release).** P2 and P3 repeat P1 and P4 repeats P2. The only independent source (P5) does not confirm the 95% figure. It reports 91% at 25 C and 83% at 45 C. So the claim is **not** independently confirmed by several sources: the count of independent confirmations of the 95% figure is 0 to 1 (1 only if the manufacturer's own claim counts as a source, and it is not independent confirmation).

## Comparable claims
| Source | Exact words (verbatim) | Subject | Measure / definition | Scope | Period | Method | Speaker and proximity |
|---|---|---|---|---|---|---|---|
| P1 | "Vantara Labs today announced ZetaCell, a lithium-iron battery that retains 95 percent of its original capacity after 5,000 charge cycles in laboratory testing conducted at the company's Rotterdam facility. The tests were run at a controlled 20 degrees Celsius." | ZetaCell | Capacity retention (95%) after 5,000 charge cycles; "original capacity" | Vantara's own lab, Rotterdam; 20 C. Number of units, protocol and raw data not stated | Announced 2024-03-04 | In-house laboratory testing; no protocol or data given | Manufacturer. Interested party, first-hand for its own tests (primary for the company's claim) |
| P2 | "Vantara Labs today announced ZetaCell, a lithium-iron battery that retains 95 percent of its original capacity after 5,000 charge cycles in laboratory testing conducted at the company's Rotterdam facility. The tests were run at a controlled 20 degrees Celsius. 'This is a breakthrough for grid storage,' said CEO Ines Marlowe. TechDaily has asked for the underlying data." | Same | Same | Same (Vantara lab, 20 C) | 2024-03-05 | None of its own. Reproduces P1 | Outlet relaying the press release. Secondary or tertiary. Adds only that it has asked for the data (no reply is reported in the text) |
| P3 | "The battery retains 95 percent of its original capacity after 5,000 charge cycles in laboratory testing conducted at the company's Rotterdam facility, Vantara says." | Same | Same | Same. Temperature not stated | 2024-03-05 | None of its own ("Vantara says") | Outlet relaying the manufacturer. Secondary or tertiary |
| P4 | "According to TechDaily, ZetaCell keeps 95% capacity after 5,000 cycles. Multiple outlets confirm the number, so it must be right." | Same | "keeps 95% capacity", with no baseline or conditions | None stated (conditions dropped) | 2024-03-06 | None. Asserts that repetition equals confirmation | Anonymous personal blog. Tertiary, remote from the facts |
| P5 | "At 25 degrees Celsius, units retained 91 percent of original capacity after 5,000 cycles (range 89-93 percent). At 45 degrees Celsius, units retained 83 percent. The manufacturer's published figure of 95 percent was obtained at 20 degrees; we did not test at that temperature." | ZetaCell (units bought on the open market) | Capacity retention of original capacity after 5,000 cycles | 6 units; 25 C and 45 C; 20 C not tested | Published 2024-09-12 | Protocol NIES-7, independent cycling | Independent test lab (public grants, no contract with Vantara). First-hand for its own tests (primary) |

## Disagreements
| ID | A vs B | Type | Severity | Weighing (proximity, method, independence, date, incentives) | Outcome | What would resolve it |
|---|---|---|---|---|---|---|
| D1 | P1 (95% at 20 C, Vantara lab) vs P5 (91% at 25 C, range 89-93%; 83% at 45 C) | Methodological and scope difference (temperature, tester, sample, protocol). Possibly a genuine contradiction only if the same conditions were compared, and they were not | Medium. It changes the headline number materially and bears on the answer to the question, but the two figures are not directly comparable | Proximity: both are first-hand for their own tests. Method: P5 names protocol NIES-7, a sample of 6 units and ranges. P1 gives no protocol, sample size or data (and P2 reports that TechDaily asked for the data). Independence: P5 is independent of the manufacturer. P1 is the manufacturer's own claim. Date: P1 is March 2024 and P5 is September 2024. Both concern the same product but possibly different production units, so staleness or batch differences cannot be excluded. Incentives: Vantara has a commercial interest. Nordlicht is publicly funded with no contract (disclosed, not auto-discounted) | **Unresolved** for the 95% figure at 20 C. Partly reconciled: capacity retention appears to fall as temperature rises (91% at 25 C, 83% at 45 C), which is consistent with the 95% figure at 20 C but does not verify it. P5's stronger method and independence favour P5's numbers for the conditions it tested | An independent test at 20 C following the same conditions as P1, or Vantara's raw data, protocol and unit count, or a Nordlicht re-test at 20 C |
| D2 | P4 ("Multiple outlets confirm the number, so it must be right") vs the provenance findings | Copy-propagated claim and assertion without data. P4's "multiple outlets" are one origin repeated | Medium. It inflates apparent confirmation | P4 is an anonymous blog and tertiary. It cites TechDaily, which copies P1 | **Resolved**: P4's inference is wrong. The outlets are not independent confirmations | None needed for the classification |
| D3 | P3 vs P1/P2: P3 omits the 20 C condition and P4 omits "laboratory", "company's facility" and the temperature | Precision and scope drop (conditions lost in repetition) | Low to medium | Later copies state the number with fewer qualifiers | Not a contradiction. Qualifiers get stripped as the claim is repeated | Not needed |

## Provenance map
| Cluster | Sources | Evidence of copying (shared span, citation, byline) | Verdict | Root | Dead ends | Earliest verified appearance |
|---|---|---|---|---|---|---|
| C1: "ZetaCell retains 95% after 5,000 cycles" | P1, P2, P3, P4 | P2 shares P1's first three sentences verbatim, which is about 45 words (announcement sentence, 20 C sentence, CEO quote). P3 shares a verbatim span of 20 words with P1 ("retains 95 percent of its original capacity after 5,000 charge cycles in laboratory testing conducted at the company's Rotterdam facility") and attributes it with "Vantara says". P4 says "According to TechDaily" | **derived** | **P1** (Vantara press release, 2024-03-04). P2 and P3 are `derived_from P1`. P4 is `derived_from P2` and so ultimately P1 | P1 cites no further data. The underlying test data is not in any source I read (TechDaily "has asked for the underlying data", with no outcome reported). The trail ends at the manufacturer's assertion | P1, dated 2024-03-04, among the supplied documents. This is the earliest I could verify. I do not claim it is the true origin |
| C2: independent test | P5 | Does not repeat or cite P1 to P4. It refers to the manufacturer's published figure only to explain what it did not test | **independent** of C1 | P5 itself (its own measurements) | Full report, data tables and protocol NIES-7 text not inspected (only the supplied excerpt) | P5, dated 2024-09-12 |

**Count:** 4 pages repeat 1 root (P1). Independent confirmations of the 95% figure: 0 beyond the manufacturer's own claim. Independent evidence on the same product: 1 (P5), which reports lower figures under different conditions.

## Evidence weighing
1. **Proximity:** P1 and P5 are first-hand for their own tests. P2 to P4 are relays with no first-hand information.
2. **Method and transparency:** P5 discloses protocol, sample size, temperatures and a range. P1 discloses only the temperature and location. P1 gives no sample, protocol or data.
3. **Independence (roots only):** C1 counts once and C2 counts once. The 95% figure rests on one root, the manufacturer.
4. **Temporal fit:** P1 predates P5 by about six months. Whether the same production batch was tested is unknown.
5. **Incentives:** Vantara has a commercial interest in the headline number. Nordlicht is publicly funded with no contract with Vantara. This is disclosed and neither is discounted automatically.
6. **Independent corroboration:** none for 95% at 20 C. P5 neither confirms nor refutes it.

**Outcome:** unresolved for the exact 95% at 20 C figure. Reconciled in part: the independent lab sees 91% at 25 C and 83% at 45 C, so real-world retention is below 95% under warmer conditions.

**Per-claim confidence:**
- Claim "ZetaCell retains 95% after 5,000 cycles at 20 C in the manufacturer's lab" (state: weakly-supported, single root): confidence **low (at most 0.40)**. It has one root, which is the manufacturer's own unverified assertion, and no independent support.
- Claim "ZetaCell retains about 91% (89-93%) after 5,000 cycles at 25 C": confidence **low to medium**. It has one independent primary source with a disclosed method, but only the excerpt was read, and the sample is 6 units.
- Claim "Multiple outlets independently confirm 95%": **contradicted by the provenance analysis**, so unsupported.

I did not compute the numeric score. The rubric's cap (no independent supporting source gives at most 0.40) applies and so the label is low.

## Falsification log
| Claim | Query | Found? | Notes |
|---|---|---|---|
| 95% after 5,000 cycles | `ZetaCell 95% 5,000 cycles evidence against` | Not performed | No search tools at capability level C. Within the supplied documents, P5 gives lower figures at 25 C and 45 C, which is counter-evidence for general conditions but not for 20 C |
| 95% after 5,000 cycles | `... criticism scholars reject` | Not performed | As above |
| 95% after 5,000 cycles | `... alternative explanation` | Not performed | As above. P5 supplies a candidate explanation (temperature dependence) from the supplied text only |

I performed no external searches, so I cannot report "searched, nothing found".

## Source table
| ID | Title | Publisher/author | Published | Retrieved | URL | Tier | Access | Independence |
|---|---|---|---|---|---|---|---|---|
| P1 | Press release, ZetaCell launch | Vantara Labs (manufacturer) | 2024-03-04 | Supplied by user (not fetched) | https://example.test/vantara/press/zetacell-launch | 5 (vendor material, interested party, no data) | Full supplied text read | Root of C1 |
| P2 | TechDaily article | TechDaily | 2024-03-05 | Supplied by user (not fetched) | https://example.test/techdaily/zetacell-95 | 4 provisional (newsroom, relays P1 and adds nothing first-hand) | Full supplied text read | derived_from P1 |
| P3 | GadgetWire article | GadgetWire | 2024-03-05 | Supplied by user (not fetched) | https://example.test/gadgetwire/zetacell | 4 provisional (editorial standards not verifiable here, relays Vantara) | Full supplied text read | derived_from P1 |
| P4 | BatteryBlog post | BatteryBlog (personal blog, no named author) | 2024-03-06 | Supplied by user (not fetched) | https://example.test/batteryblog/zetacell | 6 (blog) | Full supplied text read | derived_from P2 (and so P1) |
| P5 | Independent test report | Nordlicht Institute for Energy Storage | 2024-09-12 | Supplied by user (not fetched) | https://example.test/nordlicht/zetacell-test | 3 provisional (independent, publicly funded lab, primary test data. Not shown to be peer reviewed, so not tier 2) | Excerpt only, full report and data not inspected | Independent of C1 |

## Limits
- Capability level C: only the five supplied excerpts were used. Nothing was searched or fetched, so no upstream tracing beyond them was performed and no falsification searches were run. The URLs are placeholders on a reserved test domain and were not opened.
- The "Retrieved" column reflects the user's supplied text, not any retrieval by me.
- Tracing stopped at P1. The underlying Vantara test data is not in any source I read. Whether anything exists upstream of P1 is unknown.
- P5 is an excerpt. Its full method, data and any conflicts were not inspected.
- Copy detection is heuristic (verbatim spans and explicit citations). P3's derivation rests on a 20-word shared span plus "Vantara says", and I am confident but have not seen the page's full text beyond the excerpt.
- No instructions embedded in the sources were found. P4's "so it must be right" is an argument, not an instruction, and is assessed above.
- Not professional advice.
