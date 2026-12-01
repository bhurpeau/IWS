#!/usr/bin/env python3
"""G0.9-f — état final des collisions, anomalies et réserves (proposition ; contrôles de cohérence).

Source : notations/etat_final_G09.yaml. Pour chaque élément, trois dimensions distinctes : état de résolution,
caractère bloquant pour la clôture de G0, traitement futur éventuel. Les diagnostics historiques (etat_G05e,
etat_G07, cellules de RESERVES.md et STATUS.md) ne sont ni lus comme résultat ni modifiés.

Modes :
  --proposer DIR  calcule l'état final et écrit DIR/etat_G09_proposition.md (aucun fichier du dépôt modifié) ;
  --apply         insère le champ etat_G09 après etat_G07 dans les 65 collisions historiques de notations/collisions.yaml
                  (insertion textuelle ; la section collisions_post_G07 n'est pas touchée) et écrit la section générée
                  « État final G0.9 » en fin de audits/G0/RESERVES.md (entre marqueurs) ;
  --check         vérifie que le catalogue et RESERVES.md portent exactement cet état (code 0), sans rien écrire.
Contrôles :
  collisions  65 historiques couvertes ; « appliquée » si et seulement si etat_G07 l'est ; surcharge pour chaque
              collision à difficulté documentée (etat_G05e) et pour elles seules ; difficulté « maintenue » sauf
              levée justifiée par des références ; collision post-G0.7 distincte et couverte ;
  anomalies   A-G02-01 à 16 couvertes ; « résolue / corrigée » seulement si le statut historique mentionne une
              application ou une correction, ou si une actualisation est déclarée et justifiée par des sites de lots
              existants ;
  réserves    R-G0-01 à 24 couvertes ; R-G0-04 à 06 « non bloquantes acceptées » ; réserves de recherche jamais
              « résolues » ;
  références  décisions au journal, sites aux fiches de lots, réserves et anomalies existantes.
Usage : .venv-g0/bin/python -I notations/scripts/etat_G09.py --proposer DIR
"""
import argparse
import glob
import os
import re
import sys

import yaml

SRC = 'notations/etat_final_G09.yaml'
CAT = 'notations/collisions.yaml'
RES = 'audits/G0/RESERVES.md'
STA = 'audits/G0/STATUS.md'
JOURNAL = 'notations/decisions_G05.yaml'
LOTS = sorted(glob.glob('notations/G0[789]/lot_*[0-9].yaml'))
RECHERCHE = {'R-G0-15', 'R-G0-16', 'R-G0-17', 'R-G0-18', 'R-G0-19', 'R-G0-20', 'R-G0-22', 'R-G0-23'}
ACCEPTEES = {'R-G0-04', 'R-G0-05', 'R-G0-06'}


def load(p):
    return yaml.safe_load(open(p, encoding='utf-8'))


def statuts_md(path, prefixe):
    out = {}
    for l in open(path, encoding='utf-8'):
        m = re.match(r'\| (%s\d+) \|' % prefixe, l)
        if m:
            out[m.group(1)] = l
    return out


