#!/usr/bin/env python3
"""Audit completed local ticket deliverables against files and the removal inventory."""
import argparse
from fnmatch import fnmatchcase
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def matches_removal(target, pattern):
    if pattern.endswith('/'):
        return target.startswith(pattern)
    # [WHY] The removal inventory uses names such as docs/axioms_catalog.*.
    # Match each component so a wildcard cannot consume directory separators.
    target_parts, pattern_parts = target.split('/'), pattern.split('/')
    return len(target_parts) == len(pattern_parts) and all(
        fnmatchcase(part, glob) for part, glob in zip(target_parts, pattern_parts))


def audit(root):
    inventory = (root / 'docs/REMOVED_DOCUMENTS.md').read_text()
    removed = re.findall(r'`([^`]+)`', inventory)
    results = []
    # [WHY] #8120 moved closed ticket files to archive/tickets/; both folders are audited.
    tickets = sorted((root / 'tickets').glob('*.md')) + sorted((root / 'archive/tickets').glob('*.md'))
    for ticket in tickets:
        text = ticket.read_text()
        if not re.search(r'\*\*Status:\*\*\s*`?\[COMPLETED\]', text):
            continue
        for target in re.findall(r'\*\*Target Deliverable:\*\*\s*`([^`]+)`', text):
            exists = (root / target).is_file()
            disposed = any(matches_removal(target, p) for p in removed)
            status = 'present' if exists else 'documented removal' if disposed else 'UNRESOLVED'
            results.append((ticket.name, target, status))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    results = audit(args.root)
    for ticket, target, status in results:
        print(f'{status}\t{ticket}\t{target}')
    unresolved = sum(s == 'UNRESOLVED' for _, _, s in results)
    print(f'{len(results)} deliverables; {unresolved} without a file or removal disposition')
    return bool(unresolved)


if __name__ == '__main__':
    raise SystemExit(main())
