---
name: ecupl-thesis-citation
description: Format, convert, complete, and audit legal thesis footnote citations according to the 华东政法大学学位论文引注格式指南. Use when Codex needs to generate or check 华东政法大学/华政学位论文引注、脚注、法学论文引证, including Chinese and English primary sources, secondary literature, historical or archival materials, international-law materials, quotation signals, punctuation, and footnote placement.
---

# 华东政法大学学位论文引注

Use the complete guide: the first-part table supplies quick examples; Parts II–VIII supply general rules, source-specific formats, conditions, and exceptions. A table example is not an exhaustive list of allowed fields. The guide does not give the table automatic precedence over its later detailed rules. Read [references/guide-coverage.md](references/guide-coverage.md) for all 113 numbered sections and the indexed source PDF. The public repository does not bundle the guide; place your own copy at `references/source-guide.pdf` for original-page checks. If it is absent, use the reproduced detailed rules and identify checks requiring the original as pending; do not infer that an unconfirmed variant is absent from the guide.

## Workflow

1. Identify the source and carrier before formatting. Do not infer a more specific subtype than the metadata supports. Apply carrier-selection conditions (official reporter, available print edition, specific web/report format) before formatting its fields; do not use a generic fallback to bypass a known source-specific format. A volume number alone does not justify changing a collected-book volume into a journal issue.
2. Read [references/general-rules.md](references/general-rules.md) for shared rules, then [references/format-templates.md](references/format-templates.md) for the base template. Read the matching detailed reference below before finalizing fields, conditions, or exceptions. Do not mix unrelated source types.
3. Read the matching canonical examples before writing the citation:
   - Chinese primary or secondary sources: [references/chinese-summary-examples.md](references/chinese-summary-examples.md)
   - English primary or secondary sources: [references/english-summary-examples.md](references/english-summary-examples.md)
   - Historical, archival, international-law, GATT/WTO, or EU sources: [references/special-international-summary-examples.md](references/special-international-summary-examples.md)
4. Match the source subtype and compare the base template, detailed rules, and a canonical example. Preserve the applicable field order, punctuation, spacing, abbreviations, capitalization, quotation marks, and italic boundaries. Add a field expressly required or allowed by a detailed rule when its condition is met, even if one quick-table example omits it.
5. Check [references/guide-conflicts.md](references/guide-conflicts.md) when the guide has differing examples or rules. Apply explicit source-specific exceptions in their stated context; retain complete citations by default. For a subtype or feature not reproduced in a summary, render the relevant pages of [references/source-guide.pdf](references/source-guide.pdf) using the coverage index. OCR is a locator, not proof of punctuation or italics.
6. Check [references/verified-example-corrections.md](references/verified-example-corrections.md) when reusing a guide example. It records source-confirmed factual discrepancies, not alternative formatting rules. Preserve confirmed facts required by the applicable table and detailed rules. Omit unrelated background facts. Do not ban a date, version, identifier, publisher, locator, or role merely because one example omits it; verify its governing rule. Never invent bibliographic facts or copy factual typos from an example.
7. If a required fact is absent, format the confirmed portion and list the missing fields separately. Ask a concise question only when the missing fact blocks a usable citation.
8. Compare the draft character by character with the selected canonical example before returning it. For English citations, perform the English strict check below.
9. Return citations without explanatory prose unless the user asks for an audit. For an audit, provide the corrected citation followed by a short reason for each material change.

## Detailed-reference routing

Read the matching reference, including its opening general provisions:

- Chinese statutes, regulations, explanations, party documents, courts, Hong Kong/Macau/Taiwan and non-English laws: [detailed-chinese-primary.md](references/detailed-chinese-primary.md).
- Chinese authors, translations, books, contributions, journals, theses, newspapers, websites and WeChat: [detailed-chinese-secondary.md](references/detailed-chinese-secondary.md).
- US/Commonwealth laws, reporters, cases, procedural history, opinions and narrowly permitted case short forms: [detailed-english-primary.md](references/detailed-english-primary.md).
- English authors, titles, books, contributions, journals, special issues, theses, research papers, dictionaries, newspapers, URLs, DOIs and other secondary sources: [detailed-english-secondary.md](references/detailed-english-secondary.md).
- Ancient works, gazetteers, chronicles, published/database/held archives, British and US archives, FRUS and other archival forms: [detailed-special.md](references/detailed-special.md).
- Treaties, ICJ/PCIJ/ITLOS/ICC/ICTY/ICTR, arbitration, UN/other organizations, GATT/WTO and EU: [detailed-international.md](references/detailed-international.md).

