#!/usr/bin/env python3
"""CS1 — génération des lignes CS1 de audits/CS/JOURNAL_FR.csv.

Les extraits avant/après sont tirés mécaniquement du différentiel entre la référence
(commit BASE, état initial de CS1) et l'arbre de travail : ce sont des extraits exacts.
Les blocs de différence voisins (écart <= GAP lignes) sont regroupés en une modification ;
chaque modification reçoit ses métadonnées par une clé textuelle unique (META). Le script
échoue si un bloc n'est couvert par aucune clé, ou si une clé ne couvre aucun bloc.

Les extraits « après » sont lus au commit CIBLE (commit CS1), non dans l'arbre de travail.
Usage (depuis la racine du dépôt IWS) : python3 -I audits/CS/CS1/scripts/journal_cs1.py
"""
import csv
import difflib
import re
import subprocess
import sys

BASE = 'e6d9c77'
# Commit portant les modifications françaises de CS1 (renseigné après validation, A-CS : commit documentaire)
CIBLE = '3580b46304d087432c1cff78b963b5737ab9a657'
COMMIT_FR = CIBLE
OUT = 'audits/CS/JOURNAL_FR.csv'
GAP = 10
CHAMPS = ['id_mod', 'id_cs0', 'fichier_FR', 'label', 'lignes_avant', 'lignes_apres', 'nature',
          'texte_avant', 'texte_apres', 'objet_math', 'site_EN', 'traduction_requise',
          'commit_FR', 'etat_EN']

