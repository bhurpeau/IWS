#!/usr/bin/env python3
"""CS2 — renseigne les colonnes traitement_CS2 et journal de audits/CS/CS2/CS2_entrees.csv.

La colonne journal est calculée à partir des lignes CS2 de JOURNAL_FR.csv (id_cs0) ; la colonne
traitement_CS2 est rédigée ci-dessous. Échoue si une entrée « à traiter » ou « partiellement
intégrée » n'a aucune ligne de journal, ou si une entrée n'a pas de traitement.
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS2/scripts/correspondance_cs2.py
"""
import csv
import re
import sys

ENT = 'audits/CS/CS2/CS2_entrees.csv'
JOU = 'audits/CS/JOURNAL_FR.csv'
TRAIT = {
    'CS0-008': 'aucune modification (intégrée en CS1) ; non-régression contrôlée (ctrl_cs2 C2)',
    'CS0-009': 'forme à fenêtre sans division (ZRwin), couvrant ν=0 ; δ(K) défini seulement si ν>0 ; cas ν>0 (T=δ) et ν=0 distingués, condition exponentielle maintenue pour la fenêtre choisie (A-CS-18) ; B, livre I, table',
    'CS0-010': 'proposition énoncée aux points (t,j) du domaine hybride, états intermédiaires des cascades inclus ; B, livre I, table',
    'CS0-011': 'aucune modification (intégrée en CS1)',
    'CS0-012': 'encadrement valable pour toute trace ; hypothèses initiales de trace et propagation explicitées (B)',
    'CS0-019': 'aucune modification (reportée à CS4)',
    'CS0-021': 'définition de l\'exécution hybride de Carathéodory et de la condition initiale admissible (A)',
    'CS0-022': 'sémantique hors domaine admissible déclarée non traitée (A)',
    'CS0-023': 'τ_ign énoncé à trace gelée, à r fixé ; pas une bifurcation du système complet (C)',
    'CS0-025': 'hypothèses explicites, sens de « transcritique », hypothèses de friction (D, livre II, table)',
    'CS0-026': 'aucune modification (intégrée en CS1)',
    'CS0-027': '« condition spectrale de Hopf » ; Hopf au sens complet en limite ; franchissement établi numériquement (D, livre II) ; F en CS5',
    'CS0-028': 'aucune modification (reportée à CS4)',
    'CS0-029': 'équations du couplage mutuel explicitées (D)',
    'CS0-030': 'phrase de portée : attracteur autonome = hypothèse ; aucun verdict effectif (D, livre II) ; lot commun avec CS0-081',
    'CS0-031': 'aucune modification (retirée : énoncé exact)',
    'CS0-032': 'domaine {0≤χ≤χ∞, p<Θ}, seul [0,χ∞] invariant ; premier passage pour g>g_K sans restriction sur χ₀ ; sens de « soutenue » ; note de portée provisoire (A-CS-20) (E, livre II) ; F en CS5',
    'CS0-033': 'Δ∈(0,∞] ; retour défini là où Δ est fini (E, livre II) ; F en CS5',
    'CS0-034': 'structure triangulaire ; horaire fixé = hypothèse de modèle ; modèle linéaire impulsif réduit (E, livre II)',
    'CS0-035': '𝓜_g lu 𝓜(Δ,χ*⁻(Δ)) ; sélection non canonique (E, livre II, table) ; F en CS5',
    'CS0-036': '« seuil quasi-statique » ; inaccessibilité stricte y compris à l\'égalité (E, livre II, table)',
    'CS0-037': '« hystérésis propre de l\'interface » ; receveur forcé ; « équilibre unique, globalement attractif, convergence exponentielle » (A-CS-24) (E, livre II)',
    'CS0-038': 'phrase [NUM] sur l\'unique franchissement observé (E, livre II) ; F en CS5',
    'CS0-039': '« cycle de l\'interface » / « repos périodique » (E, livre II, table) ; trace moyenne sur tout cycle admissible, sans unicité ni attractivité (A-CS-19) ; F en CS5',
    'CS0-040': 'chaîne g_K<g_F<g_app<0,30<g_H (si existe) marquée numérique (E, livre II) ; F en CS5',
    'CS0-051': '[OUVERT] déclaré dans les limites de E ; synthèse au livre II (A-CS-11)',
    'CS0-052': '[OUVERT] déclaré (attractivité constatée numériquement) ; E et livre II (A-CS-11)',
    'CS0-053': '[OUVERT] déclaré dans les limites de E ; synthèse au livre II (A-CS-11)',
    'CS0-054': '[OUVERT] déclaré dans les limites de E ; synthèse au livre II (A-CS-11) ; F en CS5',
    'CS0-055': '[OUVERT] déclaré dans les limites de E (A-CS-11)',
    'CS0-056': '[OUVERT] déclaré dans les limites de E ; synthèse au livre II (A-CS-11)',
    'CS0-057': 'aucune modification (reportée à CS4)',
    'CS0-058': 'identité exacte (changement de variable) distinguée de l\'approximation quasi-statique (E, livre II) ; F en CS5',
    'CS0-047': 'hypothèses exactes explicitées (ρ,η>0, g≥0, w>0 ; tout q₀) ; statut : certification d\'un résultat existant (A-CS-23)',
    'CS0-067': 'C1 : système inverse indépendant de (O4) (G)',
    'CS0-068': 'C2 : quatre objets ; « limite idéale » interprétative (G)',
    'CS0-069': 'C3–C4 : « peut dépendre », dépendance directe et indirecte (G)',
    'CS0-070': 'C5 : infimum non atteint, ℓ peut être nulle, distinction avec la profondeur événementielle du volume II (G)',
    'CS0-071': 'C6 suffisance relative ; C7 exemple ; C8 inclusion non stricte, « plus fin ou égal » (G)',
    'CS0-072': 'D2 : « identité de transport » (I, J)',
    'CS0-073': 'D3 : G déjà conforme depuis G0 (site L5-E07, inchangé) ; H et I : attracteur de référence fixé par le protocole, non universel ; fixation distinguée de l\'existence, de la non-vacuité et de la qualification d\'attracteur ; autres lectures non exclues (A-CS-16)',
    'CS0-074': 'aucune modification (conservée)',
    'CS0-080': 'C9 : régime terminal déclaré sous (O2′) (G)',
    'CS0-081': 'C10–C12 : quatre propriétés, aucun verdict effectif (G) ; propagation D et livre II avec CS0-030',
    'CS0-082': 'C13 épisode d\'intensité nulle ; C14 exécution segmentée (G)',
    'CS0-089': 'PD-H1 (référence des variables omises) ; PD-I2 (unicité sur les résumés atteints) (H, I)',
    'CS0-090': 'bascule effective / point de bascule ; chemins mixtes (J)',
    'CS0-091': 'PD-K7 : corollaire conditionnel à K3 et P5 ; frontières ambiante et relative (K)',
    'CS0-092': 'PR-I1, PR-I3 (I) ; PR-J-K, PR-J3 (J)',
    'CS0-093': 'PR-K-comp, PR-K-exp (conditionnel, restreint à 𝔅), PR-K6 (K)',
    'CS0-095': 'aucune modification (intégrée en CS1)',
    'CS0-096': 'OI-K2 dans le paragraphe Statut de K3 (K)',
    'CS0-097': 'paragraphe « Instanciation » par annexe (H, I, J) et obligations du cadre (G) ; validé (A-CS-17), contrôle transversal en CS4',
    'CS0-098': '(O2′), Exec, attracteur de référence, convention pré/post-saut : obligations déclarées dans la conclusion de G',
    'CS0-099': 'aucune modification ; mention de non-entreprise dans la conclusion de G (CS2-G-E14)',
    'CS0-101': 'témoin Toy.R3 décrit en prose, autonome (A-CS-07) (L)',
    'CS0-102': 'injection isométrique ; surjectivité non établie ; restriction de domaine (L)',
    'CS0-103': 'PR-L-mon (O3), PR-L-c (quatre opérations), PR-L-stoch (relation d\'équivalence) (L)',
    'CS0-104': 'canonicité relative ; jauge ; « complexité minimale » remplacée par l\'infimum (L, main.tex)',
    'CS0-106': 'aucune modification ; limites vérifiées (arbre non causal, échantillon fini) (L)',
    'CS0-107': 'aucune modification (reportée à CS4)',
    'CS0-124': 'lignes B, D, E de la table ajustées aux énoncés CS2 ; complément de statuts en CS3',
    'CS0-125': 'aucune modification (note Lean au jalon CS6, A-CS-08)',
}


