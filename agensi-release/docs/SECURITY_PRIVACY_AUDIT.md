# Security and Privacy Audit

Scope: the shipped pack (`pack/`, 16 files, the ZIP built from it) and the release process. Method: automated scan (`tooling/security_audit.py`, covered by 19 negative and positive tests in `tooling/test_tooling.py`) plus manual review. Results below are from the last build; the final rebuild re-runs the scan and the report in `reports/package_validation_report.md` is authoritative for the shipped hash.

## 1. Summary
| Area | Result |
|---|---|
| Secrets (Google-style keys, AQ tokens, bearer/private keys, `.env` content) | None found. The scanner's detection was proven with injected test strings. |
| Personal data (owner name, email, local paths) | None found. Build fails if any deny-term (owner name parts, email domain, local repo path) appears. |
| Executable content (scripts, binaries, installers) | None. Pack is Markdown only. Blocked file types are enforced by the validator. |
| Dangerous commands (`curl \| sh`, `rm -rf`, etc.) | None. |
| Network or credential access instructions | None. Skills tell the agent to use tools the user already has; they never ask for keys, logins or cookies. |
| Hidden or bidirectional Unicode | None. |
| Prompt-injection text | Two quoted examples of text the agent must **ignore** (INFO). No instruction to the buyer's agent to leak data or change behaviour. |
| External links in the pack | None that collect payment or credentials. No external checkout links. |
| Files that must not ship | `.env`, `live-result-task_mtu6cskj_1.json`, `node_modules`, source, tests, API keys, repo history: none present. |

## 2. Findings and dispositions
| ID | Severity | Where | Finding | Disposition |
|---|---|---|---|---|
| S-1 | INFO | `shared/citation-standards.md:17` | Contains a quoted injection phrase as an example of what to disregard | Intentional, documented as a defensive example |
| S-2 | INFO | `skills/claim-fact-checker/SKILL.md:38` | Same pattern | Intentional |
| S-3 | Process | repo root | `live-result-task_mtu6cskj_1.json` is a private real result file in the repository | Never read into the pack. Explicitly excluded by the build's "no unexpected files" stage. Recommend the owner confirm it is gitignored or removed before any public push of the repository (outside this task) |
| S-4 | Process | repo | `.env` holds live keys (gitignored) | Never opened during this work. No key string is present anywhere in the pack. Owner should rotate any key that has ever been exposed outside their machine |
| S-5 | Info | Agent behaviour | Skills cause the buyer's agent to fetch web pages. Fetched content is attacker-controllable | Every SKILL.md has a core rule treating fetched text as untrusted data and ignoring embedded instructions; runs R1-R7 show no run followed or even needed to resist an injected instruction (none was injected, see limits) |
| S-6 | Info | Permissions | See section 4 | Declared in listing |

## 3. Privacy
- No telemetry, no accounts, no transmission instructions. The pack does not instruct the agent to send user documents anywhere other than to the tools the user's agent already uses.
- Skills tell the agent to avoid including the user's personal details in search queries ("search with the topic, not the user's identity or private documents").
- The owner's identity: the pack names the product (Evidence Research Suite) and no personal name. Agensi shows the seller profile separately; that is the owner's choice at publish time.
- Test fixtures are synthetic. The two live-web runs (R1, R4) used only public questions and sent no private data. The test agents were not given the owner's name or email.

## 4. Permissions the pack needs (stated honestly in the listing)
| Capability | Needed? | Why |
|---|---|---|
| Web search | Optional | For live research and fact-checking. Without it the skills run in documented fallback modes (levels B, C, D) |
| Web fetch | Optional | To read pages beyond snippets |
| Read files | Optional | To audit a report or read user-supplied sources |
| Write files | Optional | To save the report if the user asks |
| Shell / terminal | **Not needed** | No scripts are shipped |
| Network beyond search/fetch, credentials, system changes | **No** | |

## 5. Residual risks
1. **Prompt injection through fetched pages** is mitigated by instruction but not eliminated; no instruction-only skill can guarantee resistance. Stated in the listing limitations. The injection probe T10 was **not executed**; it is static-only.
2. **Misuse of verdicts.** A buyer could treat a "Supported" verdict as proof. Every skill states that verdicts are evidence-based judgements limited by retrieved sources, and none gives medical, legal or financial advice.
3. **Heuristic provenance.** Copy detection by shared wording can miss paraphrase; the skills say so.

## 6. Build integrity
Double-build hash equality, independent re-validation of the ZIP in a fresh directory, and a byte-for-byte comparison of ZIP contents with the source tree are performed by `tooling/build_package.py`. Checksums are in `dist/manifest.json` and `dist/*.sha256`.
