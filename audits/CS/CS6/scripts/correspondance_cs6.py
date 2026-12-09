#!/usr/bin/env python3
"""CS6.3 — correspondance des références numérotées sur l'ensemble du volume I (A-CS-27 étendu).

Lit les main.aux de compilations successives (même chaîne : pdflatex, bibtex, pdflatex ×2, sans _EN_)
et suit chaque label à travers les états. Aucun décalage n'est supposé : chaque numéro est lu dans la
source compilée. Chaque label reçoit un type d'après son ancre hyperref : « énoncé » (compteur partagé
des propositions, théorèmes, lemmes, corollaires, définitions), « équation », « figure », « structure »
(chapitre, section, sous-section, annexe), « autre ».
Sorties : CS6_correspondance_numeros.csv (un label par ligne, un numéro par état), et sur la sortie
standard : bilan, numéros partagés entre types dans l'état final (ambiguïtés d'un numéro codé en dur),
numéros codés en dur du manuscrit FR avec leur résolution dans l'état final et dans l'état pré-CS.
Usage (racine du dépôt IWS) :
  python3 -I audits/CS/CS6/scripts/correspondance_cs6.py ETAT=AUX [ETAT=AUX …] SORTIE.csv
le premier état étant l'état pré-CS et le dernier l'état courant.
"""
import collections
import csv
import glob
import re
import sys

NEWLABEL = re.compile(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}\{(.*)\}\{([^}]*)\}\{[^}]*\}\}\s*$')


def type_ancre(ancre):
    t = ancre.split('.')[0]
    return {'proposition': 'énoncé', 'equation': 'équation', 'figure': 'figure', 'table': 'tableau',
            'chapter': 'structure', 'chapter*': 'structure', 'section': 'structure', 'subsection': 'structure',
            'subsubsection': 'structure', 'appendix': 'structure', 'part': 'structure'}.get(t, 'autre')


def lire(aux):
    out = {}
    for line in open(aux, encoding='utf-8', errors='replace'):
        m = NEWLABEL.match(line)
        if m and not m.group(1).endswith('@cref'):
            out[m.group(1)] = (m.group(2), type_ancre(m.group(5)), m.group(3))
    return out


MOTIF_DUR = re.compile(
    r'(?<![\w{:.-])(Ann\.|Annexes?|Prop\.|Propositions?|Lemmes?|Corollaires?|Définitions?|Théorèmes?|'
    r'[Ss]ections?|[Ss]ous-sections?|[Cc]hapitres?|§|[Ff]igures?|[Éé]quations?|[Tt]ableaux?)'
    r'(?:~|\s)*\(?((?:[A-L]|\d+)(?:\.\d+)+|\d+)(?:--((?:[A-L]|\d+)(?:\.\d+)+))?\)?(?![\w}])')
REF = re.compile(r'([A-Za-zÀ-ÿ.§]+)?(?:~|\s)*\(?\\(?:eq)?ref\{([^}]*)\}')
MOTS = {'énoncé': {'proposition', 'propositions', 'théorème', 'théorèmes', 'lemme', 'lemmes', 'corollaire',
                   'corollaires', 'définition', 'définitions', 'prop.'},
        'structure': {'section', 'sections', 'sous-section', 'chapitre', 'chapitres', 'annexe', 'annexes', '§',
                      'appendice', 'partie'},
        'équation': {'équation', 'équations', 'relation', 'formule', 'identité', 'inégalité'},
        'figure': {'figure', 'figures'}}
ATTENDU = {'Ann.': None, 'Annexe': None, 'Annexes': None, '§': None}


