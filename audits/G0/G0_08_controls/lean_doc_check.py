#!/usr/bin/env python3
"""G0.8-d — contrôle du différentiel documentaire de iws-lean (README.md et commentaires de QuadraticTerm.lean).

Le différentiel de référence est audits/G0/G0_08_lean_doc/iws-lean_G08d.patch. Il est appliqué à une copie
temporaire des fichiers du commit gelé (git archive), puis comparé :
  - sans option : à rien d'autre (contrôle avant application ; iws-lean doit être propre au commit gelé) ;
  - avec --applique : au commit documentaire DOC_COMMIT (lu par git show, indépendamment de l'arbre de
    travail), qui doit en être exactement le résultat, sans aucun autre fichier modifié.
Contrôles :
 1. références : commit gelé complet ; tag annex-d-certified-v4.36.0 pointant toujours sur lui ;
 2. périmètre : README.md et fichiers .lean seulement ; rien dans tex/ ; ni création ni suppression ;
    application au commit gelé sans décalage ;
 3. lignes retirées : uniquement celles déclarées ci-dessous (REMPLACEMENTS), toutes documentaires ;
 4. contenu formel des .lean : lexèmes hors commentaires identiques ; déclarations identiques (nature, nom, ordre) ;
    signatures identiques (texte de la déclaration jusqu'à « := ») ; aucun délimiteur de commentaire ajouté ;
 5. c2_pos : hypothèses lues sur la signature au commit gelé et retrouvées, transcrites, à chaque mention
    documentaire de la positivité de c₂ ; aucune affirmation inconditionnelle subsistante ;
 6. (--applique) DOC_COMMIT : enfant direct du commit gelé, tête de la branche dédiée (locale et distante),
    distinct de main ; tex/ identique au commit gelé (empreinte d'arbre) ; aucun autre fichier modifié.
La compilation (lake build) et l'audit des axiomes sont exécutés à part (rapport G0.8 § 15).

Usage (racine IWS) : .venv-g0/bin/python -I audits/G0/G0_08_controls/lean_doc_check.py [--applique]
"""
import argparse
import io
import os
import re
import subprocess
import sys
import tarfile
import tempfile

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
LEAN = os.path.join(os.path.dirname(RACINE), 'iws-lean')
COMMIT = 'e9fb1a6728e458ab14aee37560633c27c5dbea03'
# Commit documentaire G0.8-d (branche g0.8-d/documentation de iws-lean), contrôlé en mode --applique.
DOC_COMMIT = '5aac567b173f3f8cc7ce870b3553f19775cb4446'
BRANCHE = 'g0.8-d/documentation'
MAIN_AUTORISES = {COMMIT, 'ed3c5bd0fcb74874658c0d6f03c5bf61b5929b31'}
TAG = 'annex-d-certified-v4.36.0'
PATCH = os.path.join(RACINE, 'audits/G0/G0_08_lean_doc/iws-lean_G08d.patch')
DECL = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private |protected )*(?:noncomputable )?'
                  r'(theorem|lemma|def|abbrev|structure|class|instance|inductive)\s+(\S+)', re.M)
# Lignes retirées admises (remplacements documentaires validés en G0.8-d), par fichier, identifiées par leur début.
REMPLACEMENTS = {
    'README.md': [
        "| Terme quadratique : annulation des termes en `m''` (`A c₁ + B = 0`), forme close `c₂ = -ζc₁²/(3m₁A) > 0` ;",
        "  dans le régime `ζ < 1`.",
    ],
    'IWS/AnnexD/QuadraticTerm.lean': [
        "* `quad_cancel` : comme `A c₁ + B = 0`, les termes en `m₂ = m''(r_c)` s'annulent,",
        "  `a_xx c₁² + a_xg c₁ + a_gg = ζ c₁²/3`, d'où la forme close `c₂ = -ζ c₁²/(3 m₁ A)`",
        "  (`c2_eq_closed`). Elle est strictement positive (`c2_pos`) ;",
        "/-- `c₂ > 0` (pour `ζ > 0`, `w ≠ 0` et `∂ₓG < 0`). -/",
    ],
}
INCONDITIONNEL = [r'3m₁A\)\s*>\s*0', r'strictement positive \(`c2_pos`\)', r'\(pour `ζ > 0`, `w ≠ 0` et `∂ₓG < 0`\)']

