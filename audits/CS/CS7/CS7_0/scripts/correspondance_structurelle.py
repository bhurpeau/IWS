#!/usr/bin/env python3
"""CS7.0 — correspondance structurelle entre les deux versions antérieures à G0 du volume I.

FR : g0-baseline:Volume_I (sans _EN_) ; EN : e6d9c77:Volume_I/_EN_. Pour chaque fichier : présence, identité binaire
(blob git), nombre de lignes, et décompte d'éléments structurels (chapitres, sections, sous-sections, paragraphes,
labels, énoncés \\resultheading / \\resultstep, environnements encadre, équations numérotées, affichages, figures,
tableaux, citations, renvois). Pour les labels, les renvois et les clés citées, l'égalité des ensembles est vérifiée
(ordre compris pour les labels). L'identité des labels n'est pas prise pour une identité de contenu : le contenu est
comparé par comparaison_historique.py.
Usage : python3 -I audits/CS/CS7/CS7_0/scripts/correspondance_structurelle.py SORTIE.csv
"""
import csv
import re
import subprocess
import sys

FR_REV, EN_REV = 'g0-baseline', 'e6d9c77'
MOTIFS = {
    'chapitres': r'\\chapter\*?\{', 'sections': r'\\section\*?\{', 'sous_sections': r'\\subsection\*?\{',
    'paragraphes': r'\\paragraph\{', 'tomes': r'\\tome\{', 'enonces': r'\\resultheading\{|\\resultstep\{',
    'encadres': r'\\begin\{encadre\}', 'equations': r'\\begin\{(?:equation|align|gather|multline)\}',
    'affichages': r'\\\[|\\begin\{(?:equation|align|gather|multline)\*?\}', 'figures': r'\\includegraphics',
    'tableaux': r'\\begin\{(?:tabular|longtable)\}', 'citations': r'\\cite[pt]?\{', 'renvois': r'\\(?:eq)?ref\{',
}


def ls(rev, base):
    out = subprocess.run(['git', 'ls-tree', '-r', rev, '--', base], capture_output=True, text=True).stdout
    d = {}
    for l in out.splitlines():
        meta, path = l.split('\t')
        rel = path[len(base) + 1:]
        if rel.startswith('_EN_/'):
            continue
        d[rel] = meta.split()[2]
    return d


def show(blob):
    return subprocess.run(['git', 'cat-file', '-p', blob], capture_output=True).stdout


def main(sortie):
    fr, en = ls(FR_REV, 'Volume_I'), ls(EN_REV, 'Volume_I/_EN_')
    rows = []
    for f in sorted(set(fr) | set(en)):
        r = dict(fichier=f, present_FR='oui' if f in fr else 'non', present_EN='oui' if f in en else 'non',
                 identique=('oui' if fr.get(f) == en.get(f) else 'non') if f in fr and f in en else '')
        if f.endswith(('.tex', '.bib', '.sty', '.cls', '.bst')) and f in fr and f in en:
            a, b = show(fr[f]).decode('utf-8'), show(en[f]).decode('utf-8')
            r['lignes_FR'], r['lignes_EN'] = a.count('\n'), b.count('\n')
            ecarts = []
            for k, m in MOTIFS.items():
                na, nb = len(re.findall(m, a)), len(re.findall(m, b))
                r[k] = '%d' % na if na == nb else '%d/%d' % (na, nb)
                if na != nb:
                    ecarts.append(k)
            la = re.findall(r'\\label\{([^}]*)\}|\\resultstep\{([^}]*)\}', a)
            lb = re.findall(r'\\label\{([^}]*)\}|\\resultstep\{([^}]*)\}', b)
            r['labels_meme_ordre'] = 'oui' if la == lb else 'non'
            r['renvois_memes'] = 'oui' if sorted(re.findall(r'ref\{([^}]*)\}', a)) == sorted(
                re.findall(r'ref\{([^}]*)\}', b)) else 'non'
            r['cles_citees_memes'] = 'oui' if sorted(re.findall(r'\\cite[pt]?\{([^}]*)\}', a)) == sorted(
                re.findall(r'\\cite[pt]?\{([^}]*)\}', b)) else 'non'
            r['ecarts_structurels'] = ' ; '.join(ecarts)
        rows.append(r)
    champs = ['fichier', 'present_FR', 'present_EN', 'identique', 'lignes_FR', 'lignes_EN'] + list(MOTIFS) + [
        'labels_meme_ordre', 'renvois_memes', 'cles_citees_memes', 'ecarts_structurels']
    with open(sortie, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=champs, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)
    tex = [r for r in rows if 'lignes_FR' in r]
    print('fichiers : FR %d, EN %d, communs %d, identiques %d' % (len(fr), len(en), len(set(fr) & set(en)),
                                                                   sum(r['identique'] == 'oui' for r in rows)))
    print('absents EN : %s ; absents FR : %s' % ([f for f in fr if f not in en], [f for f in en if f not in fr]))
    print('sources comparées : %d ; écarts structurels : %s' % (len(tex), {r['fichier']: r['ecarts_structurels']
                                                                        for r in tex if r['ecarts_structurels']}))
    print('labels même ordre : %d/%d ; renvois identiques : %d/%d ; citations identiques : %d/%d' % (
        sum(r['labels_meme_ordre'] == 'oui' for r in tex), len(tex), sum(r['renvois_memes'] == 'oui' for r in tex),
        len(tex), sum(r['cles_citees_memes'] == 'oui' for r in tex), len(tex)))
    print('totaux FR : %s' % {k: sum(int(str(r[k]).split('/')[0]) for r in tex) for k in MOTIFS})


if __name__ == '__main__':
    main(sys.argv[1])
