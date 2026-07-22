---
name: ecupl-thesis-citation
description: Format, convert, complete, and audit legal thesis footnote citations according to the 华东政法大学学位论文引注格式指南. Use when Codex needs to generate or check 华东政法大学/华政学位论文引注、脚注、法学论文引证, including Chinese and English primary sources, secondary literature, historical or archival materials, international-law materials, quotation signals, punctuation, and footnote placement.
---

# 华东政法大学学位论文引注

Apply the attached guide's first-part citation table as the controlling source. Use the later general rules only for issues the table does not resolve.

## Workflow

1. Identify each source type before formatting. Do not infer a more specific subtype than the supplied metadata supports.
2. Read [references/format-templates.md](references/format-templates.md), select exactly one template, and do not combine fields from neighboring templates.
3. Read the matching canonical examples before writing the citation:
   - Chinese primary or secondary sources: [references/chinese-summary-examples.md](references/chinese-summary-examples.md)
   - English primary or secondary sources: [references/english-summary-examples.md](references/english-summary-examples.md)
   - Historical, archival, international-law, GATT/WTO, or EU sources: [references/special-international-summary-examples.md](references/special-international-summary-examples.md)
4. Choose one canonical example with the same source subtype. Use only the fields present in that template and example; preserve their field order, punctuation, spacing rules, abbreviations, capitalization rules, quotation marks, and italic boundaries.
5. Read [references/general-rules.md](references/general-rules.md) only when the task concerns source reliability, footnote mechanics, quotations, signals, ordering, language, or another issue the first-part table does not resolve. The first-part table controls any conflict.
6. Preserve the factual value of every field required by the selected template. Treat other supplied facts as background metadata: do not append a publication or issuance date, identifier, locator, or other field that the selected template does not contain. Never invent missing bibliographic facts.
7. If a required fact is absent, format the confirmed portion and list the missing fields separately. Ask a concise question only when the missing fact blocks a usable citation.
8. Compare the draft character by character with the selected canonical example before returning it. For English citations, perform the English strict check below.
9. Return citations without explanatory prose unless the user asks for an audit. For an audit, provide the corrected citation followed by a short reason for each material change.

For batches or high-risk English citations, run `python3 scripts/lint_citation.py --language en "<citation>"` after the visual comparison. Treat the script as a mechanical backstop, not as a substitute for matching the canonical example.

## Output rules

- Use footnotes, not author-date parentheticals or endnotes.
- Produce a complete citation in every footnote. Do not use cross-citation forms such as “同上”“前引”“ibid.” or “supra”.
- Use simplified Chinese for Chinese-language citations, including sources published in Hong Kong, Macau, or Taiwan.
- Follow the cited source's language and punctuation for foreign-language citations.
- Preserve italics required by the templates. In Markdown, mark italic text with `*...*`; in rich documents, apply actual italic styling.
- Use pinpoint pages, articles, paragraphs, sections, or document identifiers whenever the user's proposition depends on a specific passage. An isolated citation string does not by itself prove that a pinpoint is required; do not insert a placeholder when the proposition or cited passage is unavailable.
- End each complete footnote citation with the punctuation appropriate to its language.

## English strict check

- Confirm that every word is either roman or italic exactly as the matching canonical example requires. Case-party names are roman; only the specifically shown aliases or procedural phrases such as `*Aramco*`, `*In re*`, and `*ex parte*` are italic. WTO/GATT dispute titles are italic.
- Confirm half-width commas, periods, colons, semicolons, brackets, and parentheses. Reject Chinese full-width punctuation in an English citation.
- Confirm each abbreviation and its periods, including `F.Supp. 2d`, `W.L.R.`, `E.C.R.`, `U.S.C.`, `C.F.R.`, `UN Doc.`, `WTO Doc.`, `p.`, `pp.`, `para.`, and `paras.`
- Confirm English curly quotation marks and punctuation placement. A title-ending comma normally appears inside the closing quotation mark in the canonical examples; `(Note)` and `(Case Comment)` appear outside it.
- Confirm dates, court or chamber designations, decision labels, reporter or document numbers, and locator singular/plural. Do not normalize `Judgment`, `Judgement`, `Order`, `Advisory Opinion`, or award labels.

## Conflict handling

- Prefer an official gazette, court bulletin, official database, or official institutional source over a commercial database.
- Prefer the newest or revised version unless the earlier version is itself the object of discussion.
- If a source type is not represented in the first-part table, use the nearest structurally analogous template and state that the result is an analogy, not an express example from the table.
- Do not silently substitute GB/T 7714, Bluebook, OSCOLA, Chicago, or another style.

## Audit checklist

- Verify source type and language.
- Record the canonical example used for the comparison.
- Verify every field required by the selected template. Verify a date, access date, publisher, reporter, issue, volume, locator, URL, or document number only when that template contains the corresponding field.
- Verify Chinese book-title marks, full-width nationality brackets `［］`, Chinese or English quotation marks, italics, commas, parentheses, and final punctuation.
- Verify dash identity from the matching example: `——` in Chinese titles, `-` in ranges, and `—` in the WTO/GATT dispute titles and the EU document identifier shown by the table.
- Verify the footnote marker appears after the relevant punctuation and that numbering restarts on each page.
- Verify every footnote is self-contained and contains no cross-citation shorthand.
