#!/usr/bin/env python3
"""CS5 — contrôles courants de l'articulation numérique (distincts des contrôles historiques).

  C0  intégrité : version anglaise, archives G0, audits CS1–CS3 inchangés depuis la fin de CS3 ;
      iws-lean, IWS_1, IWS_2 (CS5a) et IWS_minimality_package à leur HEAD de référence, sans modification locale
      (hors diff local préservé de lakefile.toml) ;
  C1  formulations remplacées en CS5 : absentes ; aucun nom de déclaration Lean ;
  C2  formulations CS5 attendues : chaque clé du journal CS5 présente ;
  C3  table des énoncés et statuts : inchangés depuis la fin de CS3 ;
  C4  labels : aucun nouveau, aucun disparu, aucun renvoi non résolu ;
  C5  valeurs numériques : multiset des nombres décimaux de chaque fichier FR inchangé, hors ajouts
      et retraits déclarés (retraits : ancien seuil g_F et écart de 0,4 %, A-CS-28 et § 6 de la clôture) ;
  C6  non-régression : ctrl_cs3.py (il exécute ctrl_cs2, ctrl_cs1 et la suite G0) ; écarts classés :
      site G0 LX-22 de F déplacé, et trois clés CS2 remplacées en CS5a (AN-6), vérifiées une à une ;
  C7  vérifications déterministes : verif_cs5.py sans écart inattendu.
Contrôles de texte : ils ne constituent pas une preuve de cohérence scientifique (CS5_rapport.md).
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS5/scripts/ctrl_cs5.py
"""
import collections
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'CS1', 'scripts'))
import journal_cs5  # noqa: E402
from ctrl_cs1 import labels, refs, table_statuts  # noqa: E402

BASE = '96cbbaf'   # fin de CS3
REPOS = {'/Users/lamquiem/Documents/Recherches/iws-lean': ('19ce946', {'M lakefile.toml'}),
         '/Users/lamquiem/Documents/Recherches/IWS_1': ('4240233', set()),
         '/Users/lamquiem/Documents/Recherches/IWS_2': ('a39c2d2', set()),
         '/Users/lamquiem/Documents/Recherches/IWS_minimality_package': ('b1a9738', set())}
