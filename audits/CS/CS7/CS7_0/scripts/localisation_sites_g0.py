#!/usr/bin/env python3
"""CS7.0 — localisation anglaise effective des 755 sites G0 du volume I (préparation de CS7a).

Entrée : audits/CS/CS0/CS0_ecarts_EN_sites.csv (sites G0, ligne dans g0-baseline). La version anglaise historique
(e6d9c77, _EN_) est alignée ligne à ligne sur g0-baseline par les squelettes de comparaison_historique.py ; chaque
site reçoit sa ligne anglaise, le label anglais qui la précède et un statut :
  substitution : « localisé » si la forme remplacée figure sur la ligne anglaise alignée avec le même nombre
                 d'occurrences que sur la ligne française ; « localisé (±k) » si elle figure à k lignes au plus (k ≤ 3) ;
                 « à examiner » sinon ;
  rédactionnel : « localisé par alignement » si les segments mathématiques du passage français se retrouvent
                 dans le passage anglais aligné, « à examiner » sinon (le texte est à traduire, non à remplacer).
Nature CS7a : correction scientifique historique (décisions A-G02-14, -15, -16), intervention rédactionnelle,
substitution notationnelle. Polysémie : forme remplacée présente parmi les symboles d'une collision du catalogue
(notations/collisions.yaml, lecture textuelle) ; occurrences anglaises de la forme dans le fichier non visées par un
site (à ne pas remplacer). Aucun fichier anglais n'est modifié.
Usage : python3 -I audits/CS/CS7/CS7_0/scripts/localisation_sites_g0.py SORTIE.csv
"""
import collections
import csv
import difflib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comparaison_historique import EN_REV, FR_REV, MATH, git_lines, norm_math, squelette  # noqa: E402

SITES = 'audits/CS/CS0/CS0_ecarts_EN_sites.csv'
LAB = re.compile(r'\\(?:label|resultstep)\{([^}]*)\}|\\resultheading\{[^}]*\}\{([^}]*)\}')
SCIENT = ('A-G02-14', 'A-G02-15', 'A-G02-16')


def correspondance(fr, en):
    sm = difflib.SequenceMatcher(None, squelette(fr), squelette(en), autojunk=False)
    m = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        for i in range(i1, i2):
            m[i] = j1 + (i - i1) if tag == 'equal' else min(j1 + (i - i1) * max(j2 - j1, 1) // max(i2 - i1, 1),
                                                             max(j2 - 1, j1))
    return m


def label_avant(lignes, j):
    for k in range(min(j, len(lignes) - 1), -1, -1):
        ms = [x for x in LAB.finditer(lignes[k])]
        if ms:
            return ms[-1].group(1) or ms[-1].group(2)
    return ''


def compte(ligne, forme):
    """Occurrences de la forme dans les segments mathématiques de la ligne, avec frontière de symbole (une lettre
    isolée n'est pas comptée à l'intérieur d'un mot ou d'une commande). Une ligne sans délimiteur, intérieure à un
    affichage, est traitée comme mathématique."""
    segs = [next(g for g in m.groups() if g is not None) for m in MATH.finditer(ligne)] or [ligne]
    motif = re.escape(forme)
    if re.fullmatch(r'[A-Za-z]', forme):
        motif = r'(?<![A-Za-z\\])' + motif + r'(?![A-Za-z])'
    elif re.fullmatch(r'\\[A-Za-z]+', forme):
        motif = motif + r'(?![A-Za-z])'
    return sum(len(re.findall(motif, s)) for s in segs)


def maths(txt):
    return {norm_math(next(g for g in m.groups() if g is not None)) for m in MATH.finditer(txt)}


