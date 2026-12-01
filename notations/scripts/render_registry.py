#!/usr/bin/env python3
"""G0.6 — génération du référentiel canonique et des macros sémantiques.

Entrées (sources) : notations/registry.yaml (registre consolidé G0.5e) ; notations/policy_G06.yaml (politique :
macros, conventions, contrôles) ; notations/crosswalk_relations.yaml ; notations/collisions.yaml ;
notations/decisions_G05.yaml.
Sorties (générées, jamais éditées à la main) :
  notations/canonical.yaml            référentiel canonique, un enregistrement par objet du registre ;
  notations/conventions.yaml          conventions et réservations ;
  notations/forbidden_patterns.yaml   motifs de contrôle des notations remplacées ;
  notations/latex/iws-notations.sty   macros sémantiques ;
  notations/latex/test_iws_notations.tex  document de test isolé (rendu, indices, exposants, accents) ;
  notations/NOTATIONS.md              documentation lisible.
Usage : .venv-g0/bin/python -I notations/scripts/render_registry.py [--check]
  --check : régénère en mémoire et compare aux fichiers présents (reproductibilité) ; valide la politique.
Code de sortie : 0 si tout est conforme ; 1 sinon.
"""
import argparse
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import registry_io  # noqa: E402
import yaml  # noqa: E402

REG = 'notations/registry.yaml'
POL = 'notations/policy_G06.yaml'
XW = 'notations/crosswalk_relations.yaml'
CAT = 'notations/collisions.yaml'
JOURNAL = 'notations/decisions_G05.yaml'
OUT = {
    'canonical': 'notations/canonical.yaml',
    'conventions': 'notations/conventions.yaml',
    'patterns': 'notations/forbidden_patterns.yaml',
    'sty': 'notations/latex/iws-notations.sty',
    # copie contrôlée pour la compilation autonome du volume I (G0.7, L0) : identique à 'sty', jamais éditée
    'sty_vol1': 'Volume_I/iws-notations.sty',
    'test': 'notations/latex/test_iws_notations.tex',
    'doc': 'notations/NOTATIONS.md',
}
EXISTANTES = {'IWS', 'Hyb', 'X', 'Sstruct', 'M', 'Madm', 'Supp', 'Reach', 'End', 'Word', 'Rep', 'Exec', 'Id',
              'vth', 'eps', 'D', 'R', 'Pt', 'norm', 'dl', 'zt', 'asinh'}
EN_TETE = '# GÉNÉRÉ par notations/scripts/render_registry.py — ne pas éditer ; modifier les sources.\n'


def load(p):
    return yaml.safe_load(open(p, encoding='utf-8'))


def dump(d):
    return EN_TETE + yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=110, default_flow_style=False)


def pairs(block):
    """Couples (notation historique, notation cible) du bloc de consolidation, dans l'ordre."""
    out, pend = [], None
    for it in block.get('elements', []):
        if it['categorie'] == 'notation_historique':
            pend = it
        elif it['categorie'] == 'notation_cible':
            hist = pend['contenu'] if pend else []
            for i, c in enumerate(it['contenu']):
                h = hist[i] if i < len(hist) else None
                out.append(dict(historique=h, cible=c, decisions=list(it['decisions']), remarque=it.get('remarque')))
            pend = None
    return out


