#!/usr/bin/env python3
"""CS7.0 — correspondance de JOURNAL_FR.csv (CS1 à CS6) avec la version anglaise historique (préparation de CS7b).

Pour chaque ligne du journal (identifiants et commit_FR conservés) : site anglais par le label (la colonne
`label` fait foi ; label présent dans _EN_ à e6d9c77 ou non ; à défaut, label français précédent présent dans
l'anglais, lu dans l'état français de référence iws-volI-fr-cs6), ligne anglaise du label, et catégorie CS7b :
  sans objet pour l'anglais   typographie française (espaces insécables), etat_EN « sans objet » ;
  déjà couverte               le changement est déjà présent dans l'anglais : terminologie « Annexe » (l'anglais
                              emploie déjà « Appendix », vérifié par décompte) ;
  à harmoniser scientifiquement   traduction_requise scientifique ou notationnelle (corrections, hypothèses,
                              définitions, statuts, valeurs, portée, enrichissements, registre) ;
  à traduire                  report éditorial (renvois, en-têtes, bibliographie, style, note) sans contenu
                              scientifique propre ;
  nécessitant un arbitrage    changement dont la traduction suppose un choix terminologique non fixé par le
                              glossaire provisoire (CS7_0_glossaire.md, termes « à arbitrer »).
Indicateur « nouveaux segments mathématiques déjà présents dans l'anglais » : segments mathématiques du texte après
absents du texte avant ; s'ils figurent tous dans la section anglaise du label, la ligne est signalée pour examen
(couverture possible), sans changement de catégorie.
Usage : python3 -I audits/CS/CS7/CS7_0/scripts/correspondance_journal.py SORTIE.csv
"""
import collections
import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comparaison_historique import MATH, norm_math  # noqa: E402

EN_REV, FR_REF = 'e6d9c77', 'iws-volI-fr-cs6'
LAB = re.compile(r'\\(?:label|resultstep)\{([^}]*)\}|\\resultheading\{[^}]*\}\{([^}]*)\}')
# lignes dont la traduction dépend d'un terme « à arbitrer » du glossaire provisoire
ARBITRAGE = {'CS4-III-02': 'θ : phase intermédiaire / horloge intermédiaire (A-CS-33) — terme anglais à fixer',
             'CS4-III-03': 'θ : phase intermédiaire (A-CS-33) — terme anglais à fixer'}


def show(rev, path):
    r = subprocess.run(['git', 'show', '%s:%s' % (rev, path)], capture_output=True, text=True)
    return r.stdout.splitlines() if r.returncode == 0 else None


def labels(lignes):
    out = []
    for i, l in enumerate(lignes):
        for m in LAB.finditer(l):
            out.append((m.group(1) or m.group(2), i))
    return out


def maths(txt):
    return {norm_math(next(g for g in m.groups() if g is not None)) for m in MATH.finditer(txt or '')}


def categorie(r):
    n, t = r['nature'], r['traduction_requise']
    if r['etat_EN'] == 'sans objet':
        return 'sans objet pour l\'anglais', 'typographie française'
    if r['id_mod'] in ARBITRAGE:
        return 'nécessitant un arbitrage', ARBITRAGE[r['id_mod']]
    if r['id_mod'].startswith('CS6-TERM'):
        return 'déjà couverte', 'l\'anglais emploie « Appendix » (A-CS-34 ; « Appendix » retenu pour CS7)'
    if t.startswith('aucune') or r['id_mod'].startswith(('CS6-BIB-02', 'CS6-BIB-03', 'CS6-TAB', 'CS6-TYPO-ENTETE')):
        return 'à traduire', 'report éditorial sans contenu scientifique (%s)' % n
    if 'scientifique' in t or 'notation' in t:
        return 'à harmoniser scientifiquement', n
    return 'à traduire', n


