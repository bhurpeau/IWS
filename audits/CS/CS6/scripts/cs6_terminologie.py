#!/usr/bin/env python3
"""CS6.1 — harmonisation terminologique et typographique de la version française (volume I).

T1 (A-CS-34) « Appendice » → « Annexe » dans les annexes H–L, avec les accords (annexe est féminin) ;
   chaque forme est listée avec son nombre attendu d'occurrences ; aucun label ni renvoi touché.
T2 espace insécable entre « Tome(s) » / « Annexe(s) » et le numéro ou la lettre qui suit
   (« Tome~II », « Annexe~G ») dans le texte courant ; préambule de main.tex exclu.
Idempotent : une seconde exécution ne trouve plus rien à remplacer et le signale.
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS6/scripts/cs6_terminologie.py [--appliquer]
"""
import glob
import re
import sys
from pathlib import Path

A = 'Volume_I/Annexes/IWS_ANNEXE_'
T1 = [  # (fichier, ancien, nouveau, occurrences attendues)
    (A + 'H.tex', "Dans tout l'appendice", "Dans toute l'annexe", 1),
    (A + 'H.tex', "à la fin de l'appendice", "à la fin de l'annexe", 1),
    (A + 'K.tex', 'du présent appendice', 'de la présente annexe', 1),
    (A + 'I.tex', "l'Appendice~H : celui-ci traitait", "l'Annexe~H : celle-ci traitait", 1),
    (A + 'J.tex', r'\text{Appendice G', r'\text{Annexe~G', 1),
    (A + 'J.tex', r'\text{Appendices H--I', r'\text{Annexes~H--I', 1),
    (A + 'L.tex', '(Appendice~G)', '(Annexe~G)', 1),
    (A + 'L.tex', 'déclaré, Appendice~G)', 'déclaré, Annexe~G)', 1),
    (A + 'L.tex', 'Les Appendices G à\nK', 'Les Annexes~G à~K', 1),
    (A + 'L.tex', 'Appendices H, I et K', 'Annexes~H, I et~K', 1),
    (A + 'L.tex', 'Les Appendices H à K', 'Les Annexes~H à~K', 1),
    (A + 'K.tex', 'les Appendices G et H', 'les Annexes~G et~H', 1),
]
# formes régulières « l'Appendice X » / « l'Appendice~X » / « l'Appendice~\ref »
T1_REG = (re.compile(r"l'Appendice(?:~| )(?=[A-L]\b|\\ref)"), "l'Annexe~")
# TABLE_ENONCES.tex est exclue : la table reste inchangée à l'octet (contrôles C3 de CS1 à CS5)
FR = sorted(f for f in glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex')
            if not f.endswith('TABLE_ENONCES.tex'))
T2 = [(re.compile(r'\bTomes ([IV]+) et ([IV]+)\b'), r'Tomes~\1 et~\2'),
      (re.compile(r'\bTome ([IV]+)\b'), r'Tome~\1'),
      (re.compile(r'\b(Annexes?) ([A-L])\b'), r'\1~\2')]
PREAMBULE_MAIN = 139   # lignes 1–139 de main.tex : préambule et commandes (\tome, \l@tome…)


def traiter(appliquer):
    ok, total = True, {'T1': 0, 'T1reg': 0, 'T2': 0}
    textes = {f: Path(f).read_text(encoding='utf-8') for f in FR}
    for f, a, n, k in T1:
        c = textes[f].count(a)
        if c == 0 and textes[f].count(n) >= k:
            continue
        if c != k:
            print('T1 %s : %r — %d occurrence(s), %d attendue(s) — ÉCHEC' % (f, a, c, k)); ok = False; continue
        textes[f] = textes[f].replace(a, n); total['T1'] += c
    for f in FR:
        textes[f], c = T1_REG[0].subn(T1_REG[1], textes[f]); total['T1reg'] += c
        lignes = textes[f].split('\n')
        debut = PREAMBULE_MAIN if f.endswith('main.tex') else 0
        for i in range(debut, len(lignes)):
            if '\\label' in lignes[i] and not re.sub(r'\\label\{[^}]*\}', '', lignes[i]).strip():
                continue
            for pat, rep in T2:
                lignes[i], c = pat.subn(rep, lignes[i]); total['T2'] += c
        textes[f] = '\n'.join(lignes)
    reste = sum(len(re.findall(r'[Aa]ppendice', textes[f])) for f in FR if '/Annexes/' in f)
    print('T1 formes listées : %d ; T1 « l\'Appendice X » : %d ; T2 insécables : %d ; « appendice » restants : %d'
          % (total['T1'], total['T1reg'], total['T2'], reste))
    ok &= reste == 0
    if ok and appliquer:
        for f, t in textes.items():
            if t != Path(f).read_text(encoding='utf-8'):
                Path(f).write_text(t, encoding='utf-8')
        print('écrit')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(traiter('--appliquer' in sys.argv))