def canonical(reg, pol):
    mac_by_obj = {}
    for m in pol['macros']:
        for o in m['objets']:
            mac_by_obj.setdefault(o, []).append(m)
    recs = []
    for o in reg['objets']:
        b = o.get('consolidation_G05')
        hist = [n['forme'] for n in o['notations']]
        forms = list(hist)
        alias = []
        if b:
            for p in pairs(b):
                if p['historique'] in forms:
                    forms[forms.index(p['historique'])] = p['cible']
                else:
                    forms.append(p['cible'])
                alias.append(dict(historique=p['historique'], cible=p['cible'], decisions=list(p['decisions']),
                                  application='G0.7'))
        els = b['elements'] if b else []
        txt = ' '.join(str(e['contenu']) for e in els if e['categorie'] == 'type_portee')
        if alias:
            statut = 'cible_arbitree'
        elif b:
            statut = 'conservee_arbitree'
        else:
            statut = 'conservee_sans_arbitrage'
        macs = mac_by_obj.get(o['id'], [])
        if macs:
            cat = sorted({m['categorie'] for m in macs})
        else:
            cat = ['notation_locale']
        rec = dict(id=o['id'], volume=o['id'].split('.')[0], designation=o['designation'])
        des = [e for e in els if e['categorie'] == 'designation_reference']
        if des:
            rec['designation_reference'] = dict(valeur=des[0]['contenu'], decisions=list(des[0]['decisions']))
        rec.update(notations_canoniques=forms, statut=statut, portee=o.get('portee'),
                   categorie=cat, macros=['\\' + m['nom'] for m in macs])
        if 'statut notationnel provisoire' in txt:
            rec['notation_provisoire'] = True
        if 'statut scientifique provisoire' in txt:
            rec['statut_scientifique_provisoire'] = True
        if alias:
            rec['alias_historiques'] = alias
        for cle, catg in (('derogations', 'derogation'), ('lean', 'lean')):
            v = [dict(contenu=e['contenu'], decisions=list(e['decisions'])) for e in els if e['categorie'] == catg]
            if v:
                rec[cle] = v
        rec['decisions'] = list(b['decisions']) if b else []
        b9 = o.get('etat_final_G09')
        if b9:
            # G0.9-c : état final effectivement appliqué, distinct des champs historiques et de l'arbitrage G0.5e.
            finales = list(forms)
            for e in b9['elements']:
                n = e.get('notation')
                if not n:
                    continue
                if n['historique'] is not None and n['historique'] in finales:
                    finales[finales.index(n['historique'])] = n['finale']
                elif n['finale'] not in finales:
                    finales.append(n['finale'])
            if finales != forms:
                rec['notations_finales'] = finales
            if b9['categorie'] == 'creation':
                rec['statut'] = 'creation_G09'
            if not b9['actif']:
                rec['actif'] = False
            ef = dict(phase=b9['phase'], categorie=b9['categorie'], statut_definition=b9['statut_definition_final'])
            if b9.get('requalification'):
                ef['requalification'] = dict(b9['requalification'])
            ef['elements'] = [dict(nature=e['nature'], contenu=e['contenu'], sources=dict(e['sources']),
                                   **({'site_final': dict(e['site_final'])} if e.get('site_final') else {}))
                              for e in b9['elements']]
            rec['etat_final'] = ef
        recs.append(rec)
    n = {s: sum(1 for r in recs if r['statut'] == s)
         for s in ('cible_arbitree', 'conservee_arbitree', 'conservee_sans_arbitrage', 'creation_G09')}
    fin = [r for r in recs if r.get('etat_final')]
    meta = dict(phase='G0.6 ; état final G0.9-c', sources=[REG, POL], objets=len(recs), statuts=n,
                etat_final_G09=dict(objets=len(fin), elements=sum(len(r['etat_final']['elements']) for r in fin),
                                    requalifications=sorted(r['id'] for r in fin if r['etat_final'].get('requalification')),
                                    inactifs=sorted(r['id'] for r in recs if r.get('actif') is False),
                                    notations_finales=sorted(r['id'] for r in recs if 'notations_finales' in r)),
                regle="statut (arbitrage notationnel G0.5e–G0.6) : cible_arbitree (notation remplacée par une décision, "
                      "appliquée en G0.7) ; conservee_arbitree (objet examiné, notation conservée) ; "
                      "conservee_sans_arbitrage (aucune décision ; notation historique, non présentée comme arbitrée) ; "
                      "creation_G09 (objet créé en G0.9-b à partir d'une décision appliquée). État final (G0.9) : bloc "
                      "etat_final (catégorie, statut définitionnel final, éléments, sources, site final), notations_finales "
                      "lorsque l'écriture appliquée diffère des notations canoniques, actif: false pour une entrée "
                      "historique sans contenu propre ; champs historiques du registre inchangés",
                notation_canonique_registre=pol['meta']['notation_canonique_registre'],
                validation=pol['meta']['validation'])
    return dict(meta=meta, objets=recs)


