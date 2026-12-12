#!/usr/bin/env python3
"""CS8-final - régénère les deux CSV de CS8 dont des champs contenaient des « ; » non protégés.

Dans ces fichiers, écrits à la main, le séparateur de champs est « ; » NON suivi d'une espace ; le point-virgule de ponctuation est toujours
suivi d'une espace. Les champs sont reconstruits sur cette règle, puis sérialisés par le module csv. Contrôles : nombre de champs
de chaque ligne, identifiants, texte intégral (à l'espace de fin de champ près), relecture du fichier écrit.
Usage (racine) : python3 -I cs8f_csv.py   (sans effet sur un fichier déjà conforme)
"""
import csv
import io
import re
from collections import Counter

for nom, n in (('couverture_lecture', 10), ('concordance_scientifique', 7), ('ecarts_bilingues', 8)):
    p = 'audits/CS/CS8/CS8_%s.csv' % nom
    brut = open(p, encoding='utf-8', newline='').read()
    avant = list(csv.reader(io.StringIO(brut), delimiter=';'))
    mal = sum(len(r) != n for r in avant)
    if mal:
        lignes = [re.split(r';(?! )', l) for l in brut.splitlines() if l]
        assert all(len(r) == n for r in lignes), (nom, [r[0] for r in lignes if len(r) != n])
        assert [';'.join(r) for r in lignes] == [l for l in brut.splitlines() if l]
        lignes = [[c.strip() for c in r] for r in lignes]
        with open(p, 'w', encoding='utf-8', newline='') as fh:
            csv.writer(fh, delimiter=';', quoting=csv.QUOTE_MINIMAL, lineterminator='\n').writerows(lignes)
        assert list(csv.reader(open(p, encoding='utf-8', newline=''), delimiter=';')) == lignes
        assert [r[0] for r in lignes] == [l.split(';')[0].strip() for l in brut.splitlines() if l]
    fin = list(csv.reader(open(p, encoding='utf-8', newline=''), delimiter=';'))
    ids = [r[0] for r in fin[1:]]
    print('%s : %d lignes de données ; mal structurées avant %d, après %d ; champs %s ; identifiants uniques %s'
          % (nom, len(fin) - 1, mal, sum(len(r) != n for r in fin), dict(Counter(map(len, fin))), len(set(ids)) == len(ids)))
