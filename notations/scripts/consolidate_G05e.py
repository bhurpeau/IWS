#!/usr/bin/env python3
"""G0.5e — consolidation des décisions G0.5 dans le registre, la table et le catalogue.

Entrées : notations/consolidation_G05e.yaml (source de la consolidation, chaque élément citant une décision) ;
          notations/decisions_G05.yaml (journal) ; notations/registry.yaml ; notations/crosswalk_relations.yaml ;
          notations/collisions.yaml.
Effets (mode --apply) :
  - registre : bloc « consolidation_G05 » ajouté aux objets concernés (décisions, collisions, éléments typés) ;
    relations_intra requalifiées par S2 (avec révision G0.5e) ; _meta complété. Les champs historiques
    (designation, notations, statut_definition, notation_canonique) ne sont pas modifiés.
  - table : seule la relation X037 est requalifiée (UNK → DIST, décision S6) dans crosswalk_relations.yaml ;
    crosswalk.csv est ensuite régénéré par build_crosswalk.py.
  - catalogue : corrections documentaires validées, appliquées en place et tracées dans « corrections_G05e ».
Contrôles (mode --check, et après --apply) : traçabilité de chaque élément vers une décision existante ;
couverture des entrées du journal et des 65 collisions ; champs historiques inchangés par rapport à reference_305 ;
tous les objets de reference_305 présents dans leur ordre ; seules les créations prévues par notations/consolidation_G09.yaml
(phase G0.9, bloc etat_final_G09 de catégorie « creation ») sont admises en plus.
Usage : .venv-g0/bin/python -I notations/scripts/consolidate_G05e.py --apply | --check
Code de sortie : 0 si les contrôles passent, 1 sinon.
"""
import argparse
import copy
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import registry_io  # noqa: E402
import yaml  # noqa: E402

SPEC = 'notations/consolidation_G05e.yaml'
JOURNAL = 'notations/decisions_G05.yaml'
REG = 'notations/registry.yaml'
REG_REF = 'audits/G0/G0_02_semantic/reference_305/registry_G0_03_iter3.yaml'
XW = 'notations/crosswalk_relations.yaml'
CAT = 'notations/collisions.yaml'
HIST = ['designation', 'notations', 'statut_definition', 'motif_statut', 'notation_canonique', 'definition',
        'type', 'domaine', 'codomaine', 'portee', 'dependances', 'selecteurs']
ORDRE = ['designation_reference', 'notation_historique', 'notation_cible', 'statut_definition', 'type_portee',
         'distinction', 'correspondance_etablie', 'correspondance_candidate', 'correspondance_indeterminee',
         'rapprochement_non_instruit', 'derogation', 'lean', 'reserve', 'difficulte_documentee']
NON_SCIENTIFIQUES = {'R-G0-04', 'R-G0-21'}  # réserves typographique (figures) et documentaire
ACCENTS = r'\\(widehat|hat|widetilde|tilde|dot|ddot|bar|overline|vec|boldsymbol|mathbf)$'
STAT2CAT = {'etablie': 'correspondance_etablie', 'candidate': 'correspondance_candidate',
            'indeterminee': 'correspondance_indeterminee'}


def load(path):
    return yaml.safe_load(open(path, encoding='utf-8'))


SPEC_G09 = 'notations/consolidation_G09.yaml'


def creations_G09():
    """Identifiants des créations prévues par la source de consolidation G0.9 (vide si la source est absente)."""
    if not os.path.exists(SPEC_G09):
        return set()
    return {c['id'] for c in (load(SPEC_G09).get('creations') or [])}


def substitute(form, motif, repl):
    """Remplacement LaTeX : accolades ajoutées si le motif suit _, ^ ou une commande (\\widehat, \\dot…)."""
    out, pos = [], 0
    for m in re.finditer(motif, form):
        pre = form[:m.start()]
        r = m.expand(repl)
        if r and (pre.endswith(('_', '^')) or re.search(ACCENTS, pre)):
            r = '{' + r + '}'
        out.append(form[pos:m.start()] + r)
        pos = m.end()
    out.append(form[pos:])
    return ''.join(out)


