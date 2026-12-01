#!/usr/bin/env python3
"""G0.9-b — consolidation finale du registre sémantique (état effectivement appliqué).

Source rédigée : notations/consolidation_G09.yaml. Effets (mode --apply) :
  - registre (notations/registry.yaml) : bloc « etat_final_G09 » ajouté aux objets listés (catégorie, éléments avec
    sources et site final, statut définitionnel final, caractère actif) ; objets de la section « creations » créés
    (phase G0.9) ; _meta complété (clé consolidation_G09). Les champs historiques (designation, notations,
    statut_definition, motif_statut, notation_canonique, definition, type, domaine, codomaine, portee, dependances,
    selecteurs) et le bloc consolidation_G05 ne sont pas modifiés ;
  - catalogue (notations/collisions.yaml) : section « collisions_post_G07 » ajoutée en fin de fichier, distincte des
    65 collisions historiques, qui ne sont pas modifiées ;
  - table intervolumes (notations/crosswalk_relations.yaml) : chaque objet créé est inscrit dans un bilan NEW existant
    (insertion textuelle unique, champ « bilan_crosswalk ») ; aucune relation modifiée. Les fichiers dérivés
    (crosswalk.csv, coverage_by_object.csv, crosswalk_summary.json) sont ensuite régénérés par build_crosswalk.py.
Contrôles (tous modes) :
  traçabilité  chaque élément cite au moins une source ; décisions présentes au journal ; sites présents dans les fiches
               de lots appliqués (notations/G07, notations/G08) ; anomalies présentes dans RESERVES.md ; ancre retrouvée
               dans le manuscrit final (site final consigné avec ses lignes) ;
  conservation identifiants et ordre de reference_305 conservés ; champs historiques égaux à reference_305 ; tout
               champ préexistant égal à l'état non consolidé (consolidation_G05 compris) ; 65 collisions historiques
               et autres sections du catalogue inchangées ;
  doublons     identifiants uniques (registre, source, catalogue) ; objet créé absent du registre ; désignation créée
               distincte des désignations existantes ; un seul bloc par objet ;
  cohérence    catégories admises ; requalification seulement depuis le statut historique déclaré ; objets d'une
               collision nouvelle présents au registre final ;
  reproductibilité  deux constructions identiques octet pour octet.
Modes :
  --calculer DIR  écrit dans DIR le registre et le catalogue calculés et un résumé (resume.json, differences.txt) ;
                  ne modifie aucun fichier du dépôt ;
  --apply         écrit le registre et le catalogue (refuse si déjà consolidé) ;
  --check         vérifie que le registre et le catalogue présents sont exactement le résultat de la consolidation
                  de leur état non consolidé (code 0), ou qu'ils ne sont pas encore consolidés (code 0, signalé).
Usage : .venv-g0/bin/python -I notations/scripts/consolidate_G09.py --calculer DIR | --apply | --check
"""
import argparse
import copy
import difflib
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import registry_io  # noqa: E402
import yaml  # noqa: E402

SPEC = 'notations/consolidation_G09.yaml'
REG = 'notations/registry.yaml'
REG_REF = 'audits/G0/G0_02_semantic/reference_305/registry_G0_03_iter3.yaml'
CAT = 'notations/collisions.yaml'
XW = 'notations/crosswalk_relations.yaml'
JOURNAL = 'notations/decisions_G05.yaml'
RESERVES = 'audits/G0/RESERVES.md'
LOTS = sorted(glob.glob('notations/G07/lot_L[0-9].yaml')) + sorted(glob.glob('notations/G08/lot_*[0-9].yaml'))
HIST = ['designation', 'notations', 'statut_definition', 'motif_statut', 'notation_canonique', 'definition',
        'type', 'domaine', 'codomaine', 'portee', 'dependances', 'selecteurs']
CATEGORIES = {'creation', 'precision', 'notation', 'representation', 'qualification'}
BLOC = 'etat_final_G09'
SECTION = 'collisions_post_G07'
META = ('G0.9-b (01/12/2026) : bloc etat_final_G09 tiré de notations/consolidation_G09.yaml (état effectivement '
        'appliqué : catégorie, éléments et sources, site final, statut définitionnel final, caractère actif) ; '
        'objets créés en phase G0.9 ; champs historiques et consolidation_G05 inchangés')


