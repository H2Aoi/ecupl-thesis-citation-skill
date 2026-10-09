#!/usr/bin/env python3
"""Catch mechanical citation-style errors that are easy to miss visually."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


FULLWIDTH_IN_ENGLISH = set("，。；：（）【】［］〔〕")
CROSS_CITATIONS = re.compile(r"(?:同上|前引|\bibid\.?\b|\bsupra\b)", re.IGNORECASE)
ENGLISH_HINT = re.compile(
    r"\b(?:v\.?|U\.S\.|U\.S\.C\.|C\.F\.R\.|Doc\.|Rep\.|Report|Act|Case|art\.|para\.|pp?\.)\b"
)


def infer_language(text: str) -> str:
    has_english = ENGLISH_HINT.search(text) or (text.count(" ") >= 3 and re.search(r"[A-Za-z]", text))
    has_chinese = re.search(r"[\u3400-\u9fff]", text)
    # A bilingual name inside an English caption (e.g. Lai Chee Ying (黎智英))
    # does not itself make the citation Chinese. Chinese syntax/punctuation does.
    if has_english and has_chinese and (set(text) & set("，。；：")):
        return "mixed"
    return "en" if has_english else "zh"


def lint_common(text: str, *, allow_case_short_form: bool = False) -> list[str]:
    issues: list[str] = []
    if text.count("*") % 2:
        issues.append("unbalanced Markdown italic markers")
    if "**" in text:
        issues.append("bold markers found; the guide requires roman or italic text, not bold")
    # Titles may literally discuss "ibid.", "supra", 同上 or 前引.
    # Test shorthand in the citation skeleton, not quoted/book-title fields.
    outside_titles = re.sub(r"《[^》]*》|〈[^〉]*〉|“[^”]*”", "", text)
    if CROSS_CITATIONS.search(outside_titles):
        issues.append("general cross-citation shorthand is unsupported")
    if re.match(r"^\*?Id\.\*?(?:\s+at\b)?", text, re.IGNORECASE) and not allow_case_short_form:
        issues.append("Id. requires the narrow Part V section 10 conditions; default to a full citation")
    if allow_case_short_form and re.match(r"^Id\.", text, re.IGNORECASE):
        issues.append("Id. and Id. at must be italic under Part V section 10")
    if re.search(r"\s+[,.;:]", text):
        issues.append("space before English punctuation")
    return issues


def lint_english(text: str, *, allow_case_short_form: bool = False) -> list[str]:
    issues = lint_common(text, allow_case_short_form=allow_case_short_form)
    found = sorted(set(text) & FULLWIDTH_IN_ENGLISH)
    if found:
        issues.append(f"full-width punctuation in English citation: {''.join(found)}")
    if '"' in text:
        issues.append("straight double quote found; use English curly quotation marks “ ”")
    if not text.replace("*", "").endswith("."):
        issues.append("English citation does not end with a period")

    # Check reporter tokens in the citation skeleton, not inside titles/URLs.
    skeleton = re.sub(r"“[^”]*”|<[^>]*>|\*[^*]*\*", "", text)
    substitutions = {
        r"\bF\.Supp\.2d\b": "use F.Supp. 2d",
        r"\bWLR\b": "use W.L.R. when matching the guide's reporter example",
        r"\bECR\b(?!-SC)": "use E.C.R. when matching the guide's reporter example",
    }
    for pattern, message in substitutions.items():
        if re.search(pattern, skeleton):
            issues.append(message)
    if re.search(r"(?<!\.)\.\.(?!\.)", skeleton):
        issues.append("duplicated period; an abbreviation's period can also end the citation")

    # Only test these words when they function as case aliases/procedural phrases.
    # A roman article title mentioning Aramco or ex parte is not a case caption.
    caption = text.split(",", 1)[0]
    if ("(Aramco)" in caption or re.match(r"^Aramco,", text)) and "*Aramco*" not in text:
        issues.append("Aramco case alias must be italic")
    for phrase in ("In re", "Ex parte"):
        if re.match(r"^(?:See )?" + re.escape(phrase) + r"\b", text):
            issues.append(f"{phrase} procedural phrase must be italic")
    if re.search(r",\s+ex parte\b", text) and "*ex parte*" not in text:
        issues.append("ex parte procedural phrase must be italic")
    if " v. " in caption and "ex rel." in caption and "*ex rel.*" not in caption:
        issues.append("ex rel. procedural phrase must be italic")

    if re.match(r"^\*[^*]+\bv\.?\s+[^*]+\*[,)]", text):
        issues.append("entire case name appears italic; case-party names are roman in the guide")
    return issues


def lint_chinese(text: str) -> list[str]:
    issues = lint_common(text)
    if re.search(r"\[[^\]\n]{1,12}\](?=[\u3400-\u9fff])", text):
        issues.append("half-width nationality brackets found; use full-width Chinese brackets ［］")
    if re.search(r"第\d+(?:上栏|中栏|下栏)页", text):
        issues.append("ancient-work column locator must follow 页, e.g. 第461页下栏")
    if "–" in text:
        issues.append("en dash found; summary examples use '-' for ranges")
    if re.search(r"(?<!—)—(?!—)", text):
        issues.append("single em dash found in Chinese text; summary titles use '——'")
    if text.count("《") != text.count("》"):
        issues.append("unbalanced Chinese double book-title marks")
    if re.search(r"《[^》]*《", text):
        issues.append("nested double book-title marks found; use single book-title marks 〈〉 inside 《》")
    if text.count("〈") != text.count("〉"):
        issues.append("unbalanced Chinese single book-title marks")
    return issues


def lint_mixed(text: str) -> list[str]:
    """Shared checks for guide Part II §4 mixed-language footnotes.

    Do not apply the standalone-English full-width/period prohibition to the
    whole sentence. Each source's internal syntax still needs source-aware review.
    """
    issues = lint_common(text)
    for left, right, name in (("《", "》", "book-title marks"), ("〈", "〉", "inner book-title marks")):
        if text.count(left) != text.count(right):
            issues.append(f"unbalanced Chinese {name}")
    if not text.replace("*", "").endswith((".", "。")):
        issues.append("mixed-language footnote has no final sentence-ending mark")
    return issues


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("citations", nargs="*", help="citation strings; stdin is used when omitted")
    parser.add_argument("--file", type=Path, help="read one citation per nonblank line")
    parser.add_argument("--language", choices=("auto", "zh", "en", "mixed"), default="auto")
    parser.add_argument("--allow-case-short-form", action="store_true",
                        help="caller has verified the guide Part V section 10 exception; does not validate its context")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.file:
        texts = args.file.read_text(encoding="utf-8").splitlines()
    elif args.citations:
        texts = args.citations
    else:
        texts = sys.stdin.read().splitlines()

    texts = [text.strip() for text in texts if text.strip()]
    failures = 0
    for line_number, text in enumerate(texts, 1):
        language = infer_language(text) if args.language == "auto" else args.language
        if language == "en":
            issues = lint_english(text, allow_case_short_form=args.allow_case_short_form)
        elif language == "mixed":
            issues = lint_mixed(text)
        else:
            issues = lint_chinese(text)
        if issues:
            failures += 1
            print(f"line {line_number} [{language}]:")
            for issue in issues:
                print(f"  - {issue}")

    if failures:
        print(f"FAIL: {failures} citation(s) need review")
        return 1
    print(f"PASS: {len(texts)} citation(s) passed mechanical checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
