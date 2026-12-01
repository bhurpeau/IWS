#!/usr/bin/env python3
"""G0.9-e — contrôle du différentiel documentaire iws-lean de G0.9 (README.md seul ; R-G0-08 et raccord).

Différentiel : audits/G0/G0_09_controls/iws-lean_G09e.patch, appliqué à une copie du commit documentaire G0.8-d
(5aac567, base de la branche g0.9/documentation), jamais à l'arbre de travail. Contrôles :
 1. références : tag annex-d-certified-v4.36.0 → e9fb1a6 ; main (local et origin) ∈ {e9fb1a6, ed3c5bd}, seules
    positions autorisées (avant / après l'intégration par avance rapide, G0.9-i) ; branche issue de 5aac567 ;
 2. périmètre : README.md seul ; application sans décalage ; lignes retirées = remplacements déclarés ;
 3. ventilation (R-G0-08) : sous-totaux lus dans le README proposé comparés au recomptage par module
    (audits/G0/G0_08_lean_doc/ventilation_G08d.txt) ; total 905 égal à l'audit des axiomes reproduit en G0.8-d ;
 4. intégrité Lean : entre e9fb1a6 et 5aac567, seuls README.md et IWS/AnnexD/QuadraticTerm.lean diffèrent, ce dernier
    avec des lexèmes hors commentaires et des déclarations identiques ; aucun autre fichier .lean modifié ; tex/
    identique (empreinte d'arbre) ; le différentiel G0.9 ne touche aucun fichier .lean ni tex/ ;
 5. (--applique COMMIT) le commit documentaire G0.9 a pour parent 5aac567, ne modifie que README.md, et son README
    est exactement le résultat du différentiel.
Aucune compilation ni audit des axiomes n'est rejoué : la correction ne touche que le README (décision G0.9 § 8),
l'intégrité du contenu formel étant contrôlée en 4.
Usage (racine IWS) : .venv-g0/bin/python -I audits/G0/G0_09_controls/lean_doc_check_G09e.py [--applique [COMMIT]]
(sans argument, --applique contrôle COMMIT_G09, le commit documentaire G0.9-e)
"""
import argparse
import importlib.util
import io
import os
import re
import subprocess
import sys
import tarfile
import tempfile

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
LEAN = os.path.join(os.path.dirname(RACINE), 'iws-lean')
GELE = 'e9fb1a6728e458ab14aee37560633c27c5dbea03'
BASE = '5aac567b173f3f8cc7ce870b3553f19775cb4446'
TAG = 'annex-d-certified-v4.36.0'
BRANCHE = 'g0.9/documentation'
# Commit documentaire G0.9-e (branche g0.9/documentation), contrôlé par --applique sans argument.
COMMIT_G09 = 'ed3c5bd0fcb74874658c0d6f03c5bf61b5929b31'
PATCH = os.path.join(RACINE, 'audits/G0/G0_09_controls/iws-lean_G09e.patch')
VENTIL = os.path.join(RACINE, 'audits/G0/G0_08_lean_doc/ventilation_G08d.txt')
AUDIT = os.path.join(RACINE, 'audits/G0/G0_08_lean_doc/audit_axiomes_G08d.txt')
REMPLACEMENTS = ["des modules `IWS.*` (438 pour l'Annexe A, 14 pour l'interopérabilité"]
FAMILLES = {  # famille du README → préfixes de modules (recomptage G0.8-d)
    "l'Annexe A": ('IWS.Core.', 'IWS.Vendor.'),
    "l'interopérabilité": ('IWS.Interop.',),
    "l'analyse spectrale": ('IWS.Analysis.BlockDiagonalization', 'IWS.Analysis.Companion2', 'IWS.Analysis.RouthHurwitz'),
    'la linéarisation et Chetaev locaux': ('IWS.Analysis.LocalLinearization', 'IWS.Analysis.LocalChetaev'),
    "l'unicité et la troncature génériques + l'Annexe C": ('IWS.AnnexC.', 'IWS.Analysis.Tanh ', 'IWS.Analysis.ODEUniqueness',
                                                          'IWS.Analysis.SymmetricSpectrum'),
    "l'Annexe D": ('IWS.AnnexD.', 'IWS.Analysis.Tanhc', 'IWS.Analysis.HopfSpectral', 'IWS.Analysis.TaylorBigO'),
}

echecs = []


def verifier(nom, ok, detail=''):
    print('%-74s %s %s' % (nom, 'OK ' if ok else 'ÉCHEC', detail))
    if not ok:
        echecs.append(nom)


def git(*a):
    return subprocess.run(['git', '-C', LEAN] + list(a), capture_output=True, text=True).stdout


