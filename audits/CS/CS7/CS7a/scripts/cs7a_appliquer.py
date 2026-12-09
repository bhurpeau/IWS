#!/usr/bin/env python3
"""CS7a — application à la version anglaise des changements G0 (cible : iws-notations-v1.0).

Part de e6d9c77:Volume_I/_EN_ (référence anglaise historique) et écrit Volume_I/_EN_/ dans l'arbre de travail :
  1. reports automatiques contrôlés (cs7a_analyse.analyser : hunks purement notationnels dont tous les sites sont
     des substitutions, squelette mathématique de la ligne anglaise obtenue égal à celui de la ligne FR v1.0) ;
  2. reports manuels (cs7a_manuels.M, traductions depuis le français à iws-notations-v1.0) ;
  3. ressource : copie de Volume_I/iws-notations.sty à iws-notations-v1.0 (identique à la copie française
     courante et à notations/latex/iws-notations.sty de v1.0).
Contrôles d'intégrité de l'application : chaque hunk non automatique a exactement un report manuel ; aucun
report manuel ne chevauche un autre report ; aucune ligne n'est reportée deux fois.
Sorties : audits/CS/CS7/CS7a/CS7a_sites_G0_traitement.csv (755 sites), audits/CS/JOURNAL_EN.csv (une ligne par
intervention), audits/CS/CS7/CS7a/sorties/cs7a_hunks.csv.
Idempotent : le résultat ne dépend que des révisions git et des deux modules de données.
Usage (racine du dépôt) : python3 -I audits/CS/CS7/CS7a/scripts/cs7a_appliquer.py
"""
import collections
import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cs7a_analyse import EN0, V1, analyser, show  # noqa: E402
from cs7a_manuels import M  # noqa: E402

SCIENT = ('A-G02-14', 'A-G02-15', 'A-G02-16')
LAB = re.compile(r'\\(?:label|resultstep)\{([^}]*)\}|\\resultheading\{[^}]*\}\{([^}]*)\}')
D = 'audits/CS/CS7/CS7a'


def nature(hs):
    if not hs:
        return 'éditoriale (ressource)'
    if any(any(x in s['decisions_G0'] for x in SCIENT) for s in hs):
        return 'scientifique (correction historique G0)'
    if any(s['type'] == 'redactionnel' for s in hs):
        return 'rédactionnelle'
    return 'notationnelle'


def label_avant(lignes, j):
    for k in range(min(j, len(lignes) - 1), -1, -1):
        ms = list(LAB.finditer(lignes[k]))
        if ms:
            return ms[-1].group(1) or ms[-1].group(2)
    return ''


