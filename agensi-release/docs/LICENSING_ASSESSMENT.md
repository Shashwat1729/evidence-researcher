# Licensing Assessment

Not legal advice. This is an engineering reading of the repository's licence files and what the pack contains. The seller should confirm the position with counsel if the stakes justify it.

## 1. Facts found in the repository
| Item | Finding |
|---|---|
| Repository licence | `LICENSE`: Apache License 2.0, "Copyright 2026 Evidence Researcher contributors" |
| `package.json` | `"license": "Apache-2.0"` |
| Authorship | The repository's own history shows one maintainer identity. The `package.json` author field names the account holder. The pack deliberately does not include that name (see the privacy audit). |
| Third-party code in the repo | Dependencies are installed through npm (`node_modules`, `package-lock.json`). None of that is in the pack. |
| Third-party content in the repo | The Wikimedia figure feature fetches images that carry their own licences. None of that content is in the pack. |

## 2. What the pack contains
The pack is 16 newly written Markdown files: instructions, rubrics and templates. It contains:
- **No source code** from the repository, no tests, no data files, no keys, no result files.
- **No copied prose.** The methodology is re-expressed in new wording for a different reader (an agent applying it by hand). Rule tables and the confidence formula describe the same ideas as the repository's engine modules and `docs/methodology.md`.
- **No third-party text** other than short quoted examples of what the agent must ignore (prompt-injection phrases) and descriptive mentions of public names.
- Synthetic fixtures live outside the shipped pack and use fictional entities and the reserved `.test` domain.

## 3. Can the owner sell it?
**Yes, with a high degree of confidence.**
1. The owner is the repository's author and holds the copyright in the pack text they (through this work) produced. Apache-2.0 is a permissive licence granted *to others*; it does not restrict the copyright holder's own sales.
2. Even if the pack were treated as a derivative work of Apache-2.0 material, Apache-2.0 expressly permits commercial distribution of derivatives, provided the licence conditions are met.
3. If any contributors other than the owner hold copyright in the repository ("Evidence Researcher contributors"), a methodology description is not a copy of their code. Because the pack ships no code, the residual risk is low. Action for the owner: if other people contributed to the methodology documents, confirm they agree to commercial use of the ideas.

## 4. Apache-2.0 conditions and how they are handled
| Condition | Applies? | Handling |
|---|---|---|
| Include a copy of the licence when redistributing the Work or derivative **works** | Only if code or substantial copied text were shipped. None is. | Not required. The README states provenance honestly instead (methodology derived from an Apache-2.0 project; no source included). |
| Retain copyright, patent, trademark and attribution notices in redistributed source | No source is redistributed | n/a |
| State changes | No modified source shipped | n/a |
| NOTICE file | The repository has none | n/a |
| Patent grant | Granted by contributors to users; unaffected | n/a |
| Trademarks | Apache-2.0 gives no trademark licence. The name "Evidence Researcher" is used in the provenance note only | The product is branded **Evidence Research Suite**. The owner should check that the name is not already a registered mark before relying on it. |

## 5. Third-party and platform terms
- **Agensi terms:** the owner must accept Agensi's seller terms and Content Policy at publish time, and warrants they have the right to sell the content. That is a manual step and is listed in the publish checklist. The listing must not contain external checkout links (it does not).
- **Names of other products:** the listing mentions tools like Claude Code, Cursor, Codex and Copilot only to state compatibility. It does not use their logos or imply endorsement.
- **Competitor listings:** pricing research cites public Agensi listing prices only as market data. The pack and listing do not copy their text.
- **Quoted material:** the pack quotes no copyrighted work beyond a few words. The demo uses facts and short quotations with citations to real sources, within fair-use norms; see `listing/demo_walkthrough.md`.

## 6. Residual risks
| Risk | Level | Mitigation |
|---|---|---|
| Other contributors object to commercial use of the methodology | Low | Owner confirms who contributed |
| Name collision on "Evidence Research Suite" | Low to medium | Owner searches for existing marks and Agensi listings before publishing |
| Buyer expectation that the pack "is" the software | Medium | Listing says plainly that no code runs and it is a prompt-and-rubric pack |
| Claims about accuracy | Medium | Listing contains no accuracy percentages; limits stated |

## 7. Recommended licence for buyers
The pack should be sold under Agensi's standard licence terms for purchased skills. The owner may add a short end-user terms line (personal and commercial use by the purchaser; no resale or redistribution of the pack itself). That choice is the owner's and is left for the publish step; no licence file is included inside the pack to avoid conflicting with Agensi's terms.
