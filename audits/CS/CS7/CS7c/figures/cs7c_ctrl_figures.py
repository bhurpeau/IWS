#!/usr/bin/env python3
"""CS7c.3 — contrôles de fidélité des figures anglaises.

Tome III : le rendu FR produit par cs7c_figures_III.py est identique, pixel pour pixel, aux PNG originaux ; les
PNG anglais sont produits par le même code et les mêmes données, seuls les libellés changent.
Tome II : (a) le flux de contenu réduit est le flux original privé exactement des blocs retirés (vérifié à la
génération) ; (b) les rasters à 300 dpi de l'original et du PDF réduit ne diffèrent qu'à l'intérieur des boîtes
des mots français retirés (pdftotext -bbox, élargies de 1 pt) ; (c) la page anglaise a la taille de l'originale.
Originaux : empreintes égales à celles du manifeste G0.
Tome II, contrôle final sur les PDF anglais définitifs (A-CS-57), distinct du contrôle (b) des PDF intermédiaires :
(d) dessin : aucun pixel d'encre du PDF réduit (courbes, axes, graduations, annotations) n'est modifié par la pose
des libellés anglais, à 300 dpi ; (e) graduations et annotations mathématiques : chaque mot non français de
l'original est présent dans le PDF anglais à la même position (pdftotext -bbox, tolérance 0,05 pt) ; (f) libellés :
distance minimale entre l'encre des libellés anglais et l'encre du dessin, et absence de chevauchement entre
libellés (boîtes pdftotext réduites à la hauteur d'x, 0,3 à 0,7 de la hauteur de boîte).
Usage : python3 -I cs7c_ctrl_figures.py ORIGINAUX RENDU_FR_III SORTIE_II SCRATCH
"""
import hashlib
import os
import re
import subprocess
import sys

from PIL import Image, ImageChops

G0 = {'figure_duree_appropriation.pdf': 'b785c204f5966c63878fbba3d237ab2fef6ecb68d05a310166e4333c7bd1ae01',
      'figure_frontiere_reponse.png': 'c22285ab19c8edd5bc8625d55e0609777a6a35bd50e966c1a7a5accc91920a85',
      'figure_raccord_frontiere.png': 'a24918f3ce4defa22a9e5be392f0437edd4b54a2fc4c1f26eaec45c29e4e27eb',
      'figure_separabilite_budgets.png': 'a112cd8b56dbbf7a0471d464400711691c8c4c50ce5e9497b105ff125a2b5041',
      'figure_trois_seuils.pdf': '7a7cd54a962d829133937373775d6706a85d1df010c1dbec1098acaba47b829e'}
MOTS = {'figure_trois_seuils.pdf': {'repos', 'stable', 'résistance', 'capture', 'possible', 'selon', 'le',
                                    'protocole', 'branche', 'résistante', 'instable'},
        'figure_duree_appropriation.pdf': {'prédiction', 'linéarisée', 'dyade', 'complète', 'durée', 'critique',
                                           'T', '*', '(g)', 'intensité', 'g'}}


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def taille(p):
    return [float(x) for x in re.search(r'Page size:\s+([\d.]+) x ([\d.]+)',
                                        subprocess.run(['pdfinfo', p], capture_output=True, text=True).stdout).groups()]


def main(orig, fr3, out2, tmp):
    ok = True
    for f, h in G0.items():
        e = sha(os.path.join(orig, f)) == h
        ok &= e
        print('original %-34s empreinte G0 : %s' % (f, e))
    for f in ('figure_separabilite_budgets.png', 'figure_frontiere_reponse.png', 'figure_raccord_frontiere.png'):
        a, b = Image.open(os.path.join(fr3, f)).convert('RGBA'), Image.open(os.path.join(orig, f)).convert('RGBA')
        e = a.size == b.size and ImageChops.difference(a, b).getbbox() is None
        ok &= e
        print('Tome III %-34s rendu FR identique pixel pour pixel : %s' % (f, e))
    k = 300 / 72
    for f in MOTS:
        o, r = os.path.join(orig, f), os.path.join(out2, f.replace('.pdf', '_sans_texte_fr.pdf'))
        bb = subprocess.run(['pdftotext', '-bbox', o, '-'], capture_output=True, text=True).stdout
        boites = [tuple(float(v) for v in m.groups()[:4]) for m in re.finditer(
            r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', bb)
            if m.group(5).replace('&lt;', '<') in MOTS[f]]
        ims = []
        for src, nom in ((o, 'o'), (r, 'r')):
            p = os.path.join(tmp, f + nom + '.png')
            subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-sDEVICE=png16m', '-r300', '-sOutputFile=' + p, src],
                           check=True)
            ims.append(Image.open(p).convert('RGB'))
        d = ImageChops.difference(*ims).convert('L')
        w, hh = d.size
        px = d.load()
        hors = 0
        for y in range(hh):
            for x in range(w):
                if px[x, y]:
                    X, Y = x / k, y / k
                    if not any(x0 - 1 <= X <= x1 + 1 and y0 - 1 <= Y <= y1 + 1 for x0, y0, x1, y1 in boites):
                        hors += 1
        to, te = taille(o), taille(os.path.join(out2, f))
        e = hors == 0 and all(abs(a - b) < 0.01 for a, b in zip(to, te))
        ok &= e
        print('Tome II  %-34s pixels modifiés hors des mots retirés : %d ; taille %s / %s : %s'
              % (f, hors, to, te, e))
    ok &= final_II(orig, out2, tmp)
    print('bilan figures :', 'conforme' if ok else 'NON CONFORME')