def conventions(pol, cat):
    return dict(meta=dict(phase='G0.6', source=POL), conventions=pol['conventions'],
                regles_macros=pol['meta']['regles'], reservations_V5_16=cat.get('reservations_V5_16', []),
                collisions_post_G07=cat.get('collisions_post_G07', []))


def patterns(pol):
    return dict(meta=dict(phase='G0.6', source=POL,
                          regle="motifs lexicaux de l'état historique ; un motif borne une portée, il ne prouve pas l'identité "
                                "de chaque occurrence ; « attendu » = inventaire avant G0.7, à ramener à 0"),
                motifs=pol['controles'], controles_manuels=pol['controles_manuels'])


ATOMES = ('\\mathrel{', '\\mathbin{', '\\mathop{')


def corps(m):
    """Corps de la macro : groupe supplémentaire (atome ordinaire) sauf pour un atome typé (relation…)."""
    d = m['definition']
    return d if d.startswith(ATOMES) else '{' + d + '}'


def sty(pol):
    lines = ['% GÉNÉRÉ par notations/scripts/render_registry.py — ne pas éditer ; modifier notations/policy_G06.yaml.',
             '\\NeedsTeXFormat{LaTeX2e}', '\\ProvidesPackage{iws-notations}[2026/11/30 G0.6 macros semantiques IWS]',
             '\\RequirePackage{amsmath}', '\\RequirePackage{amssymb}', '']
    for m in pol['macros']:
        lines.append('%% %s — %s (%s)' % (', '.join(m['objets']), m['categorie'], ', '.join(m['decisions'])))
        a = m.get('arguments', 0)
        if a:
            lines.append('\\newcommand{\\%s}[%d][%s]{%s}' % (m['nom'], a, m['defaut'], corps(m)))
        else:
            lines.append('\\newcommand{\\%s}{%s}' % (m['nom'], corps(m)))
    lines.append('\\endinput')
    return '\n'.join(lines) + '\n'


def example(m):
    if m.get('exemple'):
        return m['exemple']
    return '\\' + m['nom']


