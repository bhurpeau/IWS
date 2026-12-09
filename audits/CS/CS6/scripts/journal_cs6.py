#!/usr/bin/env python3
"""CS6 — génération des lignes CS6 de audits/CS/JOURNAL_FR.csv (consolidation éditoriale).

Même méthode que CS1 à CS5 (fonctions de journal_cs1.py, sans modification) avec un regroupement
propre à CS6 : chaque bloc du différentiel BASE → état CS6 est classé
  * « typographie » si les deux textes coïncident après remplacement de « ~ » par une espace et
    réduction des espaces (espaces insécables de CS6.1 T2 et CS6.4) : une ligne par fichier ;
  * « terminologie » s'ils coïncident après, en outre, l'identification Appendice/Annexe et des accords
    associés (CS6.1 T1, A-CS-34) : une ligne par fichier ;
  * sinon, modification de fond : ligne propre, couverte par une clé de META (échec sinon).
Les lignes antérieures (CS1 à CS5) sont conservées telles quelles ; seules les lignes CS6-* sont
remplacées. Tant que CS6 n'est pas commité, CIBLE vaut None et commit_FR « à renseigner ».
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS6/scripts/journal_cs6.py
"""
import collections
import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'CS1', 'scripts'))
from journal_cs1 import CHAMPS, clusters, cle_ok, git_show, label_before  # noqa: E402

BASE = 'ae032a1'   # fin de CS4 (commit documentaire ; Volume_I identique à 90c20bf)
CIBLE = '461e28e'
COMMIT_FR = CIBLE or 'à renseigner'
OUT = 'audits/CS/JOURNAL_FR.csv'
GAP = 3

