#!/usr/bin/env python3
"""CS7a — analyse des changements G0 du français (g0-baseline → iws-notations-v1.0) et de leur report dans
l'anglais (version de travail Volume_I/_EN_, partant de e6d9c77).

Pour chaque fichier, les lignes FR g0 et FR v1.0 sont alignées (difflib, lignes brutes) ; chaque bloc modifié
(« hunk ») est rattaché aux sites G0 (CS0_ecarts_EN_sites.csv, ligne_base_G0) et aux lignes anglaises par
l'alignement des squelettes (comparaison_historique.squelette). Un hunk est « notationnel » si le texte hors
mathématiques est inchangé ligne à ligne (même nombre de lignes) ; ses changements de jetons sont alors reportés
dans la ligne anglaise alignée par alignement de jetons (difflib) : un changement n'est appliqué que si tous les
jetons FR modifiés appartiennent à un bloc égal de l'alignement FR/EN. Contrôle : le squelette mathématique de la
ligne anglaise obtenue doit égaler celui de la ligne FR v1.0. Les autres hunks sont « rédactionnels » (traduction
manuelle, journalisée).
Usage : python3 -I audits/CS/CS7/CS7a/scripts/cs7a_analyse.py SORTIE.csv     (racine du dépôt ; lecture seule)
L'application est faite par cs7a_appliquer.py.
"""
import collections
import csv
import difflib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'CS7_0', 'scripts'))
from comparaison_historique import DISPLAY, FICHIERS, MATH, norm_math, squelette  # noqa: E402

G0, V1, EN0 = 'g0-baseline', 'iws-notations-v1.0', 'e6d9c77'
# sites dont ligne_base_G0 ne désigne pas la ligne de g0-baseline (numérotation d'un état intermédiaire de G0,
# relevée en CS7a) ; rattachés par contenu
DECALES = {'A15-E06', 'H816-E01', 'H816-E02', 'H816-E03', 'L1-E14', 'L1-R300', 'L4-E09', 'L5-E21'}
# rattachements explicites, vérifiés à la lecture (fichier, première ligne g0 du hunk ou ligne d'insertion)
FORCES = {'L1-R300': ('main.tex', 170), 'H816-E02': ('Annexes/IWS_ANNEXE_H.tex', 799),
          'L5-E21': ('Annexes/IWS_ANNEXE_H.tex', 842), 'A15-E07': ('Annexes/IWS_ANNEXE_D.tex', 2015)}
TOK = re.compile(r'\\[A-Za-z]+|\\.|[A-Za-zÀ-ÿ’\']+|\d+|\s+|\S')


def show(rev, p):
    return subprocess.run(['git', 'show', '%s:%s' % (rev, p)], capture_output=True, text=True,
                          check=True).stdout.split('\n')


def hors_math(l):
    return re.sub(r'\s+', ' ', MATH.sub('\x00', l)).strip()


def segs(l):
    s = [norm_math(next(g for g in m.groups() if g is not None)) for m in MATH.finditer(l)]
    return s


def sk_math(l, affichage):
    """Squelette mathématique d'une ligne : segments délimités (ligne entière dans un affichage), normalisés, et
    suite de leurs jetons non blancs hors \\text (détecte une commande collée à la lettre suivante)."""
    s = [norm_math(re.sub(r'(?<!\\)%.*', '', l))] if affichage else segs(l)
    brut = [re.sub(r'(?<!\\)%.*', '', l)] if affichage else [
        next(g for g in m.groups() if g is not None) for m in MATH.finditer(l)]
    brut = [re.sub(r'(?<=\d),(?=\d)', '.', b.replace('{,}', '.')) for b in brut]   # séparateur décimal
    jt = [[x for x in TOK.findall(re.sub(r'\\(?:text|mbox|textrm|textup)\{[^}]*\}', ' ', b)) if not x.isspace()]
          for b in brut]
    return s, jt


def alignement(a, b):
    sm = difflib.SequenceMatcher(None, squelette(a), squelette(b), autojunk=False)
    m = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        for i in range(i1, i2):
            m[i] = j1 + (i - i1) if tag == 'equal' else None
    return m


