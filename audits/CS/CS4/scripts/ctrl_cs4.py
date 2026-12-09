#!/usr/bin/env python3
"""CS4 — contrôle de conformité (cohérence scientifique transversale du volume I, FR).

C0 intégrité (périmètre : trois tomes et annexes E, F (A-CS-32) ; EN, autres annexes, table, figures, G0,
   CS1–CS5, dépôts externes inchangés ; lakefile.toml seul modifié dans iws-lean)
C1 formulations retirées absentes ; C2 formulations CS4 présentes une fois (clés du journal)
C3 table des énoncés inchangée ; C4 labels inchangés et renvois résolus
C5 valeurs numériques : ajouts et retraits déclarés seulement (0{,}12856 ; g_K 0{,}03608 → 0{,}03607)
C6 journal : 10 lignes CS4, lignes antérieures identiques à BASE
C7 non-régression : ctrl_cs5.py (qui enchaîne ctrl_cs3, ctrl_cs2 et la suite G0), inchangé. Écarts admis :
   ses lignes C5 pour E, F et le Tome II, à condition que l'écart entre ses valeurs constatées et ses
   valeurs attendues soit exactement le différentiel CS4 déclaré (C5) ; aucun autre écart.
Usage (racine du dépôt IWS ; exécution seule, séquentielle) : python3 -I audits/CS/CS4/scripts/ctrl_cs4.py
"""
import ast
import collections
import csv
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'CS5', 'scripts'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'CS1', 'scripts'))
import journal_cs4  # noqa: E402
import cs4_corrections  # noqa: E402
from ctrl_cs5 import FR, REPOS, nombres, norm, run  # noqa: E402
from ctrl_cs1 import labels, refs  # noqa: E402

BASE = journal_cs4.BASE
MODIFIES = {'Volume_I/IWS_PART_I.tex', 'Volume_I/IWS_PART_II.tex', 'Volume_I/IWS_PART_III.tex',
            'Volume_I/Annexes/IWS_ANNEXE_E.tex', 'Volume_I/Annexes/IWS_ANNEXE_F.tex'}
RETIRES = [
    ('CS4-I-01', 'La table des énoncés applique cette taxonomie aux énoncés numérotés des annexes.'),
    ('CS4-I-02', '\\cite{sontag1989smooth}. Les états restent bornés.'),
    ('CS4-II-03', 'Le couplage aligné stabilise donc les états actifs communs'),
    ('CS4-II-04', 'concordent à environ \\(10^{-4}\\) sur les quatre intensités testées'),
    ('CS4-I-02 (forme provisoire)', "dont la non-vacuité n'est établie qu'en l'absence de forçage"),
    ('A-CS-32', 'g_K=0{,}03608. }'),
    ('A-CS-32', "valeur \\(g_K=0{,}03608\\) n'est qu'une évaluation"),
    ('A-CS-32', '\\(g_K\\) & 0,03608 &'),
    ('A-CS-32', '& 0{,}03608 &'),
    ('A-CS-32', 'g_K=0{,}03608 \\]'),
    ('A-CS-33', "de l'horloge interne $\\theta$"),
]
AJOUTS = {'Volume_I/IWS_PART_II.tex': {'0{,}12856': 1},
          'Volume_I/Annexes/IWS_ANNEXE_E.tex': {'0{,}03607': 3, '0{,}98006': 1, '2{,}2959': 1},
          'Volume_I/Annexes/IWS_ANNEXE_F.tex': {'0{,}03607': 1}}
RETRAITS = {'Volume_I/Annexes/IWS_ANNEXE_E.tex': {'0{,}03608': 2},
            'Volume_I/Annexes/IWS_ANNEXE_F.tex': {'0{,}03608': 1}}


