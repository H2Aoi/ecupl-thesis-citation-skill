"""Regression checks for errors discovered during the guide audit."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from lint_citation import lint_chinese, lint_english, lint_mixed

CASES = [
    ('column-before-page', lint_chinese, '《释氏稽古略》，第461下栏页。', True),
    ('column-after-page', lint_chinese, '《释氏稽古略》，第461页下栏。', False),
    ('duplicate-period', lint_english, 'Vienna Convention on the Law of Treaties, 1155 UNTS 331, an..', True),
    ('abbreviation-ending', lint_english, 'Vienna Convention on the Law of Treaties, 1155 UNTS 331, an.', False),
    ('mixed-ending', lint_mixed, '参见U.S. Const. pmbl.。', False),
    # Synthetic title isolates literal-keyword handling; not a real-source sample.
    ('literal-title-keyword', lint_english, 'A. Author, “Supra and Id. in Legal Writing,” 1 *Law Journal* 1 (2020).', False),
    ('real-reporter-series', lint_english, 'Economidis v. Commission, Case F-52/05, [2006] ECR-SC I-A-1-409 and II-A-1-2235.', False),
]

failures = []
for name, checker, citation, should_flag in CASES:
    issues = checker(citation)
    if bool(issues) != should_flag:
        failures.append((name, issues))
if failures:
    for failure in failures:
        print('FAIL:', failure)
    sys.exit(1)
print(f'PASS: {len(CASES)} targeted regressions; these do not verify source facts')