def test_tex(pol):
    L = ['% GÉNÉRÉ par notations/scripts/render_registry.py — document de test isolé (G0.6), aucun manuscrit.',
         '\\documentclass{article}', '\\usepackage{iws-notations}', '\\newcount\\iwsfail \\iwsfail=0',
         '% \\iwscheck{nom}{expression par macro}{expression cible} : compare largeur, hauteur et profondeur',
         '\\newcommand{\\iwscheck}[3]{\\setbox0\\hbox{$#2$}\\setbox2\\hbox{$#3$}%',
         '  \\ifdim\\wd0=\\wd2 \\ifdim\\ht0=\\ht2 \\ifdim\\dp0=\\dp2 \\typeout{IWSCHECK OK #1}%',
         '  \\else\\global\\advance\\iwsfail1 \\typeout{IWSCHECK FAIL #1 (profondeur)}\\fi',
         '  \\else\\global\\advance\\iwsfail1 \\typeout{IWSCHECK FAIL #1 (hauteur)}\\fi',
         '  \\else\\global\\advance\\iwsfail1 \\typeout{IWSCHECK FAIL #1 (largeur)}\\fi}',
         '% \\iwsdiff{nom}{a}{b} : témoin négatif, doit détecter une différence de rendu',
         '\\newcommand{\\iwsdiff}[3]{\\setbox0\\hbox{$#2$}\\setbox2\\hbox{$#3$}%',
         '  \\ifdim\\wd0=\\wd2 \\global\\advance\\iwsfail1 \\typeout{IWSCHECK FAIL temoin #1 non detecte}\\else\\typeout{IWSCHECK OK temoin #1}\\fi}',
         '\\begin{document}',
         '\\iwsdiff{relation-groupee}{X{\\sim_{\\mathfrak B,\\mathfrak r}}Y}{X\\sim_{\\mathfrak B,\\mathfrak r}Y}',
         '\\iwsdiff{glyphe-different}{\\mathfrak r}{\\rho}',
         '\\iwsdiff{indice-different}{\\mathcal Y_{\\mathfrak r}}{\\mathcal Y_{\\mathfrak r_1}}']
    for m in pol['macros']:
        e, c, n = example(m), m['cible'], m['nom']
        L.append('\\iwscheck{%s}{%s}{%s}' % (n, e, c))
        nu = not m.get('arguments') and not m.get('exemple')
        L.append('\\iwscheck{%s-indice}{x_%s}{x_{%s}}' % (n, e if nu else '{' + e + '}', c))
        if nu:
            L.append('\\iwscheck{%s-exposant-nu}{x^%s}{x^{%s}}' % (n, e, c))
        L.append('\\iwscheck{%s-exposant}{x^{%s}}{x^{%s}}' % (n, e, c))
        L.append('\\iwscheck{%s-accent}{\\widehat{%s}}{\\widehat{%s}}' % (n, e, c))
    # compositions et arguments optionnels
    L += ['\\iwscheck{IWSResp-option}{\\IWSResp[\\mathfrak r_1]{X}{\\mathcal H}}{\\mathcal R_X^{\\mathfrak r_1}(\\mathcal H)}',
          '\\iwscheck{IWSObs-option}{\\IWSObs[\\mathfrak r_2]}{\\mathcal Y_{\\mathfrak r_2}}',
          '\\iwscheck{IWSEquiv-option}{\\IWSEquiv[\\mathfrak M]}{\\sim_{\\mathfrak M,\\mathfrak r}}',
          '\\iwscheck{IWSRespMap-famille}{\\widehat\\IWSRespMap_{\\mathcal P,\\IWSRes}^{(5)}}{\\widehat{\\mathcal Q}_{\\mathcal P,\\mathfrak r}^{(5)}}',
          '\\iwscheck{IWSFront-famille}{\\IWSFront_{\\mathcal P,\\IWSRes}=\\partial_Z A_{\\mathcal P,\\IWSRes}}{\\mathcal F_{\\mathcal P,\\mathfrak r}=\\partial_Z A_{\\mathcal P,\\mathfrak r}}',
          '\\iwscheck{IWSDiag-composition}{\\theta=(\\IWSDiag,\\IWSDiag),\\ \\dot\\IWSDiag}{\\theta=(\\theta_D,\\theta_D),\\ \\dot{\\theta_D}}',
          '\\iwscheck{IWSGlobResp-image}{\\IWSGlobResp(X)=(\\IWSResp{X}{\\mathcal H})_{\\mathcal H\\in\\IWSClass}}{\\mathcal R^{\\mathfrak B,\\mathfrak r}(X)=(\\mathcal R_X^{\\mathfrak r}(\\mathcal H))_{\\mathcal H\\in\\mathfrak B}}',
          '\\iwscheck{IWSEquiv-relation}{X\\IWSEquiv Y}{X\\sim_{\\mathfrak B,\\mathfrak r}Y}',
          '\\iwscheck{IWSEquiv-quotient}{\\IWSReal/{\\IWSEquiv}}{\\mathfrak X/{\\sim_{\\mathfrak B,\\mathfrak r}}}',
          '\\iwscheck{IWSClass-contexte}{\\mathcal H\\in\\IWSClass\\subseteq\\mathfrak M}{\\mathcal H\\in\\mathfrak B\\subseteq\\mathfrak M}',
          '\\iwscheck{IWSObs-fleche}{\\tau_\\IWSRes\\colon\\IWSReal\\to\\IWSObs}{\\tau_{\\mathfrak r}\\colon\\mathfrak X\\to\\mathcal Y_{\\mathfrak r}}',
          '\\iwscheck{IWSProbe-contexte}{\\IWSProbe\\in\\IWSProbeDom\\subset\\mathbb R^m,\\ \\mathcal H_\\IWSProbe}{\\mathfrak u\\in\\mathfrak U\\subset\\mathbb R^m,\\ \\mathcal H_{\\mathfrak u}}',
          '\\iwscheck{IWSSepDist-contexte}{\\IWSSepDist(X,Y)=\\exp[-\\IWSSepDepth(X,Y)]}{d_{c,\\mathfrak B,\\mathfrak r}(X,Y)=\\exp[-\\ell_{c,\\mathfrak B,\\mathfrak r}(X,Y)]}',
          '\\iwscheck{IWSContents-contexte}{\\IWSRespMap_{\\mathcal P,\\IWSRes}\\colon\\IWSContents\\to\\IWSObs}{\\mathcal Q_{\\mathcal P,\\mathfrak r}\\colon\\mathcal C\\to\\mathcal Y_{\\mathfrak r}}',
          '\\iwscheck{IWSMem-indice-double}{\\IWSMem_{\\mathcal H}}{\\mathbf s_{\\mathcal H}}',
          '\\ifnum\\iwsfail=0 \\typeout{IWSCHECK RESULTAT 0 ECHEC}\\else\\typeout{IWSCHECK RESULTAT \\the\\iwsfail\\space ECHEC(S)}\\fi',
          'Test isolé des macros IWS (G0.6).', '\\end{document}']
    return '\n'.join(L) + '\n'