def latex_defauts(f):
    """Défauts syntaxiques simples d'une notation cible : accolades déséquilibrées ; macro à plusieurs lettres
    placée sans accolades après _, ^ ou un accent ; double indice sans accolades."""
    out = []
    depth = 0
    for ch in f.replace('\\{', '').replace('\\}', ''):
        depth += (ch == '{') - (ch == '}')
        if depth < 0:
            break
    if depth != 0:
        out.append('accolades déséquilibrées : %s' % f)
    if re.search(r'[_^]\\(mathfrak|mathcal|mathbf|widehat|mathrm|boldsymbol)\b', f):
        out.append('macro sans accolades en indice ou exposant : %s' % f)
    if re.search(ACCENTS[:-1] + r'\\(mathcal|mathfrak|mathbf)', f):
        out.append('accent sur une macro sans accolades : %s' % f)
    if re.search(r'_[a-zA-Z]_', f):
        out.append('double indice : %s' % f)
    return out


def build_blocks(spec, journal, reg, xw, cat):
    by = {o['id']: o for o in reg['objets']}
    jid = {e['id'] for e in journal}
    cited = {}
    for e in journal:
        for o in e.get('objets') or []:
            cited.setdefault(o, set()).add(e['id'])
    col_of = {}
    for c in cat['collisions']:
        for o in c['objets']:
            col_of.setdefault(o, set()).add(c['id'])
    el = {}

    def add(o, item):
        el.setdefault(o, []).append(copy.deepcopy(item))

    for d in spec['designations']:
        add(d['objet'], dict(categorie='designation_reference', contenu=d['valeur'], decisions=d['decisions']))
    # notations cibles par substitution (composition dans l'ordre de la source)
    tgt = {}
    for s in spec['substitutions']:
        targets = {o: None for o in s.get('objets', [])}
        targets.update(s.get('formes') or {})
        for o, idx in targets.items():
            forms = tgt.setdefault(o, dict(formes=[n['forme'] for n in by[o]['notations']], decisions=[], regles=[]))
            for i, f in enumerate(forms['formes']):
                if idx is not None and i not in idx:
                    continue
                g = substitute(f, s['motif'], s['remplacement'])
                if g != f:
                    forms['formes'][i] = g
                    if s['regle'] not in forms['regles']:
                        forms['regles'].append(s['regle'])
                    forms['decisions'] += [x for x in s['decisions'] if x not in forms['decisions']]
    for o, t in tgt.items():
        hist = [n['forme'] for n in by[o]['notations']]
        if not t['regles']:
            continue
        add(o, dict(categorie='notation_historique', contenu=[h for h, c in zip(hist, t['formes']) if h != c],
                    decisions=t['decisions']))
        add(o, dict(categorie='notation_cible', contenu=[c for h, c in zip(hist, t['formes']) if h != c],
                    regles=t['regles'], decisions=t['decisions'], application='G0.7'))
    for c in spec['cibles']:
        add(c['objet'], dict(categorie='notation_historique',
                             contenu=[c['historique']] if c.get('historique') else [n['forme'] for n in by[c['objet']]['notations']],
                             decisions=c['decisions']))
        add(c['objet'], dict(categorie='notation_cible', contenu=[c['forme']], remarque=c['note'],
                             decisions=c['decisions'], application='G0.7'))
    for e in spec['elements']:
        add(e['objet'], dict(categorie=e['categorie'], contenu=e['contenu'], decisions=e['decisions']))
    objs = set(el) | {o for o in cited if o in by} | {o for o in col_of if o in by}
    # correspondances de la table (états existants, X037 requalifiée par S6)
    rel_dec = {}
    for e in journal:
        txt = yaml.safe_dump(e, allow_unicode=True)
        for x in set(re.findall(r'\b[XR]\d{3}\b', txt)):
            rel_dec.setdefault(x, set()).add(e['id'])
    for r in xw['relations']:
        for side, other in (('I', 'II'), ('II', 'I')):
            o = r.get(side)
            if o in objs:
                add(o, dict(categorie=STAT2CAT[r['statut']],
                            contenu='%s %s (%s) avec %s' % (r['id'], r['relation'], r['statut'], r.get(other)),
                            source='table (crosswalk_relations.yaml)',
                            decisions=sorted(rel_dec.get(r['id'], []))))
    blocks = {}
    for o in sorted(objs):
        items = sorted(el.get(o, []), key=lambda i: ORDRE.index(i['categorie']))
        decs = set(cited.get(o, set()))
        for i in items:
            decs |= set(i.get('decisions', []))
        blocks[o] = dict(phase='G0.5e', decisions=sorted(d for d in decs if d in jid),
                         collisions=sorted(col_of.get(o, [])), elements=items)
    return blocks


