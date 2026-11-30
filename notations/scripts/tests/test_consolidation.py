"""Tests de la consolidation G0.5e (lecture seule ; PyYAML requis, environnement .venv-g0)."""
import csv
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(HERE, '..'))
import registry_io  # noqa: E402

try:
    import consolidate_G05e as cons  # noqa: E402
except ImportError:  # pragma: no cover
    cons = None


class Substitution(unittest.TestCase):
    def setUp(self):
        if cons is None:
            self.skipTest('PyYAML absent')

    def test_accolades_en_indice_et_sous_accent(self):
        self.assertEqual(cons.substitute(r'\mathcal R_X^\rho', r'\\rho(?![a-zA-Z])', r'\\mathfrak r'),
                         r'\mathcal R_X^{\mathfrak r}')
        self.assertEqual(cons.substitute(r'\widehat\Omega_\rho', r'\\Omega(?![a-zA-Z])', r'\\mathcal Q'),
                         r'\widehat{\mathcal Q}_\rho')

    def test_pas_d_accolades_apres_une_relation(self):
        self.assertEqual(cons.substitute(r'u\in\Omega', r'\\Omega(?![a-zA-Z])', r'\\mathfrak U'), r'u\in\mathfrak U')

    def test_regle_rho_n_atteint_pas_les_autres_indices(self):
        self.assertEqual(cons.substitute(r'\rho_{\mathrm{sp}}', r'\\rho(?![a-zA-Z_])', r'\\mathfrak r'), r'\rho_{\mathrm{sp}}')


class DefautsLatex(unittest.TestCase):
    def setUp(self):
        if cons is None:
            self.skipTest('PyYAML absent')

    def test_defauts_detectes(self):
        self.assertTrue(cons.latex_defauts(r'\mathcal R_X^\mathfrak r'))
        self.assertTrue(cons.latex_defauts(r'\widehat\mathcal Q'))
        self.assertTrue(cons.latex_defauts(r'\mathcal D_{i'))

    def test_formes_valides(self):
        self.assertEqual(cons.latex_defauts(r'\widehat{\mathcal Q}_{\mathcal P,\mathfrak r}:Z\to\mathcal Y_{\mathfrak r}'), [])
        self.assertEqual(cons.latex_defauts(r'\{q\in D\mid x\}'), [])


class EtatConsolide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if cons is None or registry_io.yaml is None:
            raise unittest.SkipTest('PyYAML absent')
        os.chdir(ROOT)
        cls.spec = cons.load(cons.SPEC)
        cls.journal = cons.load(cons.JOURNAL)['decisions']
        cls.reg = registry_io.load(cons.REG)
        cls.cat = cons.load(cons.CAT)

    def test_tracabilite_et_champs_historiques(self):
        self.assertEqual(cons.check(self.spec, self.journal, self.reg, self.cat), [])

    def test_chaque_element_du_registre_cite_une_decision_ou_la_table(self):
        jid = {e['id'] for e in self.journal}
        for o in self.reg['objets']:
            for it in o.get('consolidation_G05', {}).get('elements', []):
                self.assertTrue(it.get('source') or it.get('decisions'), o['id'])
                for d in it.get('decisions', []):
                    self.assertIn(d, jid, o['id'])

    def test_notation_canonique_vide(self):
        for o in self.reg['objets']:
            self.assertFalse(o.get('notation_canonique'), o['id'])

    def test_table_modifiee_seulement_sur_X037(self):
        ref = list(csv.DictReader(open('audits/G0/G0_03_crosswalk/reference_E/crosswalk.csv', encoding='utf-8')))
        cur = list(csv.DictReader(open('notations/crosswalk.csv', encoding='utf-8')))
        self.assertEqual(len(ref), len(cur))
        diff = [a['id_relation'] for a, b in zip(ref, cur) if a != b]
        self.assertEqual(diff, ['X037'])
        x = [r for r in cur if r['id_relation'] == 'X037'][0]
        self.assertEqual((x['relation'], x['statut']), ('DIST', 'etablie'))

    def test_etat_de_chaque_collision(self):
        for c in self.cat['collisions']:
            self.assertIn('etat_G05e', c, c['id'])
            self.assertEqual(c['etat_G05e']['arbitrage'], 'rendu')


if __name__ == '__main__':
    unittest.main()