P1, M, BIB = 'Volume_I/IWS_PART_I.tex', 'Volume_I/main.tex', 'Volume_I/IWS_TOME_I_II_REFERENCES.bib'
TAB, BST, REG = 'Volume_I/TABLE_ENONCES.tex', 'Volume_I/iws-unsrt-doi.bst', 'notations/registry.yaml'
HORS_VOLUME = [REG]   # registre courant (A-CS-39) ; canonical.yaml et NOTATIONS.md en sont générés
META = [  # (fichier, clé, id_mod, référence, nature, objet, traduction)
    (P1, 'Note de certification.', 'CS6-CERT-01', 'A-CS-08 ; CS6.2', 'note de certification',
     'note générale de certification dans « Statut du document » : IWS-Lean 19ce946, Lean et mathlib v4.36.0, '
     'LeanForControl 21cb162, tags de certification, limites (numérique, interprétations, obligations ouvertes '
     'non certifiés ; pas de colonne Lean dans la table)', 'scientifique'),
    (P1, '\\markboth{\\MakeUppercase{Statut du document}}', 'CS6-TYPO-ENTETE-I', 'CS6.4', 'typographie (en-tête courant)',
     'en-tête courant du chapitre non numéroté (affichait « TABLE DES MATIÈRES »)', 'aucune (mise en page)'),
    (M, '\\markboth{\\MakeUppercase{Avant-propos}}', 'CS6-TYPO-ENTETE-M1', 'CS6.4', 'typographie (en-tête courant)',
     'en-tête courant de l\'avant-propos', 'aucune (mise en page)'),
    (M, '\\markboth{\\MakeUppercase{Positionnement bibliographique}}', 'CS6-TYPO-ENTETE-M2', 'CS6.4',
     'typographie (en-tête courant)', 'en-tête courant du positionnement bibliographique', 'aucune (mise en page)'),
    (M, '\\markboth{\\MakeUppercase{Conclusion générale}}', 'CS6-TYPO-ENTETE-M3', 'CS6.4',
     'typographie (en-tête courant)', 'en-tête courant de la conclusion générale (affichait « CHAPITRE 38 »)',
     'aucune (mise en page)'),
    (BIB, '@inproceedings{demoura2021lean4,', 'CS6-BIB-01', 'A-CS-08 ; CS6.2', 'bibliographie',
     'entrées demoura2021lean4, mathlib2020 (DOI vérifiés), leanforcontrol, iwslean (dépôts, commits)', 'scientifique'),
    (P1, 'désigné par son commit', 'CS6-CERT-02', 'A-CS-36', 'note de certification',
     'Annexe A : certification v4.33.1 au commit e1dcb10 (publié), tag historique local non publié, ré-audit v4.36.0',
     'scientifique'),
    (P1, 'le volume ne renvoie pas, énoncé par énoncé', 'CS6-CERT-03', 'A-CS-37', 'note de certification',
     'pas de renvoi par énoncé ; orientation vers les dossiers de certification, les tables de correspondance de '
     'IWS-Lean et CS6_correspondance_numeros.csv', 'scientifique'),
    (TAB, 'Prop.~\\ref{prop:A-existence-unicite-locale}', 'CS6-TAB-01', 'A-CS-38', 'renvoi (table des énoncés)',
     '« Ann. A.1--A.2 » → Prop.~\\ref : mêmes numéros imprimés (A.1–A.2), type explicité', 'aucune (renvoi)'),
    (TAB, 'Prop.~\\ref{prop:B-bornitude-conditionnelle}', 'CS6-TAB-02', 'A-CS-38', 'renvoi (table des énoncés)',
     '« Ann. B.1 » → Prop.~\\ref (B.1)', 'aucune (renvoi)'),
    (TAB, 'Prop.~\\ref{prop:A-absence-zenon}', 'CS6-TAB-03', 'A-CS-38', 'renvoi (table des énoncés)',
     '« Ann. A.3--A.4 » → Prop.~\\ref (A.3–A.4)', 'aucune (renvoi)'),
    (TAB, 'Prop.~\\ref{prop:D-repos-invariant}', 'CS6-TAB-04', 'A-CS-38', 'renvoi (table des énoncés)',
     '« Ann. D.1 » → Prop.~\\ref (D.1) ; « Ann. D.2 » → Prop.~\\ref (D.2)', 'aucune (renvoi)'),
    (TAB, 'Déf.~\\ref{def:D-appropriation}', 'CS6-TAB-05', 'A-CS-38', 'renvoi (table des énoncés)',
     '« Ann. D.4 » → Déf.~\\ref (D.4)', 'aucune (renvoi)'),
    (TAB, 'Cor.~\\ref{cor:H-compression-sous-critique}', 'CS6-TAB-06', 'A-CS-38', 'renvoi (table des énoncés)',
     '« Ann. H.4 » → Cor.~\\ref (H.4)', 'aucune (renvoi)'),
    (M, '\\bibliographystyle{iws-unsrt-doi}', 'CS6-BIB-02', 'A-CS-41', 'bibliographie (style)',
     'style iws-unsrt-doi (unsrt adapté localement) : DOI imprimés et cliquables pour les 13 références', 'aucune (style)'),
    (BST, 'iws-unsrt-doi.bst -- local adaptation of unsrt.bst', 'CS6-BIB-03', 'A-CS-41', 'bibliographie (style)',
     'nouveau fichier : unsrt.bst (TeX Live 2026) + champ doi + \\doilink ; renommé selon la notice de unsrt.bst',
     'aucune (style)'),
    (REG, "A-CS-39 : valeur numérique 0{,}03608 retirée", 'CS6-REG-01', 'A-CS-39', 'notation (registre courant)',
     'I.R2.EVENT_THRESHOLD : forme canonique symbolique g_K = Θκ₃λ_χ/(κ_χ√2 w), sans valeur ; valeurs 0,03607 (P4) et '
     '0,03608 (historique) documentées dans remarques ; canonical.yaml et NOTATIONS.md régénérés', 'notation'),
    (REG, r'- forme: g_K=\frac{\Theta\kappa_3\lambda_\chi}{\kappa_\chi\sqrt2w}', 'CS6-REG-02', 'A-CS-39',
     'notation (registre courant)', 'I.R2.EVENT_THRESHOLD : champ notations, forme sans la valeur 0{,}03608',
     'notation'),
    (REG, "remarques: 'Forme canonique symbolique", 'CS6-REG-03', 'A-CS-39', 'notation (registre courant)',
     'I.R2.EVENT_THRESHOLD : champ remarques (valeurs 0,03607 retenue, P4, et 0,03608 historique)', 'notation'),
]


def norm_typo(s):
    return re.sub(r'\s+', ' ', s.replace('~', ' ')).strip()


TERMES = [("Dans toute l'annexe", "Dans tout l'appendice"), ("à la fin de l'annexe", "à la fin de l'appendice"),
          ('de la présente annexe', 'du présent appendice'), ('celle-ci traitait', 'celui-ci traitait'),
          ('Annexes', 'Appendices'), ('Annexe', 'Appendice')]


def norm_terme(s):
    s = norm_typo(s)
    for a, b in TERMES:
        s = s.replace(a, b)
    return s


def lire_apres(path):
    if CIBLE:
        return git_show(path, CIBLE)
    with open(path, encoding='utf-8') as fh:
        return fh.read().splitlines()


