# Evidence Research Suite: release workspace

This folder is the upload-ready release of the Evidence Research Suite pack, built from the Evidence Researcher repository without modifying it. **Nothing has been published, submitted or paid for.** The next steps are manual and are listed in `PUBLISH_CHECKLIST.md`.

## Upload this file
`dist/evidence-research-suite-v1.0.0.zip`: check its size and SHA-256 in `dist/manifest.json` and `dist/evidence-research-suite-v1.0.0.zip.sha256`.

## Layout
| Path | Purpose | Ships to buyers? |
|---|---|---|
| `pack/` | The product: README, 5 shared rubrics, 4 skills with templates (16 files) | **Yes, only this** |
| `dist/` | Built ZIP, manifest, checksum | The ZIP is the upload |
| `listing/` | Listing copy, demo, pricing analysis, launch notes, screenshot plan | No (copy by hand) |
| `docs/` | Capability mapping, security and privacy audit, licensing assessment | No |
| `tests/` | Test cases, grading rubric, fixtures, raw agent outputs, evaluation report | No |
| `reports/` | Package validation report, final independent review | No |
| `tooling/` | Python (standard library only) validator, security scanner, deterministic builder, tests | No |
| `CHANGELOG.md`, `PUBLISH_CHECKLIST.md` | Release notes and manual steps | No |

## Rebuild and re-verify
Requires Python 3.9 or later. No packages are installed and no network is used.
```
python -I tooling/test_tooling.py
python -I tooling/build_package.py
```
The build validates the source tree, scans for secrets and personal data, refuses to build if any unexpected file is present, writes the ZIP twice and requires identical SHA-256, re-validates the ZIP independently, compares its contents byte-for-byte with the source, then writes the manifest, checksum and `reports/package_validation_report.md`. Any failure stops the build.

## How buyers use the pack
Install via Agensi or unzip into the agent's skills folder. Then ask in plain language, for example:
- "Research whether X is true, standard depth, cite everything." (Evidence-First Deep Researcher)
- "Fact-check this paragraph." (Claim-Level Fact Checker)
- "Do these five articles independently confirm the claim, or are they copies?" (Contradiction & Provenance Tracer)
- "Audit this report's citations before I send it." (Research Report Auditor)

Details are in `pack/README.md`.

## Known limits
See `tests/evaluation_report.md` (what was and was not tested) and the Limitations section of `listing/listing.md`.