Parts I–VIII, all 182 quick-table examples, all 113 numbered rule sections, and the original tables and further examples are accessible through [guide-coverage.md](references/guide-coverage.md). The local audited installation may retain the complete original so an unfamiliar variant is checked rather than incorrectly declared absent. Public installations require the user to supply the original for that check.

For batches or high-risk English citations, run `python3 scripts/lint_citation.py --language en "<citation>"` after the visual comparison. Treat the script as a mechanical backstop, not as a substitute for matching the canonical example.

## Output rules

- Use footnotes, not author-date parentheticals or endnotes.
- Default to a complete citation in every footnote, following Part II. Do not use “同上”“前引”“ibid.” or “supra”. Part V §10 expressly describes narrow US-case short forms; preserve that exception and its conditions in the detailed reference. Do not silently use it. Statute, treaty, and collection names may be abbreviated where the guide expressly allows them.
- Use simplified Chinese for Chinese-language citations, including sources published in Hong Kong, Macau, or Taiwan.
- Follow the cited source's language and punctuation for foreign-language citations.
- Preserve italics required by the templates. In Markdown, mark italic text with `*...*`; in rich documents, apply actual italic styling.
- Use pinpoint pages, articles, paragraphs, sections, or document identifiers whenever the user's proposition depends on a specific passage. An isolated citation string does not by itself prove that a pinpoint is required; do not insert a placeholder when the proposition or cited passage is unavailable.
- If the last item is an abbreviation already ending in a period, do not append a second English period (use `an.`, not `an..`). End complete footnotes according to the governing sentence language and the last source. When replacing an English sentence-ending period with a Chinese full stop, preserve periods belonging to abbreviations such as `pmbl.`, `p.`, or `trans.`; an abbreviation period is not an optional sentence mark.

## English strict check

- Confirm that every word is either roman or italic exactly as the matching canonical example requires. Case-party names are roman; aliases and procedural phrases such as `*Aramco*`, `*In re*`, `*ex parte*`, `*ex rel.*`, and case-history signals are italic where the applicable detailed rule requires. WTO/GATT dispute titles are italic.
- For a standalone English citation, confirm half-width punctuation. For a complete mixed-language footnote or an English citation embedded in a Chinese sentence, follow Part II §4: retain each source’s internal punctuation and select the overall final mark by context. Use `--language mixed` for its mechanical shared checks; do not reject a valid mixed sentence merely because it contains Chinese punctuation.
- Confirm each abbreviation and its periods, including the base-table form `F.Supp. 2d`, `W.L.R.`, `E.C.R.`, `U.S.C.`, `C.F.R.`, `UN Doc.`, `WTO Doc.`, `p.`, `pp.`, `para.`, and `paras.`
- Confirm English curly quotation marks and punctuation placement. A title-ending comma normally appears inside the closing quotation mark in the canonical examples; `(Note)` and `(Case Comment)` appear outside it.
- Confirm dates, court or chamber designations, decision labels, reporter or document numbers, and locator singular/plural. Do not normalize `Judgment`, `Judgement`, `Order`, `Advisory Opinion`, or award labels.

## Conflict handling

- Prefer an official gazette, court bulletin, official database, or official institutional source over a commercial database.
- Prefer the newest or revised version unless the earlier version is itself the object of discussion.
- First check the detailed references and indexed original pages, even when a source type is absent from the table. Only when the complete guide does not cover the case, use its preface-authorized analogous format or referenced citation manual, preserving consistency and reader convenience. Identify the result as an analogy rather than an express guide format. For Japanese and other languages, follow the preface's language-specific adaptation provisions.
- Do not silently substitute GB/T 7714, Bluebook, OSCOLA, Chicago, or another style.

## Audit checklist

- Verify source type and language.
- Record the canonical example used for the comparison.
- Verify fields required or conditionally allowed by both the template and the matching detailed rule. Confirm author counts/roles, version and volume, dates, access dates, publisher, reporter, issue, locator, URL/DOI, and document numbers as applicable.
- Verify Chinese book-title marks, full-width nationality brackets `［］`, Chinese or English quotation marks, italics, commas, parentheses, and final punctuation.
- Verify dash identity from the matching example: `——` in Chinese titles, `-` in ranges, and `—` in the WTO/GATT dispute titles and the EU document identifier shown by the table.
- Verify the footnote marker appears after the relevant punctuation and that numbering restarts on each page.
- Verify each footnote is independently identifiable by default; if invoking an express source-specific abbreviation or short-form exception, record the rule and check its conditions. For a comprehensive audit, run `python3 scripts/validate_guide_coverage.py` and `python3 scripts/validate_summary_refs.py`; these verify resource integrity and mechanical features, not semantic accuracy by themselves.
