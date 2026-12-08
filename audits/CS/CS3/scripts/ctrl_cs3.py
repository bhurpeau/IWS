#!/usr/bin/env python3
"""CS3 — jeu de contrôles CS courants, distinct des contrôles historiques (G0, ctrl_cs1.py, ctrl_cs2.py).

Les contrôles historiques ne sont ni modifiés ni neutralisés : ils sont exécutés tels quels et leurs
échecs sont classés en écarts attendus, chacun avec sa cause. Ce sont des contrôles de texte ; ils ne
constituent pas une preuve de cohérence scientifique (CS3_rapport.md).
  C0  intégrité : version anglaise, archives G0 et tags inchangés ; iws-lean à son HEAD de référence ;
  C1  formulations remplacées en CS3 et formes proscrites (noms Lean, affirmations non établies) : absentes ;
  C2  formulations CS3 attendues : chaque clé du journal CS3 présente dans son fichier ;
  C3  statuts de la table des énoncés (énoncés antérieurs et énoncés CS3) ;
  C4  labels : renvois résolus ; labels nouveaux = labels CS3 prévus ; écart FR/EN = CS1 + CS3 ;
  C5  questions ouvertes de E (A-CS-11) et limites déclarées des énoncés CS3 ;
  C6  non-régression CS2 et CS1 : ctrl_cs2.py et ctrl_cs1.py exécutés sans modification, écarts classés ;
  C7  suite G0 (via ctrl_cs2) : persistance et sites finaux identiques à l'état CS2.
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS3/scripts/ctrl_cs3.py
Code de sortie : 0 si conforme.
"""
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'CS2', 'scripts'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'CS1', 'scripts'))
import journal_cs3  # noqa: E402
from ctrl_cs2 import STATUTS as STATUTS_CS2, QUESTIONS_E  # noqa: E402
from ctrl_cs1 import labels, refs, table_statuts  # noqa: E402

