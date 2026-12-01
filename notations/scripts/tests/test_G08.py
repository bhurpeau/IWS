"""Tests de G0.8 (raccord documentaire avec Lean ; lecture seule de iws-lean)."""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
LEAN = os.path.join(ROOT, '..', 'iws-lean')


@unittest.skipUnless(os.path.isdir(os.path.join(LEAN, '.git')), 'dépôt iws-lean absent')
class CrosswalkLean(unittest.TestCase):
    def test_crosswalk_a_jour_au_commit_gele(self):
        os.chdir(ROOT)
        r = subprocess.run([sys.executable, '-I', 'notations/scripts/build_lean_crosswalk.py', '--check'],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_references_git_verifiees(self):
        os.chdir(ROOT)
        sys.path.insert(0, os.path.join(HERE, '..'))
        import yaml
        import build_lean_crosswalk as bl
        meta = yaml.safe_load(open(bl.SRC, encoding='utf-8'))['meta']
        bl.verifier_references(meta)
        for cle, mauvais in (('commit_lean', meta['commit_lean'][:12]), ('commit_iws', '0' * 40)):
            with self.assertRaises(bl.Erreur):
                bl.verifier_references(dict(meta, **{cle: mauvais}))

    def test_iws_lean_non_modifie(self):
        st = subprocess.run(['git', '-C', LEAN, 'status', '--short'], capture_output=True, text=True).stdout
        self.assertEqual(st.strip(), '')


if __name__ == '__main__':
    unittest.main()
