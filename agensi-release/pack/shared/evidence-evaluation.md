# Evidence Evaluation Rubric

Shared by all four skills. Apply it by hand; no code is required.

## 1. Classify every source by evidence, not by domain

Assign each source a **tier 1-7**. Record a one-line reason. Re-tier after you have actually read the page; a first-pass tier from the URL or snippet is provisional.

| Tier | Meaning | Typical examples | Evidentiary value |
|---|---|---|---|
| 1 | Primary evidence, original record | Excavation report, manuscript, treaty text, original dataset, transcript, census data, inscription, digitised archival original | Potentially high. Verify edition and authenticity |
| 2 | Scholarly or primary filing | Peer-reviewed paper, university-press monograph, standards body (IETF, ISO, W3C), court docket, patent, regulatory filing (10-K, 8-K, S-1), clinical-trial record | Potentially high. Verify peer review and whether you actually read it |
| 3 | Official institutional source | Legislature, government agency, central bank, intergovernmental body, science or medical agency, national archive, museum or national library | Medium-high. Official is not the same as neutral |
| 4 | Established newsroom with editorial standards | Wire services and major papers with corrections policies | Medium. Check whether it reports first-hand or relays another source |
| 5 | Specialist or niche site with identifiable author/editor | Trade press, think-tank pages, vendor documentation | Low until corroborated |
| 6 | General website or tertiary reference | Wikipedia, encyclopedias, blogs, explainers | Discovery value only. Use as leads, never as proof |
| 7 | User-generated content | Reddit, Quora, forums, social posts, comment threads | Leads only |

### Tiering rules (these are the guardrails against lazy classification)

1. **Domain alone never decides the tier.** A `.edu` or `.ac.uk` page is tier 6 unless it is itself a scholarly item (paper, repository record, journal, press). `.edu` confers no authority.
2. **Blog and opinion paths cap the tier at 6**, whatever the host's prestige. A `/blog/` page on a famous site is still a blog.
3. **A declared paper or book is tier 2.** A book hosted on archive.org is a book (tier 2), not a tier-1 original. Hosting does not promote it.
4. **Primary-evidence markers promote.** Strong markers (excavation report, court record, transcript, affidavit, filing, 10-K/10-Q/8-K, clinical trial protocol, patent, original dataset, official report, hearing, testimony, executive order) can lift a tier-4+ page to tier 3, but you must inspect the original before calling it tier 1. Weak words ("order", "brief", "act", "standard") are ordinary English and promote nothing unless a strong marker appears in the same passage.
5. **Scholarly markers promote a general page to tier 2** only when you see them in the text (DOI, "peer-reviewed", university press, dissertation). Verify before citing as scholarship.
6. **Keyword hits with no topical overlap are noise.** A scholarly-looking record that has no connection to the question is tier 5 at best.
7. **Wikipedia and Reddit are discovery.** Follow their citations to the underlying sources and assess those instead.
8. **Mirrors and archives**: `archive.today`-style mirrors are not archival institutions. Institutional archives, museum and national-library sites are tier 3. A catalogue record for an item you cannot read is a tier 3 pointer, labelled metadata-only: it shows the item exists, not what it says. An organisation's own newsletter, press release or marketing page is tier 5 at best (interested party, not a record), even when the organisation is official.
9. **Discovered is not inspected.** A book, paper or paywalled item you only saw as metadata (title, abstract, catalogue record) is **discovered**, not **read**. Say "full text not inspected". Never describe the thesis of a work you only saw a title for.

### Proximity
Label each source `primary` (original record or first-hand account), `secondary` (analysis of primary material), `tertiary` (summary of secondaries), or `unknown`. Record who is speaking and how close they were to the facts.

## 2. Independence (the most commonly skipped step)

Two pages are **one source** if one copies, syndicates, paraphrases or cites the other, or both cite the same upstream item.