def dans_affichage(lignes):
    """Indicateur par ligne : intérieur d'un affichage multiligne (\\[ … \\] ou environnement)."""
    sk = squelette(lignes)
    out, dedans = [], False
    for l, s in zip(lignes, sk):
        ouv = any(t.startswith('begin:') and (t[6:] in DISPLAY or t[6:] == '\\[') for t in s)
        ferm = any(t.startswith('end:') and t[4:] in DISPLAY for t in s)
        out.append(dedans or ouv)
        if ouv:
            dedans = True
        if ferm or ('\\]' in l and dedans and not ouv):
            dedans = False
    return out


def jetons(l):
    """Jetons non blancs, chacun avec le blanc qui le précède et sa position dans la liste complète."""
    tous = TOK.findall(l)
    out, blanc = [], ''
    for k, x in enumerate(tous):
        if x.isspace():
            blanc += x
        else:
            out.append((x, blanc, k))
            blanc = ''
    return tous, out


def reporter(fr_av, fr_ap, en):
    """Reporte dans en les changements de jetons fr_av → fr_ap ; None si non sûr.

    Comparaison sur les jetons non blancs. Un jeton FR modifié n'est reporté que s'il appartient à un bloc égal
    de l'alignement FR/EN (jetons non blancs) ; le texte de remplacement est celui du français après, blancs
    internes compris ; les blancs anglais autour de la zone remplacée sont conservés.
    """
    _, a = jetons(fr_av)
    _, p = jetons(fr_ap)
    te, e = jetons(en)
    carte = {}
    for blk in difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in e], autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            carte[blk.a + k] = blk.b + k
    rempl = []   # (début, fin) en indices de la liste complète anglaise, texte
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in p],
                                                       autojunk=False).get_opcodes():
        if tag == 'equal':
            continue
        texte = ''.join((x[1] if n else '') + x[0] for n, x in enumerate(p[j1:j2]))
        if i2 > i1:
            if any(i not in carte for i in range(i1, i2)):
                return None
            ie = [carte[i] for i in range(i1, i2)]
            if ie != list(range(ie[0], ie[0] + len(ie))):
                return None
            rempl.append((e[ie[0]][2], e[ie[-1]][2] + 1, texte))
        else:
            if i1 == 0 or (i1 - 1) not in carte:
                return None
            pos = e[carte[i1 - 1]][2] + 1
            # blanc de tête : celui du français après ; blanc de queue : celui qui sépare, en français après, le
            # texte inséré du jeton suivant, si l'anglais n'a pas déjà un blanc à cet endroit
            queue = p[j2][1] if j2 < len(p) and not (pos < len(te) and te[pos].isspace()) else ''
            rempl.append((pos, pos, p[j1][1] + texte + queue))
    out = list(te)
    for d, f, txt in sorted(rempl, reverse=True):
        out[d:f] = [txt]
    return ''.join(out)