def mots(p):
    bb = subprocess.run(['pdftotext', '-bbox', p, '-'], capture_output=True, text=True).stdout
    return [(m.group(5).replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&'),
             tuple(float(v) for v in m.groups()[:4])) for m in re.finditer(
        r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', bb)]


def final_II(orig, out2, tmp):
    ok = True
    k = 300 / 72
    for f in MOTS:
        o, r, e = os.path.join(orig, f), os.path.join(out2, f.replace('.pdf', '_sans_texte_fr.pdf')), os.path.join(out2, f)
        ims = []
        for src, nom in ((r, 'r'), (e, 'e')):
            p = os.path.join(tmp, f + nom + '_fin.png')
            subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-sDEVICE=pnggray', '-r300', '-sOutputFile=' + p, src],
                           check=True)
            ims.append(Image.open(p).convert('L'))
        red, en = ims
        w, h = min(red.size[0], en.size[0]), min(red.size[1], en.size[1])
        pr, pe = red.load(), en.load()
        dessin_modifie, encre_en, encre_dessin = 0, [], set()
        for y in range(h):
            for x in range(w):
                if pr[x, y] < 200:
                    encre_dessin.add((x, y))
                    if pe[x, y] != pr[x, y]:
                        dessin_modifie += 1
                elif pe[x, y] < 200 and pe[x, y] != pr[x, y]:
                    encre_en.append((x, y))
        dmin = min((((x - a) ** 2 + (y - b) ** 2) ** 0.5
                    for x, y in encre_en for a in range(x - 12, x + 13) for b in range(y - 12, y + 13)
                    if (a, b) in encre_dessin), default=None)
        mo, me = mots(o), mots(e)
        fr = MOTS[f]
        gardes = [(t, b) for t, b in mo if t not in fr]
        manquants = [t for t, b in gardes if not any(t == t2 and all(abs(u - v) < 0.05 for u, v in zip(b, b2))
                                                     for t2, b2 in me)]
        nouveaux = [(t, b) for t, b in me if not any(t == t2 and all(abs(u - v) < 0.05 for u, v in zip(b, b2))
                                                    for t2, b2 in mo)]
        def coeur(b):
            if b[3] - b[1] > b[2] - b[0] and b[3] - b[1] > 20:   # texte vertical
                return (b[0] + 0.3 * (b[2] - b[0]), b[1], b[0] + 0.7 * (b[2] - b[0]), b[3])
            return (b[0], b[1] + 0.3 * (b[3] - b[1]), b[2], b[1] + 0.7 * (b[3] - b[1]))
        chev = [(a[0], c[0]) for i, a in enumerate(nouveaux) for c in nouveaux[i + 1:]
                if not (coeur(a[1])[2] <= coeur(c[1])[0] or coeur(c[1])[2] <= coeur(a[1])[0]
                        or coeur(a[1])[3] <= coeur(c[1])[1] or coeur(c[1])[3] <= coeur(a[1])[1])]
        e_ok = dessin_modifie == 0 and not manquants and not chev
        ok &= e_ok
        print('Tome II final %-30s pixels du dessin modifiés : %d ; graduations et annotations conservées : %d/%d ; '
              'libellés anglais : %s ; chevauchements : %s ; distance minimale libellé–dessin : %s : %s'
              % (f, dessin_modifie, len(gardes) - len(manquants), len(gardes), ' '.join(t for t, _ in nouveaux),
                 chev or 'aucun', 'non mesurée (> 12 px)' if dmin is None else '%.1f pt' % (dmin / k), e_ok))
    return ok


if __name__ == '__main__':
    main(*sys.argv[1:5])