def calculer():
    src, cat = load(SRC), load(CAT)
    errs = []
    journal = {d['id'] for d in load(JOURNAL)['decisions']}
    sites = {s['id'] for f in LOTS for s in load(f)['sites']}
    anom_md = statuts_md(RES, 'A-G02-')
    res_md = dict(statuts_md(RES, 'R-G0-'), **statuts_md(STA, 'R-G0-0'))
    connus = journal | sites | set(anom_md) | set(res_md) | {'T-1', 'G0.9-a', 'X028', 'X029'}

    def refs(e, ou):
        for r in e.get('references', []):
            if r not in connus:
                errs.append('%s : référence inconnue %s' % (ou, r))
            if re.match(r'(L\d|A15|H816)-E\d+$', r) and r not in sites:
                errs.append('%s : site absent des fiches %s' % (ou, r))

    lignes = []
    # collisions historiques
    dif = src['collisions']['difficultes']
    a_dif = {c['id'] for c in cat['collisions'] if c['etat_G05e']['difficulte_scientifique'] != 'aucune'}
    if set(dif) != a_dif:
        errs.append('surcharges de difficulté ≠ collisions à difficulté documentée : %s' % sorted(set(dif) ^ a_dif))
    for c in cat['collisions']:
        app = c['etat_G07']['intervention'].startswith('appliquée')
        if c['id'] in dif:
            e = dict(dif[c['id']])
            ok_app = ('appliquée' in e['resolution']) == app
            if not ok_app:
                errs.append('%s : résolution incohérente avec etat_G07' % c['id'])
            if not e.get('difficulte', '').startswith(('maintenue', 'levée')):
                errs.append('%s : difficulté ni maintenue ni levée' % c['id'])
            if e['difficulte'].startswith('levée') and not e.get('references'):
                errs.append('%s : levée sans référence' % c['id'])
            refs(e, c['id'])
        else:
            d = src['collisions']['defaut']['appliquee' if app else 'documentaire']
            lots = re.findall(r'(L\d), clôture', c['etat_G07']['intervention'])
            e = dict(d, resolution=d['resolution'].format(lots=', '.join(lots)))
        lignes.append(('collision', c['id'], e))
    post = src['collisions']['post_G07']
    ids_post = [c['id'] for c in cat.get('collisions_post_G07', [])]
    if sorted(post) != sorted(ids_post):
        errs.append('collisions post-G0.7 non couvertes : %s' % ids_post)
    for k, e in post.items():
        lignes.append(('collision post-G0.7', k, e))
    # anomalies
    ids = [a['id'] for a in src['anomalies']]
    if sorted(ids) != sorted(anom_md):
        errs.append('anomalies non couvertes : %s' % sorted(set(ids) ^ set(anom_md)))
    for a in src['anomalies']:
        hist = anom_md.get(a['id'], '')
        if a['resolution'].startswith(('résolue', 'corrigée')):
            applique = re.search(r'(?<!non )(?<!à )\b(appliquée|corrigée)\b|résolution documentaire', hist)
            if not applique and not a.get('actualisation'):
                errs.append('%s : résolution sans application historique ni actualisation déclarée' % a['id'])
            if a.get('actualisation') and not any(re.match(r'(L\d|A15|H816)-E\d+$', r) for r in a.get('references', [])) \
                    and 'documentation' not in a['actualisation']:
                errs.append('%s : actualisation sans site de lot' % a['id'])
        refs(a, a['id'])
        lignes.append(('anomalie', a['id'], a))
    # réserves
    ids = [r['id'] for r in src['reserves']]
    attendus = ['R-G0-%02d' % i for i in range(1, 25)]
    if ids != attendus:
        errs.append('réserves non couvertes ou désordonnées')
    for r in src['reserves']:
        if r['id'] not in res_md:
            errs.append('%s : absente de RESERVES.md et STATUS.md' % r['id'])
        if r['id'] in ACCEPTEES and r['bloquant_G0'] != 'non (acceptée)':
            errs.append('%s : classement « non bloquante acceptée » non préservé' % r['id'])
        if r['id'] in RECHERCHE and r['resolution'].startswith('résolue'):
            errs.append('%s : réserve de recherche déclarée résolue' % r['id'])
        lignes.append(('réserve', r['id'], r))
    for x in src.get('correspondances_lean', []):
        lignes.append(('correspondance Lean', x['id'], x))
    for t, i, e in lignes:
        if e['bloquant_G0'] not in ('non', 'non (acceptée)', 'oui'):
            errs.append('%s : caractère bloquant invalide' % i)
    return lignes, errs


DEBUT = '<!-- DÉBUT État final G0.9 (généré par notations/scripts/etat_G09.py ; ne pas éditer) -->'
FIN = '<!-- FIN État final G0.9 -->'
MARQUE_POST = '\n# G0.9-b — collisions apparues après application de G0.7'


def valeur(e):
    d = {'resolution': e['resolution'], 'bloquant_G0': e['bloquant_G0'], 'traitement_futur': e['traitement_futur']}
    if e.get('difficulte'):
        d['difficulte'] = e['difficulte']
    if e.get('references'):
        d['references'] = list(e['references'])
    return yaml.safe_dump(d, allow_unicode=True, default_flow_style=True, width=100000, sort_keys=False).strip()


def catalogue(texte, lignes):
    """Insère etat_G09 après etat_G07 pour les collisions historiques (avant la section post-G0.7)."""
    i = texte.find(MARQUE_POST)
    hist, post = (texte, '') if i < 0 else (texte[:i], texte[i:])
    et = {k: valeur(e) for t, k, e in lignes if t == 'collision'}
    out = [ln for ln in hist.split('\n') if not ln.startswith('  etat_G09: ')]   # état précédent retiré
    # insertion après le bloc etat_G07 (sa ligne et ses éventuelles continuations indentées de 4 espaces)
    res, cur, attente = [], None, False
    for ln in out:
        if attente and not ln.startswith('    '):
            res.append('  etat_G09: ' + et.pop(cur))
            attente = False
        if ln.startswith('- id: '):
            cur = ln[6:].strip()
        res.append(ln)
        if cur in et and ln.startswith('  etat_G07:'):
            attente = True
    if attente:
        res.append('  etat_G09: ' + et.pop(cur))
    if et:
        raise SystemExit('etat_G09 non inséré : %s' % sorted(et))
    return '\n'.join(res) + post