BASE = 'f197838'
LEAN = '/Users/lamquiem/Documents/Recherches/iws-lean'
LEAN_HEAD = '19ce946'
FR = sorted(glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex'))
EN = sorted(glob.glob('Volume_I/_EN_/*.tex') + glob.glob('Volume_I/_EN_/Annexes/*.tex'))


def norm(s):
    return re.sub(r'\s+', ' ', s)


INTERDITS = [
    # remplacées en CS3
    ('A-CS-20', r'\paragraph{Note de portée provisoire.}'),
    ('A-CS-20', 'Leurs démonstrations ne sont pas reproduites dans la présente version'),
    ('CS0-042', "elle n'y développe pas la divergence des instants"),
    ('numérot.', 'Appropriation définie par changement de bassin autonome & Ann. D.3'),
    # formes proscrites (affirmations non établies)
    ('A-CS-06', "l'unicité du cycle est démontrée"),
    ('A-CS-06', 'le cycle de l\'interface est attractif pour'),
    ('CS0-045', r'\det\mathcal M<1\) entraîne'),
    ('CS0-045', 'la contraction du déterminant établit'),
    ('CS0-049', 'théorème de bifurcation établi'),
    ('CS0-043', 'sélection continue en \\(g\\) est établie'),
    ('CS0-094', 'compression approchée'),
    # notations écartées en CS3 (symboles nouveaux hors registre)
    ('registre', r'\Psi_g'), ('registre', r'Z_\infty(g)'), ('registre', r'\varphi^u_'),
    ('registre', r'[X]^{\mathrm{anc}}'), ('registre', r'\mathfrak P'),
]
# A-CS-08 : aucun nom de déclaration Lean dans le manuscrit
NOMS_LEAN = ['exists_isCycle', 'exists_eventSequence', 'exists_isFirstPassage', 'det_monodromy', 'isSchur',
             'exists_decay', 'decay_of_jumps', 'exists_unbounded', 'terminal_compression', 'anchored_compression',
             'le_anchoredEquivAll', 'anchoredToObs', 'sepDepth', 'sepDist', 'quotientEquiv', 'hasAutonomousOmega',
             'obsEquiv_basin_rest', 'not_obsEquiv_trace_rest', 'toyBad', 'seam_without_switch', 'R1Params',
             'coupledRest', 'locallyExponentiallyStable', 'witnessParams', 'exists_witness', 'exists_eps_of_S',
             'S_of_eps', 'IsCycle', 'periodFun', 'activeLocalLit', 'discreteTopology_jump', 'Gauge.']

LABELS_CS3 = {
    'annexe-L-jauges', 'annexe-energie-non-vacuite', 'annexe-r2-monodromie-analytique',
    'annexe-resistance-solutions-forcees', 'prop:B-temoin-non-vacuite', 'prop:D-solutions-forcees',
    'prop:E-decroissance-monodromie', 'prop:E-determinant-monodromie', 'prop:E-existence-cycle-R2',
    'prop:E-gK-premiers-passages', 'prop:E-transport-dynamique-R1', 'prop:G-ancree-maximalite',
    'prop:H-compression-structurelle', 'prop:L-jauges-filtration', 'prop:t2-existence-cycle'}
LABELS_FR_SANS_EN = LABELS_CS3 | {'eq:annexe-G-equivalence-ancree'}   # traduction en CS7

STATUTS = dict(STATUTS_CS2)
STATUTS.update({lab: '[PROP]' for lab in LABELS_CS3 if lab.startswith('prop:')})

# Limites déclarées : une phrase attendue par énoncé CS3 (fichier, motif)
LIMITES = [
    ('B', "Rien n'est conclu pour"),
    ('D', 'Ni la continuité de'),
    ('E', "Rien n'est affirmé au seuil critique"),
    ('E', 'ne recompose pas ces premiers passages en une exécution hybride'),
    ('E', "La proposition établit l'existence, non l'unicité"),
    ('E', 'La contraction du déterminant n\'établit pas la stabilité'),
    ('E', "n'est pas un théorème de bifurcation"),
    ('G', "Ces énoncés ne définissent aucun opérateur de congruence nouveau"),
    ('G', "L'origine n'y est pas qualifiée d'attracteur"),
    ('H', 'Elle ne dit rien sous extinction approchée'),
    ('L', 'ni structure stratifiée, ni objet arborescent nouveau'),
    # vérifications complémentaires de la validation CS3
    ('D', 'Elle est distincte de la composition chronologique des épisodes'),
    ('E', "aucune instabilité non linéaire du repos périodique n'en est déduite"),
    ('E', "n'utilisent ni \\(\\gamma_0>0\\)"),
    ('E', 'Seule cette condition spectrale est transportée'),
    ('L', "Seule sa descente au quotient d'observation est une ultramétrique"),
]
# Écarts attendus des contrôles historiques, état CS3
ECARTS_CS2 = {
    'C2': "CS2-E-E30 : la note de portée provisoire (A-CS-20) est remplacée par prop:E-gK-premiers-passages (CS3-E-E02)",
    'C4': 'labels nouveaux : les 15 labels CS3 (ctrl_cs2 n\'admet aucun label nouveau)',
    'C6': 'ctrl_cs1 : même cause (C4, labels CS3)',
}


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def c0():
    ok = True
    for chemin in ('Volume_I/_EN_', 'audits/G0', 'audits/CS/CS1', 'audits/CS/CS2'):
        d = run(['git', 'diff', '--quiet', BASE, '--', chemin]).returncode == 0
        s = not run(['git', 'status', '--short', '--', chemin]).stdout
        print('  %-16s %s' % (chemin, 'inchangé' if d and s else 'MODIFIÉ'))
        ok &= d and s
    tags = run(['git', 'for-each-ref', '--format=%(refname:short)', 'refs/tags']).stdout.split()
    contenant = run(['git', 'tag', '--contains', BASE]).stdout.split()
    print('  tags : %d ; tags contenant la fin de CS2 : %s' % (len(tags), contenant or 'aucun'))
    ok &= not contenant
    branche = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    print('  branche : %s' % branche)
    ok &= branche == 'consolidation/cs'
    head = run(['git', '-C', LEAN, 'rev-parse', '--short', 'HEAD']).stdout.strip()
    modifs = [m for m in run(['git', '-C', LEAN, 'status', '--short']).stdout.split('\n') if m.strip()]
    print('  iws-lean HEAD %s (attendu %s) ; modifications locales : %s' % (head, LEAN_HEAD, modifs or 'aucune'))
    ok &= head == LEAN_HEAD and all(m.strip() == 'M lakefile.toml' for m in modifs)
    return ok


def main():
    ok = True
    corpus = {f: norm(open(f, encoding='utf-8').read()) for f in FR}
    print('C0 intégrité')
    ok &= c0()
    print('C1 formulations remplacées et formes proscrites (absentes attendues)')
    for cs0, motif in INTERDITS:
        hits = [os.path.basename(f) for f, t in corpus.items() if norm(motif) in t]
        print('  %-8s %-66s %s' % (cs0, motif[:66], 'OK' if not hits else 'PRÉSENTE : ' + ', '.join(hits)))
        ok &= not hits
    noms = sorted({(n, os.path.basename(f)) for f, t in corpus.items() for n in NOMS_LEAN if n in t})
    print('  noms de déclarations Lean (A-CS-08) : %d motifs ; présents : %s' % (len(NOMS_LEAN), noms or 'aucun'))
    ok &= not noms
    print('C2 formulations CS3 (clés du journal présentes)')
    manq = [(m[2], m[1]) for m in journal_cs3.META if norm(m[1]) not in corpus[m[0]]]
    print('  clés : %d ; absentes : %d %s' % (len(journal_cs3.META), len(manq), manq or ''))
    ok &= not manq
    print('C3 statuts de la table des énoncés')
    st = table_statuts()
    for lab, att in sorted(STATUTS.items()):
        v = st.get(lab)
        if v != att or lab in LABELS_CS3:
            print('  %-36s %-34s %s' % (lab, v, 'OK' if v == att else 'ATTENDU ' + att))
        ok &= v == att
    print('  statuts contrôlés : %d' % len(STATUTS))
    print('C4 labels et renvois')
    lab_fr, lab_en = labels(FR), labels(EN)
    manquants = sorted(r for r in refs(FR) if r not in lab_fr and not r.endswith('-'))
    base = set()
    pat = re.compile(r'\\label\{([^}#]*)\}|\\resultstep\{([^}#]*)\}|\\resultheading\{[^}]*\}\{([^}#]*)\}')
    for f in FR:
        base |= {next(g for g in m.groups() if g) for m in pat.finditer(run(['git', 'show', BASE + ':' + f]).stdout)}
    nouveaux, disparus = lab_fr - base, base - lab_fr
    print('  labels FR : %d ; renvois non résolus : %d %s' % (len(lab_fr), len(manquants), manquants or ''))
    print('  labels nouveaux : %d (attendus %d) ; disparus : %s' % (len(nouveaux), len(LABELS_CS3),
                                                                    sorted(disparus) or 'aucun'))
    ok &= not manquants and nouveaux == LABELS_CS3 and not disparus and (lab_fr - lab_en) == LABELS_FR_SANS_EN
    print('  FR absents de _EN_ : %d (attendus : labels CS3 + label CS1) %s'
          % (len(lab_fr - lab_en), 'OK' if (lab_fr - lab_en) == LABELS_FR_SANS_EN else 'ÉCART'))
    print('C5 questions ouvertes de E et limites déclarées')
    e = corpus['Volume_I/Annexes/IWS_ANNEXE_E.tex']
    m = re.search(r'\\subsection\{Questions ouvertes\}(.*?)\\subsection', e)
    bloc = m.group(1) if m else ''
    for q in QUESTIONS_E:
        pres = norm(q) in bloc
        print('  %-70s %s' % (q, 'OK' if pres else 'ABSENTE'))
        ok &= pres
    ok &= '[}OUVERT{]' in bloc
    for a, motif in LIMITES:
        pres = norm(motif) in corpus['Volume_I/Annexes/IWS_ANNEXE_%s.tex' % a]
        print('  %s : %-66s %s' % (a, motif[:66], 'OK' if pres else 'ABSENTE'))
        ok &= pres
    for motif in ('obligation ouverte',):
        avant = sum(run(['git', 'show', BASE + ':' + f]).stdout.count(motif) for f in FR)
        apres = sum(open(f, encoding='utf-8').read().count(motif) for f in FR)
        print('  occurrences « %s » : %d (fin de CS2 : %d) %s' % (motif, apres, avant, 'OK' if apres == avant else 'ÉCART'))
        ok &= apres == avant
    print('C6 non-régression CS2 et CS1 (scripts inchangés), C7 suite G0')
    r = run([sys.executable, '-I', 'audits/CS/CS2/scripts/ctrl_cs2.py'])
    out = r.stdout
    c2 = re.search(r'clés : \d+ ; absentes : (\d+) (.*)', out)
    c2ok = c2 and c2.group(1) == '1' and 'CS2-E-E30' in c2.group(2)
    nv = re.search(r"labels nouveaux en CS2 : (\[.*?\])", out)
    c4ok = nv and set(eval(nv.group(1))) == LABELS_CS3  # noqa: S307 (liste imprimée par ctrl_cs2)
    autres = [l for l in out.splitlines() if re.search(r'PRÉSENTE|ATTENDU|INATTENDU|ABSENTE|MODIFIÉ', l)]
    g0 = all(k in out for k in ('persistance : absents', 'sites finaux : écarts')) and not autres
    print('  ctrl_cs2 : code %d ; C2 %s ; C4 %s ; autres écarts : %s' % (
        r.returncode, ECARTS_CS2['C2'] if c2ok else 'ÉCART', ECARTS_CS2['C4'] if c4ok else 'ÉCART', autres or 'aucun'))
    r1 = run([sys.executable, '-I', 'audits/CS/CS1/scripts/ctrl_cs1.py'])
    nv1 = re.search(r"labels nouveaux \(CS1\) : (\[.*?\])", r1.stdout)
    c6ok = nv1 and set(eval(nv1.group(1))) == LABELS_CS3 | {'eq:annexe-G-equivalence-ancree'}  # noqa: S307
    autres1 = [l for l in r1.stdout.splitlines() if re.search(r'PRÉSENTE|ATTENDU|INATTENDU|ABSENTE', l)]
    print('  ctrl_cs1 : code %d ; C4 %s ; autres écarts : %s' % (
        r1.returncode, ECARTS_CS2['C6'] if c6ok else 'ÉCART', autres1 or 'aucun'))
    print('  suite G0 (via ctrl_cs2) : %s' % ('échecs classés ; persistance et sites finaux identiques à CS2'
                                              if g0 else 'ÉCART'))
    ok &= bool(c2ok and c4ok and c6ok and g0 and not autres1)
    restes = run(['git', 'status', '--short', '--', 'audits/G0']).stdout
    print('  archives G0 après contrôles : %s' % ('intactes' if not restes else restes))
    ok &= not restes
    print('résultat : %s' % ('conforme' if ok else 'NON CONFORME'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
