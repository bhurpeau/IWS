"""Tests de G0.9-b (consolidation finale du registre ; aucun fichier du dépôt n'est écrit)."""
import copy
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..'))


class ConsolidationG09(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.chdir(ROOT)
        import consolidate_G09 as cg
        import registry_io
        cls.cg = cg
        cls.spec = cg.load(cg.SPEC)
        cls.base = cg.non_consolide(registry_io.load(cg.REG))
        cls.ref = registry_io.load(cg.REG_REF)
        cls.cat = open(cg.CAT, encoding='utf-8').read()
        cls.xw = open(cg.XW, encoding='utf-8').read()

    def construire(self, spec=None, base=None):
        return self.cg.construire(spec or self.spec, base or self.base, self.ref, self.cat, self.xw)

    def test_construction_conforme_et_decomptes(self):
        reg, cat, xw, errs = self.construire()
        self.assertEqual(errs, [])
        res = self.cg.resume(self.base, reg, self.spec)
        self.assertEqual(res['objets_apres'], res['objets_avant'] + 1)
        self.assertEqual(res['requalifications'], ['I.K.CLASS_RESPONSE', 'II.EFF.REACH', 'II.EFF.SUPPORT'])
        self.assertEqual(res['inactifs'], ['II.EFF.SUPPORT_REACH'])
        self.assertEqual(res['creations'], ['I.H.ALIGNED_SCALAR_DOMAIN'])

    def test_reproductible(self):
        reg, cat, xw, _ = self.construire()
        reg2, cat2, xw2, _ = self.cg.construire(self.spec, self.cg.non_consolide(reg), self.ref, cat, xw)
        self.assertEqual(self.cg.rendre(reg), self.cg.rendre(reg2))
        self.assertEqual((cat, xw), (cat2, xw2))

    def test_historique_conserve(self):
        reg, _, _, _ = self.construire()
        ref = {o['id']: o for o in self.ref['objets']}
        for o in reg['objets']:
            if o['id'] in ref:
                for f in self.cg.HIST:
                    self.assertEqual(o.get(f), ref[o['id']].get(f), (o['id'], f))

    def test_source_inconnue_detectee(self):
        spec = copy.deepcopy(self.spec)
        spec['objets'][0]['elements'][0]['sources']['decisions'] = ['DECISION-INEXISTANTE']
        spec['objets'][1]['elements'][0]['sources']['sites'] = ['L9-E99']
        errs = self.construire(spec=spec)[3]
        self.assertTrue(any('journal' in e for e in errs) and any('fiches de lots' in e for e in errs))

    def test_doublon_et_requalification_invalide_detectes(self):
        spec = copy.deepcopy(self.spec)
        spec['creations'][0]['id'] = 'I.H.WRITING_MAP'
        spec['objets'].append(copy.deepcopy(spec['objets'][0]))
        spec['objets'][1]['statut_definition_final'] = {'de': 'UNDEFINED', 'vers': 'EXPLICIT', 'motif': 'x'}
        errs = self.construire(spec=spec)[3]
        self.assertTrue(any('déjà présent' in e for e in errs))
        self.assertTrue(any('listé deux fois' in e for e in errs))
        self.assertTrue(any('requalification' in e for e in errs))

    def test_ancre_absente_detectee(self):
        spec = copy.deepcopy(self.spec)
        spec['objets'][0]['elements'][0]['ancre']['texte'] = 'texte absent du manuscrit final'
        self.assertTrue(any('ancre absente' in e for e in self.construire(spec=spec)[3]))

    def test_champ_historique_modifie_detecte(self):
        base = copy.deepcopy(self.base)
        base['objets'][0]['designation'] = 'modifiée'
        self.assertTrue(any('reference_305' in e for e in self.construire(base=base)[3]))

    def test_check_depot(self):
        r = subprocess.run([sys.executable, '-I', 'notations/scripts/consolidate_G09.py', '--check'],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class ControleG05eExtension(unittest.TestCase):
    def test_extension_limitee_aux_creations_prevues(self):
        os.chdir(ROOT)
        import consolidate_G05e as cons
        import registry_io
        reg = registry_io.load(cons.REG)
        args = (cons.load(cons.SPEC), cons.load(cons.JOURNAL)['decisions'], reg, cons.load(cons.CAT))
        self.assertEqual([e for e in cons.check(*args) if 'reference_305' in e], [])
        intrus = {'id': 'I.H.OBJET_NON_PREVU', 'phase': 'G0.9',
                  'etat_final_G09': {'categorie': 'creation', 'phase': 'G0.9-b', 'actif': True, 'elements': []}}
        reg2 = copy.deepcopy(reg)
        reg2['objets'].append(intrus)
        errs = cons.check(args[0], args[1], reg2, args[3])
        self.assertIn('objet absent de reference_305 : I.H.OBJET_NON_PREVU', errs)


LEAN = os.path.join(ROOT, '..', 'iws-lean')


@unittest.skipUnless(os.path.isdir(os.path.join(LEAN, '.git')), 'dépôt iws-lean absent')
class RaccordLeanG09e(unittest.TestCase):
    def test_sites_finaux_a_jour(self):
        r = subprocess.run([sys.executable, '-I', 'audits/G0/G0_09_controls/lean_sites_check.py', '--check'],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_differentiel_documentaire_G09e(self):
        r = subprocess.run([sys.executable, '-I', 'audits/G0/G0_09_controls/lean_doc_check_G09e.py', '--applique'],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("sous-total de l'Annexe D : 128 (et non 124)", r.stdout)


class EtatFinalG09f(unittest.TestCase):
    def _module(self):
        os.chdir(ROOT)
        import etat_G09
        return etat_G09

    def test_etat_final_applique(self):
        r = subprocess.run([sys.executable, '-I', 'notations/scripts/etat_G09.py', '--check'],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_coherence_detectee(self):
        import tempfile
        import yaml
        m = self._module()
        src = yaml.safe_load(open(m.SRC, encoding='utf-8'))
        for r in src['reserves']:
            if r['id'] == 'R-G0-18':
                r['resolution'] = 'résolue'
            if r['id'] == 'R-G0-05':
                r['bloquant_G0'] = 'non'
        for a in src['anomalies']:
            if a['id'] == 'A-G02-13':
                a.pop('actualisation')
        del src['collisions']['difficultes']['COL-EQ-01']
        with tempfile.NamedTemporaryFile('w', suffix='.yaml', delete=False, encoding='utf-8') as f:
            yaml.safe_dump(src, f, allow_unicode=True)
        ancien, m.SRC = m.SRC, f.name
        try:
            _, errs = m.calculer()
        finally:
            m.SRC = ancien
            os.unlink(f.name)
        self.assertTrue(any('R-G0-18' in e and 'recherche' in e for e in errs))
        self.assertTrue(any('R-G0-05' in e for e in errs))
        self.assertTrue(any('A-G02-13' in e for e in errs))
        self.assertTrue(any('COL-EQ-01' in e for e in errs))


class PersistanceLots(unittest.TestCase):
    def test_persistance_reproductible(self):
        r = subprocess.run([sys.executable, '-I', 'audits/G0/G0_09_controls/persistance_lots.py'],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(r.stdout, open(os.path.join(ROOT, 'audits/G0/G0_09_controls/persistance_lots_output.txt'),
                                        encoding='utf-8').read())


if __name__ == '__main__':
    unittest.main()