echecs = []


def verifier(nom, ok, detail=''):
    print('%-70s %s %s' % (nom, 'OK ' if ok else 'ÉCHEC', detail))
    if not ok:
        echecs.append(nom)


def git(*args):
    return subprocess.run(['git', '-C', LEAN] + list(args), capture_output=True, text=True).stdout


def sans_commentaires(src):
    out, i, prof, n = [], 0, 0, len(src)
    while i < n:
        if src.startswith('/-', i):
            prof += 1
            i += 2
        elif prof and src.startswith('-/', i):
            prof -= 1
            i += 2
        elif prof:
            i += 1
        elif src.startswith('--', i):
            j = src.find('\n', i)
            i = n if j < 0 else j
        elif src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == '\\' else 1
            out.append(src[i:j + 1])
            i = j + 1
        else:
            out.append(src[i])
            i += 1
    return ''.join(out).split()


def signatures(src):
    """Texte de chaque déclaration (de son mot-clé jusqu'à « := » ou « where »), espaces normalisés."""
    lignes, out = src.split('\n'), []
    for k, l in enumerate(lignes):
        if DECL.match(l):
            sig = []
            for m in lignes[k:k + 25]:
                coupe = re.split(r':=|\bwhere\b', m, maxsplit=1)
                sig.append(coupe[0])
                if len(coupe) > 1:
                    break
            out.append(' '.join(' '.join(sig).split()))
    return out


def retirees(base, prop):
    """Lignes de base absentes de prop (multiensemble), dans l'ordre."""
    reste = list(prop)
    out = []
    for l in base:
        if l in reste:
            reste.remove(l)
        else:
            out.append(l)
    return out


