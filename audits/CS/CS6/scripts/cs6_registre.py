#!/usr/bin/env python3
"""CS6 (A-CS-39) — registre courant : forme canonique symbolique du seuil g_K (I.R2.EVENT_THRESHOLD).

La forme notationnelle ne porte plus de valeur numérique particulière. Les valeurs sont documentées dans
`remarques` et dans une révision : 0,03607 (P4, w = 0,98006, retenue en CS4, A-CS-32) ; 0,03608 (valeur
historique, w = tanh(2,2959) des scripts de l'expérience historique). Les archives G0 (audits/G0, registres de
référence) ne sont pas modifiées. Écriture par registry_io (format du registre inchangé), puis régénération par
render_registry.py (procédure G0.6). Idempotent.
Usage : .venv-g0/bin/python -I audits/CS/CS6/scripts/cs6_registre.py [--appliquer]
"""
import os
import sys

sys.path.insert(0, 'notations/scripts')
import registry_io  # noqa: E402

REG = 'notations/registry.yaml'
ID = 'I.R2.EVENT_THRESHOLD'
ANCIENNE = r'g_K=\frac{\Theta\kappa_3\lambda_\chi}{\kappa_\chi\sqrt2w}=0{,}03608'
NOUVELLE = r'g_K=\frac{\Theta\kappa_3\lambda_\chi}{\kappa_\chi\sqrt2w}'
REMARQUE = ('Forme canonique symbolique, indépendante des valeurs numériques (A-CS-39). Valeur retenue : '
            'g_K = 0,03607 (P4 : w = 0,98006 ; 0,03607467), Annexes E et F et Tome II depuis CS4 (A-CS-32). '
            'Valeur historique : 0,03608 (w = tanh(2,2959) = 0,97993416 ; 0,03607930), conservée pour les '
            'expériences historiques et dans les archives G0.')
REVISION = {'phase': 'CS6', 'nature': 'correction',
            'motif': 'A-CS-39 : valeur numérique 0{,}03608 retirée de la forme notationnelle ; valeurs retenue '
                     '(0,03607, P4, A-CS-32) et historique (0,03608) documentées dans remarques'}


def main(appliquer):
    d = registry_io.load(REG)
    o = next(x for x in d['objets'] if x['id'] == ID)
    formes = [n['forme'] for n in o['notations']]
    if NOUVELLE in formes and o.get('remarques') == REMARQUE:
        print('déjà appliqué')
        return 0
    assert formes == [ANCIENNE], formes
    o['notations'][0]['forme'] = NOUVELLE
    # remarques placées après notation_canonique, comme dans les autres enregistrements
    nouv = {}
    for k, v in o.items():
        nouv[k] = v
        if k == 'notation_canonique':
            nouv['remarques'] = REMARQUE
    assert 'remarques' in nouv
    nouv['revisions'] = list(o['revisions']) + [REVISION]
    o.clear()
    o.update(nouv)
    print('forme : %s → %s' % (ANCIENNE, NOUVELLE))
    if appliquer:
        registry_io.dump(d, REG)
        print('écrit')
    return 0


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
    sys.exit(main('--appliquer' in sys.argv))