class Erreur(Exception):
    pass


def load(path):
    return yaml.safe_load(open(path, encoding='utf-8'))


def non_consolide(reg):
    """État du registre avant G0.9-b : sans blocs etat_final_G09, sans objets de phase G0.9, sans clé de _meta."""
    r = copy.deepcopy(reg)
    r['objets'] = [o for o in r['objets'] if o.get('phase') != 'G0.9']
    for o in r['objets']:
        o.pop(BLOC, None)
    r['_meta'].pop('consolidation_G09', None)
    return r


MARQUE = '\n# G0.9-b — collisions apparues après application de G0.7'


def catalogue_non_consolide(texte):
    i = texte.find(MARQUE)
    return texte if i < 0 else texte[:i].rstrip('\n') + '\n'


def xw_non_consolide(texte, spec):
    for c in spec['creations']:
        b = c.get('bilan_crosswalk')
        if b:
            texte = texte.replace(b['remplacement'], b['ancre'])
    return texte


def xw_construire(texte, spec, errs):
    base = yaml.safe_load(texte)
    for c in spec['creations']:
        b = c.get('bilan_crosswalk')
        if not b:
            errs.append('%s : bilan intervolumes manquant (build_crosswalk exige un bilan par objet)' % c['id'])
            continue
        if texte.count(b['ancre']) != 1 or b['remplacement'].replace(b['ancre'][:-1], '', 1) != ', %s]' % c['id']:
            errs.append('%s : insertion intervolumes non unique ou non conforme' % c['id'])
            continue
        texte = texte.replace(b['ancre'], b['remplacement'])
    fin = yaml.safe_load(texte)
    nouv = {c['id'] for c in spec['creations']}
    retire = copy.deepcopy(fin)
    for vol in (retire.get('bilans_new') or {}).values():
        for g in vol:
            g['objets'] = [o for o in g['objets'] if o not in nouv]
    if retire != base:
        errs.append('table intervolumes : modification autre que l\'inscription des objets créés')
    inscrits = {o for vol in (fin.get('bilans_new') or {}).values() for g in vol for o in g['objets']}
    for i in nouv - inscrits:
        errs.append('%s : absent des bilans NEW' % i)
    return texte


STY = 'notations/latex/iws-notations.sty'


def macros_sans_argument():
    out = {}
    for m in re.finditer(r'\\newcommand\{\\(IWS\w+)\}\{(.*)\}\s*$', open(STY, encoding='utf-8').read(), re.M):
        out[m.group(1)] = m.group(2)
    return out


def normal(txt, developper=False):
    """Forme de comparaison : macros sémantiques sans argument développées (iws-notations.sty), accolades et espaces
    retirés. Sert seulement à vérifier qu'une notation finale figure dans le manuscrit."""
    if developper:
        for nom, d in sorted(macros_sans_argument().items(), key=lambda x: -len(x[0])):
            txt = re.sub(r'\\%s(?![A-Za-z])' % nom, lambda _m, d=d: d, txt)
    return re.sub(r'[\s{}]', '', txt)


def lignes_ancre(fichier, ancre):
    lignes = open(fichier, encoding='utf-8').read().split('\n')
    hits = [k + 1 for k, l in enumerate(lignes) if ancre in l]
    return hits


def encadre(fichier, ligne):
    """Plage de l'environnement encadre contenant la ligne (définition d'un objet créé)."""
    lignes = open(fichier, encoding='utf-8').read().split('\n')
    debut = max((k + 1 for k in range(ligne) if lignes[k].lstrip().startswith('\\begin{encadre}')), default=ligne)
    fin = next((k + 1 for k in range(ligne - 1, len(lignes)) if lignes[k].lstrip().startswith('\\end{encadre}')), ligne)
    return [debut, fin]


def sources_valides(src, journal, sites, anomalies, ou, errs):
    if not (src.get('decisions') or src.get('sites') or src.get('anomalies') or src.get('origine')):
        errs.append('%s : élément sans source' % ou)
    for d in src.get('decisions') or []:
        if d not in journal:
            errs.append('%s : décision absente du journal %s' % (ou, d))
    for s in src.get('sites') or []:
        if s not in sites:
            errs.append('%s : site absent des fiches de lots %s' % (ou, s))
    for a in src.get('anomalies') or []:
        if a not in anomalies:
            errs.append('%s : anomalie absente de RESERVES.md %s' % (ou, a))