def analyser():
    """Renvoie (hunks, auto, sites) ; auto[fichier] = {indice EN (0) : ligne reportée}."""
    with open('audits/CS/CS0/CS0_ecarts_EN_sites.csv', encoding='utf-8') as fh:
        sites = list(csv.DictReader(fh))
    par_fichier = collections.defaultdict(list)
    for s in sites:   # étendue du site : lignes de 'avant' (1-indexées, bornes incluses)
        d = int(s['ligne_base_G0'])
        par_fichier[s['fichier_FR'].replace('Volume_I/', '')].append((d, d + s['avant'].count('\n'), s))
    rows, couverts, auto = [], set(), {}
    for f in FICHIERS:
        a, b = show(G0, 'Volume_I/' + f), show(V1, 'Volume_I/' + f)
        en0 = show(EN0, 'Volume_I/_EN_/' + f)
        auto[f] = {}
        m = alignement(a, en0)
        aff_a, aff_b = dans_affichage(a), dans_affichage(b)
        for n, (tag, i1, i2, j1, j2) in enumerate(difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()):
            if tag == 'equal':
                continue
            # hunk : lignes FR g0 i1+1 … i2 (insertion : entre i1 et i1+1) ; rattachement par recouvrement d'étendue
            lo, hi = (i1 + 1, i2) if i2 > i1 else (i1, i1 + 1)
            hs = [s for d, e, s in par_fichier[f] if d <= hi and e >= lo]
            # repli : sites dont la numérotation CS0 est décalée (état intermédiaire de G0) — rattachement par
            # contenu (ligne distinctive de 'avant' présente dans le hunk), à 60 lignes au plus
            for d, e, s in par_fichier[f]:
                if s in hs or s['id_site_G0'] not in DECALES:
                    continue
                cles = [x.strip() for x in s['avant'].split('\n') if len(x.strip()) > 12]
                bloc = '\n'.join(a[i1:i2]) + '\n' + '\n'.join(b[j1:j2])
                if abs(d - lo) <= 60 and cles and any(c in bloc for c in cles):
                    hs.append(s)
            for d, e, s in par_fichier[f]:
                if FORCES.get(s['id_site_G0']) == (f, lo) and s not in hs:
                    hs.append(s)
            for s in hs:
                couverts.add(s['id_site_G0'])
            ens = [m.get(i) for i in range(i1, i2)]
            notationnel = (tag == 'replace' and i2 - i1 == j2 - j1
                           and all(hors_math(a[i1 + k]) == hors_math(b[j1 + k]) or aff_a[i1 + k]
                                   for k in range(i2 - i1)))
            statut, detail = 'rédactionnel', ''
            reportable = notationnel and hs and all(s['type'] == 'substitution' for s in hs)
            if notationnel and not reportable:
                statut = 'notationnel hors substitution (manuel)'
            if reportable:
                res = []
                for k in range(i2 - i1):
                    ie = ens[k]
                    if ie is None:
                        res.append(None)
                        continue
                    nouv = reporter(a[i1 + k], b[j1 + k], en0[ie])
                    ok = nouv is not None and sk_math(nouv, aff_a[i1 + k]) == sk_math(b[j1 + k], aff_b[j1 + k])
                    res.append((ie, nouv) if ok else None)
                if all(r is not None for r in res):
                    statut = 'notationnel appliqué'
                    for ie, nouv in res:
                        auto[f][ie] = nouv
                    detail = ' | '.join(str(ie + 1) for ie, _ in res)
                else:
                    statut = 'notationnel à traiter manuellement'
                    detail = ' | '.join('%s:%s' % (ens[k] + 1 if ens[k] is not None else '?',
                                                    'ok' if r else 'échec') for k, r in enumerate(res))
            rows.append(dict(fichier=f, hunk=n, tag=tag, sites_liste=hs, lignes_FR_g0='%d-%d' % (i1 + 1, i2),
                             lignes_FR_v1='%d-%d' % (j1 + 1, j2),
                             lignes_EN=','.join(str(x + 1) if x is not None else '?' for x in ens),
                             sites=';'.join(s['id_site_G0'] for s in hs),
                             types=';'.join(sorted({s['type'] for s in hs})), statut=statut, detail=detail,
                             FR_avant='\n'.join(a[i1:i2]), FR_apres='\n'.join(b[j1:j2])))
    return rows, auto, sites, couverts


def main(sortie):
    rows, auto, sites, couverts = analyser()
    with open(sortie, 'w', encoding='utf-8', newline='') as fh:
        champs = [k for k in rows[0] if k != 'sites_liste']
        w = csv.DictWriter(fh, fieldnames=champs, quoting=csv.QUOTE_ALL, extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
    print('hunks : %d ; %s' % (len(rows), dict(collections.Counter(r['statut'] for r in rows))))
    print('hunks sans site : %d' % sum(1 for r in rows if not r['sites']))
    print('sites couverts par un hunk : %d / %d ; non couverts : %s' % (
        len(couverts), len(sites), sorted({s['id_site_G0'] for s in sites} - couverts)[:20]))
    print('par statut et type de site : %s' % dict(collections.Counter((r['statut'], r['types']) for r in rows)))


if __name__ == '__main__':
    main(sys.argv[1])
