# Final Independent Review (2026-11-18)

## Verdict
**READY WITH FIXES.** The shipped ZIP is clean and the listing is honest about testing. No blocking defect found. Fix the small internal inconsistencies below (documentation only; none touch the ZIP, so no rebuild needed).

## Blocking issues
None.

## Non-blocking issues
1. `docs/CAPABILITY_MAPPING.md:56` says the evaluation covered "seven agent runs". `tests/evaluation_report.md`, `listing/listing.md:80` and `CHANGELOG.md:9` all say nine (R1-R8 plus R6b). Fix to nine.
2. `docs/CAPABILITY_MAPPING.md` row 1 promises "a tier table with eleven guard-rail rules". `pack/shared/evidence-evaluation.md` has nine numbered tiering rules (lines 19-30). The taxonomy does have eleven types (checked), so the "eleven" may have been confused with that. Fix to nine.
3. Eval self-grading: `tests/evaluation_report.md` is graded by the builder. It discloses this. Nine of the shipped skill changes were made after the runs, and only change 2 was re-tested (R6b). Disclosed, but the listing's "Tested in 9 agent runs" describes pre-fix skill text for most revisions. Consider "tested before final wording tweaks".
4. The auditor `summary` and the pack's wording say "hand-computable" metrics. The evaluation report itself calls that "optimistic for long ledgers" and no run computed the numeric confidence formula. Soften to "countable by hand".
5. `listing/listing.md:62` lists Cursor, Codex and Copilot under Compatibility. Line 64 says only Claude-based agents were tested. Acceptable as written; do not strengthen.
6. Frontmatter `name` values are display names with spaces and `&` ("Contradiction & Provenance Tracer"). Agensi's import may expect slugs. I cannot verify the platform's rule. Folder names are slugs. The checklist already says to inspect the preview; keep that step.
7. Licensing: `pack/README.md` cites Apache-2.0 and the repo `LICENSE` copyright line matches ("Copyright 2026 Evidence Researcher contributors"). The confidence formula and weights are reproduced from `backend/src/engine/confidence.js`, which is a derivation. No LICENSE or NOTICE text ships in the ZIP. The seller owns or controls the repo per the assessment doc; a one-line NOTICE would be cleaner. Not blocking.
8. The listing's "Writing & Content" category is a weak fit and is flagged as unconfirmed in the listing. Fine.
9. Workspace hygiene: `tooling/__pycache__/*.pyc` sits in the release folder. It is not in the ZIP. Delete before any archiving of the folder.

## Verified-OK list
- ZIP, extracted independently with `python -I` into memory: **16 files**. ZIP SHA-256 is `be9141379059391c5a4e47c9fa7c83c78c15b8787796bd08e7f11472947e149c`. It matches `dist/*.sha256`, `dist/manifest.json` and `reports/package_validation_report.md:13`. All 16 per-file hashes match manifest.json, and all match the `pack/` sources.
- No `shash`, `bajpai`, `gmail`, `D:\`, `C:\Users` or `D:/` in any ZIP file. The only `@` hit was none; the only name hit was the string "evidence-researcher" (the skill path in README, intended). No CR bytes (LF only). No MZ, ELF or shebang headers; no executables.
- Personal-info grep across the workspace hits only `tooling/build_package.py` and `tooling/test_tooling.py`, which hold the scan patterns and are not shipped.
- All 4 SKILL.md files have `name, description, summary, version, tags, keywords, use_cases`. Tags are 5-6 each, keywords 5 each, use_cases 4 each. Each has a "Core rules" block that covers invention, copies, data-not-instructions and not claiming unperformed actions.
- No skill assumes browsing, Python or MCP. Each opens with "Requires (recommended, not mandatory)". Each has a capability ladder A-D or an equivalent fallback. Paywalls are never bypassed. I found no instruction that could harm a buyer. Level D forbids invented URLs or authors.
- Injection resistance: stated in every skill (e.g. fact-checker rule 7) and in `shared/citation-standards.md:15-21`. R8 was one synthetic probe, and the listing says so.
- Listing numbers: summary is 253 characters (limit 300, and `PUBLISH_CHECKLIST.md` says 253). 10 tags, 10 keywords, 8 use cases, 2 categories. No external checkout or payment links; the only URLs in the listing are none.
- README skill chooser matches the 4 skill folders and names. All five shared files it names exist, and the shared and template paths each SKILL.md references exist. Section references in CAPABILITY_MAPPING (research-method s2-6, evidence-evaluation s1-5, citation-standards s2-6, report-standards s2/s4/s5, contradiction-taxonomy s1-6) all exist.
- Repo claims checked against code: caps 0.40 (no independent support) and 0.60 (any contradiction) at `backend/src/engine/confidence.js:86-88`. Weights 0.30/0.25/0.15/0.10/0.10/0.10, tier values, state priors and severity weights match the pack. `eval/score.js` has exactly 16 checks, matching the pack's list in order. The 8 claim states match. `eval/questions.json` has 18 questions. The repo README states "404 tests" (`README.md:210`). The mapping doc separates the 404 tests of code from LLM behaviour.
- 19 tests in `tooling/test_tooling.py` (`def test_` count = 19), matching the evaluation report and the security audit doc. I did not run them.
- Demo URLs via WebFetch. Quote Investigator: Helvétius 1758 credited to Fontenelle, Voltaire 1768, Emerson 1841 and Phillips 1881 all present. Popik: Remsburg 1893 p.82 ("History," said Napoleon, "is a set of lies agreed upon."), Bryant 1887 p.67, Phillips 1881 p.13 and Helvétius p.592 all present. The demo's "series" versus "set" wording is accurately described.
- Demo counts (5 searches, 4 fetches) match `tests/runs/R1-output.md`. The R4 figures (8 searches, 15 fetches) match `tests/runs/R4-output.md:69`. The Eiffel "Partially supported" claim matches R4 C6.
- Pricing arithmetic: 70% of $12 = $8.40. $9 against $12 is a 25% discount.
- The original repo is untouched: `git status --short` shows only `?? agensi-release/`; `git diff --stat` is empty.
- No claim of accuracy percentages, no "verified by", no benchmark; the evaluation report says plainly that no baseline was run.

## Things I could not verify
- Competitor prices and Agensi platform rules in `listing/pricing_analysis.md` (fetched by the builder on 2026-11-18). I did not re-fetch agensi.io, so these are unconfirmed. The doc says to re-check.
- Demo source 3 (wordhistories.net, the 20 November 1816 date) and source 4 (napoleon.org). I fetched only sources 1 and 2. The demo's claim that the seller re-fetched source 3 is the builder's word.
- The run outputs R1-R8 were produced by subagents; I could not confirm the agents saw only the skill files, nor that `expected_behaviors.md` was hidden from them.
- Agensi's import behaviour: frontmatter field handling, `name` with spaces, pack README heading as pack name, category dropdown names, description length limits.
- The 404-test claim: taken from the repo README; I did not run `npm test`.
- Behaviour on non-Claude models, small models, or a real buyer.
