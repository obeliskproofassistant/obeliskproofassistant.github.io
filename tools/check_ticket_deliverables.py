#!/usr/bin/env python3
"""Audit completed local ticket deliverables against files and the removal inventory."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def audit(root):
    inventory = (root / 'docs/REMOVED_DOCUMENTS.md').read_text()
    removed = re.findall(r'`([^`]+)`', inventory)
    results = []
    for ticket in sorted((root / 'tickets').glob('*.md')):
        text = ticket.read_text()
        if not re.search(r'\*\*Status:\*\*\s*`?\[COMPLETED\]', text):
            continue
        for target in re.findall(r'\*\*Target Deliverable:\*\*\s*`([^`]+)`', text):
            exists = (root / target).is_file()
            disposed = any(target == p or (p.endswith('/') and target.startswith(p))
                           for p in removed)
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