def analyser():
    """Classe les blocs du différentiel BASE → CS6 ; renvoie (lignes, erreurs, blocs agrégés, fichiers)."""
    cmd = ['git', 'diff', '--name-only', BASE] + ([CIBLE] if CIBLE else []) + ['--', 'Volume_I']
    files = [f for f in subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.split()
             if '/_EN_/' not in f]
    if not CIBLE:   # fichiers nouveaux non encore suivis
        files += [f for f in subprocess.run(['git', 'ls-files', '--others', '--exclude-standard', 'Volume_I'],
                                            capture_output=True, text=True, check=True).stdout.split()
                  if '/_EN_/' not in f]
    files += [f for f in HORS_VOLUME if subprocess.run(['git', 'diff', '--quiet', BASE] + ([CIBLE] if CIBLE else [])
                                                       + ['--', f]).returncode]
    rows, used, err = [], set(), []
    agreg = collections.defaultdict(list)
    for f in files:
        try:
            a = git_show(f, BASE)
        except subprocess.CalledProcessError:
            a = []
        b = lire_apres(f)
        for i1, i2, j1, j2 in clusters(a, b, GAP):
            avant, apres = '\n'.join(a[i1:i2]), '\n'.join(b[j1:j2])
            if f in HORS_VOLUME:   # registre : identifiant de l'objet qui précède le bloc
                label = next((l.split('- id:')[1].strip() for l in reversed(b[:j1 + 1]) if l.startswith('- id:')), '')
            else:
                label = label_before(b, j1)
            hits = [m for m in META if m[0] == f and cle_ok(m[1], avant, apres, label)]
            if hits:
                used.update(m[2] for m in hits)
                rows.append(dict(
                    id_mod=' + '.join(m[2] for m in hits), id_cs0=' ; '.join(dict.fromkeys(m[3] for m in hits)),
                    fichier_FR=f, label=label,
                    lignes_avant='%d-%d' % (i1 + 1, i2) if i2 > i1 else 'insertion après %d' % i1,
                    lignes_apres='%d-%d' % (j1 + 1, j2) if j2 > j1 else 'suppression avant %d' % (j1 + 1),
                    nature=' ; '.join(dict.fromkeys(m[4] for m in hits)), texte_avant=avant, texte_apres=apres,
                    objet_math=' ; '.join(dict.fromkeys(m[5] for m in hits)),
                    site_EN=('registre notationnel, sans site anglais propre (objet %s)' % label if f in HORS_VOLUME
                             else '%s, label %s' % (f.replace('Volume_I/', 'Volume_I/_EN_/'), label)),
                    traduction_requise=' ; '.join(dict.fromkeys(m[6] for m in hits)),
                    commit_FR=COMMIT_FR, etat_EN='à faire'))
            elif norm_typo(avant) == norm_typo(apres):
                agreg[(f, 'typo')].append((i1, i2, j1, j2))
            elif norm_terme(avant) == norm_terme(apres):
                agreg[(f, 'terme')].append((i1, i2, j1, j2))
            else:
                err.append('bloc non couvert : %s l. %d-%d' % (f, j1 + 1, j2))
    for (f, k), blocs in sorted(agreg.items()):
        court = os.path.basename(f).replace('IWS_', '').replace('.tex', '')
        typo = k == 'typo'
        rows.append(dict(
            id_mod='CS6-%s-%s' % ('TYPO' if typo else 'TERM', court),
            id_cs0='CS6.1 T2 ; CS6.4' if typo else 'A-CS-34 ; CS6.1 T1 (et T2 dans les mêmes blocs)',
            fichier_FR=f, label='multiple',
            lignes_avant='%d blocs' % len(blocs), lignes_apres='; '.join('%d-%d' % (j1 + 1, j2) for _, _, j1, j2 in blocs),
            nature='typographie (espaces insécables)' if typo else 'terminologie (Appendice → Annexe, accords)',
            texte_avant='', texte_apres='',
            objet_math=('espaces insécables avant « : ; ! ? » et dans « Tome~X », « Annexe~X » ; texte identique '
                        'après normalisation des espaces' if typo else
                        '« Appendice » → « Annexe » avec accords (annexe est féminin) ; labels et renvois inchangés'),
            site_EN='%s, sites multiples' % f.replace('Volume_I/', 'Volume_I/_EN_/'),
            traduction_requise='aucune (typographie française)' if typo else
            'terminologie : vérifier « Appendix » / « Annex » lors de l\'harmonisation anglaise',
            commit_FR=COMMIT_FR, etat_EN='sans objet' if typo else 'à faire'))
    for m in META:
        if m[2] not in used:
            err.append('clé sans bloc : %s (%s)' % (m[2], str(m[1])[:50]))
    return rows, err, agreg, files


def main():
    rows, err, agreg, files = analyser()
    if err:
        print('\n'.join(err))
        sys.exit(1)
    with open(OUT, encoding='utf-8', newline='') as fh:
        anciens = [r for r in csv.DictReader(fh) if not r['id_mod'].startswith('CS6-')]
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=CHAMPS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(anciens + rows)
    n_typo = sum(len(v) for (f, k), v in agreg.items() if k == 'typo')
    n_term = sum(len(v) for (f, k), v in agreg.items() if k == 'terme')
    print('lignes CS6 : %d (fond : %d ; agrégées : %d, couvrant %d blocs typographiques et %d blocs '
          'terminologiques) ; lignes conservées : %d ; fichiers : %d'
          % (len(rows), len(rows) - len(agreg), len(agreg), n_typo, n_term, len(anciens), len(files)))


if __name__ == '__main__':
    main()
