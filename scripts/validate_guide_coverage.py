#!/usr/bin/env python3
"""Verify full-guide resource integrity, routing, source hash, section ranges and links.

This checks availability and coverage structure, not correctness of every interpretation.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / 'references'
EXPECTED = {2: 7, 3: 19, 4: 15, 5: 13, 6: 23, 7: 14, 8: 22}
RANGES = {2: (13, 19), 3: (20, 35), 4: (36, 47), 5: (48, 68),
          6: (69, 86), 7: (87, 95), 8: (96, 118)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-source', action='store_true',
                        help='Require the user-supplied original PDF and matching hash')
    args = parser.parse_args()
    errors = []
    data = json.loads((REFS / 'guide-coverage.json').read_text())
    source = REFS / data['source_file']
    if not source.exists():
        if args.require_source:
            errors.append('Complete original source PDF is missing')
    elif hashlib.sha256(source.read_bytes()).hexdigest() != data['source_sha256']:
        errors.append('Source PDF SHA-256 no longer matches audited original')
    rows = data['numbered_sections']
    expected_ids = {f'rule-{part}-{n}' for part, count in EXPECTED.items() for n in range(1, count + 1)}
    if len(rows) != 113 or {r['id'] for r in rows} != expected_ids:
        errors.append('Missing, duplicated, or unexpected numbered guide sections')
    for part, count in EXPECTED.items():
        entries = [r for r in rows if r['part'] == part]
        if len(entries) != count:
            errors.append(f'Part {part}: expected {count} sections, found {len(entries)}')
        covered = set()
        for r in entries:
            covered.update(range(r['printed_start'], r['printed_end'] + 1))
        # All substantive pages must have at least one routing entry, including section introductions.
        start, end = RANGES[part]
        if not set(range(start, end + 1)) <= covered:
            errors.append(f'Part {part}: unindexed pages {sorted(set(range(start, end + 1)) - covered)}')
    skill = (ROOT / 'SKILL.md').read_text()
    index = (REFS / 'guide-coverage.md').read_text()
    for r in rows:
        p = REFS / r['file']
        if not p.exists() or f'id="{r["anchor"]}"' not in p.read_text():
            errors.append(f'{r["id"]}: referenced treatment or anchor missing')
        if f'{r["file"]}#{r["anchor"]}' not in index:
            errors.append(f'{r["id"]}: not reachable from index')
        if (r['pdf_start'], r['pdf_end']) != (r['printed_start'] + 8, r['printed_end'] + 8):
            errors.append(f'{r["id"]}: incorrect page mapping')
        if not 21 <= r['pdf_start'] <= r['pdf_end'] <= 126:
            errors.append(f'{r["id"]}: pages outside original source')
    for r in {r['file'] for r in rows}:
        if f'references/{r}' not in skill:
            errors.append(f'SKILL.md does not route {r}')
    # Verify all actual relative links, including fragments; reject missing resources.
    for md in [ROOT / 'SKILL.md', *REFS.glob('*.md')]:
        for target in re.findall(r'\]\(([^)]+)\)', md.read_text()):
            if re.match(r'^[a-z]+://', target):
                continue
            name, _, fragment = target.partition('#')
            dest = (md.parent / name).resolve() if name else md
            if not dest.exists():
                if dest != source.resolve():
                    errors.append(f'{md.name}: broken link {target}')
            elif fragment and dest.suffix == '.md' and f'id="{fragment}"' not in dest.read_text():
                # Other markdown heading anchors need not be explicit; our indexed anchors always are.
                if fragment.startswith('rule-'):
                    errors.append(f'{md.name}: missing anchor {target}')
    if errors:
        print('\n'.join('ERROR: ' + error for error in errors))
        return 1
    if source.exists():
        print('PASS: original source SHA-256 matches the complete 126-page audited guide')
    else:
        print('NOTE: user-supplied source PDF is absent; original-page verification is pending')
    print('PASS: 113 numbered sections across Parts II–VIII; every substantive page 13–118 indexed')
    print('PASS: all detailed references are reachable; relative links and indexed anchors resolve')
    print('NOTE: resource-integrity checks do not prove semantic fidelity or all future outputs')
    return 0


if __name__ == '__main__':
    sys.exit(main())