def hypotheses_c2_pos(src):
    sig = [s for s in signatures(src) if s.startswith('theorem c2_pos ')]
    hyps = re.findall(r'\((h\w*) : ([^()]*)\)', sig[0]) if len(sig) == 1 else []
    return dict(hyps)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--applique', action='store_true')
    a = ap.parse_args()
    verifier('tag %s → commit gelé' % TAG, git('rev-parse', TAG + '^{commit}').strip() == COMMIT)
    if not a.applique:
        verifier('iws-lean : HEAD = commit gelé, arbre propre',
                 git('rev-parse', 'HEAD').strip() == COMMIT and git('status', '--porcelain').strip() == '')
    patch = open(PATCH, encoding='utf-8').read()
    fichiers = re.findall(r'^\+\+\+ b/(\S+)', patch, re.M)
    origines = re.findall(r'^--- a/(\S+)', patch, re.M)
    print('fichiers du différentiel :', ', '.join(fichiers))
    verifier('périmètre : README.md et fichiers .lean seulement',
             all(f == 'README.md' or f.endswith('.lean') for f in fichiers))
    verifier('périmètre : aucun fichier de tex/', not any(f.startswith('tex/') for f in fichiers))
    verifier('périmètre : aucune création ni suppression', origines == fichiers and '/dev/null' not in patch)
    with tempfile.TemporaryDirectory() as tmp:
        arch = subprocess.run(['git', '-C', LEAN, 'archive', COMMIT] + fichiers, capture_output=True, check=True).stdout
        tarfile.open(fileobj=io.BytesIO(arch)).extractall(tmp, filter='data')
        base = {f: open(os.path.join(tmp, f), encoding='utf-8').read() for f in fichiers}
        r = subprocess.run(['git', 'apply', '--check', '-v', PATCH], cwd=tmp, capture_output=True, text=True)
        verifier('application au commit gelé sans décalage', r.returncode == 0 and 'fuzz' not in r.stderr
                 and 'offset' not in r.stderr.lower())
        subprocess.run(['git', 'apply', PATCH], cwd=tmp, check=True)
        prop = {f: open(os.path.join(tmp, f), encoding='utf-8').read() for f in fichiers}
    ajoute = [l[1:] for l in patch.split('\n') if l.startswith('+') and not l.startswith('+++')]
    for f in fichiers:
        ret = retirees(base[f].split('\n'), prop[f].split('\n'))
        dec = REMPLACEMENTS.get(f, [])
        ok = len(ret) == len(dec) and all(l.startswith(d) for l, d in zip(ret, dec))
        verifier('%s : lignes retirées = remplacements déclarés (%d)' % (f, len(ret)), ok, '' if ok else repr(ret)[:200])
        if f.endswith('.lean'):
            verifier('%s : lexèmes hors commentaires identiques' % f,
                     sans_commentaires(base[f]) == sans_commentaires(prop[f]))
            db, dp = DECL.findall(base[f]), DECL.findall(prop[f])
            verifier('%s : déclarations identiques (%d)' % (f, len(db)), db == dp)
            verifier('%s : signatures identiques' % f, signatures(base[f]) == signatures(prop[f]))
    verifier('aucun délimiteur de commentaire ajouté', not any('-/' in l or '/-' in l for l in ajoute
                                                               if not l.startswith('/-- ')) and
             all(l.count('/-') == l.count('-/') == 1 for l in ajoute if l.startswith('/-- ')))
    # c2_pos
    q = 'IWS/AnnexD/QuadraticTerm.lean'
    h = hypotheses_c2_pos(base[q])
    print('signature c2_pos au commit gelé :', h)
    attendu = {'hζ': '0 < ζ', 'hw': 'w ≠ 0', 'hα': '0 < α', 'hGx': 'GxCrit lam α β ζ < 0'}
    verifier('c2_pos : hypothèses au commit gelé = {ζ > 0, w ≠ 0, α > 0, GxCrit < 0}', h == attendu)
    verifier('c2_pos : signature inchangée dans la proposition', hypotheses_c2_pos(prop[q]) == h)
    transcrit = '`ζ > 0`, `w ≠ 0`, `α > 0`'
    for f in fichiers:
        mentions = [l for l in prop[f].split('\n') if re.search(r'c₂ > 0', l) and 'c2_pos' in prop[f]
                    and ('c2_pos' in l or l.startswith('/--') or l.startswith('* `c2_pos`'))]
        for l in mentions:
            verifier('%s : mention de c₂ > 0 avec les quatre hypothèses' % f,
                     transcrit in l and 'GxCrit < 0' in l, l.strip()[:60])
        for motif in INCONDITIONNEL:
            verifier('%s : aucune affirmation inconditionnelle « %s »' % (f, motif), not re.search(motif, prop[f]))
    if a.applique:
        verifier('commit documentaire : parent unique = commit gelé',
                 git('rev-list', '--parents', '-n', '1', DOC_COMMIT).split() == [DOC_COMMIT, COMMIT])
        verifier('commit documentaire : tête de %s (locale)' % BRANCHE,
                 git('rev-parse', 'refs/heads/' + BRANCHE).strip() == DOC_COMMIT)
        distante = git('ls-remote', 'origin', 'refs/heads/' + BRANCHE).split()
        verifier('commit documentaire : tête de %s (origin)' % BRANCHE, distante[:1] == [DOC_COMMIT],
                 '' if distante else 'branche distante non lue')
        # G0.9-i (intégration, option A) : main d'iws-lean ne peut valoir que le commit gelé (avant intégration) ou le
        # commit documentaire G0.9-e (après avance rapide) ; le tag de certification reste sur le commit gelé.
        verifier('main (local) ∈ {e9fb1a6, ed3c5bd} (positions autorisées)',
                 git('rev-parse', 'refs/heads/main').strip() in MAIN_AUTORISES)
        modifies = sorted(git('diff', '--name-only', COMMIT, DOC_COMMIT).split())
        verifier('fichiers modifiés par le commit documentaire = différentiel', modifies == sorted(fichiers),
                 ', '.join(modifies))
        for f in fichiers:
            verifier('%s au commit documentaire = résultat exact du différentiel' % f,
                     git('show', '%s:%s' % (DOC_COMMIT, f)) == prop[f])
        verifier('tex/ : arbre git identique au commit gelé (empreinte)',
                 git('rev-parse', COMMIT + ':tex').strip() == git('rev-parse', DOC_COMMIT + ':tex').strip())
    print('résultat : %s' % ('conforme' if not echecs else 'NON CONFORME (%d)' % len(echecs)))
    return 0 if not echecs else 1


if __name__ == '__main__':
    sys.exit(main())