# (fichier, clé, id_mod, id_cs0, nature, objet_math, traduction)
A = 'Volume_I/Annexes/IWS_ANNEXE_'
META = [
    # Lot 1 — S1 (N1–N5) et propagation
    (A + 'G.tex', "C'est sur la classe complète", 'CS1-L1-E01', 'CS0-062', 'correction (propagation)',
     'I.G.OBS_EQUIVALENCE ; I.G.ANCHORED_EQUIVALENCE', 'scientifique'),
    (A + 'G.tex', "lorsque l'équivalence considérée y est une", 'CS1-L1-E02', 'CS0-062', 'terminologie',
     'I.G.OBS_EQUIVALENCE ; I.G.ANCHORED_EQUIVALENCE', 'scientifique'),
    (A + 'G.tex', r'\paragraph{Équivalences ancrées.}', 'CS1-L1-E03', 'CS0-061', 'définition',
     'I.G.ANCHORED_EQUIVALENCE', 'scientifique ; notationnelle'),
    (A + 'G.tex', 'Par conséquent, pour une lecture terminale', 'CS1-L1-E04', 'CS0-060', 'correction',
     'I.G.ANCHORED_EQUIVALENCE (transport, eq:annexe-G-transport)', 'scientifique'),
    (A + 'G.tex', 'Prenons \\(\\mathcal H\\in\\mathcal H_0^{-1}\\mathfrak B\\)', 'CS1-L1-E05', 'CS0-060',
     'correction (démonstration)', 'I.G.ANCHORED_EQUIVALENCE', 'scientifique'),
    (A + 'G.tex', r'\item[\textnormal{(i)}]', 'CS1-L1-E06', 'CS0-059 ; CS0-062', 'correction',
     'I.G.OBS_EQUIVALENCE ; I.G.ANCHORED_EQUIVALENCE (congruence de Nerode)', 'scientifique'),
    (A + 'G.tex', "ancrée en \\(\\mathcal H_0\\)\n  pour une lecture de chemin) vers", 'CS1-L1-E07', 'CS0-062',
     'tableau', 'niveaux de classe requis (annexe-histoires-table-portee)', 'scientifique'),
    (A + 'G.tex', "requiert la classe complète", 'CS1-L1-E14', 'CS0-062', 'correction (propagation)',
     'niveaux de classe requis (annexe-histoires-table-portee)', 'scientifique'),
    (A + 'G.tex', "& Lecture ancrée du segment terminal", 'CS1-L1-E08', 'CS0-061', 'notation',
     'I.G.ANCHORED_EQUIVALENCE', 'notationnelle'),
    (A + 'G.tex', r'\text{classe complète des continuations}', 'CS1-L1-E09', 'CS0-062', 'correction',
     'conclusion de l\'annexe G', 'scientifique'),
    (A + 'L.tex', "c'est le quotient d'observation complet", 'CS1-L1-E10', 'CS0-063', 'terminologie',
     'I.G.OBS_EQUIVALENCE (quotient d\'observation complet)', 'scientifique'),
    ('Volume_I/main.tex', 'ce rôle revient à une équivalence plus fine', 'CS1-L1-E11', 'CS0-064', 'correction',
     'I.G.OBS_EQUIVALENCE ; I.G.ANCHORED_EQUIVALENCE', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{lem:G-transport-prefixe}', 'CS1-L1-E12', 'CS0-059 ; CS0-060',
     'table des énoncés', 'lem:G-transport-prefixe ; prop:G-congruence-nerode', 'scientifique'),
    # Lot 2 — B et propagation au livre I
    (A + 'B.tex', r'On suppose \(\zeta\geq0\).', 'CS1-L2-E01', 'CS0-007', 'hypothèse',
     'borne du forçage B', 'scientifique'),
    (A + 'B.tex', r'de sorte que \(\delta=\delta(\widehat R)\)', 'CS1-L2-E02',
     'CS0-011 (anticipée en CS1) ; CS0-009 (anticipée en CS1, partiellement)', 'correction (démonstration)',
     'argument de franchissement ; R_\\infty ; \\nu(\\widehat R)', 'scientifique'),
    (A + 'B.tex', 'conjonction\ndes deux inégalités', 'CS1-L2-E03', 'CS0-006 ; CS0-008 (anticipée en CS1)',
     'correction', '(Z_R^\\sharp) ; R_\\infty', 'scientifique ; notationnelle'),
    (A + 'B.tex', r'Supposons \(\zeta\geq0\) et la condition \((S)\)', 'CS1-L2-E04',
     'CS0-006 ; CS0-007 ; CS0-009 (anticipée en CS1, partiellement)', 'hypothèse',
     'prop:B-bornitude-conditionnelle', 'scientifique'),
    (A + 'B.tex', r'\begin{array}{c}', 'CS1-L2-E05', 'CS0-007', 'limite / obligation',
     'bilan de l\'annexe B', 'scientifique'),
    ('Volume_I/IWS_PART_I.tex', r'et pour \(\zeta\geq0\), de sorte que', 'CS1-L2-E06', 'CS0-007', 'hypothèse',
     'estimation de flot (livre I)', 'scientifique'),
    ('Volume_I/IWS_PART_I.tex', 'Lorsque le dénominateur ci-dessous est', 'CS1-L2-E07',
     'CS0-011 (anticipée en CS1) ; CS0-009 (anticipée en CS1, partiellement)', 'correction (démonstration)',
     'argument de franchissement (livre I)', 'scientifique'),
    ('Volume_I/IWS_PART_I.tex', 'Il suffit alors d\'imposer la condition', 'CS1-L2-E08',
     'CS0-006 ; CS0-008 (anticipée en CS1) ; CS0-007', 'correction',
     '(Z_R^\\sharp) ; prop:t1-bornitude-conditionnelle', 'scientifique ; notationnelle'),
    ('Volume_I/IWS_PART_I.tex', r'sous les conditions suffisantes \(\zeta\geq0\)', 'CS1-L2-E09',
     'CS0-006 ; CS0-007', 'limite / obligation', 'bilan du livre I (t1-limite-de-la-preuve)', 'scientifique'),
    ('Volume_I/IWS_PART_I.tex', r'Ce décompte suppose déjà', 'CS1-L2-E12',
     'CS0-011 (anticipée en CS1)', 'correction (démonstration)', 'argument de franchissement (livre I)',
     'scientifique'),
    ('Volume_I/IWS_PART_I.tex', r'Sous \(\zeta\geq0\), \((S)\) et \((Z_R^\sharp)\), avec', 'CS1-L2-E13',
     'CS0-006 ; CS0-007 ; CS0-008 (anticipée en CS1) ; CS0-009 (anticipée en CS1, partiellement)', 'hypothèse',
     'prop:t1-bornitude-conditionnelle', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{prop:t1-bornitude-conditionnelle}', 'CS1-L2-E10', 'CS0-006 ; CS0-007',
     'table des énoncés', 'prop:t1-bornitude-conditionnelle', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{prop:B-bornitude-conditionnelle}', 'CS1-L2-E11', 'CS0-006 ; CS0-007',
     'table des énoncés', 'prop:B-bornitude-conditionnelle', 'scientifique'),
    # Lot 3 — H et I
    (A + 'H.tex', "c'est-à-dire à l'échange des valeurs", 'CS1-L3-E01', 'CS0-083', 'hypothèse',
     'eq:annexe-H-omega-seuil (orientation)', 'scientifique'),
    (A + 'H.tex', "l'intervalle $J$ contenant les contenus", 'CS1-L3-E02', 'CS0-083', 'correction',
     'cor:H-equation-seuil', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{cor:H-equation-seuil}', 'CS1-L3-E03', 'CS0-083', 'table des énoncés',
     'cor:H-equation-seuil', 'scientifique'),
    (A + 'I.tex', r'\emph{point de bascule} si $f$', 'CS1-L3-E04', 'CS0-084', 'correction',
     'cor:I-localisation-bascules', 'scientifique'),
    (A + 'I.tex', 'La coordonnée $z_i$ est active localement en $z$', 'CS1-L3-E05', 'CS0-085', 'définition',
     'activité locale (annexe-I-activite)', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{cor:I-localisation-bascules}', 'CS1-L3-E06', 'CS0-084',
     'table des énoncés', 'cor:I-localisation-bascules', 'scientifique'),
    # Lot 4 — J
    (A + 'J.tex', "$g_C$ donnant l'issue par son signe", 'CS1-L4-E01',
     'CS0-086 ; CS0-087 ; CS0-089 (PD-J1, PD-J2 : anticipées en CS1)', 'correction',
     'prop:J-pli-couture (1), hypothèse 4', 'scientifique'),
    (A + 'J.tex', r'$C^\circ$ est ouvert dans $D_{\mathrm r}$', 'CS1-L4-E02', 'CS0-086 ; CS0-087',
     'correction (démonstration)', 'prop:J-pli-couture (1)', 'scientifique'),
    (A + 'J.tex', "Enfin, soient $C$ et $C'$ deux cellules", 'CS1-L4-E03', 'CS0-088', 'correction (démonstration)',
     'prop:J-pli-couture (4)', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{prop:J-pli-couture}', 'CS1-L4-E04', 'CS0-086', 'table des énoncés',
     'prop:J-pli-couture', 'scientifique'),
    # Lot 5 — L
    (A + 'L.tex', r'\emph{seuil de', 'CS1-L5-E01', 'CS0-100', 'correction', 'dendrogramme (annexe-L-arbre)',
     'scientifique'),
    # Lot 6 — statuts (K, D), nomenclature, table
    (A + 'K.tex', 'obligation de preuve ouverte.}', 'CS1-L6-E01', 'CS0-095 (A-CS-01, A-CS-14)', 'limite / obligation',
     'lem:K-identite-executions', 'scientifique'),
    (A + 'K.tex', r'\paragraph{Statut.}', 'CS1-L6-E02', 'CS0-095', 'limite / obligation',
     'lem:K-identite-executions ; thm:K-equivalence-plasticite ; cor:K-invariance-frontiere', 'scientifique'),
    (A + 'L.tex', r'\emph{Application conditionnelle.}', 'CS1-L6-E03', 'CS0-095 ; CS0-102 (partiellement)',
     'limite / obligation', 'cor:L-invariance-rebapteme', 'scientifique'),
    (A + 'L.tex', "dès lors que l'identité des exécutions", 'CS1-L6-E04', 'CS0-095 ; CS0-102 (partiellement)',
     'limite / obligation', 'conclusion de l\'annexe L', 'scientifique'),
    ('Volume_I/IWS_PART_III.tex', 'instance conditionnelle de cette sous-détermination', 'CS1-L6-E05', 'CS0-095',
     'limite / obligation', 'thm:K-equivalence-plasticite (livre III)', 'scientifique'),
    ('Volume_I/IWS_PART_I.tex', 'La table des énoncés applique cette taxonomie', 'CS1-L6-E06', 'CS0-124',
     'définition', 'taxonomie des statuts ([OUVERT], [PROP-COND])', 'scientifique'),
    ('Volume_I/IWS_PART_II.tex', r'\resultheading{Proposition}{prop:t2-branche-resistante}', 'CS1-L6-E07',
     'CS0-026', 'hypothèse', 'prop:t2-branche-resistante (statut [PROP])', 'scientifique'),
    ('Volume_I/IWS_PART_II.tex', 'Cette branche naît localement par une bifurcation', 'CS1-L6-E08', 'CS0-026',
     'correction', 'conclusion du livre II', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{prop:t2-branche-resistante}', 'CS1-L6-E09', 'CS0-026 ; CS0-124',
     'table des énoncés', 'prop:t2-branche-resistante', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{lem:K-identite-executions}', 'CS1-L6-E10', 'CS0-095 ; CS0-124',
     'table des énoncés', 'lem:K-identite-executions ; thm:K-equivalence-plasticite', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{cor:K-invariance-frontiere}', 'CS1-L6-E11', 'CS0-095 ; CS0-124',
     'table des énoncés', 'cor:K-invariance-frontiere', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{cor:L-invariance-rebapteme}', 'CS1-L6-E12', 'CS0-095 ; CS0-102 ; CS0-124',
     'table des énoncés', 'cor:L-invariance-rebapteme', 'scientifique'),
    # Lot 7 — clôture de CS1 : arbitrages A-CS-12 à A-CS-14 et vérifications complémentaires
    (A + 'A.tex', r'B=|\zeta|\sqrt d+u_{\max}.', 'CS1-L7-E01', 'CN-A-ζ (découverte CS1, A-CS-12)', 'correction',
     'constante B de non-explosion (annexe A)', 'scientifique'),
    (A + 'A.tex', r'\(|\zeta|\sqrt d\), quel que soit le signe', 'CS1-L7-E02', 'CN-A-ζ (découverte CS1, A-CS-12)',
     'correction (démonstration)', 'majoration du couplage (annexe A)', 'scientifique'),
    ('Volume_I/IWS_PART_I.tex', r'borne la norme de ce terme par \(|\zeta|\sqrt d\)', 'CS1-L7-E03',
     'CN-A-ζ (découverte CS1, A-CS-12)', 'correction', 'couplage relationnel (livre I)', 'scientifique'),
    ('Volume_I/IWS_PART_I.tex', (r'B=|\zeta|\sqrt d+u_{\max}.', 't1-absence-dexplosion-pendant-le-flot'), 'CS1-L7-E04',
     'CN-A-ζ (découverte CS1, A-CS-12)', 'correction', 'constante B de non-explosion pendant le flot (livre I)',
     'scientifique'),
    ('Volume_I/IWS_PART_I.tex', (r'B=|\zeta|\sqrt d+u_{\max}.', 't1-absence-daccumulation-de-sauts-en-temps-fini'), 'CS1-L7-E05', 'CN-A-ζ (découverte CS1, A-CS-12)',
     'correction', 'non-explosion hybride (livre I)', 'scientifique'),
    ('Volume_I/IWS_PART_I.tex', r'B=|\zeta|\sqrt d+u_{\max}=\zeta\sqrt d', 'CS1-L7-E06',
     'CN-A-ζ (découverte CS1, A-CS-12) ; CS0-007', 'correction', 'constante B sous ζ≥0 (bornitude, livre I)',
     'scientifique'),
    (A + 'K.tex', r'\emph{Volet structurel.}', 'CS1-L7-E07', 'CS0-095 (A-CS-14)', 'statut',
     'cor:K-horloge-ontologie', 'scientifique'),
    (A + 'K.tex', 'témoin du volet structurel (i)', 'CS1-L7-E08', 'CS0-095 (A-CS-14)', 'statut',
     'cor:K-horloge-ontologie (validation numérique)', 'scientifique'),
    (A + 'K.tex', 'indécidable comme ontologie sous la conclusion', 'CS1-L7-E09', 'CS0-095 (A-CS-01, A-CS-14)',
     'statut', 'registre de statut de K', 'scientifique'),
    ('Volume_I/TABLE_ENONCES.tex', r'\ref{cor:K-horloge-ontologie}', 'CS1-L7-E10', 'CS0-095 ; CS0-124 (A-CS-14)',
     'table des énoncés', 'cor:K-horloge-ontologie', 'scientifique'),
    (A + 'L.tex', r'\emph{Résultat général.}', 'CS1-L7-E11', 'CS0-095 ; CS0-102 (A-CS-13)', 'statut',
     'cor:L-invariance-rebapteme', 'scientifique'),
    (A + 'J.tex', r"\overline C\cap\overline{C'}\subseteq K_\kappa", 'CS1-L7-E12', 'CS0-088 (vérification de clôture)',
     'précision', 'prop:J-pli-couture (4)', 'scientifique'),
    (A + 'J.tex', 'contient lui-même un voisinage ambiant', 'CS1-L7-E13', 'CS0-086 (vérification de clôture)',
     'précision (démonstration)', 'prop:J-pli-couture (1), condition différentielle', 'scientifique'),
    (A + 'L.tex', 'Sans séparatrice, la profondeur est infinie', 'CS1-L7-E14', 'CS0-100 (vérification de clôture)',
     'précision', 'atteinte de l\'infimum (annexe-L-arbre)', 'scientifique'),
    ('Volume_I/IWS_PART_II.tex', 'conditions de friction du modèle', 'CS1-L7-E15', 'CS0-026 ; CS0-025 (vérification de clôture)',
     'hypothèse', 'conclusion du livre II (transcritique, échange de stabilité)', 'scientifique'),
]

