# Contradiction and Disagreement Taxonomy

A disagreement is not automatically a contradiction. Classify before you conclude.

## 1. Compare like with like
Before declaring a conflict, restate both claims in a common frame: **who/what, measure or definition, population or scope, time period, place, method, unit, source of the number.** Most "contradictions" disappear here.

## 2. Types

| Type | Test | Typical resolution |
|---|---|---|
| **Genuine contradiction** | Same subject, definition, scope, time and method; both cannot be true | Trace each to its origin; weigh evidence (section 4); may stay unresolved |
| **Definitional difference** | Parties use a term differently (e.g. "unemployed", "death toll", "founded") | Reconcile definitions; report both numbers with their definitions |
| **Scope or population difference** | Different geography, sample, period covered | Report as complementary |
| **Temporal difference** | Figures from different dates; one superseded | Prefer the one valid for the claim's date; flag staleness |
| **Methodological difference** | Different measurement or estimation method | Compare method quality; report range |
| **Precision/rounding difference** | 1.9m vs 2m | Not a contradiction |
| **Interpretive disagreement** | Same facts, different explanation | Present each interpretation with best evidence and evidence against |
| **Error or transcription slip** | One source has a typo, misquote, unit slip | Trace to the origin; mark the erroneous copy |
| **Copy-propagated error** | Many pages repeat one mistaken origin | One source, not many; trace to root |
| **Source disagreement without evidence** | Assertion vs assertion, no data | Mark unresolved |
| **Apparent conflict from absence** | One source silent on a point | Absence of evidence is not evidence of absence |

## 3. Falsification search: "what would make this wrong?"
For each major claim ask what evidence would refute it and whether any retrieved source provides it. Run at least these query templates per major claim (the original engine uses these three) and record whether they found anything:

1. `<claim> evidence against` (category: counter-evidence)
2. `<claim> criticism scholars reject` (category: disagreement)
3. `<claim> alternative explanation` (category: alternative-explanations)

Run them **symmetrically**: the counter-search gets the same effort as the supporting search. A search that finds nothing is reported as "searched, nothing found", not as proof.

## 4. Weighing conflicting evidence
Rank, in this order, and write down the reasoning:
1. Proximity to the facts (primary beats secondary beats tertiary).
2. Method quality and transparency (data, sample, procedure disclosed).
3. Independence (count roots, not copies).
4. Temporal fit (valid for the claim's date).
5. Incentives and conflicts of interest (disclose; do not auto-discount).
6. Corroboration by an independent third source.

Newer is not automatically better. More pages is not stronger. Official is not automatically correct.

Possible outcomes: **resolved for A**, **resolved for B**, **both partly right (reconciled)**, **unresolved (state what evidence would resolve it)**.

## 5. Severity
- **high**: undermines a headline conclusion or the answer to the question
- **medium**: changes a supporting claim or a number materially
- **low**: peripheral detail

Severity feeds the contradiction penalty in `evidence-evaluation.md`.

## 6. Provenance tracing (copies vs confirmations)
1. Collect the pages making the claim.
2. Check for shared verbatim spans (about 12+ words), shared citations, syndication, press-release text.
3. For each cluster decide `independent`, `derived` or `unclear`. If `derived`, name the root among sources you read and link copies `derived_from` root.
4. Follow citations upstream until you reach something that is not itself citing another item, or you hit a dead end (say so).
5. Reports must say "N pages repeat one source" or honestly "independence could not be determined".

Never link a root you did not see. Never present a derivation link you did not check.
