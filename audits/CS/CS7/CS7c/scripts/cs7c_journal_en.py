#!/usr/bin/env python3
"""CS7c — ajoute à audits/CS/JOURNAL_EN.csv une ligne par correction CS7c (sorties/cs7c_corrections.csv) et une
ligne par figure anglaise. Les lignes CS7a et CS7b sont conservées telles quelles ; relancer le script remplace
seulement les lignes CS7c. Usage (racine IWS) : python3 -I audits/CS/CS7/CS7c/scripts/cs7c_journal_en.py
"""
import csv

J = 'audits/CS/JOURNAL_EN.csv'
NATURE = {'T': 'terminologique (CS7c.1)', 'L': 'linguistique (CS7c.2)', 'F': 'figure (CS7c.3)',
          'P': 'éditoriale : planches et couverture (CS7c.4)', 'E': 'éditoriale : typographie et mise en page (CS7c.5)'}
FIGS = [('figure_trois_seuils.pdf', 'IWS_PART_II.tex', 'retrait des 6 blocs de texte français du flux PDF original ; libellés anglais composés en DejaVu Sans (cs7c_figures_II.py)'),
        ('figure_duree_appropriation.pdf', 'IWS_PART_II.tex', 'retrait des 4 blocs de texte français du flux PDF original ; libellés anglais composés en DejaVu Sans (cs7c_figures_II.py)'),
        ('figure_frontiere_reponse.png', 'IWS_PART_III.tex', 'nouveau rendu des données archivées fiii9_report.json par le code de tracé historique, libellés anglais (cs7c_figures_III.py)'),
        ('figure_raccord_frontiere.png', 'IWS_PART_III.tex', 'nouveau rendu des données archivées fiii10_report.json par le code de tracé historique, libellés anglais (cs7c_figures_III.py)'),
        ('figure_separabilite_budgets.png', 'IWS_PART_III.tex', 'nouveau rendu des données archivées fiii3_report.json par le code de tracé historique, libellés anglais (cs7c_figures_III.py)')]


def main():
    lignes = list(csv.DictReader(open(J, encoding='utf-8')))
    champs = list(lignes[0].keys())
    lignes = [r for r in lignes if r['sous_jalon'] != 'CS7c']
    vide = dict.fromkeys(champs, '')
    for c in csv.DictReader(open('audits/CS/CS7/CS7c/sorties/cs7c_corrections.csv', encoding='utf-8')):
        r = dict(vide)
        r.update(id_EN=c['id'], sous_jalon='CS7c', origine=c['reference'],
                 reference_FR='461e28e:Volume_I/' + c['fichier'], fichier_EN='Volume_I/_EN_/' + c['fichier'],
                 texte_avant=c['ancien'], texte_apres=c['nouveau'], nature=NATURE[c['id'].split('-')[1]],
                 mode='script cs7c_corrections.py (depuis iws-volI-en-cs7b)',
                 controle='occurrences vérifiées (%s) ; renvois, statuts, macros inchangés (ctrl_cs7c C1)' % c['occurrences'],
                 etat_integration='intégré (CS7c, arbre de travail ; non commité)',
                 revision_EN_reference='CS7c (arbre de travail)', lignes_EN_reference=c['lignes_EN'])
        lignes.append(r)
    for i, (f, src, m) in enumerate(FIGS, 1):
        r = dict(vide)
        r.update(id_EN='CS7c-FIG-%02d' % i, sous_jalon='CS7c', origine='A-CS-45 ; DH-13',
                 reference_FR='461e28e:Volume_I/fig/scientifiques/' + f,
                 fichier_EN='Volume_I/_EN_/fig/scientifiques/en/' + f, texte_avant='fig/scientifiques/' + f,
                 texte_apres='fig/scientifiques/en/' + f, nature='figure (CS7c.3)', mode=m,
                 controle='original conforme G0 et conservé ; données et tracés identiques (cs7c_ctrl_figures.py)',
                 etat_integration='intégré (CS7c, arbre de travail ; non commité)',
                 revision_EN_reference='CS7c (arbre de travail)', lignes_EN_reference=src)
        lignes.append(r)
    with open(J, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=champs, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(lignes)
    print('JOURNAL_EN.csv :', len(lignes), 'lignes ;', sum(r['sous_jalon'] == 'CS7c' for r in lignes), 'CS7c')


if __name__ == '__main__':
    main()