def main(sortie):
    with open('audits/CS/JOURNAL_FR.csv', encoding='utf-8') as fh:
        jl = list(csv.DictReader(fh))
    cache = {}
    rows = []
    n_appendix = n_annex = 0
    for f in subprocess.run(['git', 'ls-tree', '-r', '--name-only', EN_REV, '--', 'Volume_I/_EN_'], capture_output=True,
                            text=True).stdout.split():
        if f.endswith('.tex'):
            txt = '\n'.join(show(EN_REV, f))
            n_appendix += len(re.findall(r'\bAppendi(?:x|ces)\b', txt))
            n_annex += len(re.findall(r'\bAnnex(?:es)?\b', re.sub(r'\\input\{[^}]*\}', '', txt)))
    for r in jl:
        f = r['fichier_FR']
        if f.startswith('Volume_I/'):
            fe = f.replace('Volume_I/', 'Volume_I/_EN_/')
            if fe not in cache:
                en = show(EN_REV, fe)
                frc = show(FR_REF, f)
                cache[fe] = (en, labels(en) if en else [], labels(frc) if frc else [])
            en, lab_en, lab_fr = cache[fe]
        else:
            fe, en, lab_en, lab_fr = '', None, [], []
        lab = r['label'].strip().split(' ; ')[0]
        d_en = dict(lab_en)
        refl = [i for i, l in enumerate(en or []) if '\\ref{%s}' % lab in l]
        if en is not None and lab == 'multiple':
            site, ligne, etat = 'sites multiples', '', 'ligne agrégée : sites multiples du fichier'
        elif en is not None and lab.startswith('sans label'):
            site, ligne, etat = 'fichier', '', 'passage sans label (préambule, chapitre non étiqueté, bibliographie)'
        elif en is not None and lab not in d_en and refl:
            site, ligne, etat = lab, refl[0] + 1, 'renvoi présent (ligne de table ou de renvoi)'
        elif en is None:
            site, ligne, etat = ('registre notationnel commun' if not fe else 'fichier absent de l\'anglais'), '', \
                ('sans site anglais (registre notationnel)' if not fe else 'fichier nouveau, absent de l\'anglais')
        elif lab in d_en:
            site, ligne, etat = lab, d_en[lab] + 1, 'label présent'
        else:
            prec = ''
            ordre = [x for x, _ in lab_fr]
            if lab in ordre:
                for x in reversed(ordre[:ordre.index(lab)]):
                    if x in d_en:
                        prec = x
                        break
            site = prec
            ligne = d_en[prec] + 1 if prec else ''
            etat = ('label absent de l\'anglais historique (ajout CS) ; site à créer après %s' % prec if prec
                    else 'label non résolu (%s)' % (lab or 'vide'))
        cat, precision = categorie(r)
        nouveaux = maths(r['texte_apres']) - maths(r['texte_avant'])
        couv = ''
        if nouveaux and en is not None and isinstance(ligne, int):
            fin = next((i for x, i in lab_en if i > ligne), len(en))
            sect = maths('\n'.join(en[ligne - 1:fin]))
            couv = 'oui (à examiner)' if nouveaux <= sect else 'non'
        rows.append(dict(id_mod=r['id_mod'], id_cs0=r['id_cs0'], commit_FR=r['commit_FR'], fichier_FR=f,
                         label=lab, nature=r['nature'], categorie_CS7b=cat, precision=precision,
                         fichier_EN=fe, site_EN=site, ligne_label_EN=ligne, etat_site_EN=etat,
                         nouveaux_segments_math_deja_dans_EN=couv, traduction_requise=r['traduction_requise'],
                         etat_EN=r['etat_EN']))
    with open(sortie, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)
    print('lignes du journal : %d' % len(rows))
    print('catégories : %s' % dict(collections.Counter(x['categorie_CS7b'] for x in rows)))
    print('par chantier : %s' % dict(collections.Counter((x['id_mod'].split('-')[0], x['categorie_CS7b']) for x in rows)))
    print('sites : %s' % dict(collections.Counter(x['etat_site_EN'].split(' ;')[0].split(' (')[0] for x in rows)))
    print('couverture possible (segments nouveaux déjà dans l\'anglais) : %d'
          % sum(x['nouveaux_segments_math_deja_dans_EN'].startswith('oui') for x in rows))
    print('anglais historique : « Appendix/Appendices » %d ; « Annex(es) » %d' % (n_appendix, n_annex))


if __name__ == '__main__':
    main(sys.argv[1])
