#!/usr/bin/env python3
"""G0.8-a — génère notations/lean_crosswalk.csv (raccord manuscrit ↔ Lean), lecture seule de iws-lean.

Source rédigée : notations/lean_crosswalk_source.yaml (objet du registre, notation harmonisée, référence au
manuscrit, décisions, identifiants Lean, statut, écart, certification antérieure, justification).
Pour chaque identifiant Lean, le script lit la déclaration au commit gelé (git grep / git show sur le dépôt
iws-lean, jamais dans l'arbre de travail) et en extrait : fichier, ligne, espace de noms, nom qualifié,
nature (définition, fonction, structure, théorème, lemme), signature (jusqu'à « := », « where » ou « by »),
hypothèses nommées (lieurs « (h… : …) ») et classes d'instances.

Dimensions (plan G0.8, § 7) : statut ∈ {établie, conditionnelle, non formalisée, indéterminée} ;
écart ∈ {aucun, notation seule, différence de portée, divergence scientifique potentielle}.
Les dimensions décrivent le diagnostic à l'état IWS gelé (commit_iws) ; la colonne « resolution » (facultative) rend
compte d'une résolution ultérieure dans le manuscrit courant, sans effacer ce diagnostic.
La colonne « verification_G08 » distingue ce qui a été vérifié pendant G0.8 (présence et signature de la
déclaration au commit gelé) de la certification antérieure (README de iws-lean), qui n'est pas refaite.

Références Git vérifiées à chaque exécution : identifiants complets, existence des commits, tag Lean,
commit IWS ancêtre de la tête courante.

Usage (depuis la racine du dépôt IWS) :
  .venv-g0/bin/python -I notations/scripts/build_lean_crosswalk.py          écrit le CSV
  .venv-g0/bin/python -I notations/scripts/build_lean_crosswalk.py --check  compare au CSV existant (code 1 si écart)
"""
import argparse
import csv
import io
import re
import subprocess
import sys

import yaml

SRC = 'notations/lean_crosswalk_source.yaml'
OUT = 'notations/lean_crosswalk.csv'
JOURNAL = 'notations/decisions_G05.yaml'
REG = 'notations/registry.yaml'
STATUTS = {'établie', 'conditionnelle', 'non formalisée', 'indéterminée'}
ECARTS = {'aucun', 'notation seule', 'différence de portée', 'divergence scientifique potentielle'}
COLS = ['id', 'objet', 'notation', 'manuscrit', 'decisions', 'lean_nom_qualifie', 'lean_nature', 'lean_fichier',
        'lean_ligne', 'lean_signature', 'lean_hypotheses', 'commit_lean', 'commit_iws', 'statut', 'ecart',
        'certification_anterieure', 'verification_G08', 'justification', 'resolution']
DECL = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private |protected )*(?:noncomputable )?(theorem|lemma|def|abbrev|structure|class|instance)\s+(\S+)')


class Erreur(Exception):
    pass


def git(depot, *args):
    r = subprocess.run(['git', '-C', depot] + list(args), capture_output=True, text=True)
    if r.returncode not in (0, 1):
        raise Erreur('git %s : %s' % (' '.join(args), r.stderr.strip()))
    return r.stdout


def declaration(depot, commit, nom):
    motif = r'^(@\[[^]]*\] *)?((private|protected) )*(noncomputable )?(theorem|lemma|def|abbrev|structure|class|instance) +([A-Za-z0-9_.ιϑ₀-₉]*\.)?%s( |$|:)' % re.escape(nom)
    hits = [l for l in git(depot, 'grep', '-nE', motif, commit, '--', 'IWS').splitlines() if l]
    if len(hits) != 1:
        raise Erreur('%s : %d déclaration(s) au commit %s' % (nom, len(hits), commit[:7]))
    _, fichier, ligne, _ = hits[0].split(':', 3)
    ligne = int(ligne)
    lignes = git(depot, 'show', '%s:%s' % (commit, fichier)).split('\n')
    ns = []
    for l in lignes[:ligne - 1]:
        m = re.match(r'^namespace\s+(\S+)', l)
        if m:
            ns.append(m.group(1))
        m = re.match(r'^end\s+(\S+)', l)
        if m and ns and ns[-1] == m.group(1):
            ns.pop()
    m = DECL.match(lignes[ligne - 1])
    mot, nomdecl = m.group(1), m.group(2)
    sig = []
    for l in lignes[ligne - 1:ligne + 24]:
        coupe = re.split(r':=|\bwhere\b|\bby\b', l, maxsplit=1)
        sig.append(coupe[0].rstrip())
        if len(coupe) > 1:
            break
    signature = ' '.join(s.strip() for s in sig if s.strip())
    if mot in ('theorem',):
        nature = 'théorème'
    elif mot == 'lemma':
        nature = 'lemme'
    elif mot in ('structure', 'class'):
        nature = 'structure'
    elif re.search(r':\s*Prop\s*$', signature) or re.search(r'\)\s*:\s*Prop\b', signature):
        nature = 'définition (prédicat)'
    else:
        nature = 'fonction' if re.search(r'[(\[{]', signature.split(nomdecl, 1)[-1]) else 'définition'
    hyps = re.findall(r'\((h[\w₀-₉\']*\s*:\s*[^()]*(?:\([^()]*\)[^()]*)*)\)', signature)
    insts = re.findall(r'\[([^\]]+)\]', signature.split(nomdecl, 1)[-1])
    qual = '.'.join(ns + [nomdecl]) if not nomdecl.startswith(tuple(n + '.' for n in ns)) else nomdecl
    return dict(fichier=fichier, ligne=ligne, nature=nature, qualifie=qual, signature=signature[:600],
                hypotheses=' ; '.join(hyps + ['[%s]' % i for i in insts])[:600])


