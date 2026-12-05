# Manual Publish Checklist

Everything below is for **you** to do by hand. Nothing here has been done. Agensi's screens and rules may differ from this list; follow what Agensi shows you and re-read its current docs.

## A. Before you log in
1. Read `reports/final_review.md` and `tests/evaluation_report.md`. Decide whether you accept the stated limits.
2. Confirm the SHA-256 of `dist/evidence-research-suite-v1.0.0.zip` matches `dist/evidence-research-suite-v1.0.0.zip.sha256` (PowerShell: `Get-FileHash dist\evidence-research-suite-v1.0.0.zip -Algorithm SHA256`).
3. Unzip a copy somewhere else and skim the four `SKILL.md` files and `README.md`. These are what buyers receive.
4. Confirm you are comfortable selling this under your seller name. The pack contains no personal name.
5. Check the name "Evidence Research Suite" for collisions (web search, Agensi search).
6. If other people contributed to the repository's methodology, confirm they are fine with commercial use (see `docs/LICENSING_ASSESSMENT.md`).
7. Re-check competitor prices (see `listing/pricing_analysis.md`).

## B. On Agensi (you, logged in)
1. Read Agensi's seller terms and Content Policy yourself.
2. Create a new listing in Creator Studio. Choose pack/multi-skill upload if offered.
3. Upload `dist/evidence-research-suite-v1.0.0.zip`.
4. Check Agensi's preview: it should show the pack name "Evidence Research Suite" and four skills. If it shows a different count or name, stop and compare with `pack/README.md`.
5. Paste fields from `listing/listing.md`: name, tagline, summary (253 characters), description, categories, tags, keywords, use cases, compatibility, permissions, limitations, FAQ. Do not add any external checkout or payment links.
6. Set price (recommended $12 one-time; see `listing/pricing_analysis.md`).
7. Payout and payment details: Agensi collects these in its own screens. Enter them yourself. Nothing in this workspace needs them.
8. Submit for review only after you have re-read the listing as a buyer would.

## C. After submission
1. Respond to any review feedback. If a change is needed, edit `pack/`, then run `python -I tooling/test_tooling.py` and `python -I tooling/build_package.py` and upload the new ZIP with a version bump in each SKILL.md and the CHANGELOG.
2. Do not claim accuracy figures or "tested on" agents that were not tested.

## D. Things this build could not do
- It could not log in, check Agensi's current preview behaviour, or confirm the category names in Creator Studio.
- It did not test the ZIP through Agensi's own import.
