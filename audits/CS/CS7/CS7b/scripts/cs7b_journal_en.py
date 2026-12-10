#!/usr/bin/env python3
"""CS7b — ajout des lignes CS7b à audits/CS/JOURNAL_EN.csv (les 590 lignes CS7a sont conservées telles quelles).

Une ligne par hunk de traduction (356) : référence FR 461e28e, plage de l'anglais iws-volI-en-cs7a (colonne
lignes_EN_e6d9c77, réemployée pour la plage CS7a), texte anglais avant / après, entrées de JOURNAL_FR.csv
rattachées ; une ligne agrégée par fichier pour les hunks typographiques ; une ligne pour iws-unsrt-doi.bst.
Schéma (A-CS-52) : deux colonnes ajoutées en fin de ligne, revision_EN_reference et lignes_EN_reference, qui
donnent sans ambiguïté la révision de l'anglais à laquelle se rapporte la plage. Pour les 590 lignes CS7a,
elles recopient e6d9c77 et la valeur historique de lignes_EN_e6d9c77, laissée intacte ; pour les lignes CS7b,
lignes_EN_e6d9c77 est vide et la plage se rapporte à iws-volI-en-cs7a. Corrections sémantiques A-CS-49/50 :
lignes CS7b-SEM-nn (plage relative à l'anglais CS7b après application des hunks).
Idempotent : les lignes CS7b existantes sont remplacées.
Usage : python3 -I audits/CS/CS7/CS7b/scripts/cs7b_journal_en.py   (racine du dépôt)
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cs7b_analyse as A  # noqa: E402
import cs7b_appliquer as P  # noqa: E402

J = 'audits/CS/JOURNAL_EN.csv'
ETAT = 'intégré (CS7b, arbre de travail ; non commité)'


def main():
    rows = list(csv.DictReader(open(J, encoding='utf-8')))
    champs = [c for c in rows[0] if c not in ('revision_EN_reference', 'lignes_EN_reference')]
    champs += ['revision_EN_reference', 'lignes_EN_reference']
    for r in rows:
        if r['sous_jalon'] == 'CS7a':
            r['revision_EN_reference'] = 'e6d9c77'
            r['lignes_EN_reference'] = r['lignes_EN_e6d9c77']
    garde = [r for r in rows if r['sous_jalon'] != 'CS7b']
    t = list(csv.DictReader(open(os.path.join(A.ICI, 'CS7b_table_259.csv'), encoding='utf-8')))
    orig = {}
    for r in t:
        if r['entree_agregee']:
            continue
        for h in r['hunks_traduction'].split():
            orig.setdefault(h, []).append(r['id_mod'])
    neuf = []
    for f in A.FICHIERS:
        hs, a, b, en = A.hunks(f)
        bl, plages = P.blocs(f)
        lab = re.compile(r'\\(?:label|resultstep)\{([^}]*)\}|\\resultheading\{[^}]*\}\{([^}]*)\}')
        ntypo = 0
        for h in hs:
            if h['classe'] != 'traduction':
                ntypo += 1
                continue
            e1, e2 = plages.get(h['id'], (h['e1'], h['e2']))
            label = ''
            for l in en[:e2][::-1]:
                m = lab.search(l)
                if m:
                    label = m.group(1) or m.group(2)
                    break
            avant = '\n'.join(en[e1:e2])
            conserve = bl[h['id']] == 'CONSERVE'
            neuf.append({'id_EN': h['id'], 'sous_jalon': 'CS7b', 'origine': ' ; '.join(orig.get(h['id'], [])),
                         'decisions_G0': '', 'reference_FR': '%s:Volume_I/%s:%d-%d' % (A.CS6, f, h['j1'] + 1,
                                                                                        h['j2']),
                         'fichier_EN': 'Volume_I/_EN_/' + f, 'label_EN': label,
                         'lignes_EN_e6d9c77': '', 'revision_EN_reference': 'iws-volI-en-cs7a',
                         'lignes_EN_reference': '%d-%d' % (e1 + 1, e2),
                         'texte_avant': avant, 'texte_apres': avant if conserve else '\n'.join(bl[h['id']]),
                         'nature': 'conservé (changement français sans objet en anglais)' if conserve
                         else 'scientifique (état définitif 461e28e)',
                         'mode': 'manuel',
                         'controle': 'traduction relue sur le français 461e28e ; énoncé, hypothèses, statut, '
                                     'formules, nombres et renvois vérifiés'
                                     + (' ; plage anglaise fixée explicitement' if h['id'] in plages else ''),
                         'etat_integration': ETAT})
        if ntypo:
            neuf.append({'id_EN': 'CS7b-TYPO-' + A.code(f), 'sous_jalon': 'CS7b',
                         'origine': 'CS6-TYPO / CS6-TERM (JOURNAL_FR)', 'decisions_G0': '',
                         'reference_FR': '%s:Volume_I/%s' % (A.CS6, f), 'fichier_EN': 'Volume_I/_EN_/' + f,
                         'label_EN': '', 'lignes_EN_e6d9c77': '', 'revision_EN_reference': 'iws-volI-en-cs7a',
                         'lignes_EN_reference': '', 'texte_avant': '',
                         'texte_apres': '%d hunks typographiques (espaces insécables, ~, \\,) : anglais inchangé'
                                        % ntypo,
                         'nature': 'sans objet (typographie française)', 'mode': 'aucun',
                         'controle': 'texte normalisé identique entre v1.0 et 461e28e (cs7b_analyse.typo)',
                         'etat_integration': 'sans objet'})
    neuf.append({'id_EN': 'CS7b-RES-bst', 'sous_jalon': 'CS7b', 'origine': 'CS6-BIB-03', 'decisions_G0': '',
                 'reference_FR': A.CS6 + ':Volume_I/iws-unsrt-doi.bst',
                 'fichier_EN': 'Volume_I/_EN_/iws-unsrt-doi.bst', 'label_EN': '', 'lignes_EN_e6d9c77': '',
                 'revision_EN_reference': 'iws-volI-en-cs7a', 'lignes_EN_reference': '(nouveau)',
                 'texte_avant': '', 'texte_apres': 'copie à l\'identique', 'nature': 'éditoriale (ressource)',
                 'mode': 'copie', 'controle': 'DOI imprimés et cliquables (\\doilink → \\href) ; 13 DOI identiques au '
                 'français', 'etat_integration': ETAT})
    for cid, cf, ancien, nouveau, arb in P.CORRECTIONS:
        en = open('Volume_I/_EN_/' + cf, encoding='utf-8').read().split('\n')
        n = [k for k, l in enumerate(en) if nouveau in l]
        assert len(n) == 1, cid
        neuf.append({'id_EN': cid, 'sous_jalon': 'CS7b', 'origine': arb, 'decisions_G0': '',
                     'reference_FR': A.CS6 + ':Volume_I/' + cf, 'fichier_EN': 'Volume_I/_EN_/' + cf, 'label_EN': '',
                     'lignes_EN_e6d9c77': '', 'revision_EN_reference': 'CS7b (arbre de travail)',
                     'lignes_EN_reference': '%d-%d' % (n[0] + 1, n[0] + 1), 'texte_avant': ancien,
                     'texte_apres': nouveau, 'nature': 'correction sémantique (CS7b)', 'mode': 'manuel',
                     'controle': 'conforme au français 461e28e ; conditions et portée inchangées ; volets PROP / '
                                 'PROP-COND préservés', 'etat_integration': ETAT})
    with open(J, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=champs, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(garde + neuf)
    print('CS7a conservées %d ; CS7b ajoutées %d' % (len(garde), len(neuf)))


if __name__ == '__main__':
    main()