def md_esc(s):
    return str(s).replace('|', '\\|')


def doc(can, conv, pat, pol):
    O = can['objets']
    L = ['<!-- GÉNÉRÉ par notations/scripts/render_registry.py — ne pas éditer. -->', '# Référentiel des notations IWS (G0.6 ; état final G0.9)', '',
         "Référentiel canonique généré à partir du registre consolidé (G0.5e, état final G0.9) et de la politique "
         "`notations/policy_G06.yaml`. Les notations **cibles arbitrées** ont été appliquées aux manuscrits en G0.7 ; "
         "l'état final effectivement appliqué (G0.9) figure dans les tables d'objets et dans la section « État final appliqué ».", '',
         '**Champ `notation_canonique` du registre.** ' + can['meta']['notation_canonique_registre'], '',
         "**Statut `conservee_sans_arbitrage`.** Aucune décision n'a porté sur l'objet ; sa notation historique est conservée "
         "sans être présentée comme individuellement arbitrée. **Statut `creation_G09`.** Objet créé en G0.9-b à partir "
         "d'une décision appliquée.", '',
         '**Rôle des macros.** ' + pol['meta']['regles'][-1], '',
         '| Statut | Objets |', '|---|---|']
    L += ['| %s | %d |' % (k, v) for k, v in can['meta']['statuts'].items()]
    L += ['', '## Conventions', '']
    L += ['- **%s** (%s) : %s' % (c['id'], ', '.join(c['decisions']), c['regle']) for c in conv['conventions']]
    L += ['', '## Macros sémantiques (`notations/latex/iws-notations.sty`)', '', '| Macro | Rendu cible | Catégorie | Objets | Décisions | Usage |', '|---|---|---|---|---|---|']
    for m in pol['macros']:
        sig = '\\%s' % m['nom'] + ('[…]' + '{…}' * (m['arguments'] - 1) if m.get('arguments') else '')
        L.append('| `%s` | $%s$ | %s | %s | %s | %s |' % (sig, m['cible'], m['categorie'], ', '.join(m['objets']), ', '.join(m['decisions']), md_esc(m['usage'])))
    L += ['', 'Macros existantes conservées (volume II) : `\\IWS`, `\\Hyb`, `\\X`, `\\Sstruct`, `\\M`, `\\Madm`, `\\Supp`, `\\Reach`, `\\End`, `\\Word`, `\\Rep`, `\\Exec`, `\\Id`.', '']
    L += ['## Alias historiques (remplacés en G0.7)', '', '| Objet | Historique | Cible | Décisions |', '|---|---|---|---|']
    for r in O:
        for a in r.get('alias_historiques', []):
            L.append('| %s | $%s$ | $%s$ | %s |' % (r['id'], md_esc(a['historique']) if a['historique'] else '—', md_esc(a['cible']), ', '.join(a['decisions'])))
    L += ['', '## Dérogations motivées', '', '| Objet | Dérogation | Décisions |', '|---|---|---|']
    for r in O:
        for d in r.get('derogations', []):
            L.append('| %s | %s | %s |' % (r['id'], md_esc(d['contenu']), ', '.join(d['decisions'])))
    L += ['', '## Correspondances Lean (documentaires, G0.8)', '', '| Objet | Correspondance | Décisions |', '|---|---|---|']
    for r in O:
        for d in r.get('lean', []):
            L.append('| %s | %s | %s |' % (r['id'], md_esc(d['contenu']), ', '.join(d['decisions'])))
    fin = [r for r in O if r.get('etat_final')]
    L += ['', '## État final appliqué (G0.9)', '',
          "Bloc `etat_final_G09` du registre (source `notations/consolidation_G09.yaml`). Les champs historiques et "
          "l'arbitrage G0.5e ne sont pas modifiés ; une requalification porte sur le statut définitionnel, non sur la "
          "résolution des réserves scientifiques associées.", '',
          '| Objet | Catégorie | Statut définitionnel final | Éléments | Sources |', '|---|---|---|---|---|']
    for r in fin:
        e = r['etat_final']
        src = sorted({x for el in e['elements'] for k in ('decisions', 'sites', 'anomalies')
                      for x in el['sources'].get(k, [])})
        L.append('| %s | %s | %s%s | %s | %s |' % (
            r['id'], e['categorie'], e['statut_definition'],
            ' (requalifié depuis %s)' % e['requalification']['de'] if e.get('requalification') else '',
            md_esc(' ; '.join(el['nature'] for el in e['elements'])), md_esc(', '.join(src))))
    L += ['', 'Entrées historiques inactives (identifiant conservé, exclues des tables d\'objets actifs) : ' +
          (', '.join('%s (%s)' % (r['id'], md_esc(r['etat_final']['elements'][0]['contenu']))
                     for r in O if r.get('actif') is False) or 'aucune') + '.', '']
    L += ['## Collisions documentées après G0.7', '',
          "Distinctes des 65 collisions historiques du catalogue (section `collisions_post_G07` de "
          "`notations/collisions.yaml`) ; aucune notation nouvelle.", '',
          '| Collision | Symboles | Objets | Portées | Décision |', '|---|---|---|---|---|']
    for c in conv.get('collisions_post_G07', []):
        L.append('| %s | %s | %s | %s | %s |' % (c['id'], md_esc(' ; '.join(c['symboles'])), ', '.join(c['objets']),
                                                 md_esc(c['portees_respectives']), md_esc(c['decision'])))
    L += ['', '## Contrôles lexicaux (`notations/forbidden_patterns.yaml`)', '', '| Motif | Fichiers | Cible | Attendu avant G0.7 | Décisions |', '|---|---|---|---|---|']
    for c in pat['motifs']:
        L.append('| %s | %s | %s | %d | %s |' % (c['id'], md_esc(', '.join(c['fichiers'])), md_esc(c['cible']), c['attendu'], ', '.join(c['decisions'])))
    L += ['', 'Contrôles manuels : ' + ' ; '.join('%s (%s)' % (c['contenu'], ', '.join(c['decisions'])) for c in pat['controles_manuels']) + '.', '']
    for vol, titre in (('I', 'Volume I'), ('II', 'Volume II'), ('C', 'Preuves compagnons')):
        L += ['## Objets — %s' % titre, '', '| Identifiant | Désignation | Notations canoniques | Statut | Macros |', '|---|---|---|---|---|']
        for r in O:
            if r['volume'] != vol or r.get('actif') is False:
                continue
            des = r['designation_reference']['valeur'] if 'designation_reference' in r else r['designation']
            forms = ' ; '.join('$%s$' % md_esc(f) for f in r.get('notations_finales', r['notations_canoniques']))
            L.append('| %s | %s | %s | %s%s | %s |' % (r['id'], md_esc(des), forms, r['statut'],
                                                     ' (notation provisoire)' if r.get('notation_provisoire') else '',
                                                     ' '.join('`%s`' % x for x in r['macros'])))
        L.append('')
    return '\n'.join(L)