def main(sortie):
    with open(SITES, encoding='utf-8') as fh:
        sites = list(csv.DictReader(fh))
    with open('notations/collisions.yaml', encoding='utf-8') as fh:
        col = fh.read()
    symboles = set()
    for liste in re.findall(r"symboles:\s*\[(.*?)\]", col):
        for it in re.findall(r"'((?:[^']|'')*)'", liste):
            symboles.add(it.replace("''", "'").split(' (')[0].strip())
    cache, rows = {}, []
    par_fichier = collections.Counter((s['fichier_FR'], s['avant']) for s in sites if s['type'] == 'substitution')
    for s in sites:
        f = s['fichier_FR'].replace('Volume_I/', '')
        if f not in cache:
            fr, en = git_lines(FR_REV, 'Volume_I/' + f), git_lines(EN_REV, 'Volume_I/_EN_/' + f)
            cache[f] = (fr, en, correspondance(fr, en), '\n'.join(en))
        fr, en, m, en_txt = cache[f]
        i = int(s['ligne_base_G0']) - 1
        j = m.get(i, i)
        av = s['avant']
        nlig = av.count('\n') + 1
        if s['type'] == 'substitution':
            nf = compte(fr[i], av)
            statut = 'à examiner'
            for k in range(0, 4):
                cands = [x for x in {j - k, j + k} if 0 <= x < len(en)]
                hit = [x for x in cands if compte(en[x], av) >= max(nf, 1) if k > 0 or compte(en[x], av) == nf]
                if hit:
                    j = hit[0]
                    statut = 'localisé' if k == 0 else 'localisé (±%d)' % k
                    break
            occ_en = compte(en[j], av) if 0 <= j < len(en) else 0
            extrait = en[j] if 0 <= j < len(en) else ''
            total_en = sum(compte(l, av) for l in en)
            non_vises = total_en - par_fichier[(s['fichier_FR'], av)]
        else:
            nf = occ_en = ''
            bloc_fr = '\n'.join(fr[i:i + nlig + 1])
            bloc_en = '\n'.join(en[max(j - 1, 0):j + nlig + 2])
            mf, me = maths(bloc_fr), maths(bloc_en)
            statut = 'localisé par alignement' if mf <= me else 'à examiner'
            extrait = '\n'.join(en[j:j + nlig])
            total_en = non_vises = ''
        scient = any(d in s['decisions_G0'] for d in SCIENT)
        nature = ('correction scientifique historique' if scient else
                  'intervention rédactionnelle' if s['type'] == 'redactionnel' else 'substitution notationnelle')
        poly = 'oui' if s['type'] == 'substitution' and av.strip() in symboles else 'non'
        rows.append(dict(id_site_G0=s['id_site_G0'], lot=s['lot'], type=s['type'], nature_CS7a=nature,
                         decisions_G0=s['decisions_G0'], fichier_EN='Volume_I/_EN_/' + f,
                         ligne_FR_g0=i + 1, ligne_EN=j + 1, label_EN=label_avant(en, j), statut=statut,
                         occ_avant_ligne_FR=nf, occ_avant_ligne_EN=occ_en, occ_avant_fichier_EN=total_en,
                         occ_EN_non_visees=non_vises, collision_catalogue=poly, avant=av, apres=s['apres'],
                         extrait_EN=extrait[:500]))
    with open(sortie, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)
    print('sites : %d' % len(rows))
    print('statuts : %s' % dict(collections.Counter((r['type'], r['statut']) for r in rows)))
    print('nature CS7a : %s' % dict(collections.Counter(r['nature_CS7a'] for r in rows)))
    print('substitutions dont la forme est dans le catalogue des collisions : %d'
          % sum(r['collision_catalogue'] == 'oui' for r in rows))
    mot = {(r['fichier_EN'], r['avant']): r['occ_EN_non_visees'] for r in rows if r['type'] == 'substitution'}
    print('couples (fichier, forme) : %d ; avec occurrences anglaises non visées : %d (total %d)'
          % (len(mot), sum(1 for v in mot.values() if v > 0), sum(v for v in mot.values() if v > 0)))


if __name__ == '__main__':
    main(sys.argv[1])
