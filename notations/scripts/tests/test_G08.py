"""Tests de G0.8 (raccord documentaire avec Lean ; lecture seule de iws-lean)."""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
LEAN = os.path.join(ROOT, '..', 'iws-lean')
GELE = 'e9fb1a6728e458ab14aee37560633c27c5dbea03'


def etat_lean_gele():
    head = subprocess.run(['git', '-C', LEAN, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    st = subprocess.run(['git', '-C', LEAN, 'status', '--short'], capture_output=True, text=True).stdout.strip()
    return head == GELE and st == ''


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
        """iws-lean est soit propre au commit gelé, soit porteur du seul différentiel documentaire G0.8-d."""
        if etat_lean_gele():
            return
        os.chdir(ROOT)
        r = subprocess.run([sys.executable, '-I', 'audits/G0/G0_08_controls/lean_doc_check.py', '--applique'],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


@unittest.skipUnless(os.path.isdir(os.path.join(LEAN, '.git')), 'dépôt iws-lean absent')
class LotA15(unittest.TestCase):
    def test_a15_check_conforme_et_reproductible(self):
        os.chdir(ROOT)
        r = subprocess.run([sys.executable, '-I', 'audits/G0/G0_08_controls/a15_check.py'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        ref = open('audits/G0/G0_08_controls/a15_check_output.txt', encoding='utf-8').read()
        self.assertEqual(r.stdout, ref)


@unittest.skipUnless(os.path.isdir(os.path.join(LEAN, '.git')), 'dépôt iws-lean absent')
class DocumentationLeanG08d(unittest.TestCase):
    def _module(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            'lean_doc_check', os.path.join(ROOT, 'audits/G0/G0_08_controls/lean_doc_check.py'))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m

    def test_differentiel_documentaire_conforme(self):
        os.chdir(ROOT)
        mode = [] if etat_lean_gele() else ['--applique']
        r = subprocess.run([sys.executable, '-I', 'audits/G0/G0_08_controls/lean_doc_check.py'] + mode,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_detecteurs(self):
        m = self._module()
        src = '/-! doc /- imbriqué -/ -/\ntheorem t (h : 0 < x) : x ≠ 0 := by\n  -- note\n  positivity\n'
        doc = src.replace('doc', 'doc précisée').replace('-- note', '-- autre note')
        code = src.replace('0 < x', '0 ≤ x')
        self.assertEqual(m.sans_commentaires(src), m.sans_commentaires(doc))
        self.assertNotEqual(m.sans_commentaires(src), m.sans_commentaires(code))
        self.assertEqual(m.retirees(['a', 'b', 'c'], ['a', 'x', 'b', 'c']), [])
        self.assertEqual(m.retirees(['a', 'b', 'c'], ['a', 'b2', 'c']), ['b'])
        self.assertNotEqual(m.signatures('theorem t (h : 0 < x) : P := by\n  simp'),
                            m.signatures('theorem t (h : 0 ≤ x) : P := by\n  simp'))
        self.assertEqual(m.hypotheses_c2_pos('theorem c2_pos (hζ : 0 < ζ) (hw : w ≠ 0) :\n    P := by'),
                         {'hζ': '0 < ζ', 'hw': 'w ≠ 0'})
        self.assertEqual(m.DECL.findall(src), [('theorem', 't')])


if __name__ == '__main__':
    unittest.main()