def validate(pol, reg, journal):
    errs = []
    jid = {e['id'] for e in journal}
    ids = {o['id'] for o in reg['objets']}
    noms = [m['nom'] for m in pol['macros']]
    for n in noms:
        if noms.count(n) > 1:
            errs.append('macro dupliquée : %s' % n)
        if n in EXISTANTES:
            errs.append('macro existante redéfinie : %s' % n)
        if not re.fullmatch(r'IWS[A-Z][A-Za-z]+', n):
            errs.append('nom de macro hors convention : %s' % n)
    for sec in ('macros', 'conventions', 'controles', 'controles_manuels'):
        for it in pol[sec]:
            if not it.get('decisions'):
                errs.append('%s : élément sans décision' % sec)
            for d in it.get('decisions', []):
                if d not in jid:
                    errs.append('%s : décision inconnue %s' % (sec, d))
            for o in it.get('objets', []):
                if o not in ids:
                    errs.append('%s : objet inconnu %s' % (sec, o))
    for m in pol['macros']:
        d = m['definition']
        if not (d.startswith('{') or d.startswith(ATOMES)) or not d.endswith('}'):
            errs.append('macro %s : définition ni groupée ni atome typé' % m['nom'])
    for c in pol['controles']:
        try:
            r = re.compile(c['motif'])
        except re.error as e:
            errs.append('%s : motif invalide (%s)' % (c['id'], e))
            continue
        for ex in c.get('exemples_interdits', []):
            if not r.search(ex):
                errs.append('%s : exemple interdit non détecté %r' % (c['id'], ex))
        for ex in c.get('exemples_autorises', []):
            if r.search(ex):
                errs.append('%s : exemple autorisé détecté %r' % (c['id'], ex))
        if not any(glob.glob(f) for f in c['fichiers']):
            errs.append('%s : aucun fichier' % c['id'])
    return errs