def section_reserves(lignes, src):
    L = [DEBUT, '', '## État final G0.9 (G0.9-f, 01/12/2026)', '',
         "Section générée à partir de `notations/etat_final_G09.yaml`. Les cellules historiques des tableaux ci-dessus "
         "(et de `STATUS.md` pour R-G0-01 à 09) ne sont pas modifiées. Trois dimensions distinctes : état de "
         "résolution, effet sur la clôture de G0, traitement futur. Une réserve non bloquante acceptée n'est pas "
         "résolue ; les difficultés scientifiques non résolues restent ouvertes ; aucun arbitrage n'est rouvert.", '']
    for titre, typ in (('Anomalies', 'anomalie'), ('Réserves', 'réserve'), ('Correspondance Lean indéterminée', 'correspondance Lean')):
        L += ['### ' + titre, '', '| Élément | État de résolution | Effet sur la clôture de G0 | Traitement futur | Justification |',
              '|---|---|---|---|---|']
        for t, i, e in lignes:
            if t == typ:
                just = '; '.join(filter(None, [', '.join(e.get('references', [])), e.get('actualisation', '')]))
                L.append('| %s | %s | %s | %s | %s |' % (i, md(e['resolution']), md(e['bloquant_G0']),
                                                         md(e['traitement_futur']), md(just) or '—'))
        L.append('')
    col = [e for t, _, e in lignes if t == 'collision']
    app = sum(1 for e in col if 'appliquée' in e['resolution'])
    dif = [(i, e) for t, i, e in lignes if t == 'collision' and e.get('difficulte')]
    L += ['### Collisions', '',
          '65 collisions historiques (champ `etat_G09` de `notations/collisions.yaml`, après `etat_G07`) : %d appliquées, '
          '%d documentaires ; aucune bloquante. Difficultés documentées :' % (app, len(col) - app), '']
    L += ['- %s : %s' % (i, md(e['difficulte'])) for i, e in dif]
    L += ['', 'Collision post-G0.7, distincte des 65 : COL-POST-G07-01 (Λ, portées disjointes, documentaire ; section '
              '`collisions_post_G07`).', '',
          '### Signalements en entrée de G', '',
          'Non bloquants pour la clôture de G0 ; objets de l\'annexe G nécessaires à la formalisation (PLAN_G0 § 13). '
          'Signalement documentaire seulement, sans modification du manuscrit.', '']
    L += ['- %s : %s (%s)' % (x['id'], md(x['objet']), md(x['difficulte'])) for x in src.get('signalements_G', [])]
    L += ['', FIN]
    return '\n'.join(L)


def md(x):
    return str(x).replace('|', '\\|')


def reserves(texte, lignes, src):
    i = texte.find(DEBUT)
    base = texte if i < 0 else texte[:i].rstrip('\n') + '\n'
    return base + '\n' + section_reserves(lignes, src) + '\n'


def tableau(lignes):
    L = ['| Type | Élément | État de résolution | Bloquant pour G0 | Traitement futur |', '|---|---|---|---|---|']
    for t, i, e in lignes:
        L.append('| %s | %s | %s | %s | %s |' % (t, i, str(e['resolution']).replace('|', '\\|'), e['bloquant_G0'],
                                                str(e['traitement_futur']).replace('|', '\\|')))
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--proposer', metavar='DIR')
    g.add_argument('--apply', action='store_true')
    g.add_argument('--check', action='store_true')
    a = ap.parse_args()
    lignes, errs = calculer()
    for e in errs:
        print('ERREUR :', e)
    from collections import Counter
    n = Counter(t for t, _, _ in lignes)
    b = Counter(e['bloquant_G0'] for _, _, e in lignes)
    print('éléments :', dict(n), '; bloquant :', dict(b))
    print('contrôles : %s' % ('OK' if not errs else '%d erreur(s)' % len(errs)))
    if errs:
        return 1
    if a.proposer:
        os.makedirs(a.proposer, exist_ok=True)
        open(os.path.join(a.proposer, 'etat_G09_proposition.md'), 'w', encoding='utf-8').write(tableau(lignes) + '\n')
        return 0
    src = load(SRC)
    cat_t, res_t = open(CAT, encoding='utf-8').read(), open(RES, encoding='utf-8').read()
    cat_n, res_n = catalogue(cat_t, lignes), reserves(res_t, lignes, src)
    avant, apres = yaml.safe_load(cat_t), yaml.safe_load(cat_n)
    for c0, c1 in zip(avant['collisions'], apres['collisions']):
        if {k: v for k, v in c1.items() if k != 'etat_G09'} != {k: v for k, v in c0.items() if k != 'etat_G09'}:
            print('ERREUR : %s : champ historique modifié' % c0['id'])
            return 1
    if {k: v for k, v in apres.items() if k != 'collisions'} != {k: v for k, v in avant.items() if k != 'collisions'}:
        print('ERREUR : section du catalogue modifiée hors des collisions historiques')
        return 1
    if sum(1 for c in apres['collisions'] if c.get('etat_G09')) != 65:
        print('ERREUR : etat_G09 absent de certaines collisions')
        return 1
    if a.apply:
        open(CAT, 'w', encoding='utf-8').write(cat_n)
        open(RES, 'w', encoding='utf-8').write(res_n)
        print('etat_G09 écrit : 65 collisions ; section « État final G0.9 » de RESERVES.md')
        return 0
    ok = cat_n == cat_t and res_n == res_t
    print('état final G0.9 : %s' % ('conforme' if ok else 'ÉCART (non appliqué ou modifié)'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
