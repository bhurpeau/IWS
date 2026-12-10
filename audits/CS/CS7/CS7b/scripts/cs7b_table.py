#!/usr/bin/env python3
"""CS7b — table de traitement des 259 entrées de JOURNAL_FR.csv (ordre CS1 → CS2 → CS3 → CS5 → CS4 → CS6).

Entrée : sorties/cs7b_journal_hunks.csv (cs7b_journal.py). Une ligne par entrée du journal ; une entrée agrégée
(« A + B ») reçoit en outre une ligne par entrée élémentaire. Statuts : intégré ; déjà couvert après vérification ;
sans objet ; couvert par une intervention agrégée ; soumis à arbitrage.
Clé non ambiguë (A-CS-51) : « cle » = J<rang du journal> pour l'entrée d'origine, J<rang>.<n> pour sa n-ième
entrée élémentaire ; id_mod peut se répéter (une entrée élémentaire figure aussi seule dans le journal).
Usage : python3 -I audits/CS/CS7/CS7b/scripts/cs7b_table.py   (racine du dépôt)
"""
import collections
import csv
import os

ICI = os.path.join('audits', 'CS', 'CS7', 'CS7b')
ORDRE = ['CS1', 'CS2', 'CS3', 'CS5', 'CS4', 'CS6']


def statut(j, h):
    tr, ty, txt = h['hunks_traduction'].split(), h['hunks_typographie'].split(), h['texte_retrouve']
    i = j['id_mod']
    if j['fichier_FR'] == 'notations/registry.yaml':
        return ('sans objet', 'registre français des notations, hors sources anglaises ; les formules et valeurs '
                'concernées sont vérifiées dans les sources par les entrées correspondantes')
    if j['fichier_FR'].endswith('.bst'):
        return ('intégré', 'iws-unsrt-doi.bst copié à l\'identique depuis 461e28e (Volume_I/_EN_/iws-unsrt-doi.bst)')
    if i.startswith('CS6-TYPO-'):
        return ('sans objet', 'typographie française (espaces insécables, ~, \\,) ; anglais inchangé ; '
                '%d hunks typographiques ; les hunks de traduction rencontrés sont traités par leurs entrées '
                'scientifiques' % len(ty))
    if i.startswith('CS6-TERM-'):
        return ('déjà couvert après vérification', '« Appendice » → « Annexe » : l\'anglais garde « Appendix », '
                'terme établi (aucune occurrence de « Annex » dans les sources anglaises) ; accords sans objet en '
                'anglais ; les hunks rencontrés sont traités par leurs entrées scientifiques')
    if not tr:
        return ('soumis à arbitrage', 'aucun hunk de traduction rattaché')
    n, d = (int(x) for x in txt.split('/')) if txt else (0, 0)
    if d and n == 0:
        return ('couvert par une intervention agrégée', 'texte de l\'entrée remplacé par une intervention '
                'ultérieure du journal ; l\'état définitif 461e28e est traduit dans les hunks ' + ' '.join(tr))
    note = 'état définitif 461e28e traduit ; hunks ' + ' '.join(tr)
    if d and n < d:
        note += ' ; texte retrouvé %s (reste modifié par une intervention ultérieure)' % txt
    if j['traduction_requise'].startswith('aucune'):
        note += ' ; ' + j['traduction_requise']
    return ('intégré', note)


def main():
    J = list(csv.DictReader(open('audits/CS/JOURNAL_FR.csv', encoding='utf-8')))
    H = list(csv.DictReader(open(os.path.join(ICI, 'sorties', 'cs7b_journal_hunks.csv'), encoding='utf-8')))
    assert [j['id_mod'] for j in J] == [h['id_mod'] for h in H]
    rang = sorted(range(len(J)), key=lambda k: (ORDRE.index(J[k]['id_mod'][:3]), k))
    out = []
    for k in rang:
        j, h = J[k], H[k]
        s, note = statut(j, h)
        base = {'cle': 'J%03d' % (k + 1), 'rang_journal': k + 1, 'phase': j['id_mod'][:3], 'id_mod': j['id_mod'], 'entree_agregee': '',
                'fichier_FR': j['fichier_FR'], 'label': j['label'], 'nature': j['nature'],
                'traduction_requise': j['traduction_requise'], 'lignes_461e28e': h['lignes_CS6'],
                'hunks_traduction': h['hunks_traduction'], 'hunks_typographie': h['hunks_typographie'],
                'texte_retrouve': h['texte_retrouve'], 'statut': s, 'justification': note}
        out.append(base)
        parts = [p.strip() for p in j['id_mod'].split('+')]
        if len(parts) > 1:
            for n, p in enumerate(parts, 1):
                e = dict(base, cle='J%03d.%d' % (k + 1, n), id_mod=p, entree_agregee=j['id_mod'],
                         justification='éclatée de l\'entrée agrégée ; mêmes hunks ; ' + note)
                out.append(e)
    p = os.path.join(ICI, 'CS7b_table_259.csv')
    with open(p, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(out)
    assert len({o['cle'] for o in out}) == len(out)
    prim = [o for o in out if not o['entree_agregee']]
    rep = collections.Counter(o['id_mod'] for o in out)
    print('lignes', len(out), '; identifiants répétés', {k: v for k, v in rep.items() if v > 1})
    print('entrées du journal', len(prim), '; lignes éclatées', len(out) - len(prim))
    print(collections.Counter(o['statut'] for o in prim))
    print(collections.Counter((o['phase'], o['statut']) for o in prim))


if __name__ == '__main__':
    main()