def render():
    reg, pol = registry_io.load(REG), load(POL)
    can = canonical(reg, pol)
    conv = conventions(pol, load(CAT))
    pat = patterns(pol)
    return {'canonical': dump(can), 'conventions': dump(conv), 'patterns': dump(pat), 'sty': sty(pol), 'sty_vol1': sty(pol),
            'test': test_tex(pol), 'doc': doc(can, conv, pat, pol) + '\n'}, pol, reg, can


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    files, pol, reg, can = render()
    errs = validate(pol, reg, load(JOURNAL)['decisions'])
    if a.check:
        for k, txt in files.items():
            p = OUT[k]
            if not os.path.exists(p) or open(p, encoding='utf-8').read() != txt:
                errs.append('fichier généré absent ou différent : %s' % p)
    else:
        os.makedirs('notations/latex', exist_ok=True)
        for k, txt in files.items():
            open(OUT[k], 'w', encoding='utf-8').write(txt)
    print('objets : %d ; statuts : %s ; macros : %d ; motifs : %d' % (
        len(can['objets']), can['meta']['statuts'], len(pol['macros']), len(pol['controles'])))
    for e in errs:
        print('  ERREUR', e)
    print('contrôles : %s' % ('OK' if not errs else '%d erreur(s)' % len(errs)))
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