def ids_cs0(champ):
    out = set(re.findall(r'CS0-\d{3}', champ))
    for a, b in re.findall(r'CS0-(\d{3}) à CS0-(\d{3})', champ):
        out |= {'CS0-%03d' % k for k in range(int(a), int(b) + 1)}
    return out


def main():
    jou = {}
    with open(JOU, encoding='utf-8', newline='') as fh:
        for r in csv.DictReader(fh):
            if r['id_mod'].startswith('CS2-'):
                for c in ids_cs0(r['id_cs0']):
                    jou.setdefault(c, []).extend(r['id_mod'].split(' + '))
    with open(ENT, encoding='utf-8', newline='') as fh:
        rd = csv.DictReader(fh)
        champs, rows = rd.fieldnames, list(rd)
    err = []
    for r in rows:
        c = r['id_cs']
        if c not in TRAIT:
            err.append('sans traitement : ' + c)
            continue
        r['traitement_CS2'] = TRAIT[c]
        r['journal'] = ' ; '.join(sorted(set(jou.get(c, [])))) or '—'
        actif = r['categorie_CS2'].startswith(('à traiter', 'partiellement', 'traitée sur arbitrage'))
        if actif and r['journal'] == '—':
            err.append('entrée active sans journal : ' + c)
        if not actif and r['journal'] != '—' and c not in ('CS0-099', 'CS0-124'):
            err.append('entrée inactive avec journal : %s (%s)' % (c, r['journal']))
    if err:
        print('\n'.join(err))
        sys.exit(1)
    with open(ENT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=champs, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)
    print('entrées : %d ; avec journal : %d' % (len(rows), sum(r['journal'] != '—' for r in rows)))


if __name__ == '__main__':
    main()