Detection signals:
- A verbatim span of about 12 or more words shared between pages.
- Near-identical vocabulary and structure (very high overlap, not mere topical overlap; two independent pages on one topic share roughly half their distinctive words).
- Shared citation lists, wire-service bylines (AP, Reuters, PTI), "according to a report by...", press-release language, syndication footers.
- A claim whose trail leads to the same single study, dataset, quote or person.

Procedure: group suspected copies, **find the root** (the earliest or most original item among the sources you actually saw), and label the others `derived_from root`. Link only sources you have really read. Never invent a root. If you cannot decide, write "independence could not be determined".

**The root counts as one independent source. Its copies count as zero.** N pages repeating one origin is one confirmation.

## 3. Temporal validity
- Record publication date and, where possible, the date of the underlying event or data.
- A newer source is not automatically more reliable. A recent blog does not outrank an older primary record.
- Prefer the version that fits the claim's date. Flag claims that were true then and are stale now (prices, office-holders, guidance, statistics, "latest" anything).
- If a source has no date, say so. Do not infer one.

## 4. Claim states (8) and the status each maps to

| State | Meaning | Reported status |
|---|---|---|
| strongly-supported | Several independent, high-quality sources establish it; no credible counter-evidence | supported |
| supported | Good independent support | supported |
| plausible | Reasonable but thin or indirect | partially-supported |
| weakly-supported | Some support, poor quality or single root (a named, traceable source) | partially-supported |
| disputed | Credible sources conflict | mixed |
| contradicted | Credible evidence against; support is weak | contradicted |
| unsupported | No adequate evidence found. Also use this for a claim whose only basis is unattributed hearsay (anonymous, no traceable origin, "I can't remember where I saw it"): report it as a lead, never as support | insufficient-evidence |
| unknown | Not assessed or no usable sources | insufficient-evidence |

"Many mentions" is not strong evidence. `supported` and `strongly-supported` require source **quality and independence**, not volume.

## 5. Claim confidence (auditable, qualitative first)

Confidence is **per claim**, never one global percentage for a report. State the label and one sentence naming what establishes or undermines the claim. If you want a number, compute it as below and show the factors.

Inputs, each 0 to 1:
- **breadth** = min(1, independent supporting sources / 4). Copies are excluded; the root is included.
- **quality** = mean over supporting sources of tier value: T1 1.00, T2 0.90, T3 0.75, T4 0.55, T5 0.40, T6 0.25, T7 0.15 (unclassified 0.50).
- **proximity** = mean of primary 1.0, secondary 0.7, tertiary 0.45, unknown 0.6.
- **diversity** = min(1, distinct outlets/domains / min(3, number of supporting sources)).
- **contradiction penalty** = min(0.85, (sum of linked contradictions: high 1.0, medium 0.6, low 0.3, plus 0.5 per contradicting source) / 3).
- **state prior**: strongly-supported 0.90, supported 0.75, plausible 0.55, disputed 0.40, weakly-supported 0.35, unsupported 0.15, contradicted 0.10, unknown 0.40. It is a weak prior and never the score.

`score = 0.30*breadth + 0.25*quality + 0.15*proximity + 0.10*diversity + 0.10*state_prior + 0.10*(1 - contradiction_penalty)`

Caps: if no independent supporting source exists, score is at most **0.40**. If any contradiction or contradicting source exists, score is at most **0.60**. If there are no sources at all, the score is **null** ("insufficient evidence"), not 0.

Labels: >= 0.80 high, >= 0.60 medium, >= 0.40 low, below 0.40 very-low.

Honesty note: these weights come from the Evidence Researcher implementation. They are an explainable heuristic and have not been calibrated against ground truth. Use them to make your reasoning inspectable and consistent, and say so if a reader asks. Judgement that overrides the score must be written down.

## 6. Sufficiency test
Evidence is sufficient only when it genuinely answers the question, with adequate quality and independence. "Many pages agree" is not sufficient. Stop searching early when it is sufficient; escalate depth when sources disagree.
