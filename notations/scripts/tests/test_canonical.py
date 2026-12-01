"""Tests du référentiel canonique G0.6 (PyYAML requis, environnement .venv-g0)."""
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(HERE, '..'))
import registry_io  # noqa: E402

try:
    import render_registry as rr  # noqa: E402
    import check_notations as cn  # noqa: E402
except ImportError:  # pragma: no cover
    rr = cn = None


class Referentiel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if rr is None or registry_io.yaml is None:
            raise unittest.SkipTest('PyYAML absent')
        os.chdir(ROOT)
        cls.files, cls.pol, cls.reg, cls.can = rr.render()

    def test_politique_valide(self):
        self.assertEqual(rr.validate(self.pol, self.reg, rr.load(rr.JOURNAL)['decisions']), [])

    def test_fichiers_generes_a_jour(self):
        for k, txt in self.files.items():
            self.assertEqual(open(rr.OUT[k], encoding='utf-8').read(), txt, rr.OUT[k])

    def test_copie_volume_I_identique(self):
        self.assertEqual(self.files['sty_vol1'], self.files['sty'])
        self.assertEqual(open(rr.OUT['sty_vol1'], encoding='utf-8').read(), open(rr.OUT['sty'], encoding='utf-8').read())

    def test_identifiants_stables(self):
        self.assertEqual([r['id'] for r in self.can['objets']], [o['id'] for o in self.reg['objets']])

    def test_cible_arbitree_tracee(self):
        for r in self.can['objets']:
            if r['statut'] == 'cible_arbitree':
                self.assertTrue(r['alias_historiques'], r['id'])
                for a in r['alias_historiques']:
                    self.assertTrue(a['decisions'], r['id'])
            if r['statut'] == 'conservee_sans_arbitrage':
                self.assertFalse(r['decisions'], r['id'])

    def test_macros_uniques_et_non_existantes(self):
        sty = self.files['sty']
        for m in self.pol['macros']:
            self.assertEqual(sty.count('\\newcommand{\\%s}' % m['nom']), 1, m['nom'])
            self.assertNotIn(m['nom'], rr.EXISTANTES)

    def test_macros_groupees_ou_atomes(self):
        for m in self.pol['macros']:
            c = rr.corps(m)
            self.assertTrue(c.startswith('{{') or c.startswith(rr.ATOMES), m['nom'])

    def test_pas_de_macro_pour_les_notations_locales(self):
        locales = sum(1 for r in self.can['objets'] if r['categorie'] == ['notation_locale'])
        self.assertGreater(locales, 250)


class ControleLexical(unittest.TestCase):
    def setUp(self):
        if cn is None:
            self.skipTest('PyYAML absent')
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d)

    def _f(self, txt):
        p = os.path.join(self.d, 'a.tex')
        open(p, 'w', encoding='utf-8').write(txt)
        return p

    def test_bornes_et_lignes(self):
        p = self._f('x a_1\n\\label{deb}\na_1 et a_2\n\\section{fin}\na_2\n')
        m = dict(id='T', fichiers=[p], motif='a_[12](?![0-9])', entre=['\\label{deb}', '\\section{fin}'])
        self.assertEqual([h[1] for h in cn.scan(m)], [3, 3])

    def test_borne_absente(self):
        p = self._f('a_1\n')
        with self.assertRaises(cn.ConfigError):
            cn.scan(dict(id='T', fichiers=[p], motif='a_1', entre=['\\label{x}', None]))

    def test_motif_invalide(self):
        p = self._f('a\n')
        with self.assertRaises(cn.ConfigError):
            cn.scan(dict(id='T', fichiers=[p], motif='(', entre=None))

    def test_inventaire_de_reference(self):
        # décomptes « attendu » = état avant G0.7 (commit de clôture de L0) ; l'état courant est contrôlé
        # par lot (apply_G07.py --controler)
        os.chdir(ROOT)
        self.assertEqual(cn.main(['--inventaire', '--ref', '6a637c8']), 0)


@unittest.skipUnless(shutil.which('pdflatex'), 'pdflatex absent')
class Latex(unittest.TestCase):
    def test_macros_compilent_et_rendent_la_cible(self):
        os.chdir(ROOT)
        import check_macros_latex as cl
        sys.argv = ['check_macros_latex.py', '--moteurs', 'pdflatex']
        self.assertEqual(cl.main(), 0)


if __name__ == '__main__':
    unittest.main()
