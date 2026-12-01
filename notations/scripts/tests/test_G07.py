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


class _Lot:
    LOT = None
    FICHIER_TEMOIN = None

    @classmethod
    def setUpClass(cls):
        os.chdir(ROOT)
        cls.base, cls.fichiers, cls.par_f, cls.red = ag.construire(cls.LOT)

    def test_fiche_generee_a_jour(self):
        txt = open('notations/G07/lot_%s.yaml' % self.LOT, encoding='utf-8').read()
        self.assertEqual(txt, ag.fiche(self.LOT, self.base, self.par_f, self.red))

    def test_retro_substitution_par_site(self):
        nouveaux, pos = ag.appliquer_textes(self.fichiers, self.par_f)
        for f, ss in self.par_f.items():
            self.assertEqual(ag.retablir(nouveaux[f], ss, pos), self.fichiers[f], f)

    def test_un_seul_passage_et_lignes_declarees(self):
        nouveaux, _ = ag.appliquer_textes(self.fichiers, self.par_f)
        for f, ss in self.par_f.items():
            delta = sum(s.get('lignes', 0) for s in ss)
            self.assertEqual(nouveaux[f].count('\n'), self.fichiers[f].count('\n') + delta, f)

    def test_lot_applique_conforme(self):
        # lot clos : contrôlé sur son état de clôture (base du lot suivant) ; sinon sur l'arbre de travail
        lire = ag.lecteur(ag.cloture(self.LOT))
        if lire(self.FICHIER_TEMOIN) == self.fichiers[self.FICHIER_TEMOIN]:
            self.skipTest('lot %s non appliqué' % self.LOT)
        err, _ = ag.controler(self.LOT, self.base, self.fichiers, self.par_f)
        self.assertEqual(err, [])

    def test_retablissement_refuse_si_site_altere(self):
        nouveaux, pos = ag.appliquer_textes(self.fichiers, self.par_f)
        f = self.FICHIER_TEMOIN
        s = self.par_f[f][0]
        a, b = pos[s['id']]
        altere = nouveaux[f][:a] + 'X' + nouveaux[f][a + 1:]
        with self.assertRaises(ag.Erreur):
            ag.retablir(altere, self.par_f[f], pos)


@unittest.skipIf(ag is None, 'PyYAML absent')
class LotL1(_Lot, unittest.TestCase):
    LOT = 'L1'
    FICHIER_TEMOIN = 'Volume_I/IWS_PART_III.tex'

    def test_retablissement_refuse_si_site_altere(self):
        self.FICHIER_TEMOIN = 'Volume_I/main.tex'
        super().test_retablissement_refuse_si_site_altere()


@unittest.skipIf(ag is None, 'PyYAML absent')
class LotL2(_Lot, unittest.TestCase):
    LOT = 'L2'
    FICHIER_TEMOIN = 'Volume_I/Annexes/IWS_ANNEXE_H.tex'

    def test_compter_borne_le_nom_de_macro(self):
        self.assertEqual(ag.compter('\\IWSRespMap \\IWSRes', '\\IWSRes'), 1)
        self.assertEqual(ag.compter('\\IWSProbeDom \\IWSProbe_1', '\\IWSProbe'), 1)

    def test_indice_nu_entre_accolades(self):
        for s in self.par_f['Volume_I/Annexes/IWS_ANNEXE_J.tex']:
            if s.get('motif') == 'P-DB1-D':
                t = self.fichiers['Volume_I/Annexes/IWS_ANNEXE_J.tex']
                indice = t[s['debut'] - 1] == '_'
                self.assertEqual(s['apres'], '{D_{\\mathrm r}}' if indice else 'D_{\\mathrm r}')


@unittest.skipIf(ag is None, 'PyYAML absent')
class LotL3(_Lot, unittest.TestCase):
    LOT = 'L3'
    FICHIER_TEMOIN = 'Volume_I/Annexes/IWS_ANNEXE_C.tex'

    def test_groupes_de_vartheta(self):
        g = {}
        for s in self.par_f[self.FICHIER_TEMOIN]:
            if s.get('motif') == 'P-C9-VTH':
                g.setdefault(s['groupe'], set()).add(s['apres'])
        self.assertEqual(g, {'A (réduction diagonale)': {'\\IWSDiag'}, 'B (dimension un)': {'\\theta'},
                             "C (points d'axe)": {'\\theta_1'}})

    def test_coefficients_groupes(self):
        # a_x suivi de x ne doit jamais s'écrire a_xx (confusion avec a_{xx}) : indices entre accolades
        for f in ('Volume_I/Annexes/IWS_ANNEXE_D.tex', 'Volume_I/IWS_PART_II.tex'):
            for s in self.par_f[f]:
                if s.get('motif', '').startswith('P-DB4'):
                    self.assertIn(s['apres'], ('a_{g}', 'a_{x}'))


@unittest.skipIf(ag is None, 'PyYAML absent')
class LotL4(_Lot, unittest.TestCase):
    LOT = 'L4'
    FICHIER_TEMOIN = 'Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex'

    def test_q_borne_au_bloc_arbitre(self):
        # B5 : 17 occurrences, toutes dans les lignes 1262–1286 de la base ; q, q_0 conservés ailleurs
        n = sum(1 for s in self.par_f[self.FICHIER_TEMOIN] if s.get('motif') == 'LOC-B5-Q')
        self.assertEqual(n, 14)
        for s in self.par_f[self.FICHIER_TEMOIN]:
            if s.get('motif') == 'LOC-B5-Q':
                self.assertTrue(1262 <= s['ligne'] <= 1286)
                self.assertIn(s['apres'], ('j_0', '{j_0}'))


@unittest.skipIf(ag is None, 'PyYAML absent')
class LotL5(_Lot, unittest.TestCase):
    LOT = 'L5'
    FICHIER_TEMOIN = 'Volume_I/Annexes/IWS_ANNEXE_D.tex'

    def test_categories_declarees(self):
        # chaque site distingue complément définitionnel et correction scientifique
        for ss in self.par_f.values():
            for s in ss:
                self.assertIn(s['categorie'], ('complément définitionnel', 'correction scientifique'), s['id'])

    def test_A_G02_15_exclue(self):
        for ss in self.par_f.values():
            for s in ss:
                self.assertNotIn('A-G02-15', s['decisions'], s['id'])

    def test_verification_zeta_inf_reproductible(self):
        # A-G02-16 : valeurs publiées retrouvées (script versé, indépendant de la session)
        import subprocess
        r = subprocess.run([sys.executable, '-I', 'audits/G0/G0_07_controls/zeta_inf_check.py'],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-500:])


@unittest.skipIf(ag is None, 'PyYAML absent')
class LotL6(_Lot, unittest.TestCase):
    LOT = 'L6'
    FICHIER_TEMOIN = 'Volume_I/IWS_PART_III.tex'


@unittest.skipIf(ag is None, 'PyYAML absent')
class AuditTransversal(unittest.TestCase):
    def test_etat_G07_du_catalogue(self):
        import subprocess
        os.chdir(ROOT)
        r = subprocess.run([sys.executable, '-I', 'notations/scripts/etat_G07.py', '--check'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_audit_G07(self):
        import subprocess
        os.chdir(ROOT)
        r = subprocess.run([sys.executable, '-I', 'audits/G0/G0_07_controls/audit_G07.py'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-800:])


if __name__ == '__main__':
    unittest.main()
