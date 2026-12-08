#!/usr/bin/env python3
"""CS3 — correspondance des références numérotées (A-CS-27).

Compare, label par label, les numéros imprimés par LaTeX avant CS3 (fin de CS2, f197838) et après CS3,
à partir des fichiers .aux des deux compilations. Aucun décalage uniforme n'est supposé : chaque
numéro est lu dans la source compilée. Recense aussi les numéros codés en dur dans le manuscrit FR
(« Ann. D.3 », « Proposition E.12 »…) qui ne passent pas par \\ref.

Usage (racine du dépôt IWS) :
  python3 -I audits/CS/CS3/scripts/correspondance_cs3.py AUX_AVANT AUX_APRES [SORTIE.csv]
où AUX_AVANT est le main.aux d'une compilation de `git archive f197838 Volume_I` et AUX_APRES celui
de la version courante (même chaîne : pdflatex, bibtex, pdflatex x3, sans _EN_).
Le contrôle analogue pour l'ensemble du volume I est prévu en CS6 (A-CS-27).
"""
import csv
import glob
import re
import sys

NEWLABEL = re.compile(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}')


def lire(aux):
    out = {}
    for line in open(aux, encoding='utf-8', errors='replace'):
        m = NEWLABEL.match(line)
        if m and not m.group(1).endswith('@cref'):
            out[m.group(1)] = m.group(2)
    return out


def main():
    avant, apres = lire(sys.argv[1]), lire(sys.argv[2])
    sortie = sys.argv[3] if len(sys.argv) > 3 else None
    lignes = []
    for lab in sorted(set(avant) | set(apres)):
        a, b = avant.get(lab), apres.get(lab)
        etat = 'nouveau' if a is None else 'disparu' if b is None else 'inchangé' if a == b else 'renuméroté'
        lignes.append((lab, a or '', b or '', etat))
    cpt = {}
    for l in lignes:
        cpt[l[3]] = cpt.get(l[3], 0) + 1
    print('labels : %d ; %s' % (len(lignes), cpt))
    for l in lignes:
        if l[3] in ('renuméroté', 'nouveau', 'disparu'):
            print('  %-10s %-48s %-8s -> %s' % (l[3], l[0], l[1], l[2]))
    # numéros codés en dur dans le manuscrit FR (hors \ref, \label)
    fr = sorted(glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex'))
    motif = re.compile(r'(?<![\w{:.-])(?:Ann\.|Annexe|Prop\.|Proposition|Lemme|Corollaire|Définition|section|§)'
                       r'~?\s*([A-L]\.\d+(?:\.\d+)?)\b')
    durs = []
    for f in fr:
        for i, line in enumerate(open(f, encoding='utf-8'), 1):
            for m in motif.finditer(line):
                durs.append((f, i, m.group(0)))
    print('numéros codés en dur (FR) : %d' % len(durs))
    for d in durs:
        print('  %s:%d  %s' % d)
    if sortie:
        with open(sortie, 'w', encoding='utf-8', newline='') as fh:
            w = csv.writer(fh, quoting=csv.QUOTE_ALL)
            w.writerow(['label', 'numero_fin_CS2', 'numero_CS3', 'etat'])
            w.writerows(lignes)


if __name__ == '__main__':
    main()
