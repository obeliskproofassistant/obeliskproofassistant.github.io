#!/usr/bin/env python3
"""The proof tree viewer and the dependency graph of the site (Tickets 190, 191, 193)."""

from pathlib import Path
import unittest

REPO_DIR = Path(__file__).resolve().parent.parent


class TestProofTreesAndTools(unittest.TestCase):
    def test_proof_tree_viewer_and_html_pages_exist(self):
        viewer_js = REPO_DIR / "js" / "proof_tree_viewer.js"
        dag_js = REPO_DIR / "js" / "obelisk_dag.js"
        self.assertTrue(viewer_js.is_file(), "js/proof_tree_viewer.js must exist")
        self.assertTrue(dag_js.is_file(), "js/obelisk_dag.js must exist")
        dag_text = dag_js.read_text(encoding="utf-8")
        self.assertIn("renderDependencyDAG", dag_text)
        self.assertIn("hasCycle", dag_text)

        proofs_html = (REPO_DIR / "MKTD1/proofs.html").read_text(encoding="utf-8")
        self.assertIn("MathJax", proofs_html)


if __name__ == "__main__":
    unittest.main()