def verifier_references(meta):
    """Références Git : identifiants complets (40 caractères hexadécimaux), existants, et cohérents :
    le tag Lean désigne le commit Lean ; le commit IWS est un ancêtre (ou l'égal) de la tête courante."""
    for cle, depot in (('commit_lean', meta['depot_lean']), ('commit_iws', '.')):
        h = meta[cle]
        if not re.fullmatch(r'[0-9a-f]{40}', h):
            raise Erreur('%s : identifiant incomplet %r' % (cle, h))
        if git(depot, 'rev-parse', '--verify', '--quiet', h + '^{commit}').strip() != h:
            raise Erreur('%s : commit %s introuvable dans %s' % (cle, h, depot))
    if git(meta['depot_lean'], 'rev-parse', meta['tag_lean'] + '^{commit}').strip() != meta['commit_lean']:
        raise Erreur('le tag %s ne désigne pas %s' % (meta['tag_lean'], meta['commit_lean']))
    r = subprocess.run(['git', 'merge-base', '--is-ancestor', meta['commit_iws'], 'HEAD'], capture_output=True)
    if r.returncode != 0:
        raise Erreur('commit IWS %s non ancêtre de HEAD' % meta['commit_iws'])


def construire():
    src = yaml.safe_load(open(SRC, encoding='utf-8'))
    meta = src['meta']
    depot, commit = meta['depot_lean'], meta['commit_lean']
    verifier_references(meta)
    dec = {e['id'] for e in yaml.safe_load(open(JOURNAL, encoding='utf-8'))['decisions']}
    reg = {o['id'] for o in yaml.safe_load(open(REG, encoding='utf-8'))['objets']}
    lignes = []
    for c in src['correspondances']:
        if c['statut'] not in STATUTS or c['ecart'] not in ECARTS:
            raise Erreur('%s : statut ou écart hors des dimensions' % c['id'])
        if c['objet'] not in reg:
            raise Erreur('%s : objet absent du registre %s' % (c['id'], c['objet']))
        for d in c['decisions']:
            if d not in dec and not d.startswith('A-G02-'):
                raise Erreur('%s : décision inconnue %s' % (c['id'], d))
        if (c['statut'] == 'non formalisée') != (not c['lean']):
            raise Erreur('%s : statut « non formalisée » et identifiants Lean incompatibles' % c['id'])
        base = dict(id=c['id'], objet=c['objet'], notation=c['notation'], manuscrit=c['manuscrit'],
                    decisions=', '.join(c['decisions']), commit_lean=commit, commit_iws=meta['commit_iws'],
                    statut=c['statut'], ecart=c['ecart'], certification_anterieure=c['certification_anterieure'],
                    justification=c['justification'], resolution=c.get('resolution', ''))
        if not c['lean']:
            lignes.append(dict(base, lean_nom_qualifie='', lean_nature='', lean_fichier='', lean_ligne='',
                               lean_signature='', lean_hypotheses='',
                               verification_G08='absence constatée (recherche des modules Core, AnnexC, AnnexD, Analysis au commit gelé)'))
        for nom in c['lean']:
            d = declaration(depot, commit, nom)
            lignes.append(dict(base, lean_nom_qualifie=d['qualifie'], lean_nature=d['nature'], lean_fichier=d['fichier'],
                               lean_ligne=d['ligne'], lean_signature=d['signature'], lean_hypotheses=d['hypotheses'],
                               verification_G08='déclaration unique retrouvée au commit gelé ; signature lue ; preuve non recompilée'))
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLS, lineterminator='\n')
    w.writeheader()
    for l in lignes:
        w.writerow(l)
    return buf.getvalue(), len(src['correspondances']), len(lignes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    try:
        txt, n, m = construire()
    except Erreur as e:
        print('ERREUR :', e)
        return 2
    if a.check:
        ok = open(OUT, encoding='utf-8').read() == txt
        print('lean_crosswalk.csv : %s (%d correspondances, %d lignes)' % ('à jour' if ok else 'ÉCART', n, m))
        return 0 if ok else 1
    open(OUT, 'w', encoding='utf-8').write(txt)
    print('écrit %s : %d correspondances, %d lignes' % (OUT, n, m))
    return 0


if __name__ == '__main__':
    sys.exit(main())
