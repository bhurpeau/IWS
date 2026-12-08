#!/usr/bin/env python3
"""CS2 — jeu de contrôles CS courants, distinct des contrôles historiques G0 et de ctrl_cs1.py.

Les contrôles historiques (suite G0, ctrl_cs1.py) ne sont ni modifiés ni neutralisés : ils sont
exécutés tels quels et leurs échecs sont classés en écarts historiques attendus, chacun avec sa
cause. Ces contrôles sont des contrôles de texte ; ils ne constituent pas une preuve de cohérence
scientifique (CS2_rapport.md).
  C0  intégrité : version anglaise, archives G0 et tags inchangés ; iws-lean à son HEAD de référence ;
  C1  formulations remplacées en CS2 : absentes du français (espaces normalisés) ;
  C2  formulations CS2 attendues : chaque clé du journal CS2 présente dans son fichier ;
  C3  statuts de la table des énoncés (énoncés CS1 et énoncés touchés en CS2) ;
  C4  labels : renvois résolus ; aucun label nouveau en CS2 ; écart FR/EN limité au label CS1 ;
  C5  questions ouvertes de E (A-CS-11) : six items déclarés ;
  C6  non-régression CS1 : ctrl_cs1.py exécuté sans modification ;
  C7  suite G0 : échecs classés ; détail des écarts manuscrits (persistance, sites finaux)
      comparé à la liste attendue ; archives G0 restaurées.
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS2/scripts/ctrl_cs2.py
Code de sortie : 0 si conforme.
"""
import csv
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'CS1', 'scripts'))
import journal_cs2  # noqa: E402
from ctrl_cs1 import G0_ATTENDUS as G0_CS1, STATUTS as STATUTS_CS1, labels, refs, table_statuts  # noqa: E402