# Ligne hors manuscrit : registre des notations (A-CS-03)
REGISTRE = dict(
    id_mod='CS1-L1-E13', id_cs0='CS0-061', fichier_FR='notations/registry.yaml',
    label='I.G.ANCHORED_EQUIVALENCE', lignes_avant='—', lignes_apres='objet inséré après I.G.OBS_EQUIVALENCE',
    nature='notation',
    texte_avant='(absent)',
    texte_apres=('objet I.G.ANCHORED_EQUIVALENCE (phase CS1) : \\mathcal R_X^{\\mathfrak r,\\mathrm{fin}}(\\mathcal H_0\\cdot'
                 '\\mathcal H\\,;\\mathcal H) ; X\\sim^{\\mathrm{anc}(\\mathcal H_0)}_{\\mathfrak B,\\mathfrak r}Y ; '
                 'X\\sim^{\\mathrm{anc}}_{\\mathfrak B,\\mathfrak r}Y ; aucune macro ; sorties régénérées : '
                 'canonical.yaml, NOTATIONS.md (iws-notations.sty inchangé)'),
    objet_math='I.G.ANCHORED_EQUIVALENCE', site_EN='registre commun (notation identique FR/EN, A-CS-03)',
    traduction_requise='notationnelle', commit_FR=COMMIT_FR, etat_EN='à faire')


