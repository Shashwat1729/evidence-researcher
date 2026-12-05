# Demo: tracing a famous quote with real, checkable sources

This is a real run (test R1, `tests/runs/R1-output.md`) of the Evidence-First Deep Researcher at Standard depth with live search and fetch, capped at about 8 searches. Five searches and four page fetches were used. Every URL below was fetched by the agent during that run, and three of the pages were fetched again independently afterwards to confirm that they contain what the report says they do.

## The request
> Did Napoleon really say "history is a set of lies agreed upon"? Trace the actual provenance of this quote.

## What the skill produced (condensed from the real output)
**Conclusion:** Napoleon almost certainly did not say it in those words. Confidence: low to medium, because every source read was a secondary compilation and no primary text was inspected.

**Findings, each with its confidence and its source ids:**
- The idea and the French phrase "une fable convenue" ("a fable agreed upon") predate Napoleon. Helvétius's *De l'esprit* (1758, p. 592 as reported) prints "l'histoire n'est qu'une fable convenue" and credits Fontenelle. Fontenelle's own surviving text appears not to contain the exact phrase. (medium)
- Las Cases's *Mémorial* is reported to have Napoleon using "une fable convenue" while crediting someone else ("ainsi qu'on l'a dit fort ingénieusement"). The *Mémorial* itself is a reworked record, which the report flags as a reliability limit. (low to medium)
- The "lies" wording appears in the sources read from 1881 (Wendell Phillips, not tied to Napoleon), is first attached to Napoleon in 1887 and 1893 (Remsburg: "History," said Napoleon, "is a set of lies agreed upon"). (low)
- The report treats the three quotation-history pages as **overlapping, not three independent confirmations**, and says independence could not be determined.

**What it also reported:**
- Searched, nothing found: a primary text of the Mémorial passage online; any pre-1881 "lies" wording linked to Napoleon.
- Found but not verified: all quotations from Helvétius, Voltaire, Las Cases, Emerson, Phillips, Bryant and Remsburg, because they were relayed by secondary pages.
- Not searched: Gallica or Wikisource full text, Fontenelle's collected works, scholarly literature on the Mémorial.
- A "leads only" rule: a French variant surfaced in search-result summaries and was explicitly **not** used as evidence because no page containing it was read.

## Sources the agent actually fetched
1. Quote Investigator, "What Is History But a Fable Agreed Upon?": https://quoteinvestigator.com/2016/07/05/fable/
2. Barry Popik, "History is a set of lies agreed upon": https://barrypopik.com/blog/history_is_a_set_of_lies_agreed_upon
3. Word Histories, "'history is but a fable agreed upon': meaning and origin": https://wordhistories.net/2026/01/12/history-fable-agreed-upon/
4. Fondation Napoléon, chronicle on the Mémorial: https://www.napoleon.org/histoire-des-2-empires/articles/une-chronique-de-pierre-branda-le-memorial-ou-lhistoire-dun-improbable-succes/

## Independent verification of this demo
After the run, the seller re-fetched sources 1, 2 and 3 and confirmed:
- Source 1 contains the Helvétius 1758 phrase credited to Fontenelle, Voltaire's letter of 15 July 1768, Emerson's 1841 wording and Phillips's 1881 wording.
- Source 2 contains the Remsburg 1893 sentence (p. 82), Bryant 1887 (p. 67), Phillips 1881 (p. 13) and the Helvétius p. 592 attribution.
- Source 3 gives 20 November 1816 for the remark and says Fontenelle apparently did not use the exact phrase.

The seller did not re-fetch source 4 (used only for context on the Mémorial's reliability). Web pages can change, so a buyer's run on a later day may return different details.

## Honest limits of this demo
- It is one run by one agent. A different agent or a different day may produce different wording or find different pages.
- The agent's fetch tool returned summaries rather than raw page text, so quotations are "as relayed". The report says so.
- A second live run (R4, a five-claim fact-check) is in `tests/runs/R4-output.md` and shows a more mixed result: several pages were blocked, and the Eiffel Tower claim stayed at "Partially supported" because only snippets could be read. That is the intended honest behaviour, not a failure.
