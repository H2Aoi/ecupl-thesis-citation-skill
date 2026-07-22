#!/usr/bin/env python3
"""Validate coverage and fragile invariants in the summary-table references."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from lint_citation import lint_chinese, lint_english


ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"

EXPECTED_COUNTS = {
    "chinese-summary-examples.md": 54,
    "english-summary-examples.md": 55,
    "special-international-summary-examples.md": 73,
}

EXPECTED_HEADINGS = {
    "chinese-summary-examples.md": (
        "法律", "法规规章", "立法解释", "司法解释", "党的会议决议",
        "其他规范性文件", "立法说明", "香港地区立法", "澳门地区立法",
        "台湾地区立法", "法院案例", "香港地区案例", "澳门地区案例",
        "台湾地区案例", "专著", "译著", "编著", "编著析出文献",
        "期刊论文", "集刊论文", "台湾地区期刊", "学位论文", "报纸",
        "网络资源", "微信公众号",
    ),
    "english-summary-examples.md": (
        "美国宪法", "美国制定法", "美国联邦规则", "美国联邦法规",
        "英联邦制定法", "英联邦次级立法", "美国法院案例",
        "英联邦法院案例", "专著", "译著", "编著", "编著析出文献",
        "期刊论文", "特殊类型论文", "学位论文", "研究报告",
        "辞书与百科全书", "报纸", "网络资源",
    ),
    "special-international-summary-examples.md": (
        "古籍", "中文档案", "英文档案", "国际条约", "国际法院与国际仲裁",
        "国际组织文件", "GATT 与 WTO", "欧盟文献",
    ),
}

EXPECTED_SECTION_COUNTS = {
    "chinese-summary-examples.md": {
        "中文原始文献/法律": 4,
        "中文原始文献/法规规章": 2,
        "中文原始文献/立法解释": 1,
        "中文原始文献/司法解释": 1,
        "中文原始文献/党的会议决议": 1,
        "中文原始文献/其他规范性文件": 2,
        "中文原始文献/立法说明": 1,
        "中文原始文献/香港地区立法": 4,
        "中文原始文献/澳门地区立法": 3,
        "中文原始文献/台湾地区立法": 1,
        "中文原始文献/法院案例": 3,
        "中文原始文献/香港地区案例": 2,
        "中文原始文献/澳门地区案例": 1,
        "中文原始文献/台湾地区案例": 3,
        "中文次级文献/专著": 3,
        "中文次级文献/译著": 2,
        "中文次级文献/编著": 2,
        "中文次级文献/编著析出文献": 2,
        "中文次级文献/期刊论文": 4,
        "中文次级文献/集刊论文": 2,
        "中文次级文献/台湾地区期刊": 3,
        "中文次级文献/学位论文": 2,
        "中文次级文献/报纸": 2,
        "中文次级文献/网络资源": 1,
        "中文次级文献/微信公众号": 2,
    },
    "english-summary-examples.md": {
        "英文原始文献/美国宪法": 1,
        "英文原始文献/美国制定法": 2,
        "英文原始文献/美国联邦规则": 1,
        "英文原始文献/美国联邦法规": 2,
        "英文原始文献/英联邦制定法": 4,
        "英文原始文献/英联邦次级立法": 2,
        "英文原始文献/美国法院案例": 6,
        "英文原始文献/英联邦法院案例": 4,
        "英文次级文献/专著": 3,
        "英文次级文献/译著": 3,
        "英文次级文献/编著": 4,
        "英文次级文献/编著析出文献": 2,
        "英文次级文献/期刊论文": 6,
        "英文次级文献/特殊类型论文": 3,
        "英文次级文献/学位论文": 2,
        "英文次级文献/研究报告": 2,
        "英文次级文献/辞书与百科全书": 4,
        "英文次级文献/报纸": 2,
        "英文次级文献/网络资源": 2,
    },
    "special-international-summary-examples.md": {
        "古籍": 7,
        "中文档案": 4,
        "英文档案": 7,
        "国际条约/中文": 5,
        "国际条约/英文": 8,
        "国际法院与国际仲裁/国际法院判决、命令与咨询意见": 5,
        "国际法院与国际仲裁/常设国际法院判决与咨询意见": 2,
        "国际法院与国际仲裁/国际法院其他文书": 1,
        "国际法院与国际仲裁/其他国际法院判决": 3,
        "国际法院与国际仲裁/国际仲裁裁决": 3,
        "国际组织文件/中文": 5,
        "国际组织文件/英文": 5,
        "GATT 与 WTO/条约、入世议定书与工作组报告": 4,
        "GATT 与 WTO/WTO 争端解决机构报告": 2,
        "GATT 与 WTO/GATT 专家组报告": 1,
        "GATT 与 WTO/GATT/WTO 官方文件": 2,
        "欧盟文献/欧盟立法": 2,
        "欧盟文献/欧盟文件": 3,
        "欧盟文献/欧盟法院判决": 4,
    },
}

REQUIRED_FRAGMENTS = (
    "法释〔2020〕15号",
    "台湾地区“宪法法院”2023年宪判字第11号宪法法庭判决书",
    "［德］巴多·法斯本德",
    "［芬兰］马尔蒂·科斯肯涅米",
    "《债法原理——基本理论：债之发生、契约、无因管理》",
    "所译〈刑案汇览〉为中心的讨论",
    "《镜中观法：〈中国评论〉与十九世纪晚期西方视野中的中国法》",
    "U.S.C. §§ 2471-2479",
    "F.Supp. 2d",
    "(*Aramco*)",
    "*In re* Luck’s Settlement Trusts",
    "*ex parte* Morris",
    "46 *Air & Space Law* (Special Issue)",
    "*Black’s Law Dictionary*",
    "*Foreign Relations of the United States, 1901, Appendix; Affairs in China*",
    "Judgement (Trial Chamber)",
    "UNRIAA, vol. XII",
    "*China—Measures Affecting Trading Rights and Distribution Services",
    "COMP/M.2903—DaimlerChrysler/Deutsche Telekom/JV",
    "ECLI:EU:T: 2023:425",
)


def citation_lines(text: str, *, exclude_usage: bool = False) -> list[str]:
    lines: list[str] = []
    in_usage = False
    for line in text.splitlines():
        if line.startswith("## "):
            in_usage = line == "## 使用要求"
        match = re.fullmatch(r"- `(.*)`", line)
        if match and not (exclude_usage and in_usage):
            lines.append(match.group(1))
    return lines


def section_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    level_two = ""
    level_three = ""
    for line in text.splitlines():
        if line.startswith("## "):
            level_two = line[3:]
            level_three = ""
        elif line.startswith("### "):
            level_three = line[4:]
        elif re.fullmatch(r"- `(.*)`", line) and level_two != "使用要求":
            key = f"{level_two}/{level_three}" if level_three else level_two
            counts[key] = counts.get(key, 0) + 1
    return counts


def special_english_citations(text: str) -> list[str]:
    lines: list[str] = []
    level_two = ""
    level_three = ""
    for line in text.splitlines():
        if line.startswith("## "):
            level_two = line[3:]
            level_three = ""
        elif line.startswith("### "):
            level_three = line[4:]
        else:
            match = re.fullmatch(r"- `(.*)`", line)
            if not match:
                continue
            is_english = (
                level_two in {"英文档案", "国际法院与国际仲裁", "GATT 与 WTO", "欧盟文献"}
                or (level_two in {"国际条约", "国际组织文件"} and level_three == "英文")
            )
            if is_english:
                lines.append(match.group(1))
    return lines


def special_chinese_citations(text: str) -> list[str]:
    lines: list[str] = []
    level_two = ""
    level_three = ""
    for line in text.splitlines():
        if line.startswith("## "):
            level_two = line[3:]
            level_three = ""
        elif line.startswith("### "):
            level_three = line[4:]
        else:
            match = re.fullmatch(r"- `(.*)`", line)
            if not match:
                continue
            is_chinese = (
                level_two in {"古籍", "中文档案"}
                or (level_two in {"国际条约", "国际组织文件"} and level_three == "中文")
            )
            if is_chinese:
                lines.append(match.group(1))
    return lines


def main() -> int:
    errors: list[str] = []
    all_text = ""
    for filename, expected_count in EXPECTED_COUNTS.items():
        path = REFERENCES / filename
        text = path.read_text(encoding="utf-8")
        all_text += "\n" + text
        lines = citation_lines(text, exclude_usage=filename.startswith("special-"))
        if len(lines) != expected_count:
            errors.append(f"{filename}: expected {expected_count} canonical citations, found {len(lines)}")
        if section_counts(text) != EXPECTED_SECTION_COUNTS[filename]:
            errors.append(
                f"{filename}: per-section citation counts differ: "
                f"expected {EXPECTED_SECTION_COUNTS[filename]}, found {section_counts(text)}"
            )
        for heading in EXPECTED_HEADINGS[filename]:
            if f"### {heading}\n" not in text and f"## {heading}\n" not in text:
                errors.append(f"{filename}: missing heading {heading}")
        for number, citation in enumerate(lines, 1):
            if citation.count("*") % 2:
                errors.append(f"{filename}:{number}: unbalanced italic markers")

    english_path = REFERENCES / "english-summary-examples.md"
    for number, citation in enumerate(citation_lines(english_path.read_text(encoding="utf-8")), 1):
        for issue in lint_english(citation):
            errors.append(f"english-summary-examples.md:{number}: {issue}")

    special_path = REFERENCES / "special-international-summary-examples.md"
    special_english = special_english_citations(special_path.read_text(encoding="utf-8"))
    if len(special_english) != 52:
        errors.append(f"special-international-summary-examples.md: expected 52 English citations, found {len(special_english)}")
    for number, citation in enumerate(special_english, 1):
        for issue in lint_english(citation):
            errors.append(f"special-international-summary-examples.md English citation {number}: {issue}")

    chinese_path = REFERENCES / "chinese-summary-examples.md"
    foreign_in_chinese_table = [
        citation
        for citation in citation_lines(chinese_path.read_text(encoding="utf-8"))
        if citation.startswith(("Probate ", "Legislation ", "Classifica ", "HKSAR "))
    ]
    if len(foreign_in_chinese_table) != 4:
        errors.append(f"expected 4 foreign-language citations in Chinese table, found {len(foreign_in_chinese_table)}")
    for number, citation in enumerate(foreign_in_chinese_table, 1):
        for issue in lint_english(citation):
            errors.append(f"Chinese table foreign-language citation {number}: {issue}")

    chinese_language = [
        citation
        for citation in citation_lines(chinese_path.read_text(encoding="utf-8"))
        if not citation.startswith(("Probate ", "Legislation ", "Classifica ", "HKSAR "))
    ]
    chinese_language.extend(special_chinese_citations(special_path.read_text(encoding="utf-8")))
    if len(chinese_language) != 71:
        errors.append(f"expected 71 Chinese-language citations, found {len(chinese_language)}")
    for number, citation in enumerate(chinese_language, 1):
        for issue in lint_chinese(citation):
            errors.append(f"Chinese-language citation {number}: {issue}")

    for filename in ("chinese-summary-examples.md", "special-international-summary-examples.md"):
        path = REFERENCES / filename
        for number, citation in enumerate(citation_lines(path.read_text(encoding="utf-8")), 1):
            if re.search(r"\[[^\]\n]{1,12}\](?=[\u3400-\u9fff])", citation):
                errors.append(f"{filename}:{number}: half-width nationality brackets")
            if re.search(r"《[^》]*《", citation):
                errors.append(f"{filename}:{number}: nested double book-title marks")

    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in all_text:
            errors.append(f"missing fragile invariant: {fragment}")

    template = (REFERENCES / "format-templates.md").read_text(encoding="utf-8")
    for fragment in (
        "联合发布文件：`《<名称>》（<发布机关>[等]发），<文号>。` 仅在发布机关未全部列明时使用“等”。",
        "指导性案例：`<案名>，最高人民法院第<编号>号指导性案例。`",
        "台湾地区宪法裁判：`<案名>，台湾地区“宪法法院”<年份>年宪判字第<编号>号宪法法庭判决书。`",
        "译著：`［<国别>］<作者或主编及角色>",
    ):
        if fragment not in template:
            errors.append(f"format-templates.md missing exact template invariant: {fragment}")
    for target in (
        "chinese-summary-examples.md",
        "english-summary-examples.md",
        "special-international-summary-examples.md",
    ):
        if f"]({target})" not in template:
            errors.append(f"format-templates.md does not link {target}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"FAIL: {len(errors)} reference-integrity error(s)")
        return 1

    print("PASS: 182 canonical citations across all summary-table sections")
    print("PASS: 71 Chinese-language citations passed mechanical lint")
    print("PASS: 111 English or other foreign-language citations passed mechanical lint")
    print("PASS: fragile punctuation and italic invariants are present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