def main():
    hunks, auto, sites, couverts = analyser()
    assert len(couverts) == len(sites) == 755, 'couverture des sites'
    man = {(f, h): (d, e, l) for f, h, d, e, l in M}
    assert len(man) == len(M), 'reports manuels en double'
    non_auto = {(h['fichier'], h['lignes_FR_g0']) for h in hunks if h['statut'] != 'notationnel appliqué'}
    assert set(man) == non_auto, ('hunks manuels', sorted(non_auto - set(man)), sorted(set(man) - non_auto))
    journal, traitement = [], {}
    fichiers = sorted({h['fichier'] for h in hunks})
    for f in fichiers:
        en0 = show(EN0, 'Volume_I/_EN_/' + f)
        en = list(en0)
        touches = collections.Counter()
        for ie, nouv in auto[f].items():
            en[ie] = nouv
            touches[ie] += 1
        plages = sorted(((d, e, l, k) for k, (d, e, l) in man.items() if k[0] == f), key=lambda x: (x[0], x[1]))
        for d, e, l, k in plages:
            for i in range(d - 1, e):
                touches[i] += 1
        assert all(v == 1 for v in touches.values()), (f, [i + 1 for i, v in touches.items() if v > 1])
        for i in range(len(plages) - 1):   # insertions comprises : début du suivant > fin du précédent
            assert plages[i + 1][0] > plages[i][1], (f, plages[i][3], plages[i + 1][3])
        for d, e, l, k in sorted(plages, key=lambda x: (x[0], x[1]), reverse=True):
            en[d - 1:e] = l
        with open('Volume_I/_EN_/' + f, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(en))
        # journal : un enregistrement par hunk
        for h in [x for x in hunks if x['fichier'] == f]:
            k = (f, h['lignes_FR_g0'])
            if k in man:
                d, e, l = man[k]
                avant, apres, mode = '\n'.join(en0[d - 1:e]), '\n'.join(l), 'manuel'
                lig = '%d-%d' % (d, e) if e >= d else 'insertion avant %d' % d
            else:
                idx = sorted(int(x) - 1 for x in h['detail'].split(' | '))
                avant = '\n'.join(en0[i] for i in idx)
                apres = '\n'.join(auto[f][i] for i in idx)
                mode = 'automatique contrôlé'
                lig = ','.join(str(i + 1) for i in idx)
                d = idx[0] + 1
            hs = h['sites_liste']
            nat = nature(hs)
            ctrl = ('squelette mathématique de la ligne EN = ligne FR v1.0 ; occurrences visées seules'
                    if mode != 'manuel' else
                    'traduction relue sur le français v1.0 ; objets, formules, nombres et renvois vérifiés'
                    if nat != 'scientifique (correction historique G0)' else
                    'vérification sémantique : hypothèses, formules, valeurs et conclusion conformes au français v1.0')
            jid = 'CS7a-%s-%s' % (re.sub(r'.*IWS_(ANNEXE_|PART_)?|\.tex$', '', f).replace('main', 'M')
                                  .replace('TABLE_ENONCES', 'T'), h['lignes_FR_g0'])
            journal.append(dict(id_EN=jid, sous_jalon='CS7a',
                                origine=';'.join(s['id_site_G0'] for s in hs) or 'G0 (ressource, sans site)',
                                decisions_G0=';'.join(sorted({s['decisions_G0'] for s in hs})),
                                reference_FR='%s:Volume_I/%s:%s' % (V1, f, h['lignes_FR_v1']),
                                fichier_EN='Volume_I/_EN_/' + f, label_EN=label_avant(en0, d - 1),
                                lignes_EN_e6d9c77=lig, texte_avant=avant, texte_apres=apres,
                                nature=nat, mode=mode, controle=ctrl,
                                etat_integration='intégré (CS7a, arbre de travail ; non commité)'))
            for s in hs:
                traitement.setdefault(s['id_site_G0'], []).append((jid, mode, nat, lig))
    # ressource
    sty = subprocess.run(['git', 'show', V1 + ':Volume_I/iws-notations.sty'], capture_output=True, check=True).stdout
    with open('Volume_I/_EN_/iws-notations.sty', 'wb') as fh:
        fh.write(sty)
    journal.append(dict(id_EN='CS7a-RES-sty', sous_jalon='CS7a', origine='G0.6 (macros sémantiques)',
                        decisions_G0='', reference_FR='%s:Volume_I/iws-notations.sty' % V1,
                        fichier_EN='Volume_I/_EN_/iws-notations.sty', label_EN='', lignes_EN_e6d9c77='(nouveau)',
                        texte_avant='', texte_apres='copie octet pour octet (39 lignes)',
                        nature='éditoriale (ressource)', mode='copie',
                        controle='identique à la copie française courante et à notations/latex ; aucun texte',
                        etat_integration='intégré (CS7a, arbre de travail ; non commité)'))
    with open('audits/CS/JOURNAL_EN.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(journal[0]), quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(journal)
    with open(D + '/CS7a_sites_G0_traitement.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, quoting=csv.QUOTE_ALL)
        w.writerow(['id_site_G0', 'lot', 'type', 'decisions_G0', 'fichier_FR', 'ligne_base_G0', 'avant', 'apres',
                    'id_EN', 'mode', 'nature', 'lignes_EN_e6d9c77'])
        for s in sites:
            t = traitement[s['id_site_G0']]
            w.writerow([s['id_site_G0'], s['lot'], s['type'], s['decisions_G0'], s['fichier_FR'],
                        s['ligne_base_G0'], s['avant'], s['apres'], ';'.join(x[0] for x in t),
                        ';'.join(sorted({x[1] for x in t})), ';'.join(sorted({x[2] for x in t})),
                        ';'.join(x[3] for x in t)])
    os.makedirs(D + '/sorties', exist_ok=True)
    with open(D + '/sorties/cs7a_hunks.csv', 'w', encoding='utf-8', newline='') as fh:
        champs = [k for k in hunks[0] if k != 'sites_liste']
        w = csv.DictWriter(fh, fieldnames=champs, quoting=csv.QUOTE_ALL, extrasaction='ignore')
        w.writeheader()
        w.writerows(hunks)
    print('hunks : %d (automatiques %d, manuels %d) ; journal : %d lignes' % (
        len(hunks), len(hunks) - len(man), len(man), len(journal)))
    print('nature des interventions : %s' % dict(collections.Counter(j['nature'] for j in journal)))
    print('sites traités : %d / %d ; par mode : %s' % (
        len(traitement), len(sites), dict(collections.Counter(';'.join(sorted({x[1] for x in v}))
                                                              for v in traitement.values()))))


if __name__ == '__main__':
    main()