def construire(spec, base, ref, cat_texte, xw_texte):
    """Registre et catalogue consolidés à partir de l'état non consolidé ; liste des erreurs de contrôle."""
    errs = []
    journal = {e['id'] for e in load(JOURNAL)['decisions']}
    sites = {s['id']: s for lot in LOTS for s in load(lot)['sites']}
    anomalies = set(re.findall(r'^\| (A-G02-\d+) \|', open(RESERVES, encoding='utf-8').read(), re.M))
    reg = copy.deepcopy(base)
    ids = [o['id'] for o in reg['objets']]
    par_id = {o['id']: o for o in reg['objets']}
    if len(set(ids)) != len(ids):
        errs.append('identifiants dupliqués dans le registre de départ')
    vus = set()
    # objets existants
    for it in spec['objets']:
        oid, cat = it['id'], it['categorie']
        if oid in vus:
            errs.append('%s : objet listé deux fois dans la source' % oid)
        vus.add(oid)
        if cat not in CATEGORIES - {'creation'}:
            errs.append('%s : catégorie invalide %s' % (oid, cat))
        o = par_id.get(oid)
        if o is None:
            errs.append('%s : objet absent du registre' % oid)
            continue
        bloc = {'phase': 'G0.9-b', 'categorie': cat}
        sdf = it.get('statut_definition_final')
        if sdf:
            if o.get('statut_definition') != sdf['de']:
                errs.append('%s : requalification depuis %s, statut historique %s' % (oid, sdf['de'], o.get('statut_definition')))
            bloc['statut_definition_final'] = sdf['vers']
            bloc['requalification'] = {'de': sdf['de'], 'vers': sdf['vers'], 'motif': sdf['motif']}
        else:
            bloc['statut_definition_final'] = o.get('statut_definition')
        bloc['actif'] = it.get('actif', True)
        bloc['elements'] = []
        for k, el in enumerate(it['elements']):
            ou = '%s.elements[%d]' % (oid, k)
            sources_valides(el['sources'], journal, sites, anomalies, ou, errs)
            e = {'nature': el['nature'], 'contenu': el['contenu'],
                 'sources': {c: el['sources'].get(c) for c in ('decisions', 'sites', 'anomalies', 'origine')
                             if el['sources'].get(c)}}
            if el.get('notation'):
                n = el['notation']
                connues = [x['forme'] for x in o.get('notations', [])] + [
                    f for it2 in (o.get('consolidation_G05') or {}).get('elements', [])
                    if it2['categorie'] == 'notation_cible' for f in it2['contenu']]
                if n.get('historique') is not None and n['historique'] not in connues:
                    errs.append('%s : notation historique inconnue de l\'objet %s' % (ou, n['historique']))
                if not n.get('finale'):
                    errs.append('%s : notation finale vide' % ou)
                elif el.get('ancre') and normal(n['finale'].split('=')[0]) not in normal(
                        open(el['ancre']['fichier'], encoding='utf-8').read(), developper=True):
                    errs.append('%s : notation finale absente du manuscrit (%s)' % (ou, n['finale']))
                e['notation'] = {'historique': n.get('historique'), 'finale': n['finale']}
            if el.get('ancre'):
                f, t = el['ancre']['fichier'], el['ancre']['texte']
                hits = lignes_ancre(f, t)
                if not hits:
                    errs.append('%s : ancre absente du manuscrit final (%s)' % (ou, f))
                e['site_final'] = {'fichier': f, 'lignes': hits}
            elif cat != 'qualification':
                errs.append('%s : ancre manquante' % ou)
            bloc['elements'].append(e)
        o[BLOC] = bloc
    # créations
    designations = {o.get('designation') for o in reg['objets']}
    for c in spec['creations']:
        oid = c['id']
        if oid in par_id or oid in vus:
            errs.append('%s : identifiant déjà présent' % oid)
        if c['designation'] in designations:
            errs.append('%s : désignation déjà employée' % oid)
        if c.get('phase') != 'G0.9':
            errs.append('%s : phase attendue G0.9' % oid)
        sources_valides(c['sources'], journal, sites, anomalies, oid, errs)
        d = dict(c['definition'])
        hits = lignes_ancre(d['fichier'], d.pop('ancre'))
        if len(hits) != 1:
            errs.append('%s : ancre de définition trouvée %d fois' % (oid, len(hits)))
            hits = hits or [0]
        o = {k: v for k, v in c.items() if k not in ('sources', 'bilan_crosswalk')}
        o['definition'] = {'fichier': d['fichier'], 'lignes': encadre(d['fichier'], hits[0]), 'label': d.get('label'),
                           'environnement': d.get('environnement')}
        o[BLOC] = {'phase': 'G0.9-b', 'categorie': 'creation', 'statut_definition_final': c['statut_definition'],
                   'actif': True,
                   'elements': [{'nature': 'creation', 'contenu': c['designation'],
                                 'sources': {k: v for k, v in c['sources'].items() if v},
                                 'site_final': {'fichier': d['fichier'], 'lignes': hits}}]}
        prefixe = oid.rsplit('.', 1)[0] + '.'
        pos = max((k for k, x in enumerate(reg['objets']) if x['id'].startswith(prefixe)), default=len(reg['objets']) - 1)
        reg['objets'].insert(pos + 1, o)
        par_id[oid] = o
    reg['_meta']['consolidation_G09'] = META
    # conservation
    refo = {o['id']: o for o in ref['objets']}
    finaux = [o['id'] for o in reg['objets']]
    if [i for i in finaux if i in refo] != [o['id'] for o in ref['objets']]:
        errs.append('identifiants ou ordre de reference_305 non conservés')
    if len(set(finaux)) != len(finaux):
        errs.append('identifiants dupliqués dans le registre final')
    for o in reg['objets']:
        b = next((x for x in base['objets'] if x['id'] == o['id']), None)
        if b is None:
            continue
        for k in b:
            if o.get(k) != b[k]:
                errs.append('%s : champ préexistant modifié %s' % (o['id'], k))
        r = refo.get(o['id'])
        if r is not None:
            for f in HIST:
                if o.get(f) != r.get(f):
                    errs.append('%s : champ historique différent de reference_305 : %s' % (o['id'], f))
    # catalogue
    cat_base = catalogue_non_consolide(cat_texte)
    hist = yaml.safe_load(cat_base)
    ids_cat = {c['id'] for c in hist['collisions']} | {d['id'] for d in hist.get('decouvertes_post_G04') or []}
    nouv = spec.get(SECTION) or []
    for c in nouv:
        for cle in ('symboles', 'objets', 'nature'):
            if not all(isinstance(x, str) for x in c.get(cle, [])):
                errs.append('%s : %s doit être une liste de chaînes' % (c['id'], cle))
        if c['id'] in ids_cat:
            errs.append('%s : identifiant déjà employé au catalogue' % c['id'])
        for oid in c['objets']:
            if oid not in par_id:
                errs.append('%s : objet absent du registre final %s' % (c['id'], oid))
    if len({c['id'] for c in nouv}) != len(nouv):
        errs.append('collisions nouvelles dupliquées')
    bloc_cat = (MARQUE + ' (distinctes des 65 collisions historiques ci-dessus ;\n'
                '# non comptées par build_collisions.py ni par etat_G07.py ; reference_F inchangée). Source : %s.\n' % SPEC)
    bloc_cat += yaml.safe_dump({SECTION: nouv}, allow_unicode=True, sort_keys=False, width=110)
    cat_final = cat_base + bloc_cat
    fin = yaml.safe_load(cat_final)
    for k in hist:
        if fin.get(k) != hist[k]:
            errs.append('catalogue : section historique modifiée %s' % k)
    xw_final = xw_construire(xw_non_consolide(xw_texte, spec), spec, errs)
    return reg, cat_final, xw_final, errs


