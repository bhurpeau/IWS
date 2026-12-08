#!/usr/bin/env python3
"""CS1 — contrôles textuels, de statuts, de labels et de non-régression notationnelle.

Ces contrôles sont des contrôles de texte : ils ne constituent pas une preuve de cohérence
scientifique (CS1_rapport.md, § 6). Contrôles :
  C1  formes fautives corrigées en CS1 : absentes du français (espaces normalisés) ;
  C2  formes corrigées attendues : présentes ;
  C3  statuts de la table des énoncés pour les énoncés traités en CS1 ;
  C4  labels : tout \\ref, \\eqref, \\autoref résolu ; labels nouveaux par rapport à la
      référence ; labels français absents de la version anglaise (attendus : nouveaux labels) ;
  C5  suite de tests G0 (notations/scripts/tests) : échecs classés en écarts attendus et
      inattendus ; les archives G0 éventuellement réécrites par les tests sont restaurées.
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS1/scripts/ctrl_cs1.py
Code de sortie : 0 si conforme.
"""
import glob
import os
import re
import subprocess
import sys

BASE = 'e6d9c77'
FR = sorted(glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex'))
EN = sorted(glob.glob('Volume_I/_EN_/*.tex') + glob.glob('Volume_I/_EN_/Annexes/*.tex'))


def norm(s):
    return re.sub(r'\s+', ' ', s)


def corpus(files):
    return {f: norm(open(f, encoding='utf-8').read()) for f in files}


INTERDITS = [
    ('PD-B-C', r'r_JC'),
    ('PD-B-C', r'r_J C'),
    ('CS0-063', 'quotient de Nerode lorsque le budget est complet'),
    ('CS0-059', r'Soit \(\IWSRes\) une lecture terminale ou une lecture de chemin compatible au suffixe. La relation'),
    ('CS0-060', "même convention d'ancrage terminal pour les histoires préfixées"),
    ('CS0-062', r"est le quotient comportemental complet à la résolution \(\IWSRes\)"),
    ('CS0-064', "définit une congruence comportementale. Le manuscrit réserve pour cette raison"),
    ('CS0-083', 'les points de bascule $b$ de la famille préfixée sont les solutions de'),
    ('CS0-084', r'les points de bascule de la famille sont contenus dans \[ H^{-1}'),
    ('CS0-085', "s'il existe un voisinage $U\\ni z$ sur lequel la carte de réponse ne se factorise pas"),
    ('CS0-086', 'si $g_C$ est de classe $C^1$ et zéro une valeur régulière'),
    ('CS0-087', "en l'absence de plateau de signe, elle lui est égale localement"),
    ('CS0-088', 'incluses dans le complément des intérieurs'),
    ('CS0-100', "une bifurcation marque l'apparition d'une histoire séparatrice"),
    ('CS0-011', 'Un argument de premier franchissement montre donc'),
    ('CS0-095', 'instance exacte de cette sous-détermination'),
    ('CN-A-ζ', r'B=\zeta\sqrt d'),
    ('CN-A-ζ', r'borne ce terme par \(\zeta\sqrt d\)'),
    ('A-CS-14', r'\paragraph{Esquisse de démonstration.}'),
    ('A-CS-14', 'éventuellement sa loi d\'usage et son échelle de temps.'),
]

ATTENDUS = [
    ('Volume_I/Annexes/IWS_ANNEXE_G.tex', r'\label{eq:annexe-G-equivalence-ancree}'),
    ('Volume_I/Annexes/IWS_ANNEXE_G.tex', r'X\sim^{\mathrm{anc}}_{\mathfrak M,\IWSRes}Y'),
    ('Volume_I/Annexes/IWS_ANNEXE_G.tex', r'\emph{quotient comportemental complet ancré}'),
    ('Volume_I/Annexes/IWS_ANNEXE_B.tex', r'On suppose \(\zeta\geq0\).'),
    ('Volume_I/Annexes/IWS_ANNEXE_B.tex', r'R \geq 2r_JR_\infty'),
    ('Volume_I/IWS_PART_I.tex', r'Sous \(\zeta\geq0\), \((S)\) et \((Z_R^\sharp)\)'),
    ('Volume_I/Annexes/IWS_ANNEXE_K.tex', r'\paragraph{Argument de correspondance --- obligation de preuve ouverte.}'),
    ('Volume_I/Annexes/IWS_ANNEXE_K.tex', r'\emph{Volet conditionnel.}'),
    ('Volume_I/Annexes/IWS_ANNEXE_L.tex', r'\emph{Application conditionnelle.}'),
    ('Volume_I/Annexes/IWS_ANNEXE_A.tex', r'B=|\zeta|\sqrt d+u_{\max}.'),
    ('Volume_I/IWS_PART_I.tex', r'B=|\zeta|\sqrt d+u_{\max}.'),
    ('Volume_I/Annexes/IWS_ANNEXE_J.tex', r"\overline C\cap\overline{C'}\subseteq K_\kappa"),
    ('Volume_I/IWS_PART_I.tex', r'La table des énoncés applique cette taxonomie'),
]

STATUTS = {
    'prop:t1-bornitude-conditionnelle': '[PROP-COND]',
    'prop:t2-branche-resistante': '[PROP]',
    'prop:B-bornitude-conditionnelle': '[PROP-COND]',
    'lem:G-transport-prefixe': '[PROP]',
    'prop:G-congruence-nerode': '[PROP]',
    'cor:H-equation-seuil': '[PROP]',
    'cor:I-localisation-bascules': '[PROP]',
    'prop:J-pli-couture': '[PROP]',
    'lem:K-identite-executions': '[OUVERT]',
    'thm:K-equivalence-plasticite': '[PROP-COND]',
    'cor:K-invariance-frontiere': '[PROP-COND]',
    'cor:K-horloge-ontologie': '[PROP] ; volet (ii) : [PROP-COND]',
    'cor:L-invariance-rebapteme': '[PROP] ; cas K : [PROP-COND]',
}

LABELS_NOUVEAUX_ATTENDUS = {'eq:annexe-G-equivalence-ancree'}

# Échecs G0 attendus après CS1, avec motif
G0_ATTENDUS = {
    'test_iws_lean_non_modifie': 'environnement : main de iws-lean postérieur au commit gelé de G0 (échoue aussi à la référence)',
    'test_differentiel_documentaire_conforme': 'environnement (idem, échoue aussi à la référence)',
    'test_differentiel_documentaire_G09e': 'environnement (idem, échoue aussi à la référence)',
    'test_extension_limitee_aux_creations_prevues': 'registre : objet CS1 I.G.ANCHORED_EQUIVALENCE (A-CS-03), hors créations G0',
    'test_tracabilite_et_champs_historiques': 'registre : objet CS1 absent de reference_305 (archive G0 non réécrite)',
    'test_chaque_objet_a_un_bilan': 'registre : objet CS1 sans bilan de crosswalk G0',
    'test_build_sans_erreur': 'registre : objet CS1 sans bilan de crosswalk G0',
    'test_check_depot': 'registre : 307 objets au lieu de 306 (état G0.9 figé)',
    'test_persistance_reproductible': 'manuscrit : 4 sites rédactionnels G0 réécrits par CS1 — G0 L1-E03 (énoncé faux, N4 : CS1-L1-E02), G0 L4-E07 (registre K, A-CS-14), G0 L4-E08 (table K4, A-CS-01 : CS1-L6-E10), G0 L4-E11 (corollaire L, A-CS-13 : CS1-L6-E03) ; terminologie « présentations état--loi » conservée',
    'test_sites_finaux_a_jour': 'manuscrit : site LX-02 (livre I l. 626) décalé de 2 lignes par l\'insertion CS1-L6-E06 (l. 36-37) ; les 18 autres références identiques à la référence',
}


def table_statuts():
    out = {}
    for line in open('Volume_I/TABLE_ENONCES.tex', encoding='utf-8'):
        m = re.match(r'\\ref\{([^}]*)\} & (.*?) & ', line)
        if m:
            out[m.group(1)] = re.sub(r'\\texttt\{\{\[\}([A-Z-]+)\{\]\}\}', r'[\1]', m.group(2)).strip()
    return out


def labels(files):
    pat = re.compile(r'\\label\{([^}#]*)\}|\\resultstep\{([^}#]*)\}|\\resultheading\{[^}]*\}\{([^}#]*)\}')
    s = set()
    for f in files:
        for m in pat.finditer(open(f, encoding='utf-8').read()):
            s.add(next(g for g in m.groups() if g))
    return s


def refs(files):
    pat = re.compile(r'\\(?:eq|auto)?ref\{([^}]*)\}')
    s = set()
    for f in files:
        s.update(pat.findall(open(f, encoding='utf-8').read()))
    return s


def base_labels():
    files = subprocess.run(['git', 'ls-tree', '-r', '--name-only', BASE, 'Volume_I'], capture_output=True,
                           text=True, check=True).stdout.split()
    pat = re.compile(r'\\label\{([^}#]*)\}|\\resultstep\{([^}#]*)\}|\\resultheading\{[^}]*\}\{([^}#]*)\}')
    s = set()
    for f in files:
        if f.endswith('.tex') and '/_EN_/' not in f:
            txt = subprocess.run(['git', 'show', BASE + ':' + f], capture_output=True, text=True).stdout
            for m in pat.finditer(txt):
                s.add(next(g for g in m.groups() if g))
    return s


def main():
    ok = True
    c = corpus(FR)
    print('C1 formes fautives (absentes attendues)')
    for cs0, motif in INTERDITS:
        hits = [f for f, t in c.items() if norm(motif) in t]
        print('  %-8s %-70s %s' % (cs0, motif[:70], 'OK' if not hits else 'PRÉSENTE : ' + ', '.join(hits)))
        ok &= not hits
    print('C2 formes corrigées (présentes attendues)')
    for f, motif in ATTENDUS:
        pres = norm(motif) in c[f]
        print('  %-40s %-60s %s' % (os.path.basename(f), motif[:60], 'OK' if pres else 'ABSENTE'))
        ok &= pres
    print('C3 statuts de la table des énoncés')
    st = table_statuts()
    for lab, att in STATUTS.items():
        v = st.get(lab)
        print('  %-36s %-30s %s' % (lab, v, 'OK' if v == att else 'ATTENDU ' + att))
        ok &= v == att
    print('C4 labels et renvois')
    lab_fr, lab_en = labels(FR), labels(EN)
    manquants = sorted(r for r in refs(FR) if r not in lab_fr and not r.endswith('-'))
    nouveaux = lab_fr - base_labels()
    print('  labels FR : %d ; renvois non résolus : %d %s' % (len(lab_fr), len(manquants), manquants or ''))
    print('  labels nouveaux (CS1) : %s' % sorted(nouveaux))
    print('  labels FR absents de _EN_ : %s (attendus pour CS7b : %s)' % (sorted(lab_fr - lab_en),
                                                                    sorted(LABELS_NOUVEAUX_ATTENDUS)))
    ok &= not manquants and nouveaux == LABELS_NOUVEAUX_ATTENDUS and (lab_fr - lab_en) == LABELS_NOUVEAUX_ATTENDUS
    print('C5 suite G0')
    if subprocess.run(['git', 'diff', '--quiet', '--', 'audits/G0']).returncode != 0:
        print('  audits/G0 modifié avant le contrôle : arrêt')
        sys.exit(1)
    py = '.venv-g0/bin/python' if os.path.exists('.venv-g0/bin/python') else sys.executable
    r = subprocess.run([py, '-I', '-m', 'unittest', 'discover', '-s', 'notations/scripts/tests'],
                       capture_output=True, text=True)
    subprocess.run(['git', 'checkout', '--', 'audits/G0'], check=True)
    echecs = re.findall(r'^(?:FAIL|ERROR): (\S+)', r.stderr, re.M)
    total = re.search(r'^Ran (\d+) tests', r.stderr, re.M)
    print('  tests : %s ; échecs : %d' % (total.group(1) if total else '?', len(echecs)))
    for e in echecs:
        print('  %-45s %s' % (e, G0_ATTENDUS.get(e, 'INATTENDU')))
        ok &= e in G0_ATTENDUS
    restes = subprocess.run(['git', 'status', '--short', '--', 'audits/G0'], capture_output=True, text=True).stdout
    print('  archives G0 après restauration : %s' % ('intactes' if not restes else restes))
    ok &= not restes
    print('résultat : %s' % ('conforme' if ok else 'NON CONFORME'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
