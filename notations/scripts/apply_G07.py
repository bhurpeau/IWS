#!/usr/bin/env python3
"""G0.7 — application site par site d'un lot aux manuscrits, avec contrôles.

Fiche d'un lot : sites rédactionnels rédigés (notations/G07/lot_<L>_redactionnel.yaml) et sites de
substitution générés depuis l'état de base du lot (commit « base » : les textes sont lus par `git show`,
jamais dans l'arbre de travail). La fiche complète générée est notations/G07/lot_<L>.yaml.

Règles :
- chaque site rédactionnel a un texte « avant » unique dans son fichier et le même nombre de lignes avant
  et après ; un site ne chevauche aucun autre ;
- les substitutions sont sélectionnées par motif, dans la portée du lot (fichiers, lignes conjointes
  réservées à un lot ultérieur exclues), jamais par remplacement global ;
- un seul passage par ligne : les \\rho situés dans un site rédactionnel sont traités par ce site.

Modes (depuis la racine du dépôt) :
  --fiche        écrit la fiche complète générée
  --appliquer    applique le lot (refus si un fichier diffère de l'état de base)
  --controler    contrôles après application (code 0 conforme, 1 sinon)
  --retro DIR    écrit dans DIR une copie de Volume_I/ et Volume_II/ où les sites rédactionnels sont
                 rétablis (les substitutions sont conservées) : sert au contrôle de rendu
Références (trois niveaux, à ne pas confondre) :
- g0-baseline (c74fa04) : référence historique immuable. Inventaires figés G0.1, catalogue G0.4 et
  ses fichiers dérivés sont calculés sur elle (build_collisions.py lit les sources à ce tag) ;
- commit de départ d'un lot (« base » de lot_<L>_redactionnel.yaml) : référence intermédiaire
  d'application. La fiche est construite sur lui, la rétro-substitution le redonne, et les décomptes
  « attendu » de forbidden_patterns.yaml valent pour l'état de départ de G0.7 (6a637c8) ;
- état courant : corpus en cours d'harmonisation (arbre de travail).
Un lot clos est contrôlé sur son état de clôture, c'est-à-dire la base du lot suivant quand la fiche
de celui-ci existe ; sinon sur l'arbre de travail.
Usage : .venv-g0/bin/python -I notations/scripts/apply_G07.py --lot L1 --controler
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

import yaml

PAT = 'notations/forbidden_patterns.yaml'

LOTS = {
    'L1': dict(
        substitutions=[dict(motif='P-C1-RHO', avant='\\rho', apres='\\IWSRes', decisions=['C1'])],
        # lignes réservées à L2 (expressions conjointes, un seul passage) : lignes portant un motif de L2
        lignes_reservees=['P-C8-OMEGA-III', 'P-C8-OMEGA-HK', 'P-C8-U-III', 'P-C8-U-II', 'P-C7-SIGMA',
                          'P-C7-SIGMA-EXT', 'P-DA3-BOLDS', 'P-DA3-CALS', 'P-DB1-D', 'P-DC-A'],
        attendu_substitutions=306,
        motifs_soldes=['P-C6-PROF'],          # motifs entièrement traités par le lot
        motifs_reduits={'P-C1-RHO': 89},      # décompte résiduel attendu (traitement en L2)
        positif={'\\IWSRes': ('Volume_I/main.tex Volume_I/IWS_PART_III.tex Volume_I/Annexes/IWS_ANNEXE_[G-L].tex', 309)},
    ),
    'L2': dict(
        # un seul passage : toutes les occurrences des motifs de L2 sont traitées ensemble, site par site ;
        # « apres_indice » : écriture utilisée quand l'occurrence est un indice nu (précédée de « _ »)
        substitutions=[
            dict(motif='P-C1-RHO', avant='\\rho', apres='\\IWSRes', decisions=['C1']),
            dict(motif='P-C8-OMEGA-III', avant='\\Omega', apres='\\IWSProbeDom', decisions=['C8-C10']),
            dict(motif='P-C8-OMEGA-HK', avant='\\Omega', apres='\\IWSRespMap', decisions=['C8-C10']),
            dict(motif='P-C8-U-III', avant='u', apres='\\IWSProbe', decisions=['C8-C10']),
            dict(motif='P-C8-U-II', avant='u', apres='\\IWSProbe', decisions=['C8-C10-COMPL']),
            dict(motif='P-C7-SIGMA', avant='\\Sigma', apres='\\IWSFront', decisions=['C7']),
            dict(motif='P-DA3-BOLDS', avant='\\boldsymbol s', apres='\\IWSMem', decisions=['D-A3']),
            dict(motif='P-DA3-CALS', avant='\\mathcal S', apres='\\IWSContents', decisions=['D-A3']),
            dict(motif='P-DB1-D', avant='D', apres='D_{\\mathrm r}', apres_indice='{D_{\\mathrm r}}', decisions=['D-B1']),
            dict(motif='P-DC-A', avant='\\mathcal A', apres='\\mathcal A_1', decisions=['D-C']),
        ],
        lignes_reservees=[],
        # occurrences par motif (substitutions + occurrences traitées dans un site rédactionnel)
        attendu_par_motif={'P-C1-RHO': 89, 'P-C8-OMEGA-III': 28, 'P-C8-OMEGA-HK': 72, 'P-C8-U-III': 53,
                           'P-C8-U-II': 4, 'P-C7-SIGMA-EXT': 6, 'P-C7-SIGMA': 34, 'P-DA3-BOLDS': 6,
                           'P-DA3-CALS': 3, 'P-DB1-D': 12, 'P-DC-A': 3},
        # motifs nuls après le lot (cumul L1 + L2)
        motifs_soldes=['P-C6-PROF', 'P-C1-RHO', 'P-C8-OMEGA-III', 'P-C8-OMEGA-HK', 'P-C8-U-III', 'P-C8-U-II',
                       'P-C7-SIGMA-EXT', 'P-C7-SIGMA', 'P-DA3-BOLDS', 'P-DA3-CALS', 'P-DB1-D', 'P-DC-A'],
        motifs_reduits={},
        positif={
            '\\IWSRes': ('Volume_I/main.tex Volume_I/IWS_PART_III.tex Volume_I/Annexes/IWS_ANNEXE_[G-L].tex', 398),
            '\\IWSProbeDom': ('Volume_I/IWS_PART_III.tex', 28),
            '\\IWSRespMap': ('Volume_I/Annexes/IWS_ANNEXE_[H-K].tex', 72),
            '\\IWSProbe': ('Volume_I/IWS_PART_III.tex Volume_I/IWS_PART_II.tex', 58),
            '\\IWSFront': ('Volume_I/Annexes/IWS_ANNEXE_[IJK].tex', 34),
            '\\IWSMem': ('Volume_I/Annexes/IWS_ANNEXE_F.tex', 6),
            '\\IWSContents': ('Volume_I/Annexes/IWS_ANNEXE_H.tex', 4),
            'D_{\\mathrm r}': ('Volume_I/Annexes/IWS_ANNEXE_J.tex', 15),
            '\\mathcal A_1': ('Volume_I/IWS_PART_II.tex', 4),
        },
        # macros nouvelles de L2 : absentes de tout autre fichier du volume I
        macros_portee=['\\IWSContents', '\\IWSFront', '\\IWSMem', '\\IWSProbe', '\\IWSProbeDom', '\\IWSRespMap'],
        # contrôle de rendu : macros rendues par l'ancienne écriture ; les autres substitutions sont rétablies
        rendu={'\\IWSProbeDom': '\\Omega', '\\IWSRespMap': '\\Omega', '\\IWSProbe': 'u', '\\IWSFront': '\\Sigma',
               '\\IWSMem': '\\boldsymbol s', '\\IWSContents': '\\mathcal S'},
    ),
    'L3': dict(
        # « groupes » : écriture selon la plage de lignes (état de base) ; « table » : écriture selon le texte apparié
        substitutions=[
            dict(motif='P-C9-VTH', avant='\\vartheta', groupes=[
                dict(nom='A (réduction diagonale)', lignes=[(71, 71), (836, 839), (1343, 1376), (1736, 1806)],
                     apres='\\IWSDiag', decisions=['C9']),
                dict(nom='B (dimension un)', lignes=[(976, 1142), (1398, 1398)], apres='\\theta',
                     decisions=['C9', 'C9-COMPL']),
                dict(nom="C (points d'axe)", lignes=[(1241, 1273)], apres='\\theta_1', decisions=['C9', 'C9-COMPL'])]),
            dict(motif='P-DB2-C-I', avant='C', apres='R_\\infty', decisions=['D-B2']),
            dict(motif='P-DB2-C-B', avant='C', apres='R_\\infty', decisions=['D-B2']),
            dict(motif='P-DC-RB', avant='R_b', apres='\\widehat R', decisions=['D-C']),
            dict(motif='P-DC-GN', avant='\\mathcal G_N', apres='\\mathfrak G_N', decisions=['D-C']),
            dict(motif='P-DB4-A12-D', table={'a_1': 'a_{g}', 'a_2': 'a_{x}'}, decisions=['D-B4']),
            dict(motif='P-DB4-A12-II', table={'a_1': 'a_{g}', 'a_2': 'a_{x}'}, decisions=['D-B4-COMPL']),
        ],
        lignes_reservees=[],
        attendu_par_motif={'P-C9-VTH': 40, 'P-DB2-C-I': 4, 'P-DB2-C-B': 5, 'P-DC-RB': 14, 'P-DC-GN': 1,
                           'P-DB4-A12-D': 8, 'P-DB4-A12-II': 5},
        attendu_par_groupe={'A (réduction diagonale)': 18, 'B (dimension un)': 16, "C (points d'axe)": 5},
        motifs_soldes=['P-C6-PROF', 'P-C1-RHO', 'P-C8-OMEGA-III', 'P-C8-OMEGA-HK', 'P-C8-U-III', 'P-C8-U-II',
                       'P-C7-SIGMA-EXT', 'P-C7-SIGMA', 'P-DA3-BOLDS', 'P-DA3-CALS', 'P-DB1-D', 'P-DC-A',
                       'P-C9-VTH', 'P-DB2-C-I', 'P-DB2-C-B', 'P-DC-RB', 'P-DC-GN', 'P-DB4-A12-D', 'P-DB4-A12-II'],
        motifs_reduits={},
        positif={
            '\\IWSDiag': ('Volume_I/Annexes/IWS_ANNEXE_C.tex', 18),
            '\\theta': ('Volume_I/Annexes/IWS_ANNEXE_C.tex', 81),
            '\\theta_1': ('Volume_I/Annexes/IWS_ANNEXE_C.tex', 5),
            'R_\\infty': ('Volume_I/IWS_PART_I.tex Volume_I/Annexes/IWS_ANNEXE_B.tex', 9),
            '\\widehat R': ('Volume_I/IWS_PART_I.tex Volume_I/Annexes/IWS_ANNEXE_B.tex', 30),
            '\\mathfrak G_N': ('Volume_I/IWS_PART_I.tex', 3),
            'a_{g}': ('Volume_I/Annexes/IWS_ANNEXE_D.tex Volume_I/IWS_PART_II.tex', 5),
            'a_{x}': ('Volume_I/Annexes/IWS_ANNEXE_D.tex Volume_I/IWS_PART_II.tex', 8),
        },
        macros_portee=['\\IWSDiag'],
        rendu={'\\IWSDiag': '\\vartheta'},
    ),
    'L4': dict(
        # B5 : aucun motif lexical sûr dans forbidden_patterns ; motif local borné aux lignes arbitrées (base)
        motifs_locaux=[dict(id='LOC-B5-Q', fichiers=['Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex'],
                            motif='(?<![\\\\a-zA-Z])q(?![a-zA-Z])', lignes=(1262, 1286), decisions=['B5'])],
        substitutions=[dict(motif='LOC-B5-Q', avant='q', apres='j_0', apres_indice='{j_0}', decisions=['B5'])],
        lignes_reservees=[],
        attendu_par_motif={'LOC-B5-Q': 17, 'P-B9-K7': 3},
        motifs_soldes=['P-C6-PROF', 'P-C1-RHO', 'P-C8-OMEGA-III', 'P-C8-OMEGA-HK', 'P-C8-U-III', 'P-C8-U-II',
                       'P-C7-SIGMA-EXT', 'P-C7-SIGMA', 'P-DA3-BOLDS', 'P-DA3-CALS', 'P-DB1-D', 'P-DC-A',
                       'P-C9-VTH', 'P-DB2-C-I', 'P-DB2-C-B', 'P-DC-RB', 'P-DC-GN', 'P-DB4-A12-D', 'P-DB4-A12-II',
                       'P-B9-K7'],
        motifs_reduits={},
        positif={
            'j_0': ('Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex', 17),
            'état--loi': ('Volume_I/*.tex Volume_I/Annexes/*.tex', 13),
            'non-commutativité des Kairos': ('Volume_I/IWS_PART_I.tex', 1),
            'Non-commutativité des Kairos': ('Volume_I/TABLE_ENONCES.tex', 1),
            "d'opacité complète": ('Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex', 2),
            'admissible au flot': ('Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex', 3),
            'septième Kairos': ('Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex', 3),
            '\\Supp^{G_1}_{\\M}(C)': ('Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex', 1),
        },
    ),
    'L5': dict(
        # interventions arbitrées, T-1 et S5 (rédactions validées le 01/12/2026) ; aucune substitution : sites
        # rédactionnels, contrôlés par le sens et par les calculs de référence
        substitutions=[],
        lignes_reservees=[],
        attendu_par_motif={},
        motifs_soldes=['P-C6-PROF', 'P-C1-RHO', 'P-C8-OMEGA-III', 'P-C8-OMEGA-HK', 'P-C8-U-III', 'P-C8-U-II',
                       'P-C7-SIGMA-EXT', 'P-C7-SIGMA', 'P-DA3-BOLDS', 'P-DA3-CALS', 'P-DB1-D', 'P-DC-A',
                       'P-C9-VTH', 'P-DB2-C-I', 'P-DB2-C-B', 'P-DC-RB', 'P-DC-GN', 'P-DB4-A12-D', 'P-DB4-A12-II',
                       'P-B9-K7'],
        motifs_reduits={},
        positif={
            '\\IWSGlobResp': ('Volume_I/Annexes/IWS_ANNEXE_G.tex Volume_I/Annexes/IWS_ANNEXE_K.tex', 5),
            '\\mathcal R^{\\mathfrak B,\\IWSRes}': ('Volume_I/*.tex Volume_I/Annexes/*.tex', 0),
            '\\zeta_{\\inf}': ('Volume_I/Annexes/IWS_ANNEXE_D.tex Volume_I/IWS_PART_II.tex', 9),
            '\\zeta_{\\min}': ('Volume_I/*.tex Volume_I/Annexes/*.tex', 0),
            '-2{,}1774': ('Volume_I/*.tex Volume_I/Annexes/*.tex', 0),
            '-2{,}1779(g-g_c)': ('Volume_I/IWS_PART_II.tex Volume_I/Annexes/IWS_ANNEXE_D.tex Volume_I/Annexes/IWS_ANNEXE_F.tex', 3),
            '0{,}3216': ('Volume_I/*.tex Volume_I/Annexes/*.tex', 0),
            '-0{,}1411': ('Volume_I/Annexes/IWS_ANNEXE_F.tex', 0),
            '\\partial_\\Lambda': ('Volume_I/Annexes/IWS_ANNEXE_H.tex', 4),
            '\\Reach^{\\mathrm{flow}}_{\\mathcal B}(I)': ('Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex', 2),
            '\\mathcal B\\cap\\Madm_x': ('Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex', 4),
        },
    ),
    'L6': dict(
        # série L close : clôture de G0.7 (23acd16) ; L6 n'est plus contrôlé sur l'arbre de travail
        cloture='23acd16f00b3d86b1ad1973e7720682a12fbb1d6',
        # figures : légendes de raccord et complément documentaire (F-III.6) ; images contrôlées contre g0-baseline
        substitutions=[],
        lignes_reservees=[],
        attendu_par_motif={},
        motifs_soldes=['P-C6-PROF', 'P-C1-RHO', 'P-C8-OMEGA-III', 'P-C8-OMEGA-HK', 'P-C8-U-III', 'P-C8-U-II',
                       'P-C7-SIGMA-EXT', 'P-C7-SIGMA', 'P-DA3-BOLDS', 'P-DA3-CALS', 'P-DB1-D', 'P-DC-A',
                       'P-C9-VTH', 'P-DB2-C-I', 'P-DB2-C-B', 'P-DC-RB', 'P-DC-GN', 'P-DB4-A12-D', 'P-DB4-A12-II',
                       'P-B9-K7'],
        motifs_reduits={},
        positif={
            '$\\Sigma_P$ désigne la frontière': ('Volume_I/IWS_PART_III.tex', 2),
            '\\IWSFront_{\\mathcal P,\\IWSRes}=\\partial_Z A_{\\mathcal P,\\IWSRes}': ('Volume_I/IWS_PART_III.tex', 1),
            '\\IWSFront=\\partial_{D_{\\mathrm r}}A': ('Volume_I/IWS_PART_III.tex', 1),
            'NOTE\\_FIII6\\_REGIMES.md': ('Volume_I/IWS_PART_III.tex', 1),
        },
        intacts={'g0-baseline': ['Volume_I/fig', 'Volume_II/fig']},
    ),
    'A15': dict(
        # lot scientifique distinct (G0.8, arbitrage A-G02-15, option A15-2) ; appliqué et clos (3bb8103) :
        # contrôlé sur son état de clôture, et non sur l'arbre de travail (G0.9-d)
        cloture='3bb8103c2f3eca0d6b9f61b862b045b51958de43',
        repertoire='notations/G08',
        substitutions=[],
        lignes_reservees=[],
        attendu_par_motif={},
        motifs_soldes=['P-C6-PROF', 'P-C1-RHO', 'P-C8-OMEGA-III', 'P-C8-OMEGA-HK', 'P-C8-U-III', 'P-C8-U-II',
                       'P-C7-SIGMA-EXT', 'P-C7-SIGMA', 'P-DA3-BOLDS', 'P-DA3-CALS', 'P-DB1-D', 'P-DC-A',
                       'P-C9-VTH', 'P-DB2-C-I', 'P-DB2-C-B', 'P-DC-RB', 'P-DC-GN', 'P-DB4-A12-D', 'P-DB4-A12-II',
                       'P-B9-K7'],
        motifs_reduits={},
        positif={
            "s'annulent presque": ('Volume_I/Annexes/IWS_ANNEXE_D.tex', 0),
            'quasi-annulation': ('Volume_I/IWS_PART_II.tex', 0),
            '27{,}40': ('Volume_I/Annexes/IWS_ANNEXE_D.tex', 0),
            '-52{,}31': ('Volume_I/Annexes/IWS_ANNEXE_D.tex', 0),
            'compensation entre trois contributions': ('Volume_I/Annexes/IWS_ANNEXE_D.tex', 0),
            'compensation de ses différentes': ('Volume_I/Annexes/IWS_ANNEXE_F.tex', 0),
            'pas encore établie': ('Volume_I/IWS_PART_II.tex', 0),
            'm_1A\\neq0': ('Volume_I/Annexes/IWS_ANNEXE_D.tex', 1),
            '-\\frac{\\zeta c_1^2}{3m_1A}': ('Volume_I/Annexes/IWS_ANNEXE_D.tex', 1),
        },
    ),
    'H816': dict(
        # lot éditorial G0.9-d (annexe H : synthèse l. 816 et entrée ∂A de la table) ; appliqué et clos (e40a243) :
        # contrôlé sur son état de clôture (G0.9-g)
        cloture='e40a243aa65c478664b997d0b5aa93e3a06a6b42',
        repertoire='notations/G09',
        substitutions=[],
        lignes_reservees=[],
        attendu_par_motif={},
        motifs_soldes=['P-C6-PROF', 'P-C1-RHO', 'P-C8-OMEGA-III', 'P-C8-OMEGA-HK', 'P-C8-U-III', 'P-C8-U-II',
                       'P-C7-SIGMA-EXT', 'P-C7-SIGMA', 'P-DA3-BOLDS', 'P-DA3-CALS', 'P-DB1-D', 'P-DC-A',
                       'P-C9-VTH', 'P-DB2-C-I', 'P-DB2-C-B', 'P-DC-RB', 'P-DC-GN', 'P-DB4-A12-D', 'P-DB4-A12-II',
                       'P-B9-K7'],
        motifs_reduits={},
        positif={
            'pour localiser les bascules générales': ('Volume_I/Annexes/IWS_ANNEXE_H.tex', 0),
            'S_{\\mathcal A}^{-1}(\\partial A': ('Volume_I/Annexes/IWS_ANNEXE_H.tex', 0),
            'qui contient les bascules d\'une famille alignée': ('Volume_I/Annexes/IWS_ANNEXE_H.tex', 1),
            'garde un rôle descriptif': ('Volume_I/Annexes/IWS_ANNEXE_H.tex', 1),
            'au sens descriptif': ('Volume_I/Annexes/IWS_ANNEXE_H.tex', 1),
        },
    ),
}


class Erreur(Exception):
    pass


def git_show(base, path):
    r = subprocess.run(['git', 'show', '%s:%s' % (base, path)], capture_output=True)
    if r.returncode:
        raise Erreur('fichier absent de %s : %s' % (base, path))
    return r.stdout.decode('utf-8')


def cloture(lot):
    """État de clôture d'un lot : clôture déclarée (champ « cloture » du lot), sinon base du lot suivant de la même
    série si sa fiche existe, sinon None (arbre de travail)."""
    if LOTS[lot].get('cloture'):
        return LOTS[lot]['cloture']
    ordre = sorted(k for k in LOTS if k[0] == lot[0])   # série de lots (L1…L6 ; A15 isolé)
    i = ordre.index(lot)
    if i + 1 < len(ordre):
        p = '%s/lot_%s_redactionnel.yaml' % (repertoire(ordre[i + 1]), ordre[i + 1])
        if os.path.exists(p):
            return yaml.safe_load(open(p, encoding='utf-8'))['base']
    return None


def repertoire(lot):
    return LOTS[lot].get('repertoire', 'notations/G07')


def lecteur(ref):
    if ref is None:
        return lambda p: open(p, encoding='utf-8').read()
    return lambda p: git_show(ref, p)


def compter(txt, ecriture):
    """Occurrences d'une écriture ; un nom de macro ne compte pas comme préfixe d'un autre (\\IWSRes / \\IWSRespMap)."""
    rx = re.escape(ecriture) + ('(?![a-zA-Z])' if re.fullmatch(r'\\[a-zA-Z]+', ecriture) else '')
    return len(re.findall(rx, txt))


def ligne_de(txt, pos):
    return txt.count('\n', 0, pos) + 1


def construire(lot):
    conf = LOTS[lot]
    red = yaml.safe_load(open('%s/lot_%s_redactionnel.yaml' % (repertoire(lot), lot), encoding='utf-8'))
    base = red['base']
    motifs = {m['id']: m for m in yaml.safe_load(open(PAT, encoding='utf-8'))['motifs']}
    motifs.update({m['id']: m for m in conf.get('motifs_locaux', [])})
    import glob
    fichiers = {}

    def texte(f):
        if f not in fichiers:
            fichiers[f] = git_show(base, f)
        return fichiers[f]

    sites = []
    spans = {}
    for s in red['sites']:
        t = texte(s['fichier'])
        if t.count(s['avant']) != 1:
            raise Erreur('%s : texte « avant » trouvé %d fois' % (s['id'], t.count(s['avant'])))
        if s['avant'].count('\n') + s.get('lignes', 0) != s['apres'].count('\n'):
            raise Erreur('%s : variation du nombre de lignes différente de la déclaration' % s['id'])
        if s['avant'].count('\\rho') - s['apres'].count('\\rho') != s.get('rho', 0):
            raise Erreur('%s : décompte rho incohérent' % s['id'])
        if compter(s['apres'], '\\IWSRes') - compter(s['avant'], '\\IWSRes') - s.get('rho', 0) != s.get('iwsres_ajoutes', 0):
            raise Erreur('%s : décompte iwsres_ajoutes incohérent' % s['id'])
        a = t.find(s['avant'])
        d = dict(s, debut=a, fin=a + len(s['avant']), ligne=ligne_de(t, a), type='redactionnel')
        sites.append(d)
        spans.setdefault(s['fichier'], []).append((a, d['fin']))

    def hits(mid):
        m = motifs[mid]
        out = []
        for f in sorted({f for g in m['fichiers'] for f in glob.glob(g)}):
            t = texte(f)
            a, b = 0, len(t)
            if m.get('entre'):
                deb, fin = m['entre']
                a = t.find(deb)
                if fin:
                    b = t.find(fin, a + len(deb))
            for mt in re.finditer(m['motif'], t[:b]):
                if mt.start() >= a:
                    if 'lignes' in m and not m['lignes'][0] <= ligne_de(t, mt.start()) <= m['lignes'][1]:
                        continue
                    out.append((f, mt.start(), mt.end()))
        return out

    reservees = {(f, ligne_de(texte(f), p)) for mid in conf['lignes_reservees'] for f, p, _ in hits(mid)}
    n = 0
    par_motif, par_groupe = {}, {}
    for sub in conf['substitutions']:
        for f, p, q in hits(sub['motif']):
            t = texte(f)
            attendu_txt = sub['table'] if 'table' in sub else [sub['avant']]
            if t[p:q] not in attendu_txt:
                raise Erreur('%s:%d : occurrence inattendue %r' % (f, ligne_de(t, p), t[p:q]))
            if (f, ligne_de(t, p)) in reservees:
                continue
            if any(a <= p < b for a, b in spans.get(f, [])):
                continue
            n += 1
            par_motif[sub['motif']] = par_motif.get(sub['motif'], 0) + 1
            decisions, groupe = sub['decisions'] if 'decisions' in sub else None, None
            if 'table' in sub:
                apres = sub['table'][t[p:q]]
            elif 'groupes' in sub:
                lg = ligne_de(t, p)
                gs = [g for g in sub['groupes'] if any(a <= lg <= b for a, b in g['lignes'])]
                if len(gs) != 1:
                    raise Erreur('%s:%d : occurrence hors groupe (%s)' % (f, lg, sub['motif']))
                apres, decisions, groupe = gs[0]['apres'], gs[0]['decisions'], gs[0]['nom']
                par_groupe[groupe] = par_groupe.get(groupe, 0) + 1
            else:
                apres = sub['apres']
            if 'apres_indice' in sub and t[p - 1] == '_':
                apres = sub['apres_indice']
            debl = t.rfind('\n', 0, p) + 1
            finl = t.find('\n', p)
            d = dict(id='%s-R%03d' % (lot, n), fichier=f, type='substitution', avant=t[p:q],
                     apres=apres, decisions=decisions, debut=p, fin=q,
                     ligne=ligne_de(t, p), colonne=p - debl,
                     contexte=t[max(debl, p - 60):min(finl if finl >= 0 else len(t), q + 60)])
            if 'attendu_par_motif' in conf:
                d['motif'] = sub['motif']
            if groupe:
                d['groupe'] = groupe
            sites.append(d)
    if 'attendu_par_motif' in conf:
        # réconciliation par motif : substitutions + occurrences situées dans un site rédactionnel
        for mid, att in conf['attendu_par_motif'].items():
            dans = sum(1 for f, p, _ in hits(mid) if any(a <= p < b for a, b in spans.get(f, [])))
            tot = par_motif.get(mid, 0) + dans
            if tot != att:
                raise Erreur('%s : %d occurrences (substitutions %d + sites rédactionnels %d), attendu %d' % (
                    mid, tot, par_motif.get(mid, 0), dans, att))
        if par_groupe != conf.get('attendu_par_groupe', {}):
            raise Erreur('substitutions par groupe : %s, attendu %s' % (par_groupe, conf.get('attendu_par_groupe')))
        for s in red['sites']:
            for macro, k in s.get('ajouts', {}).items():
                if compter(s['apres'], macro) - compter(s['avant'], macro) != k:
                    raise Erreur('%s : ajouts de %s incohérents' % (s['id'], macro))
    else:
        total = n + sum(s.get('rho', 0) for s in red['sites'])
        if total != conf['attendu_substitutions']:
            raise Erreur('substitutions : %d (sites %d + sites rédactionnels %d), attendu %d' % (
                total, n, total - n, conf['attendu_substitutions']))
    par_f = {}
    for s in sites:
        par_f.setdefault(s['fichier'], []).append(s)
    for f, ss in par_f.items():
        ss.sort(key=lambda s: s['debut'])
        for x, y in zip(ss, ss[1:]):
            if y['debut'] < x['fin']:
                raise Erreur('chevauchement : %s et %s' % (x['id'], y['id']))
    return base, fichiers, par_f, red


def appliquer_textes(fichiers, par_f):
    """Retourne les textes après application et, par site, la position du texte « apres »."""
    nouveaux, pos = {}, {}
    for f, ss in par_f.items():
        t = fichiers[f]
        out, k, dec = [], 0, 0
        for s in ss:
            out.append(t[k:s['debut']])
            nd = s['debut'] + dec
            out.append(s['apres'])
            pos[s['id']] = (nd, nd + len(s['apres']))
            dec += len(s['apres']) - len(s['avant'])
            k = s['fin']
        out.append(t[k:])
        nouveaux[f] = ''.join(out)
    return nouveaux, pos


def retablir(texte, ss, pos, garder=lambda s: False):
    out, k = [], 0
    for s in sorted(ss, key=lambda s: pos[s['id']][0]):
        a, b = pos[s['id']]
        if texte[a:b] != s['apres']:
            raise Erreur('%s : texte « apres » absent à sa position' % s['id'])
        out.append(texte[k:a])
        out.append(s['apres'] if garder(s) else s['avant'])
        k = b
    out.append(texte[k:])
    return ''.join(out)


def fiche(lot, base, par_f, red):
    sites = []
    for f in sorted(par_f):
        for s in par_f[f]:
            d = {k: s[k] for k in ('id', 'type', 'fichier', 'ligne', 'decisions', 'avant', 'apres')}
            for k in ('motif', 'groupe', 'colonne', 'contexte', 'categorie', 'nature', 'rho', 'iwsres_ajoutes', 'lignes',
                      'ajouts', 'labels_ajoutes', 'lean', 'hypotheses_domaine', 'consequences', 'controles', 'source'):
                if k in s:
                    d[k] = s[k]
            sites.append(d)
    n = {t: sum(1 for s in sites if s['type'] == t) for t in ('substitution', 'redactionnel')}
    meta = dict(lot=lot, base=base, genere_par='notations/scripts/apply_G07.py --fiche',
                sites=len(sites), par_type=n, conf={k: v for k, v in LOTS[lot].items() if k != 'cloture'})
    return '# GÉNÉRÉ par notations/scripts/apply_G07.py — ne pas éditer ; modifier lot_%s_redactionnel.yaml.\n' % lot + \
        yaml.safe_dump(dict(meta=meta, sites=sites), allow_unicode=True, sort_keys=False, width=200)


def labels(txt):
    return sorted(re.findall(r'\\label\{([^}]*)\}', txt))


def controler(lot, base, fichiers, par_f, ref='auto'):
    """Contrôles d'un lot sur son état de clôture (ref='auto'), un commit donné, ou l'arbre (ref=None)."""
    import glob
    if ref == 'auto':
        ref = cloture(lot)
    lire = lecteur(ref)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_notations as cn
    conf = LOTS[lot]
    err, rapport = [], []
    nouveaux, pos = appliquer_textes(fichiers, par_f)
    for f in sorted(par_f):
        cur = lire(f)
        if cur != nouveaux[f]:
            err.append('%s : diffère de l\'application de la fiche' % f)
            continue
        if retablir(cur, par_f[f], pos) != fichiers[f]:
            err.append('%s : la rétro-substitution par site ne redonne pas l\'état de base' % f)
        delta = sum(s.get('lignes', 0) for s in par_f[f])
        if cur.count('\n') != fichiers[f].count('\n') + delta:
            err.append('%s : nombre de lignes : %+d, déclaré %+d' % (f, cur.count('\n') - fichiers[f].count('\n'), delta))
        lignes_sites = set()
        for s in par_f[f]:
            l0 = s['ligne']
            lignes_sites.update(range(l0, l0 + s['avant'].count('\n') + 1))
        # texte hors sites : chaque segment entre deux sites est identique à celui de la base (comparaison
        # exacte par positions, indépendante des lignes supprimées) ; lignes modifiées = lignes de la base
        # couvertes par un site
        k0, kc, hors = 0, 0, []
        for s in sorted(par_f[f], key=lambda s: s['debut']):
            a, b = pos[s['id']]
            if fichiers[f][k0:s['debut']] != cur[kc:a]:
                hors.append(ligne_de(fichiers[f], k0))
            k0, kc = s['fin'], b
        if fichiers[f][k0:] != cur[kc:]:
            hors.append(ligne_de(fichiers[f], k0))
        modifiees = set(lignes_sites)
        if hors:
            err.append('%s : texte modifié hors sites (segments commençant aux lignes %s)' % (f, hors[:10]))
        ajoutes = [l for s in par_f[f] for l in s.get('labels_ajoutes', [])]
        if labels(cur) != sorted(labels(fichiers[f]) + ajoutes):
            err.append('%s : étiquettes LaTeX modifiées (hors ajouts déclarés)' % f)
        rapport.append('%-70s sites %3d ; lignes modifiées %3d' % (f, len(par_f[f]), len(modifiees)))
    # fichiers du dépôt hors fiche : inchangés depuis la base
    r = subprocess.run(['git', 'diff', '--name-only', base] + ([ref] if ref else []) + ['--', 'Volume_I', 'Volume_II'],
                       capture_output=True, text=True)
    hors = sorted(set(r.stdout.split()) - set(par_f))
    if hors:
        err.append('fichiers modifiés hors fiche : %s' % hors)
    # motifs
    motifs = yaml.safe_load(open(PAT, encoding='utf-8'))['motifs']
    reservees = set()
    for m in motifs:
        if m['id'] in conf['lignes_reservees']:
            reservees |= {(f, l) for f, l, _ in cn.scan(m, read=lire)}
    for m in motifs:
        h = cn.scan(m, read=lire)
        if m['id'] in conf['motifs_soldes']:
            att = 0
        elif m['id'] in conf['motifs_reduits']:
            att = conf['motifs_reduits'][m['id']]
            hors_res = [(f, l) for f, l, _ in h if (f, l) not in reservees]
            if hors_res:
                err.append('%s : occurrences résiduelles hors lignes réservées : %s' % (m['id'], hors_res[:5]))
        else:
            att = m['attendu']
        ok = len(h) == att
        rapport.append('%-16s %4d  attendu %4d  %s' % (m['id'], len(h), att, 'OK' if ok else 'ÉCART'))
        if not ok:
            err.append('%s : %d, attendu %d' % (m['id'], len(h), att))
    # motifs locaux : nuls dans leur plage après le lot (plage valide : variation nette nulle des lignes en amont)
    for m in conf.get('motifs_locaux', []):
        for f in m['fichiers']:
            t = lire(f)
            amont = sum(s.get('lignes', 0) for s in par_f.get(f, []) if s['ligne'] < m['lignes'][0])
            a, b = m['lignes'][0] + amont, m['lignes'][1] + amont
            n = sum(1 for mt in re.finditer(m['motif'], t) if a <= ligne_de(t, mt.start()) <= b)
            rapport.append('%-16s %4d  attendu    0  %s' % (m['id'], n, 'OK' if n == 0 else 'ÉCART'))
            if n:
                err.append('%s : %d occurrences résiduelles' % (m['id'], n))
    # contrôle positif
    for macro, (globs, att) in conf['positif'].items():
        n = sum(compter(lire(f), macro) for g in globs.split() for f in glob.glob(g))
        rapport.append('positif %-10s %4d  attendu %4d  %s' % (macro, n, att, 'OK' if n == att else 'ÉCART'))
        if n != att:
            err.append('positif %s : %d, attendu %d' % (macro, n, att))
    for f, ss in par_f.items():
        cur = lire(f)
        for s in ss:
            if s['type'] == 'redactionnel' and cur.count(s['apres']) != 1:
                err.append('%s : texte « apres » non unique ou absent' % s['id'])
    # fichiers devant rester identiques octet pour octet à une référence (figures)
    for refi, chemins in conf.get('intacts', {}).items():
        r = subprocess.run(['git', 'diff', '--name-only', refi] + ([ref] if ref else []) + ['--'] + chemins,
                           capture_output=True, text=True)
        n = len(r.stdout.split())
        rapport.append('intacts depuis %-12s %s : %d fichier(s) modifié(s)  %s' % (refi, ' '.join(chemins), n, 'OK' if n == 0 else 'ÉCART'))
        if n:
            err.append('fichiers modifiés depuis %s : %s' % (refi, r.stdout.split()))
    # macros nouvelles du lot : employées seulement dans leur portée
    for macro in sorted(conf.get('macros_portee', ())):
        portee = {f for g in conf['positif'][macro][0].split() for f in glob.glob(g)}
        ailleurs = [f for f in sorted(glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex'))
                    if f not in portee and compter(lire(f), macro)]
        if ailleurs:
            err.append('%s employée hors de sa portée : %s' % (macro, ailleurs))
    rapport.insert(0, 'état contrôlé : %s' % (ref or 'arbre de travail'))
    return err, rapport


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--lot', required=True, choices=sorted(LOTS))
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--fiche', action='store_true')
    g.add_argument('--appliquer', action='store_true')
    g.add_argument('--controler', action='store_true')
    g.add_argument('--retro')
    a = ap.parse_args()
    try:
        base, fichiers, par_f, red = construire(a.lot)
        sortie = '%s/lot_%s.yaml' % (repertoire(a.lot), a.lot)
        if a.fiche:
            open(sortie, 'w', encoding='utf-8').write(fiche(a.lot, base, par_f, red))
            print('fiche écrite : %s (%d sites)' % (sortie, sum(len(v) for v in par_f.values())))
            return 0
        if a.appliquer:
            if os.path.exists(sortie) and open(sortie, encoding='utf-8').read() != fiche(a.lot, base, par_f, red):
                raise Erreur('fiche %s différente de la génération' % sortie)
            for f in par_f:
                if open(f, encoding='utf-8').read() != fichiers[f]:
                    raise Erreur('%s diffère de l\'état de base %s : application refusée' % (f, base))
            nouveaux, _ = appliquer_textes(fichiers, par_f)
            for f, t in nouveaux.items():
                open(f, 'w', encoding='utf-8').write(t)
            print('lot %s appliqué : %d fichiers, %d sites' % (a.lot, len(nouveaux), sum(len(v) for v in par_f.values())))
            return 0
        if a.retro:
            nouveaux, pos = appliquer_textes(fichiers, par_f)
            for v in ('Volume_I', 'Volume_II'):
                shutil.copytree(v, os.path.join(a.retro, v))
            rendu = LOTS[a.lot].get('rendu')
            garder = (lambda s: s['type'] == 'substitution') if rendu is None else \
                (lambda s: s['type'] == 'substitution' and s['apres'] in rendu)
            for f, ss in par_f.items():
                cur = open(f, encoding='utf-8').read()
                t = retablir(cur, ss, pos, garder=garder)
                open(os.path.join(a.retro, f), 'w', encoding='utf-8').write(t)
            if rendu:
                # macros rendues par l'ancienne écriture (non groupée : jeton d'origine), juste après le chargement
                m = os.path.join(a.retro, 'Volume_I/main.tex')
                t = open(m, encoding='utf-8').read()
                ligne = next(l for l in t.split('\n') if l.startswith('\\usepackage{iws-notations}'))
                ajout = ''.join('\\renewcommand{%s}{%s}' % (k, v) for k, v in sorted(rendu.items()))
                t = t.replace(ligne, '\\usepackage{iws-notations}' + ajout + ligne[len('\\usepackage{iws-notations}'):], 1)
                open(m, 'w', encoding='utf-8').write(t)
            print('copie de rendu écrite dans %s' % a.retro)
            return 0
        err, rapport = controler(a.lot, base, fichiers, par_f)
        if os.path.exists(sortie) and open(sortie, encoding='utf-8').read() != fiche(a.lot, base, par_f, red):
            err.append('fiche %s différente de la génération' % sortie)
        print('\n'.join(rapport))
        for e in err:
            print('  ERREUR', e)
        print('résultat : %s' % ('conforme' if not err else '%d erreur(s)' % len(err)))
        return 1 if err else 0
    except Erreur as e:
        print('ERREUR :', e)
        return 2


if __name__ == '__main__':
    sys.exit(main())