def main():
    *etats, sortie = sys.argv[1:]
    noms = [e.split('=', 1)[0] for e in etats]
    data = [lire(e.split('=', 1)[1]) for e in etats]
    labels = sorted(set().union(*data))
    lignes, cpt = [], collections.Counter()
    for lab in labels:
        nums = [d.get(lab, ('', '', ''))[0] for d in data]
        typ = next((d[lab][1] for d in reversed(data) if lab in d), '')
        presents = [n for n, d in zip(nums, data) if lab in d]
        if lab not in data[-1]:
            etat = 'disparu'
        elif lab not in data[0]:
            etat = 'nouveau depuis %s' % noms[next(i for i, d in enumerate(data) if lab in d)]
        elif len(set(presents)) == 1:
            etat = 'inchangé'
        else:
            etat = 'renuméroté'
        cpt[etat.split(' ')[0]] += 1
        lignes.append([lab, typ] + nums + [etat])
    with open(sortie, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, quoting=csv.QUOTE_ALL)
        w.writerow(['label', 'type'] + ['numero_' + n for n in noms] + ['etat'])
        w.writerows(lignes)
    print('labels : %d ; %s' % (len(lignes), dict(cpt)))
    print('types (état final) : %s' % dict(collections.Counter(v[1] for v in data[-1].values())))
    # numéros partagés entre labels de types différents (état final)
    par_num = collections.defaultdict(list)
    for lab, (num, typ, _) in data[-1].items():
        if num:
            par_num[num].append((typ, lab))
    partages = {n: v for n, v in par_num.items() if len({t for t, _ in v}) > 1}
    print('numéros partagés entre types dans l\'état final : %d' % len(partages))
    for n in sorted(partages, key=lambda s: [(c.isdigit(), int(c) if c.isdigit() else c) for c in re.split(r'\.', s)]):
        print('  %-8s %s' % (n, ' ; '.join('%s %s' % tl for tl in sorted(partages[n]))))
    # numéros codés en dur dans le manuscrit FR
    fr = sorted(glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex'))
    print('numéros codés en dur (FR, hors \\ref) :')
    n_dur = 0
    for f in fr:
        for i, line in enumerate(open(f, encoding='utf-8'), 1):
            if line.lstrip().startswith('%'):
                continue
            for m in MOTIF_DUR.finditer(line):
                if '.' not in m.group(2) and m.group(1) in ('Annexe', 'Annexes', 'Ann.'):
                    continue
                for num in [x for x in (m.group(2), m.group(3)) if x]:
                    n_dur += 1
                    fin = ' ; '.join('%s %s' % tl for tl in sorted(par_num.get(num, []))) or 'aucun label'
                    pre = ' ; '.join(sorted(l for l, v in data[0].items() if v[0] == num)) or 'aucun label'
                    print('  %s:%d  « %s » (%s)\n      final : %s\n      pré-CS : %s'
                          % (f.replace('Volume_I/', ''), i, m.group(0).strip(), num, fin, pre))
    print('total des numéros codés en dur : %d' % n_dur)
    # numéros nus de la colonne « Dépendances principales » de la table (aucun mot introducteur)
    print('numéros nus de la colonne des dépendances (TABLE_ENONCES.tex) :')
    n_nus, n_ok = 0, 0
    for i, line in enumerate(open('Volume_I/TABLE_ENONCES.tex', encoding='utf-8'), 1):
        if '&' not in line:
            continue
        cells = line.split('&')
        ligne_de = re.search(r'\\ref\{([^}]*)\}', cells[0])
        for m in re.finditer(r'(?<![\w.{])([A-L])\.(\d+)(?:--([A-L])\.(\d+))?(?![\w}])', cells[-1]):
            for num in [m.group(1) + '.' + m.group(2)] + ([m.group(3) + '.' + m.group(4)] if m.group(3) else []):
                n_nus += 1
                enon = [l for t_, l in par_num.get(num, []) if t_ == 'énoncé']
                n_ok += len(enon) == 1
                print('  l. %d  %s  « %s » (%s) → énoncé %s ; autres : %s'
                      % (i, ligne_de.group(1) if ligne_de else '?', m.group(0), num, enon or 'AUCUN',
                         [l for t_, l in par_num.get(num, []) if t_ != 'énoncé']))
    print('numéros nus : %d ; désignant exactement un énoncé : %d' % (n_nus, n_ok))
    # renvois \ref : cohérence entre le mot qui précède et le type de la cible
    print('renvois \\ref dont le mot introducteur ne correspond pas au type de la cible :')
    n_ref, incoh, sans = 0, 0, collections.Counter()
    for f in fr:
        txt = open(f, encoding='utf-8').read()
        for m in REF.finditer(txt):
            n_ref += 1
            lab = m.group(2)
            typ = data[-1].get(lab, ('', 'inconnu', ''))[1]
            mot = (m.group(1) or '').lower()
            if not mot or not any(mot in v for v in MOTS.values()):
                sans[typ] += 1
                continue
            if mot not in MOTS.get(typ, set()):
                incoh += 1
                ligne = txt.count('\n', 0, m.start()) + 1
                print('  %s:%d  « %s » → %s (%s)' % (f.replace('Volume_I/', ''), ligne, m.group(0), lab, typ))
    print('renvois \\ref : %d ; incohérents : %d ; sans mot de type reconnu, par type de cible : %s'
          % (n_ref, incoh, dict(sans)))


if __name__ == '__main__':
    main()