def main():
    ok = True
    print('C0 intégrité')
    diff = set(run(['git', 'diff', '--name-only', BASE, '--', 'Volume_I']).stdout.split())
    print('  fichiers Volume_I modifiés depuis %s : %s %s' % (BASE, sorted(diff), 'OK' if diff == MODIFIES else 'ÉCART'))
    ok &= diff == MODIFIES
    autres_annexes = ['Volume_I/Annexes/IWS_ANNEXE_%s.tex' % x for x in 'ABCDGHIJKL']
    for chemin in ['Volume_I/_EN_'] + autres_annexes + ['Volume_I/fig', 'Volume_I/main.tex', 'audits/G0',
                   'audits/CS/CS1', 'audits/CS/CS2', 'audits/CS/CS3', 'audits/CS/CS5', 'notations']:
        d = run(['git', 'diff', '--quiet', BASE, '--', chemin]).returncode == 0
        s = not run(['git', 'status', '--short', '--', chemin]).stdout
        print('  %-36s %s' % (chemin, 'inchangé' if d and s else 'MODIFIÉ'))
        ok &= d and s
    br = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    hd = run(['git', 'rev-parse', '--short', 'HEAD']).stdout.strip()
    if journal_cs4.CIBLE:
        meme = run(['git', 'diff', '--quiet', journal_cs4.CIBLE, '--', 'Volume_I']).returncode == 0
        print('  branche : %s ; HEAD : %s ; Volume_I identique au commit CS4 %s : %s'
              % (br, hd, journal_cs4.CIBLE, meme))
        ok &= br == 'consolidation/cs' and meme
    else:
        print('  branche : %s ; HEAD : %s (attendu %s, aucun commit CS4)' % (br, hd, BASE))
        ok &= br == 'consolidation/cs' and hd == BASE
    for dep, (head, admis) in REPOS.items():
        h = run(['git', '-C', dep, 'rev-parse', '--short', 'HEAD']).stdout.strip()
        mods = {m.strip() for m in run(['git', '-C', dep, 'status', '--short']).stdout.split('\n') if m.strip()}
        bon = h == head and mods <= admis
        print('  %-28s HEAD %s ; modifications : %s %s' % (os.path.basename(dep), h, sorted(mods) or 'aucune',
                                                         'OK' if bon else 'ÉCART'))
        ok &= bon
    corpus = {f: norm(open(f, encoding='utf-8').read()) for f in FR}
    print('C1 formulations retirées (absentes attendues)')
    for cid, motif in RETIRES:
        hits = [os.path.basename(f) for f, t in corpus.items() if norm(motif) in t]
        print('  %-10s %-62s %s' % (cid, motif[:62], 'OK' if not hits else 'PRÉSENTE : ' + ', '.join(hits)))
        ok &= not hits
    print('C2 formulations CS4')
    manq = [m[2] for m in journal_cs4.META if (corpus[m[0]].count(norm(m[1])) != 1 if isinstance(m[1], str)
                                               else norm(m[1][0]) not in corpus[m[0]])]
    corr = [c[0] for c in cs4_corrections.CORRECTIONS
            if corpus['Volume_I/' + c[1]].count(norm(c[3])) != 1 or (norm(c[2]) not in norm(c[3]) and norm(c[2]) in corpus['Volume_I/' + c[1]])]
    print('  clés du journal : %d ; absentes ou multiples : %s' % (len(journal_cs4.META), manq or 'aucune'))
    print('  corrections : %d ; non appliquées exactement une fois : %s' % (len(cs4_corrections.CORRECTIONS),
                                                                           corr or 'aucune'))
    ok &= not manq and not corr
    print('C3 table des énoncés')
    t_ok = run(['git', 'diff', '--quiet', BASE, '--', 'Volume_I/TABLE_ENONCES.tex']).returncode == 0
    print('  TABLE_ENONCES.tex inchangée : %s' % t_ok)
    ok &= t_ok
    print('C4 labels et renvois')
    pat = re.compile(r'\\label\{([^}#]*)\}|\\resultstep\{([^}#]*)\}|\\resultheading\{[^}]*\}\{([^}#]*)\}')
    lab = labels(FR)
    lab_base = set()
    for f in FR:
        lab_base |= {next(g for g in m.groups() if g) for m in pat.finditer(run(['git', 'show', BASE + ':' + f]).stdout)}
    nr = sorted(r for r in refs(FR) if r not in lab and not r.endswith('-'))
    print('  labels : %d ; nouveaux : %s ; disparus : %s ; renvois non résolus : %s'
          % (len(lab), sorted(set(lab) - lab_base) or 'aucun', sorted(lab_base - set(lab)) or 'aucun', nr or 'aucun'))
    ok &= set(lab) == lab_base and not nr
    print('C5 valeurs numériques')
    for f in sorted(MODIFIES):
        avant = nombres(run(['git', 'show', BASE + ':' + f]).stdout)
        apres = nombres(open(f, encoding='utf-8').read())
        plus, moins = dict(apres - avant), dict(avant - apres)
        bon = plus == AJOUTS.get(f, {}) and moins == RETRAITS.get(f, {})
        print('  %-28s ajouts %s ; retraits %s %s' % (os.path.basename(f), plus or 'aucun', moins or 'aucun',
                                                     'OK' if bon else 'ÉCART'))
        ok &= bon
    print('C6 journal')
    lignes = list(csv.DictReader(open(journal_cs4.OUT, encoding='utf-8')))
    base_l = list(csv.DictReader(io.StringIO(run(['git', 'show', BASE + ':' + journal_cs4.OUT]).stdout)))
    cs4 = [l for l in lignes if l['id_mod'].startswith('CS4-')]
    autres = [l for l in lignes if not l['id_mod'].startswith('CS4-')]
    bon = len(cs4) == len(journal_cs4.META) and autres == base_l
    print('  lignes CS4 : %d ; lignes antérieures : %d, identiques à %s : %s %s'
          % (len(cs4), len(autres), BASE, autres == base_l, 'OK' if bon else 'ÉCART'))
    ok &= bon
    print('C7 non-régression (ctrl_cs5.py, inchangé)')
    r = run([sys.executable, '-I', 'audits/CS/CS5/scripts/ctrl_cs5.py'])
    ecarts = [l for l in r.stdout.splitlines() if re.search(r'PRÉSENTE|INATTENDU|MODIFIÉ|ÉCART', l)
              and 'écarts classés' not in l and 'OK' not in l.split()[-1:]]
    c5 = re.compile(r"^\s*(\S+)\s+retirés (\{.*?\}) \(attendus (\{.*?\})\) ; ajoutés (\{.*?\}) "
                    r"\(attendus (\{.*?\})\) ÉCART$")
    classes = []
    for l in ecarts:
        m = c5.match(l)
        if not m or m.group(1) not in MODIFIES:
            continue
        ret, ret_att, aj, aj_att = (collections.Counter(ast.literal_eval(g)) for g in m.groups()[1:])
        constate = collections.Counter(aj); constate.subtract(ret)
        attendu5 = collections.Counter(aj_att); attendu5.subtract(ret_att)
        cs4 = collections.Counter(AJOUTS.get(m.group(1), {})); cs4.subtract(RETRAITS.get(m.group(1), {}))
        constate.subtract(attendu5)
        if {k: v for k, v in constate.items() if v} == {k: v for k, v in cs4.items() if v}:
            classes.append(m.group(1))
    autres = [l for l in ecarts if not (c5.match(l) and c5.match(l).group(1) in classes)]
    print('  ctrl_cs5 : code %d ; écarts C5 classés (= différentiel CS4 déclaré) : %s ; autres écarts : %s'
          % (r.returncode, sorted(os.path.basename(c) for c in classes) or 'aucun', autres or 'aucun'))
    ok &= sorted(classes) == sorted(AJOUTS) and not autres
    print('résultat : %s' % ('conforme' if ok else 'NON CONFORME'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