FR = sorted(glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex'))
INTERDITS = [
    ('CS0-035', "La période \\(\\Delta(g)\\) est la solution positive"),
    ('CS0-040', 'La hiérarchie correcte est'),
    ('CS0-020', "à l'ordre de quelques pourcents"),
    ('CS0-035', 'Une résolution scalaire fournit'),
    ('CS5a AN-6', 'un seul franchissement du cercle unité a été observé'),
    ('CS5a AN-6', 'seul franchissement du cercle unité a été observé'),
    ('CS5a AN-6', 'au-delà du franchissement observé numériquement'),
    ('CS5a AN-5', "L'écart reste inférieur à \\(0{,}5\\,\\%\\)"),
    ('CS5a AN-5', "L'écart relatif reste inférieur à \\(0{,}5\\,\\%\\)"),
    # clôture CS5 (A-CS-28 à A-CS-31, § 6)
    ('A-CS-28', 'g_F=0{,}0763'),
    ('A-CS-28', '\\(g_F\\) & 0,0763'),
    ('A-CS-28', 'g_F^{qs}=0{,}0760'),
    ('A-CS-28', 'Cette valeur est une estimation historique'),
    ('A-CS-28', 'est une estimation historique, obtenue par une dichotomie'),
    ('A-CS-28', "dépasse l'estimation historique"),
    ('A-CS-30', '\\simeq3\\text{ à }4'),
    ('A-CS-30', 'environ \\(3\\) à \\(4\\)'),
    ('A-CS-30', "La trace varie peu à l'échelle d'un cycle"),
    ('§ 6', "L'écart est de \\(0{,}4\\,\\%\\)"),
    ('§ 6', "L'écart relatif est d'environ \\(0{,}4\\,\\%\\)"),
    ('A-CS-29', 'reste linéairement stable dans les variables'),
]
# Clés CS2 remplacées en CS5a (AN-6) : seules clés CS2 absentes admises, outre CS2-E-E30 (classée en CS3)
CLES_CS2_REMPLACEES = {'CS2-E-E30', 'CS2-E-E12', 'CS2-E-E16', 'CS2-E-E24'}
NOMS_LEAN = ['exists_isCycle', 'det_monodromy', 'isSchur', 'exists_decay', 'exists_unbounded', 'IsCycle',
             'floquet_rest', 'rest_cycle']
# ajouts et retraits de nombres déclarés (fichier → nombres) ; aucun autre retrait admis
AJOUTS = {'Volume_I/IWS_PART_I.tex': ['1{,}027'],
          # CS5 : 0,30 (livre II) ; CS5a : notes de provenance P-AN1 à P-AN4 et statut AN-6 (valeurs déjà
          # publiées ailleurs, constantes des scripts de référence ou racine recalculée 0,12856) ; 2,300 et
          # 0,97993 (P-AN3) n'étaient pas comptés avant l'extension de NOMBRE aux valeurs suivant \simeq
          'Volume_I/Annexes/IWS_ANNEXE_F.tex': ['0{,}30'] + ['0{,}98006'] * 2 + ['2{,}2959', '1{,}3', '0{,}03607',
                                                '0{,}03608', '0{,}5', '0{,}12856', '1{,}02', '0{,}16']
                                               + ['0{,}002'] * 2 + ['2{,}300', '0{,}97993']
                                               # clôture CS5 (A-CS-28 à A-CS-31, § 6) : protocole P4, encadrement
                                               # et non-monotonie (grille CS5b), provenance, biais de période,
                                               # quasi-statique (sorties CS5b, p4_reference.json)
                                               + ['0{,}98006'] * 2 + ['2{,}2959', '0{,}5', '0{,}002', '0{,}002',
                                                  '0{,}16', '0{,}16', '1{,}1', '5{,}7', '0{,}0763', '0{,}0763',
                                                  '1{,}7', '1{,}7', '0{,}07526', '0{,}0752', '0{,}07480',
                                                  '0{,}07530', '0{,}038', '0{,}045', '1{,}49', '0{,}124',
                                                  '0{,}0753', '0{,}0753', '1{,}0', '0{,}0760', '4{,}54', '0{,}55',
                                                  '0{,}198', '0{,}342', '0{,}267'],
          'Volume_I/Annexes/IWS_ANNEXE_E.tex': ['0{,}5', '0{,}98006', '4{,}54', '0{,}55', '1{,}7']
                                               + ['0{,}0753'] * 4,
          'Volume_I/IWS_PART_II.tex': ['0{,}5', '0{,}0753']}
RETRAITS = {'Volume_I/Annexes/IWS_ANNEXE_E.tex': ['0{,}0763'] * 3 + ['0{,}4'],   # A-CS-28, § 6
            'Volume_I/IWS_PART_II.tex': ['0{,}4']}                               # § 6 (0,0763 conservé : valeur historique)
NOMBRE = re.compile(r'(?<![\w{}])\d+\{,\}\d+(?![\w}])')     # valeurs décimales (écriture française)
# Écart attendu de la suite G0 (lean_sites_check, exécutée par ctrl_cs2 via ctrl_cs3) : le site LX-22
# « annexe F l. 319–337 » (section annexe-num-asymptotique-resistance) est déplacé de 12 lignes par les
# insertions CS5 de la section précédente ; son texte est inchangé (vérifié en C6).
SITES_G0_CS2 = "[('LX-02', 'livre I l. 626'), ('LX-22', 'annexe D l. 661–811'), ('LX-22', 'livre II l. 434–490'), ('LX-30', 'livre II l. 816–861')]"
SITES_G0_CS5 = "[('LX-02', 'livre I l. 626'), ('LX-22', 'annexe D l. 661–811'), ('LX-22', 'annexe F l. 319–337'), ('LX-22', 'livre II l. 434–490'), ('LX-30', 'livre II l. 816–861')]"


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def norm(s):
    return re.sub(r'\s+', ' ', s)


def nombres(txt):
    txt = re.sub(r'\\(label|ref|eqref|cite[pt]?|includegraphics|resultstep|resultheading)(\[[^]]*\])?\{[^}]*\}', '', txt)
    txt = re.sub(r'%.*', '', txt)
    # clôture CS5 : les valeurs précédées d'une macro (\\simeq0{,}0753) étaient ignorées par NOMBRE
    txt = re.sub(r'\\(simeq|approx|leq|geq)(?=\d)', r'\\\1 ', txt)
    return collections.Counter(NOMBRE.findall(txt))


def main():
    ok = True
    print('C0 intégrité')
    for chemin in ('Volume_I/_EN_', 'audits/G0', 'audits/CS/CS1', 'audits/CS/CS2', 'audits/CS/CS3'):
        d = run(['git', 'diff', '--quiet', BASE, '--', chemin]).returncode == 0
        s = not run(['git', 'status', '--short', '--', chemin]).stdout
        print('  %-16s %s' % (chemin, 'inchangé' if d and s else 'MODIFIÉ'))
        ok &= d and s
    br = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    print('  branche : %s' % br)
    ok &= br == 'consolidation/cs'
    for dep, (head, admis) in REPOS.items():
        h = run(['git', '-C', dep, 'rev-parse', '--short', 'HEAD']).stdout.strip()
        mods = {m.strip() for m in run(['git', '-C', dep, 'status', '--short']).stdout.split('\n') if m.strip()}
        bon = h == head and mods <= admis
        print('  %-28s HEAD %s (attendu %s) ; modifications : %s %s' % (os.path.basename(dep), h, head,
                                                                       sorted(mods) or 'aucune', 'OK' if bon else 'ÉCART'))
        ok &= bon
    corpus = {f: norm(open(f, encoding='utf-8').read()) for f in FR}
    print('C1 formulations remplacées (absentes attendues)')
    for cs0, motif in INTERDITS:
        hits = [os.path.basename(f) for f, t in corpus.items() if norm(motif) in t]
        print('  %-8s %-60s %s' % (cs0, motif[:60], 'OK' if not hits else 'PRÉSENTE : ' + ', '.join(hits)))
        ok &= not hits
    noms = sorted({(n, os.path.basename(f)) for f, t in corpus.items() for n in NOMS_LEAN if n in t})
    print('  noms Lean ou de fonctions de script : %s' % (noms or 'aucun'))
    ok &= not noms
    print('C2 formulations CS5 (clés du journal)')
    manq = [m[2] for m in journal_cs5.META
            if norm(m[1][0] if isinstance(m[1], tuple) else m[1]) not in corpus[m[0]]]
    print('  clés : %d ; absentes : %s' % (len(journal_cs5.META), manq or 'aucune'))
    ok &= not manq
    print('C3 table des énoncés')
    t_ok = run(['git', 'diff', '--quiet', BASE, '--', 'Volume_I/TABLE_ENONCES.tex']).returncode == 0
    print('  TABLE_ENONCES.tex inchangée : %s ; statuts lus : %d' % (t_ok, len(table_statuts())))
    ok &= t_ok
    print('C4 labels et renvois')
    lab = labels(FR)
    base = set()
    pat = re.compile(r'\\label\{([^}#]*)\}|\\resultstep\{([^}#]*)\}|\\resultheading\{[^}]*\}\{([^}#]*)\}')
    for f in FR:
        base |= {next(g for g in m.groups() if g) for m in pat.finditer(run(['git', 'show', BASE + ':' + f]).stdout)}
    manquants = sorted(r for r in refs(FR) if r not in lab and not r.endswith('-'))
    print('  labels : %d ; nouveaux : %s ; disparus : %s ; renvois non résolus : %s' % (
        len(lab), sorted(lab - base) or 'aucun', sorted(base - lab) or 'aucun', manquants or 'aucun'))
    ok &= lab == base and not manquants
    print('C5 valeurs numériques (multiset par fichier)')
    for f in FR:
        avant, apres = nombres(run(['git', 'show', BASE + ':' + f]).stdout), nombres(open(f, encoding='utf-8').read())
        retires = avant - apres
        ajoutes = apres - avant
        attendus = collections.Counter(AJOUTS.get(f, []))
        r_att = collections.Counter(RETRAITS.get(f, []))
        if retires != r_att or ajoutes != attendus:
            print('  %-40s retirés %s (attendus %s) ; ajoutés %s (attendus %s) ÉCART'
                  % (f, dict(retires), dict(r_att), dict(ajoutes), dict(attendus)))
            ok = False
        elif attendus or r_att:
            print('  %-40s ajouts déclarés seulement : %s ; retraits déclarés : %s OK'
                  % (f, sum(ajoutes.values()), dict(retires) or 'aucun'))
    print('  fichiers contrôlés : %d' % len(FR))
    print('C6 non-régression (ctrl_cs3.py, inchangé)')
    r = run([sys.executable, '-I', 'audits/CS/CS3/scripts/ctrl_cs3.py'])
    ecarts = [l for l in r.stdout.splitlines() if re.search(r'PRÉSENTE|ATTENDU|INATTENDU|ABSENTE|MODIFIÉ|ÉCART', l)]
    attendu_site = 'sites finaux : écarts %s ATTENDU %s' % (SITES_G0_CS5, SITES_G0_CS2)
    c2_cs3 = [l for l in ecarts if l.strip().startswith('ctrl_cs2 : code 1 ; C2 ÉCART ;')
              and l.endswith("autres écarts : [\"  " + attendu_site + "\"]")]
    classes = [l for l in ecarts if (attendu_site in l and l not in c2_cs3)
               or l.strip() == 'suite G0 (via ctrl_cs2) : ÉCART'] + c2_cs3
    # vérification directe des clés CS2 absentes (ctrl_cs3 n'en admet qu'une, CS2-E-E30)
    sys.path.insert(0, os.path.join(HERE, '..', '..', 'CS2', 'scripts'))
    import journal_cs2  # noqa: E402
    abs_cs2 = {m[2] for m in journal_cs2.META if norm(m[1]) not in corpus[m[0]]}
    print('  clés CS2 absentes : %s (admises : %s) %s' % (sorted(abs_cs2), sorted(CLES_CS2_REMPLACEES),
                                                         'OK' if abs_cs2 == CLES_CS2_REMPLACEES else 'ÉCART'))
    ok &= abs_cs2 == CLES_CS2_REMPLACEES
    autres = [l for l in ecarts if l not in classes]
    def section(t):
        i = t.index(r'\section{Validation du développement asymptotique}')
        return t[i:t.index(r'\section{Durée minimale', i)]
    fa = run(['git', 'show', BASE + ':Volume_I/Annexes/IWS_ANNEXE_F.tex']).stdout
    fb = open('Volume_I/Annexes/IWS_ANNEXE_F.tex', encoding='utf-8').read()
    meme = section(fa) == section(fb)
    print('  ctrl_cs3 : code %d ; écarts classés : %d (site G0 LX-22 « annexe F l. 319–337 » déplacé, texte '
          'identique : %s) ; autres écarts : %s' % (r.returncode, len(classes), meme, autres or 'aucun'))
    ok &= len(classes) == 2 and len(c2_cs3) == 1 and not autres and meme
    print('C7 vérifications déterministes (verif_cs5.py)')
    r = run([sys.executable, '-I', 'audits/CS/CS5/scripts/verif_cs5.py', '../IWS_1'])
    print('  verif_cs5 : code %d ; %s' % (r.returncode, r.stdout.strip().splitlines()[-1]))
    ok &= r.returncode == 0
    print('résultat : %s' % ('conforme' if ok else 'NON CONFORME'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