def check(spec, journal, reg, cat, blocks=None):
    errs = []
    jid = {e['id'] for e in journal}
    by = {o['id']: o for o in reg['objets']}
    groups = ['designations', 'cibles', 'elements', 'reports', 'relations_intra', 'conjoints', 'table', 'catalogue',
              'incoherences', 'substitutions', 'sans_objet']
    for g in ('g07', 'difficultes'):
        for i, it in enumerate(spec['etats_catalogue'][g]):
            for d in it.get('decisions') or ['(aucune)']:
                if d not in jid:
                    errs.append('etats_catalogue.%s[%d] : décision inconnue %s' % (g, i, d))
    for g in groups:
        for i, it in enumerate(spec.get(g, [])):
            ds = it.get('decisions') or []
            if not ds:
                errs.append('%s[%d] : aucune décision citée' % (g, i))
            for d in ds:
                if d not in jid:
                    errs.append('%s[%d] : décision inconnue %s' % (g, i, d))
            for k in ('objet',):
                if k in it and it[k] not in by:
                    errs.append('%s[%d] : objet inconnu %s' % (g, i, it[k]))
            for o in it.get('objets', []) or []:
                if o not in by:
                    errs.append('%s[%d] : objet inconnu %s' % (g, i, o))
            if g == 'elements' and it['categorie'] not in ORDRE:
                errs.append('elements[%d] : catégorie invalide %s' % (i, it['categorie']))
    cols = {c['id'] for c in cat['collisions']}
    nodec = sorted(c['id'] for c in cat['collisions'] if not c.get('decision_G05'))
    if nodec:
        errs.append('collisions sans décision : %s' % nodec)
    jcols = {c for e in journal for c in (e.get('collisions') or [])}
    if cols - jcols:
        errs.append('collisions non citées par le journal : %s' % sorted(cols - jcols))
    ref = {o['id']: o for o in registry_io.load(REG_REF)['objets']}
    for o in reg['objets']:
        r = ref.get(o['id'])
        if r is None:
            # G0.9-b : seules les créations explicitement prévues par la source de consolidation G0.9
            # (notations/consolidation_G09.yaml, section « creations ») sont admises hors de reference_305 ; la seule
            # présence d'un bloc etat_final_G09 ne suffit pas. Elles portent la phase G0.9, un bloc de catégorie
            # « creation » et aucun bloc consolidation_G05.
            b9 = o.get('etat_final_G09') or {}
            if (o['id'] not in creations_G09() or o.get('phase') != 'G0.9' or b9.get('categorie') != 'creation'
                    or o.get('consolidation_G05')):
                errs.append('objet absent de reference_305 : %s' % o['id'])
            continue
        for f in HIST:
            if o.get(f) != r.get(f):
                errs.append('%s : champ historique modifié %s' % (o['id'], f))
        b = o.get('consolidation_G05')
        if b:
            for it in b['elements']:
                if not it.get('decisions') and not it.get('source'):
                    errs.append('%s : élément sans décision ni source' % o['id'])
                if it['categorie'] == 'notation_cible':
                    for f in it['contenu']:
                        errs += ['%s : notation cible %s' % (o['id'], e) for e in latex_defauts(f)]
    if [o['id'] for o in reg['objets'] if o['id'] in ref] != list(ref):
        errs.append('objets de reference_305 absents ou réordonnés')
    return errs