def git_show(path, rev=BASE):
    r = subprocess.run(['git', 'show', rev + ':' + path], capture_output=True, text=True, check=True)
    return r.stdout.splitlines()


def label_before(lines, j):
    pat = re.compile(r'\\(?:label|resultstep)\{([^}]*)\}|\\resultheading\{[^}]*\}\{([^}]*)\}')
    for k in range(min(j, len(lines) - 1), -1, -1):
        m = list(pat.finditer(lines[k]))
        m = [x for x in m if '#' not in (x.group(1) or x.group(2))]
        if m:
            return m[-1].group(1) or m[-1].group(2)
    return 'sans label (chapitre non étiqueté)'


def clusters(a, b, gap):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    blocs = [(i1, i2, j1, j2) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal']
    out = []
    for bl in blocs:
        if out and bl[2] - out[-1][3] <= gap:
            p = out[-1]
            out[-1] = (p[0], bl[1], p[2], bl[3])
        else:
            out.append(bl)
    return out


def cle_ok(cle, avant, apres, label):
    """Clé textuelle, ou couple (texte, label) lorsque le même texte figure dans plusieurs blocs."""
    if isinstance(cle, tuple):
        return (cle[0] in apres or cle[0] in avant) and label == cle[1]
    return cle in apres or cle in avant


def main():
    files = subprocess.run(['git', 'diff', '--name-only', BASE, CIBLE, '--', 'Volume_I'], capture_output=True,
                           text=True, check=True).stdout.split()
    files = [f for f in files if '/_EN_/' not in f]
    rows, used, err = [], set(), []
    for f in files:
        a, b = git_show(f), git_show(f, CIBLE)
        gap = 0 if f.endswith('TABLE_ENONCES.tex') else GAP
        for i1, i2, j1, j2 in clusters(a, b, gap):
            avant, apres = '\n'.join(a[i1:i2]), '\n'.join(b[j1:j2])
            lab0 = label_before(b, j1)
            hits = [m for m in META if m[0] == f and cle_ok(m[1], avant, apres, lab0)]
            if not hits:
                err.append('bloc non couvert : %s l. %d-%d' % (f, j1 + 1, j2))
                continue
            used.update(m[2] for m in hits)
            ids = ' + '.join(m[2] for m in hits)
            label = label_before(b, j1)
            if f.endswith('TABLE_ENONCES.tex'):
                m = re.search(r'\\ref\{([^}]*)\}', apres)
                label = m.group(1) if m else label
            rows.append(dict(
                id_mod=ids, id_cs0=' ; '.join(dict.fromkeys(m[3] for m in hits)), fichier_FR=f, label=label,
                lignes_avant='%d-%d' % (i1 + 1, i2) if i2 > i1 else 'insertion après %d' % i1,
                lignes_apres='%d-%d' % (j1 + 1, j2) if j2 > j1 else 'suppression avant %d' % (j1 + 1),
                nature=' ; '.join(dict.fromkeys(m[4] for m in hits)), texte_avant=avant, texte_apres=apres,
                objet_math=' ; '.join(dict.fromkeys(m[5] for m in hits)),
                site_EN='%s, label %s' % (f.replace('Volume_I/', 'Volume_I/_EN_/'), label),
                traduction_requise=' ; '.join(dict.fromkeys(m[6] for m in hits)),
                commit_FR=COMMIT_FR, etat_EN='à faire'))
    for m in META:
        if m[2] not in used:
            err.append('clé sans bloc : %s (%s)' % (m[2], str(m[1])[:40]))
    if err:
        print('\n'.join(err))
        sys.exit(1)
    rows.append(REGISTRE)
    rows.sort(key=lambda r: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', r['id_mod'])])
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=CHAMPS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)
    print('lignes : %d ; fichiers : %d ; entrées META : %d' % (len(rows), len(files) + 1, len(META)))


if __name__ == '__main__':
    main()
