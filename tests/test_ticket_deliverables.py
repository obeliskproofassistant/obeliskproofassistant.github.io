import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('deliverables', Path(__file__).resolve().parents[1] / 'tools/check_ticket_deliverables.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class Deliverables(unittest.TestCase):
    def test_inventory_extension_globs_do_not_hide_other_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'tickets').mkdir()
            (root / 'docs').mkdir()
            (root / 'docs/REMOVED_DOCUMENTS.md').write_text('Removed `docs/axioms_catalog.*`.')
            targets = ['docs/axioms_catalog.md', 'docs/axioms_catalog.html',
                       'docs/axioms_catalog_extra.md', 'docs/axioms_catalog.old/page.md']
            for i, target in enumerate(targets):
                (root / f'tickets/{i}.md').write_text(
                    f'**Status:** `[COMPLETED]`\n**Target Deliverable:** `{target}`\n')
            self.assertEqual([x[2] for x in module.audit(root)],
                             ['documented removal', 'documented removal', 'UNRESOLVED', 'UNRESOLVED'])

    def test_missing_present_removed_and_boundary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'tickets').mkdir()
            (root / 'docs').mkdir()
            (root / 'docs/REMOVED_DOCUMENTS.md').write_text('Removed `docs/old/`.')
            (root / 'present.html').touch()
            for i, target in enumerate(['present.html', 'missing.html', 'docs/old/page.md', 'docs/older/page.md']):
                (root / f'tickets/{i}.md').write_text(f'**Status:** `[COMPLETED]`\n**Target Deliverable:** `{target}`\n')
            self.assertEqual([x[2] for x in module.audit(root)],
                             ['present', 'UNRESOLVED', 'documented removal', 'UNRESOLVED'])


if __name__ == '__main__':
    unittest.main()