def apply(spec, journal, reg, xw_text, cat_text):
    xw = yaml.safe_load(xw_text)
    cat = yaml.safe_load(cat_text)
    blocks = build_blocks(spec, journal, reg, xw, cat)
    by = {o['id']: o for o in reg['objets']}
    for o, b in blocks.items():
        by[o]['consolidation_G05'] = b
    for r in spec['relations_intra']:
        o = by[r['objet']]
        rels = o.setdefault('relations_intra', [])
        if r['ajout']:
            rels.append(dict(type=r['apres'], cible=r['cible'], source='G0.5e : décision %s' % ', '.join(r['decisions'])))
        else:
            ancien = None
            for x in rels:
                if x['cible'] == r['cible'] and x['type'] == r['avant']:
                    ancien = '%s — %s' % (x['type'], x['source'])
                    x['type'] = r['apres']
                    if r.get('nouvelle_source'):
                        x['source'] = 'G0.5e (%s) : %s' % (', '.join(r['decisions']), r['nouvelle_source'])
                    else:
                        x['source'] = x['source'] + ' ; G0.5e : requalifiée (%s), identité non établie' % ', '.join(r['decisions'])
            if ancien is None:
                raise SystemExit('relation intra absente : %s → %s' % (r['objet'], r['cible']))
        rev = dict(phase='G0.5e', nature='requalification',
                   motif='relation vers %s : %s (%s)' % (r['cible'], r['apres'], ', '.join(r['decisions'])))
        if not r['ajout']:
            rev['formulation_anterieure'] = ancien
        o.setdefault('revisions', []).append(rev)
    reg['_meta']['consolidation_G05e'] = (
        'G0.5e (30/11/2026) : bloc consolidation_G05 sur %d objets, tiré de notations/consolidation_G05e.yaml ; '
        'champs historiques inchangés ; notation_canonique vide jusqu\'à G0.6 ; relations_intra requalifiées par S2'
        % len(blocks))
    # table : X037
    t = spec['table'][0]
    m = re.search(r'(- id: X037\n(?:  .*\n)+?)(?=- id: )', xw_text)
    blk = m.group(1)
    new = blk.replace('  relation: UNK\n', '  relation: DIST\n').replace('  statut: indeterminee\n', '  statut: etablie\n') \
             .replace('  confiance: faible\n', '  confiance: haute\n')
    new = re.sub(r'(  justification: ")(.*)("\n)', lambda g: g.group(1) + g.group(2) +
                 ' ; G0.5e : UNK → DIST, décision %s (objets distincts)' % ', '.join(t['decisions']) + g.group(3), new)
    xw_text = xw_text.replace(blk, new)
    # catalogue : corrections en place, tracées
    lines = cat_text.split('\n')
    corr = {c['collision']: c for c in spec['catalogue']}
    cur, i = None, 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('- id: '):
            cur = ln[6:].strip()
        c = corr.get(cur)
        if c and ln.startswith('  %s: ' % c['champ']):
            old = ln[len('  %s: ' % c['champ']):]
            if c['champ'] == 'symboles':
                newv = old.replace('l. 154, 168', 'l. 165, 168').replace('l. 761', 'l. 764')
            elif c.get('remplace'):
                frag_old, frag_new = (x.replace('\\', '\\\\') for x in c['remplace'])
                if frag_old not in old:
                    raise SystemExit('fragment absent : %s' % cur)
                newv = old.replace(frag_old, frag_new)
            elif c['champ'] == 'impact_lean':
                newv = '"' + c['contenu'] + '"'
            else:
                newv = old[:-1] + ' ; correction G0.5e : ' + c['contenu'].replace('\\', '\\\\') + '"'
            lines[i] = '  %s: %s' % (c['champ'], newv)
            esc = lambda s: s.replace('\\', '\\\\').replace('"', '\\"')  # noqa: E731
            av = yaml.safe_load('v: ' + old)['v']
            av = av if isinstance(av, str) else str(av)
            lines.insert(i + 1, '  corrections_G05e: [{champ: %s, decisions: [%s], avant: "%s"}]'
                         % (c['champ'], ', '.join(c['decisions']), esc(av)))
            del corr[cur]
            i += 1
        i += 1
    if corr:
        raise SystemExit('corrections non appliquées : %s' % list(corr))
    # catalogue : état de chaque collision (arbitrage rendu ; difficulté documentée ; intervention restante)
    etats = catalogue_states(spec, cat)
    out, cur = [], None
    for ln in lines:
        if ln.startswith('- id: '):
            cur = ln[6:].strip()
        out.append(ln)
        if cur in etats and ln.startswith('  decision_G05: '):
            out.append('  etat_G05e: ' + etats.pop(cur))
    if etats:
        raise SystemExit('état non inséré : %s' % list(etats))
    return reg, xw_text, '\n'.join(out)


