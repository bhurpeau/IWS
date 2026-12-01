"""Tests de l'application G0.7 (PyYAML et git requis, environnement .venv-g0)."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(HERE, '..'))
try:
    import apply_G07 as ag  # noqa: E402
except ImportError:  # pragma: no cover
    ag = None


@unittest.skipIf(ag is None, 'PyYAML absent')
class LotL1(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.chdir(ROOT)
        cls.base, cls.fichiers, cls.par_f, cls.red = ag.construire('L1')

    def test_fiche_generee_a_jour(self):
        txt = open('notations/G07/lot_L1.yaml', encoding='utf-8').read()
        self.assertEqual(txt, ag.fiche('L1', self.base, self.par_f, self.red))

    def test_retro_substitution_par_site(self):
        nouveaux, pos = ag.appliquer_textes(self.fichiers, self.par_f)
        for f, ss in self.par_f.items():
            self.assertEqual(ag.retablir(nouveaux[f], ss, pos), self.fichiers[f], f)

    def test_un_seul_passage_et_lignes_conservees(self):
        nouveaux, _ = ag.appliquer_textes(self.fichiers, self.par_f)
        for f in self.par_f:
            self.assertEqual(nouveaux[f].count('\n'), self.fichiers[f].count('\n'), f)

    def test_lot_applique_conforme(self):
        # lot clos : contrôlé sur son état de clôture (base du lot suivant) ; sinon sur l'arbre de travail
        lire = ag.lecteur(ag.cloture('L1'))
        if lire('Volume_I/IWS_PART_III.tex') == self.fichiers['Volume_I/IWS_PART_III.tex']:
            self.skipTest('lot L1 non appliqué')
        err, _ = ag.controler('L1', self.base, self.fichiers, self.par_f)
        self.assertEqual(err, [])

    def test_retablissement_refuse_si_site_altere(self):
        nouveaux, pos = ag.appliquer_textes(self.fichiers, self.par_f)
        f = 'Volume_I/main.tex'
        s = self.par_f[f][0]
        a, b = pos[s['id']]
        altere = nouveaux[f][:a] + 'X' + nouveaux[f][a + 1:]
        with self.assertRaises(ag.Erreur):
            ag.retablir(altere, self.par_f[f], pos)


if __name__ == '__main__':
    unittest.main()
