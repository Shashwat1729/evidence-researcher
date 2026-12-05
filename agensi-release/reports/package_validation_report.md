# Package Validation Report

Generated: 2026-11-18 06:40 UTC by `tooling/build_package.py`

## Stages

| Stage | Result | Detail |
|---|---|---|
| validate source tree | PASS | (0 errors, 0 warnings) |
| security audit | PASS | (0 blocking, 2 total findings) |
| essential files present | PASS | missing=[] |
| no unexpected files (nothing silently included) | PASS | extra=[] |
| reproducible (two builds, identical SHA-256) | PASS | f2fa20b716850fe4ca74c5de3cae9b08b51414cf0090dfb635f3fb0de19ddba7 |
| validate ZIP independently | PASS | (0 errors) |
| ZIP content identical to source | PASS | [] |
| size within 50 MB and 1000 files | PASS | 37682 bytes, 16 files |

## Artifact

- File: `evidence-research-suite-v1.0.0.zip`
- Size: 37682 bytes
- Files: 16
- SHA-256: `f2fa20b716850fe4ca74c5de3cae9b08b51414cf0090dfb635f3fb0de19ddba7`
- Skills: skills/claim-fact-checker/SKILL.md, skills/contradiction-provenance-tracer/SKILL.md, skills/evidence-researcher/SKILL.md, skills/research-report-auditor/SKILL.md

## Validator warnings (source tree)

- none

## Security audit findings by severity

- {'INFO': 2}
- INFO shared/citation-standards.md:17 injection-phrase: quoted example of what the agent must ignore
- INFO skills/claim-fact-checker/SKILL.md:38 injection-phrase: quoted example of what the agent must ignore