def catalogue_states(spec, cat):
    """État de chaque collision : arbitrage rendu ; intervention G0.7 selon la liste explicite de la source
    (chaque entrée cite ses décisions) ; difficulté documentée si la décision renvoie à une réserve R-G0-xx
    ou si la source en signale une."""
    g07 = {e['collision']: e for e in spec['etats_catalogue']['g07']}
    dif = {e['collision']: e for e in spec['etats_catalogue']['difficultes']}
    out = {}
    for c in cat['collisions']:
        res = sorted(set(re.findall(r'R-G0-\d+', c.get('decision_G05', ''))) - NON_SCIENTIFIQUES)
        if c['id'] in dif:
            res.append(dif[c['id']]['contenu'] + ' (' + ', '.join(dif[c['id']]['decisions']) + ')')
        inter = ('à appliquer en G0.7 (%s)' % ', '.join(g07[c['id']]['decisions'])) if c['id'] in g07 else \
            'documentaire (G0.5e, G0.6) ; aucune édition des manuscrits'
        diff = ('documentée, non résolue : %s' % ' ; '.join(res)) if res else 'aucune'
        out[c['id']] = '{arbitrage: rendu, intervention: "%s", difficulte_scientifique: "%s"}' % (
            inter, diff.replace('\\', '\\\\').replace('"', '\\"'))
    return out


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--apply', action='store_true')
    g.add_argument('--check', action='store_true')
    a = ap.parse_args()
    spec, journal = load(SPEC), load(JOURNAL)['decisions']
    reg = registry_io.load(REG)
    if a.apply:
        if any('consolidation_G05' in o for o in reg['objets']):
            raise SystemExit('registre déjà consolidé ; repartir de reference_305')
        reg, xw_text, cat_text = apply(spec, journal, reg, open(XW, encoding='utf-8').read(),
                                       open(CAT, encoding='utf-8').read())
        registry_io.dump(reg, REG)
        open(XW, 'w', encoding='utf-8').write(xw_text)
        open(CAT, 'w', encoding='utf-8').write(cat_text)
        reg = registry_io.load(REG)
    errs = check(spec, journal, reg, load(CAT))
    n = sum(1 for o in reg['objets'] if 'consolidation_G05' in o)
    ne = sum(len(o['consolidation_G05']['elements']) for o in reg['objets'] if 'consolidation_G05' in o)
    print('objets consolidés : %d ; éléments : %d ; entrées du journal : %d' % (n, ne, len(journal)))
    for e in errs:
        print('  ERREUR', e)
    print('contrôles : %s' % ('OK' if not errs else '%d erreur(s)' % len(errs)))
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
