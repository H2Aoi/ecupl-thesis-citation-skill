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
    if ENGLISH_HINT.search(text) or (text.count(" ") >= 3 and re.search(r"[A-Za-z]", text)):
        return "en"
    return "zh"


def lint_common(text: str) -> list[str]:
    issues: list[str] = []
    if text.count("*") % 2:
        issues.append("unbalanced Markdown italic markers")
    if "**" in text:
        issues.append("bold markers found; the guide requires roman or italic text, not bold")
    if CROSS_CITATIONS.search(text):
        issues.append("cross-citation shorthand is prohibited")
    if re.search(r"\s+[,.;:]", text):
        issues.append("space before English punctuation")
    return issues


def lint_english(text: str) -> list[str]:
    issues = lint_common(text)
    found = sorted(set(text) & FULLWIDTH_IN_ENGLISH)
    if found:
        issues.append(f"full-width punctuation in English citation: {''.join(found)}")
    if '"' in text:
        issues.append("straight double quote found; use English curly quotation marks “ ”")
    if not text.endswith("."):
        issues.append("English citation does not end with a period")

    substitutions = {
        "F. Supp. 2d": "use F.Supp. 2d",
        "F.Supp.2d": "use F.Supp. 2d",
        "WLR": "use W.L.R. when matching the guide's reporter example",
        "ECR": "use E.C.R. when matching the guide's reporter example",
    }
    for wrong, message in substitutions.items():
        if wrong in text:
            issues.append(message)

    required_italics = ("Aramco", "In re", "ex parte")
    for phrase in required_italics:
        if phrase in text and f"*{phrase}*" not in text:
            issues.append(f"{phrase} must be italic in the matching canonical case example")

    if re.match(r"^\*[^*]+\bv\.?\s+[^*]+\*[,)]", text):
        issues.append("entire case name appears italic; case-party names are roman in the guide")
    return issues


def lint_chinese(text: str) -> list[str]:
    issues = lint_common(text)
    if re.search(r"\[[^\]\n]{1,12}\](?=[\u3400-\u9fff])", text):
        issues.append("half-width nationality brackets found; use full-width Chinese brackets ［］")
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


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("citations", nargs="*", help="citation strings; stdin is used when omitted")
    parser.add_argument("--file", type=Path, help="read one citation per nonblank line")
    parser.add_argument("--language", choices=("auto", "zh", "en"), default="auto")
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
        issues = lint_english(text) if language == "en" else lint_chinese(text)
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