def g08():
    spec = importlib.util.spec_from_file_location('g08', os.path.join(RACINE, 'audits/G0/G0_08_controls/lean_doc_check.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def recomptage():
    par = {}
    for l in open(VENTIL, encoding='utf-8'):
        p = l.split()
        if len(p) == 2 and p[1].isdigit():
            par[p[0]] = int(p[1])
    fam = {}
    for f, pref in FAMILLES.items():
        fam[f] = sum(n for m, n in par.items() if any((m + ' ').startswith(x) if x.endswith(' ') else m.startswith(x)
                                                       for x in pref))
    return par, fam


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--applique', metavar='COMMIT', nargs='?', const=COMMIT_G09)
    a = ap.parse_args()
    m8 = g08()
    verifier('tag %s → e9fb1a6' % TAG, git('rev-parse', TAG + '^{commit}').strip() == GELE)
    # G0.9-i : main ∈ {e9fb1a6 (avant intégration), COMMIT_G09 (après avance rapide)} ; aucune autre position admise
    verifier('main ∈ {e9fb1a6, ed3c5bd} (positions autorisées)',
             git('rev-parse', 'refs/heads/main').strip() in (GELE, COMMIT_G09))
    distante = git('ls-remote', 'origin', 'refs/heads/main').split()
    verifier('main (origin) ∈ {e9fb1a6, ed3c5bd}', distante[:1] in ([GELE], [COMMIT_G09]))
    verifier('branche %s issue de 5aac567' % BRANCHE,
             subprocess.run(['git', '-C', LEAN, 'merge-base', '--is-ancestor', BASE, 'refs/heads/' + BRANCHE]).returncode == 0)
    patch = open(PATCH, encoding='utf-8').read()
    fichiers = re.findall(r'^\+\+\+ b/(\S+)', patch, re.M)
    verifier('périmètre : README.md seul', fichiers == ['README.md'])
    with tempfile.TemporaryDirectory() as tmp:
        arch = subprocess.run(['git', '-C', LEAN, 'archive', BASE, 'README.md'], capture_output=True, check=True).stdout
        tarfile.open(fileobj=io.BytesIO(arch)).extractall(tmp, filter='data')
        base = open(os.path.join(tmp, 'README.md'), encoding='utf-8').read()
        r = subprocess.run(['git', 'apply', '--check', '-v', PATCH], cwd=tmp, capture_output=True, text=True)
        verifier('application à 5aac567 sans décalage', r.returncode == 0 and 'fuzz' not in r.stderr
                 and 'offset' not in r.stderr.lower())
        subprocess.run(['git', 'apply', PATCH], cwd=tmp, check=True)
        prop = open(os.path.join(tmp, 'README.md'), encoding='utf-8').read()
    ret = m8.retirees(base.split('\n'), prop.split('\n'))
    verifier('lignes retirées = remplacements déclarés (%d)' % len(ret),
             len(ret) == len(REMPLACEMENTS) and all(l.startswith(d) for l, d in zip(ret, REMPLACEMENTS)))
    # ventilation
    m = re.search(r'couvre les (\d+) théorèmes\s+des modules `IWS\.\*` \((.*?)\) : axiomes', prop, re.S)
    lu = {f.strip(): int(n) for n, f in re.findall(r'(\d+) pour ([^,]+?)(?=,| :|$|\))', m.group(2))}
    total_lu = int(m.group(1))
    par, fam = recomptage()
    lu_f = {"l'Annexe A": lu.get("l'Annexe A"), "l'interopérabilité": lu.get("l'interopérabilité"),
            "l'analyse spectrale": lu.get("l'analyse spectrale"),
            'la linéarisation et Chetaev locaux': lu.get('la linéarisation et Chetaev locaux'),
            "l'unicité et la troncature génériques + l'Annexe C": (lu.get("l'unicité et la troncature génériques") or 0)
            + (lu.get("l'Annexe C") or 0),
            "l'Annexe D": lu.get("l'Annexe D")}
    for f in FAMILLES:
        verifier('ventilation : %s (README %s, recompté %d)' % (f, lu_f[f], fam[f]), lu_f[f] == fam[f])
    audit = int(re.match(r'(\d+) théorèmes', open(AUDIT, encoding='utf-8').read()).group(1))
    verifier('total : README %d = somme %d = recomptage %d = audit %d' % (
        total_lu, sum(v for v in lu.values()), sum(par.values()), audit),
        total_lu == sum(lu.values()) == sum(par.values()) == audit == 905)
    verifier('sous-total de l\'Annexe D : 128 (et non 124)', lu.get("l'Annexe D") == 128)
    # intégrité Lean
    mod = git('diff', '--name-only', GELE, BASE).split()
    verifier('e9fb1a6 → 5aac567 : README.md et QuadraticTerm.lean seuls', sorted(mod) == ['IWS/AnnexD/QuadraticTerm.lean', 'README.md'])
    q0, q1 = (git('show', '%s:IWS/AnnexD/QuadraticTerm.lean' % c) for c in (GELE, BASE))
    verifier('QuadraticTerm.lean : lexèmes hors commentaires identiques', m8.sans_commentaires(q0) == m8.sans_commentaires(q1))
    verifier('QuadraticTerm.lean : déclarations et signatures identiques',
             m8.DECL.findall(q0) == m8.DECL.findall(q1) and m8.signatures(q0) == m8.signatures(q1))
    nlean = len([f for f in git('ls-tree', '-r', '--name-only', BASE, '--', 'IWS', 'scripts').split() if f.endswith('.lean')])
    print('fichiers .lean au commit 5aac567 : %d' % nlean)
    verifier('tex/ : arbre identique (e9fb1a6, 5aac567)', git('rev-parse', GELE + ':tex') == git('rev-parse', BASE + ':tex'))
    verifier('différentiel G0.9 : aucun fichier .lean ni tex/', not any(f.endswith('.lean') or f.startswith('tex/') for f in fichiers))
    if a.applique:
        c = git('rev-parse', a.applique).strip()
        verifier('commit G0.9 : parent unique 5aac567', git('rev-list', '--parents', '-n', '1', c).split() == [c, BASE])
        verifier('commit G0.9 : README.md seul modifié', git('diff', '--name-only', BASE, c).split() == ['README.md'])
        verifier('commit G0.9 : README = résultat exact du différentiel', git('show', '%s:README.md' % c) == prop)
        verifier('commit G0.9 : tête de %s' % BRANCHE, git('rev-parse', 'refs/heads/' + BRANCHE).strip() == c)
        verifier('tex/ : arbre identique au commit G0.9', git('rev-parse', GELE + ':tex') == git('rev-parse', c + ':tex'))
    print('résultat : %s' % ('conforme' if not echecs else 'NON CONFORME (%d)' % len(echecs)))
    return 0 if not echecs else 1


if __name__ == '__main__':
    sys.exit(main())