BASE = '67b69bf'
LEAN = '/Users/lamquiem/Documents/Recherches/iws-lean'
LEAN_HEAD = '19ce946'
FR = sorted(glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex'))
EN = sorted(glob.glob('Volume_I/_EN_/*.tex') + glob.glob('Volume_I/_EN_/Annexes/*.tex'))
PY = '.venv-g0/bin/python' if os.path.exists('.venv-g0/bin/python') else sys.executable


def norm(s):
    return re.sub(r'\s+', ' ', s)


INTERDITS = [
    ('CS0-009', r'défini. On découpe le temps continu en fenêtres semi-ouvertes \(W_n=[n\delta,(n+1)\delta)\)'),
    ('CS0-009', r'\([t,t+\delta(K))\), chaque nœud saute au plus une fois'),
    ('CS0-025', r'La branche résistante naît en \(g=g_c\) par une bifurcation transcritique. Pour'),
    ('CS0-027', 'condition algébrique de Hopf ;'),
    ('CS0-027', 'branche perd finalement sa stabilité par Hopf, elle'),
    ('CS0-029', 'Considérons deux systèmes identiques, couplés symétriquement.'),
    ('CS0-033', 'Le prochain Kairos se produit au plus petit temps positif'),
    ('CS0-033', 'jusqu\'au prochain événement est le plus petit zéro positif'),
    ('CS0-036', r'R1 transporte un seuil \(g_\star^0\)'),
    ('CS0-036', r'\(g_{\mathrm{eff}}\) reste sous \(g_\star^0\).'),
    ('CS0-037', "La loi R1 minimale ne produit pas d'hystérésis propre en régime stationnaire"),
    ('CS0-039', "donne un cycle attractif de l'interface."),
    ('CS0-039', "met en évidence un cycle attractif d'événements"),
    ('CS0-039', 'Le cycle réduit perd sa stabilité'),
    ('CS0-039', 'perte de stabilité locale du cycle R2 réduit'),
    ('CS0-039', 'signifie que le cycle périodique du repos est localement instable'),
    ('CS0-039', 'sépare activité événementielle, stabilité locale et appropriation'),
    ('CS0-035', 'Dans le cycle événementiel stationnaire de R2'),
    ('CS0-089', 'il existe une application unique sur le domaine atteignable'),
    ('CS0-092', 'Il contient les points où la signature n\'est pas localement constante.'),
    ('CS0-093', r'En revanche, le Théorème~\ref{thm:K-equivalence-plasticite} montre qu\'aucune expérience'),
    ('CS0-091', r'Les deux présentations du Théorème~\ref{thm:K-equivalence-plasticite} induisent le même ensemble'),
    ('CS0-104', 'géométrie canonique portée par la question qui les traverse toutes'),
    ('CS0-104', 'Le choix canonique utilisé ici est'),
    ('CS0-104', 'complexité minimale'),
    ('CS0-102', r'induisent la même ultramétrique sur leurs classes correspondantes'),
    ('CS0-101', 'Cet exemple valide une instance finie'),
    ('CS0-071', 'quotient plus fin}'),
    ('CS0-067', 'La condition (O4) assure, en amont, que les projections de lecture'),
    ('A-CS-16', "L'attracteur de référence du verdict est celui que déclare le protocole"),
    ('A-CS-18', r'toute durée \(T>0\) est admissible'),
    ('A-CS-21', "& non observée jusqu'à 0,30 & seuil éventuel non identifié"),
    ('A-CS-24', r'\(q_\infty(g)\), globalement stable'),
    ('A-CS-24', 'est globalement exponentiellement stable'),
]

STATUTS = dict(STATUTS_CS1)
STATUTS.update({
    'prop:D-bifurcation-transcritique': '[PROP]',
    'prop:E-transport-seuil-R1': '[PROP]',
    'prop:E-trace-moyenne-R2': '[PROP]',
    'prop:t2-rupture-hopf': '[PROP-NUM]',
})

LABELS_FR_SANS_EN = {'eq:annexe-G-equivalence-ancree'}   # label CS1 (traduction en CS7b)

QUESTIONS_E = ["l'unicité du cycle de l'interface", "l'attractivité du cycle de l'interface",
               'la stabilité non linéaire du repos périodique', "l'existence, l'unicité et la localisation d'un "
               'franchissement spectral', 'la monotonie du rayon spectral', "l'ordre analytique des quatre seuils"]

# Écarts G0 attendus après CS2 : ceux de CS1, avec causes complétées pour les deux tests sensibles au manuscrit
G0_ATTENDUS = dict(G0_CS1)
G0_ATTENDUS['test_persistance_reproductible'] = (
    G0_CS1['test_persistance_reproductible'] + ' ; CS2 : G0 L5-E07 (résolution binaire terminale) prolongé par '
    'l\'insertion CS2-G-E05 (CS0-081) entre « par exemple le repos. » et « Une résolution plus fine » ; texte G0 conservé')
# La cause CS1 (« les 18 autres références identiques ») est incomplète : elle comparait les listings
# imprimés par --check. Comparées valeur à valeur à l'archive, LX-22 livre II et LX-30 diffèrent déjà
# à la fin de CS1 (+6 lignes par CS1-L6-E07, livre II l. 456-464) ; elles sont identiques à e6d9c77.
G0_ATTENDUS['test_sites_finaux_a_jour'] = (
    'manuscrit : CS1 — LX-02 (livre I l. 626) décalé de 2 lignes par CS1-L6-E06 ; LX-22 livre II (plage '
    '434–490 → 434–496) et LX-30 livre II (décalage +6) par CS1-L6-E07 (cause CS1 complétée en CS2) ; '
    'CS2 — LX-22 annexe D (bornes de section et fin de paragraphe : CS2-D-E01), LX-22 livre II (fin de '
    'paragraphe : CS2-D-E07), LX-30 livre II (fin de paragraphe : CS2-D-E07) ; autres références identiques')
PERSISTANCE_ABSENTS = {'L1-E03', 'L4-E07', 'L4-E08', 'L4-E11', 'L5-E07'}
# lignes de lean_sites_final.csv régénérées qui diffèrent de l'archive : CS1 (LX-02, LX-22 livre II, LX-30)
# et CS2 (LX-22 annexe D ; nouvelles valeurs pour LX-22 livre II et LX-30)
# Seuls les identifiants sont comparés : lean_sites_check.py reporte les lignes par le différentiel
# référence..HEAD mais lit les paragraphes dans l'arbre de travail ; avant le commit CS2, les valeurs
# mêlent donc deux états. Simulation de l'état commité (différentiel vers l'arbre de travail) : même
# ensemble d'identifiants (CS2_rapport.md, § contrôles).
SITES_ECARTS = {('LX-02', 'livre I l. 626'), ('LX-22', 'annexe D l. 661–811'), ('LX-22', 'livre II l. 434–490'),
                ('LX-30', 'livre II l. 816–861')}


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def c0():
    ok = True
    for chemin in ('Volume_I/_EN_', 'audits/G0'):
        d = run(['git', 'diff', '--quiet', BASE, '--', chemin]).returncode == 0
        s = not run(['git', 'status', '--short', '--', chemin]).stdout
        print('  %-16s %s' % (chemin, 'inchangé' if d and s else 'MODIFIÉ'))
        ok &= d and s
    tags = run(['git', 'for-each-ref', '--format=%(refname:short) %(objectname)', 'refs/tags']).stdout
    contenant = run(['git', 'tag', '--contains', BASE]).stdout.split()
    print('  tags : %d ; tags contenant la fin de CS1 : %s' % (len(tags.split('\n')) - 1, contenant or 'aucun'))
    ok &= not contenant
    head = run(['git', '-C', LEAN, 'rev-parse', '--short', 'HEAD']).stdout.strip()
    modifs = run(['git', '-C', LEAN, 'status', '--short']).stdout.split('\n')
    modifs = [m for m in modifs if m.strip()]
    print('  iws-lean HEAD %s (attendu %s) ; modifications locales : %s' % (head, LEAN_HEAD, modifs or 'aucune'))
    ok &= head == LEAN_HEAD and all(m.strip() == 'M lakefile.toml' for m in modifs)
    if modifs:
        print('    (lakefile.toml : modification locale antérieure à CS2, non introduite par CS ; signalée)')
    return ok


def main():
    ok = True
    corpus = {f: norm(open(f, encoding='utf-8').read()) for f in FR}
    print('C0 intégrité')
    ok &= c0()
    print('C1 formulations remplacées (absentes attendues)')
    for cs0, motif in INTERDITS:
        hits = [os.path.basename(f) for f, t in corpus.items() if norm(motif) in t]
        print('  %-8s %-72s %s' % (cs0, motif[:72], 'OK' if not hits else 'PRÉSENTE : ' + ', '.join(hits)))
        ok &= not hits
    print('C2 formulations CS2 (clés du journal présentes)')
    manq = [(m[2], m[1]) for m in journal_cs2.META if norm(m[1]) not in corpus[m[0]]]
    print('  clés : %d ; absentes : %d %s' % (len(journal_cs2.META), len(manq), manq or ''))
    ok &= not manq
    print('C3 statuts de la table des énoncés')
    st = table_statuts()
    for lab, att in STATUTS.items():
        v = st.get(lab)
        print('  %-36s %-34s %s' % (lab, v, 'OK' if v == att else 'ATTENDU ' + att))
        ok &= v == att
    print('C4 labels et renvois')
    lab_fr, lab_en = labels(FR), labels(EN)
    manquants = sorted(r for r in refs(FR) if r not in lab_fr and not r.endswith('-'))
    base = set()
    pat = re.compile(r'\\label\{([^}#]*)\}|\\resultstep\{([^}#]*)\}|\\resultheading\{[^}]*\}\{([^}#]*)\}')
    for f in FR:
        txt = run(['git', 'show', BASE + ':' + f]).stdout
        base |= {next(g for g in m.groups() if g) for m in pat.finditer(txt)}
    nouveaux = lab_fr - base
    print('  labels FR : %d ; renvois non résolus : %d %s' % (len(lab_fr), len(manquants), manquants or ''))
    print('  labels nouveaux en CS2 : %s ; FR absents de _EN_ : %s' % (sorted(nouveaux) or 'aucun',
                                                                      sorted(lab_fr - lab_en)))
    ok &= not manquants and not nouveaux and (lab_fr - lab_en) == LABELS_FR_SANS_EN
    print('C5 questions ouvertes de E (A-CS-11)')
    e = corpus['Volume_I/Annexes/IWS_ANNEXE_E.tex']
    m = re.search(r'\\subsection\{Questions ouvertes\}(.*?)\\subsection', e)
    bloc = m.group(1) if m else ''
    for q in QUESTIONS_E:
        pres = norm(q) in bloc
        print('  %-70s %s' % (q, 'OK' if pres else 'ABSENTE'))
        ok &= pres
    ok &= '[}OUVERT{]' in bloc
    print('C6 non-régression CS1 (ctrl_cs1.py inchangé)')
    r = run([sys.executable, '-I', 'audits/CS/CS1/scripts/ctrl_cs1.py'])
    print('  ' + (r.stdout.strip().splitlines() or ['?'])[-1])
    ok &= r.returncode == 0
    print('C7 suite G0 (écarts historiques attendus)')
    if run(['git', 'diff', '--quiet', '--', 'audits/G0']).returncode != 0:
        print('  audits/G0 modifié avant le contrôle : arrêt')
        sys.exit(1)
    r = run([PY, '-I', '-m', 'unittest', 'discover', '-s', 'notations/scripts/tests'])
    subprocess.run(['git', 'checkout', '--', 'audits/G0'], check=True)
    echecs = re.findall(r'^(?:FAIL|ERROR): (\S+)', r.stderr, re.M)
    total = re.search(r'^Ran (\d+) tests', r.stderr, re.M)
    print('  tests : %s ; échecs : %d' % (total.group(1) if total else '?', len(echecs)))
    for x in echecs:
        print('  %-45s %s' % (x, G0_ATTENDUS.get(x, 'INATTENDU')))
        ok &= x in G0_ATTENDUS
    p = run([PY, '-I', 'audits/G0/G0_09_controls/persistance_lots.py']).stdout
    absents = set(re.findall(r'ABSENT : \S+ (\S+)', p))
    print('  persistance : absents %s %s' % (sorted(absents), 'OK' if absents == PERSISTANCE_ABSENTS else
                                             'ATTENDU ' + str(sorted(PERSISTANCE_ABSENTS))))
    ok &= absents == PERSISTANCE_ABSENTS
    arch = 'audits/G0/G0_09_controls/lean_sites_final.csv'
    ancien = list(csv.reader(open(arch, encoding='utf-8')))
    run([PY, '-I', 'audits/G0/G0_09_controls/lean_sites_check.py'])
    nouveau = list(csv.reader(open(arch, encoding='utf-8')))
    subprocess.run(['git', 'checkout', '--', arch], check=True)
    ecarts = {(n[0], n[1]) for n in nouveau if n not in ancien}
    print('  sites finaux : écarts %s %s' % (sorted(ecarts), 'OK' if ecarts == SITES_ECARTS else
                                              'ATTENDU ' + str(sorted(SITES_ECARTS))))
    ok &= ecarts == SITES_ECARTS
    restes = run(['git', 'status', '--short', '--', 'audits/G0']).stdout
    print('  archives G0 après restauration : %s' % ('intactes' if not restes else restes))
    ok &= not restes
    print('résultat : %s' % ('conforme' if ok else 'NON CONFORME'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