def rendre(reg):
    txt = yaml.safe_dump(reg, allow_unicode=True, sort_keys=False, width=110, default_flow_style=False)
    return '# Registre sémantique candidat — voir _meta. YAML 1.2 style bloc, généré par registry_io.py.\n' + txt


def resume(base, reg, spec):
    cats = {}
    for o in reg['objets']:
        b = o.get(BLOC)
        if b:
            cats[b['categorie']] = cats.get(b['categorie'], 0) + 1
    req = sorted(o['id'] for o in reg['objets'] if (o.get(BLOC) or {}).get('requalification'))
    inactifs = sorted(o['id'] for o in reg['objets'] if o.get(BLOC) and not o[BLOC]['actif'])
    return {'objets_avant': len(base['objets']), 'objets_apres': len(reg['objets']),
            'objets_avec_bloc': sum(1 for o in reg['objets'] if o.get(BLOC)), 'par_categorie': dict(sorted(cats.items())),
            'requalifications': req, 'inactifs': inactifs,
            'elements': sum(len(o[BLOC]['elements']) for o in reg['objets'] if o.get(BLOC)),
            'creations': [c['id'] for c in spec['creations']],
            'collisions_post_G07': [c['id'] for c in spec.get(SECTION) or []]}


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--calculer', metavar='DIR')
    g.add_argument('--apply', action='store_true')
    g.add_argument('--check', action='store_true')
    a = ap.parse_args()
    spec = load(SPEC)
    courant = registry_io.load(REG)
    cat_texte = open(CAT, encoding='utf-8').read()
    xw_texte = open(XW, encoding='utf-8').read()
    base = non_consolide(courant)
    ref = registry_io.load(REG_REF)
    reg, cat_final, xw_final, errs = construire(spec, base, ref, cat_texte, xw_texte)
    reg2, cat2, xw2, _ = construire(spec, non_consolide(reg), ref, cat_final, xw_final)
    if rendre(reg2) != rendre(reg) or cat2 != cat_final or xw2 != xw_final:
        errs.append('construction non reproductible')
    res = resume(base, reg, spec)
    for e in errs:
        print('ERREUR :', e)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    if errs:
        print('contrôles : %d erreur(s)' % len(errs))
        return 1
    print('contrôles : OK (traçabilité, conservation, doublons, cohérence, reproductibilité)')
    reg_txt = rendre(reg)
    if a.calculer:
        os.makedirs(a.calculer, exist_ok=True)
        open(os.path.join(a.calculer, 'registry.yaml'), 'w', encoding='utf-8').write(reg_txt)
        open(os.path.join(a.calculer, 'collisions.yaml'), 'w', encoding='utf-8').write(cat_final)
        open(os.path.join(a.calculer, 'crosswalk_relations.yaml'), 'w', encoding='utf-8').write(xw_final)
        open(os.path.join(a.calculer, 'resume.json'), 'w', encoding='utf-8').write(json.dumps(res, ensure_ascii=False, indent=1) + '\n')
        diff = list(difflib.unified_diff(open(REG, encoding='utf-8').read().split('\n'), reg_txt.split('\n'),
                                         'a/' + REG, 'b/' + REG, lineterm='', n=1))
        diff += list(difflib.unified_diff(cat_texte.split('\n'), cat_final.split('\n'), 'a/' + CAT, 'b/' + CAT,
                                          lineterm='', n=1))
        diff += list(difflib.unified_diff(xw_texte.split('\n'), xw_final.split('\n'), 'a/' + XW, 'b/' + XW,
                                          lineterm='', n=1))
        open(os.path.join(a.calculer, 'differences.txt'), 'w', encoding='utf-8').write('\n'.join(diff) + '\n')
        print('écrit dans %s (dépôt inchangé)' % a.calculer)
        return 0
    deja = any(o.get(BLOC) for o in courant['objets']) or ('\n%s:' % SECTION) in cat_texte or xw_texte != xw_non_consolide(xw_texte, spec)
    if a.apply:
        if deja:
            print('registre ou catalogue déjà consolidé (G0.9-b) ; rien n\'est écrit')
            return 1
        open(REG, 'w', encoding='utf-8').write(reg_txt)
        open(CAT, 'w', encoding='utf-8').write(cat_final)
        open(XW, 'w', encoding='utf-8').write(xw_final)
        print('consolidation G0.9-b appliquée : %s, %s, %s ; régénérer ensuite build_crosswalk.py' % (REG, CAT, XW))
        return 0
    if not deja:
        print('registre non consolidé (G0.9-b non appliquée) ; source et contrôles conformes')
        return 0
    ok = open(REG, encoding='utf-8').read() == reg_txt and cat_texte == cat_final and xw_texte == xw_final
    print('état consolidé : %s' % ('conforme' if ok else 'ÉCART'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
