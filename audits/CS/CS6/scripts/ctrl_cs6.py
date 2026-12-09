#!/usr/bin/env python3
"""CS6 — contrôle de la consolidation éditoriale du volume I (français).

  C0  intégrité : seuls changent depuis BASE les fichiers FR du volume, la bibliographie, le style local
      iws-unsrt-doi.bst, le journal, requirements-cs.txt, audits/CS/CS6 et, dans notations/, le registre courant
      et ses deux fichiers générés (A-CS-39) ; _EN_, figures, copie de iws-notations.sty, autres fichiers de
      notations/, audits/G0, audits/CS/CS0 à CS5 inchangés ; dépôts externes à leurs commits (lakefile.toml).
  C1  différentiel : tout bloc BASE → CS6 est typographique, terminologique ou couvert par une clé déclarée
      (journal_cs6.analyser) ; journal CS6 à jour.
  C2  terminologie et typographie : aucune occurrence de « appendice » ; aucune espace sécable avant
      « : ; ! ? » en mode texte ; en-têtes courants des quatre chapitres non numérotés ; table des énoncés :
      seuls les sept renvois de A-CS-38 diffèrent de BASE.
  C3  labels et renvois : ensemble des labels identique à BASE ; renvois résolus.
  C4  valeurs numériques : multiset des nombres décimaux de chaque fichier identique à BASE.
  C5  formulations des chantiers antérieurs : chaque clé des journaux CS1 à CS5 et CS4 garde, après
      normalisation typographique et terminologique, le même nombre d'occurrences qu'en BASE.
  C6  notations : check_notations, render_registry --check, check_macros_latex ; différentiel sémantique du
      registre limité à I.R2.EVENT_THRESHOLD (forme, remarques, révision CS6) ; macros inchangées ; échecs de la
      suite G0 = échecs de BASE + deux tests G0.9 de conservation des champs historiques (écart attendu).
  C7  non-régression : ctrl_cs4.py (inchangé) ; ses écarts doivent être exactement ceux qu'induit CS6
      (fichiers modifiés hors périmètre CS4, clés et corrections décalées par une espace insécable, table et
      registre modifiés par A-CS-38 et A-CS-39).
  C8  (option --pdf CHEMIN) PDF compilé : 13 liens https://doi.org/ distincts, un par DOI de la bibliographie.
Usage (racine du dépôt IWS, outils séquentiellement, jamais en parallèle d'un autre contrôle CS) :
  python3 -I audits/CS/CS6/scripts/ctrl_cs6.py
Code de sortie : 0 si conforme, 1 sinon.
"""
import collections
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('CS1', 'CS2', 'CS3', 'CS4', 'CS5', 'CS6'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'scripts'))
import journal_cs6  # noqa: E402
from journal_cs6 import norm_terme, norm_typo  # noqa: E402
from journal_cs1 import git_show  # noqa: E402
from ctrl_cs5 import REPOS, nombres, run  # noqa: E402
from ctrl_cs1 import labels, refs  # noqa: E402

BASE = journal_cs6.BASE
PY = '.venv-g0/bin/python' if os.path.exists('.venv-g0/bin/python') else sys.executable
FR = sorted(glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex'))
TABLE = 'Volume_I/TABLE_ENONCES.tex'
BIB = 'Volume_I/IWS_TOME_I_II_REFERENCES.bib'
BST = 'Volume_I/iws-unsrt-doi.bst'
MODIFIABLES = set(FR) | {BIB, BST}
NOTATIONS_MODIF = {'notations/registry.yaml', 'notations/canonical.yaml', 'notations/NOTATIONS.md'}
HORS_VOLUME = {'audits/CS/JOURNAL_FR.csv', 'audits/CS/requirements-cs.txt'} | NOTATIONS_MODIF
TABLE_A_CS_38 = {
    'Ann. A.1--A.2': 'Prop.~\\ref{prop:A-existence-unicite-locale}--\\ref{prop:A-non-explosion-flot}',
    'Ann. B.1': 'Prop.~\\ref{prop:B-bornitude-conditionnelle}',
    'Ann. A.3--A.4': 'Prop.~\\ref{prop:A-absence-zenon}--\\ref{prop:A-execution-hybride-unique}',
    'Ann. D.1': 'Prop.~\\ref{prop:D-repos-invariant}', 'Ann. D.2': 'Prop.~\\ref{prop:D-bifurcation-transcritique}',
    'Ann. D.4': 'Déf.~\\ref{def:D-appropriation}', 'Ann. H.4': 'Cor.~\\ref{cor:H-compression-sous-critique}'}
# échecs de la suite G0 propres à CS6 (A-CS-39) : conservation des champs historiques contre reference_305
G0_CS6 = {'test_construction_conforme_et_decomptes', 'test_historique_conserve'}
OBJ_G = 'I.R2.EVENT_THRESHOLD'
TABLE_OK = [False]   # résultat de C2 pour la table, réutilisé en C7
# autres échecs de la suite G0 sur l'état CS6 hors registre (déjà présents avant A-CS-39 ; leur classement
# relève de la chaîne ctrl_cs4 → ctrl_cs5 → ctrl_cs3 → ctrl_cs2, vérifiée en C7)
G0_AUTRES = {'test_iws_lean_non_modifie', 'test_differentiel_documentaire_conforme', 'test_check_depot',
             'test_extension_limitee_aux_creations_prevues', 'test_persistance_reproductible',
             'test_differentiel_documentaire_G09e', 'test_sites_finaux_a_jour',
             'test_tracabilite_et_champs_historiques', 'test_build_sans_erreur', 'test_chaque_objet_a_un_bilan'}
PRE_CS = 'e6d9c77'
COMMITS_CS = {'CS1': '3580b46', 'CS2': 'c744e80', 'CS3': '6edb895', 'CS5': '9464bff', 'CS4': '90c20bf'}
PREFIXES_LIBRES = ('audits/CS/CS6/',)
INCHANGES = ['Volume_I/_EN_', 'Volume_I/fig', 'Volume_I/iws-notations.sty', 'notations/latex', 'audits/G0',
             'audits/CS/CS0', 'audits/CS/CS1', 'audits/CS/CS2', 'audits/CS/CS3', 'audits/CS/CS4',
             'audits/CS/CS5']
ENTETES = {'Volume_I/main.tex': ['Avant-propos', 'Positionnement bibliographique', 'Conclusion générale'],
           'Volume_I/IWS_PART_I.tex': ['Statut du document']}


def lire(f, rev=None):
    if rev:
        return '\n'.join(git_show(f, rev))
    return open(f, encoding='utf-8').read()


def c0():
    ok = True
    print('C0 intégrité')
    suivis = run(['git', 'diff', '--name-only', BASE]).stdout.split()
    nouveaux = run(['git', 'ls-files', '--others', '--exclude-standard']).stdout.split()
    for f in suivis + nouveaux:
        admis = f in MODIFIABLES or f in HORS_VOLUME or f.startswith(PREFIXES_LIBRES)
        if not admis:
            print('  %-50s MODIFIÉ HORS PÉRIMÈTRE' % f)
            ok = False
    for p in INCHANGES:
        r = run(['git', 'status', '--porcelain', '--', p]).stdout.strip()
        d = run(['git', 'diff', '--name-only', BASE, '--', p]).stdout.strip()
        if r or d:
            print('  %-50s MODIFIÉ' % p)
            ok = False
    print('  fichiers modifiés depuis %s : %d dans Volume_I, %d hors volume ; exclus inchangés : %s'
          % (BASE, sum(f.startswith('Volume_I/') for f in suivis), len(nouveaux) +
             sum(not f.startswith('Volume_I/') for f in suivis), 'OK' if ok else 'ÉCART'))
    for rep, (rev, attendu) in REPOS.items():
        head = run(['git', '-C', rep, 'rev-parse', '--short', 'HEAD']).stdout.strip()
        st = {l.strip() for l in run(['git', '-C', rep, 'status', '--short']).stdout.splitlines() if l.strip()}
        bon = head.startswith(rev) and st == attendu
        print('  %-55s %s %s %s' % (rep, head, sorted(st), 'OK' if bon else 'ÉCART'))
        ok &= bon
    branche = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).stdout.strip()
    print('  branche : %s %s' % (branche, 'OK' if branche == 'consolidation/cs' else 'ÉCART'))
    return ok and branche == 'consolidation/cs'


def c1():
    print('C1 différentiel classé')
    rows, err, agreg, files = journal_cs6.analyser()
    for e in err:
        print('  ' + e)
    n_typo = sum(len(v) for (f, k), v in agreg.items() if k == 'typo')
    n_term = sum(len(v) for (f, k), v in agreg.items() if k == 'terme')
    fond = [r['id_mod'] for r in rows if r['label'] != 'multiple']
    print('  blocs : %d typographiques, %d terminologiques, %d de fond %s' % (n_typo, n_term, len(fond), fond))
    jour = [l for l in open('audits/CS/JOURNAL_FR.csv', encoding='utf-8').read().splitlines()]
    ids_j = {re.match(r'"([^"]*)"', l).group(1) for l in jour[1:] if l.startswith('"CS6-')}
    ids_c = {r['id_mod'] for r in rows}
    print('  journal CS6 : %d lignes ; à jour : %s' % (len(ids_j), ids_j == ids_c))
    # traçabilité depuis CS1 : tout fichier FR modifié depuis l'état pré-CS a des lignes ; commits résolus
    import csv
    jl = list(csv.DictReader(open('audits/CS/JOURNAL_FR.csv', encoding='utf-8')))
    modif = {f for f in run(['git', 'diff', '--name-only', PRE_CS, '--', 'Volume_I']).stdout.split() if '/_EN_/' not in f}
    sans = sorted(modif - {r['fichier_FR'] for r in jl})
    par = collections.Counter(r['id_mod'].split('-')[0] for r in jl)
    mauvais = sorted({(r['id_mod'].split('-')[0], r['commit_FR']) for r in jl if r['id_mod'].split('-')[0] in COMMITS_CS
                      and not r['commit_FR'].startswith(COMMITS_CS[r['id_mod'].split('-')[0]])})
    cs6 = {r['commit_FR'] for r in jl if r['id_mod'].startswith('CS6-')}
    print('  traçabilité depuis %s : lignes par chantier %s ; fichiers modifiés sans ligne : %s ; commits incohérents : %s ;'
          ' commit CS6 : %s' % (PRE_CS, dict(par), sans or 'aucun', mauvais or 'aucun', sorted(cs6)))
    return not err and ids_j == ids_c and not sans and not mauvais


def c2():
    print('C2 terminologie et typographie')
    ok = True
    app = [(f, i) for f in FR for i, l in enumerate(open(f, encoding='utf-8'), 1)
           if re.search(r'appendice', l, re.I) and not l.lstrip().startswith('%')]
    print('  occurrences de « appendice » : %d %s' % (len(app), app[:5]))
    ok &= not app
    r = run([sys.executable, '-I', os.path.join(HERE, 'cs6_ponctuation.py')])
    n = re.search(r'posées : (\d+)', r.stdout)
    print('  espaces sécables avant « : ; ! ? » (mode texte) : %s' % (n.group(1) if n else '?'))
    ok &= bool(n) and n.group(1) == '0' and r.returncode == 0
    a, b = lire(TABLE, BASE).splitlines(), lire(TABLE).splitlines()
    vus = set()
    ok_t = len(a) == len(b)
    for x, y in zip(a, b):
        if x == y:
            continue
        cle = next((k for k in TABLE_A_CS_38 if '& %s \\\\' % k in x), None)
        ok_t &= cle is not None and y == x.replace('& %s \\\\' % cle, '& %s \\\\' % TABLE_A_CS_38[cle])
        vus.add(cle)
    ok_t &= vus == set(TABLE_A_CS_38)
    TABLE_OK[0] = ok_t
    print('  table des énoncés : seuls les 7 renvois A-CS-38 modifiés : %s' % ok_t)
    ok &= ok_t
    for f, titres in ENTETES.items():
        t = lire(f)
        for x in titres:
            pres = ('\\markboth{\\MakeUppercase{%s}}' % x) in t
            print('  en-tête « %s » : %s' % (x, 'OK' if pres else 'ABSENT'))
            ok &= pres
    return ok


def c3():
    print('C3 labels et renvois')
    import tempfile
    avant = set()
    with tempfile.TemporaryDirectory() as tmp:
        for f in FR:
            p = os.path.join(tmp, f.replace('/', '_'))
            try:
                open(p, 'w', encoding='utf-8').write(lire(f, BASE))
            except subprocess.CalledProcessError:
                continue
            avant |= labels([p])
    apres = labels(FR)
    nr = sorted(r for r in refs(FR) if r not in apres)
    print('  labels : %d ; nouveaux : %s ; disparus : %s ; renvois non résolus : %s'
          % (len(apres), sorted(apres - avant) or 'aucun', sorted(avant - apres) or 'aucun', nr or 'aucun'))
    return avant == apres and not nr


def c4():
    print('C4 valeurs numériques')
    ok = True
    for f in FR:
        a, b = nombres(lire(f, BASE)), nombres(lire(f))
        if a != b:
            print('  %-42s ajouts %s retraits %s ÉCART' % (f, dict(b - a), dict(a - b)))
            ok = False
    print('  multisets inchangés dans les %d fichiers : %s' % (len(FR), ok))
    return ok


# écarts de C5 induits par A-CS-38 (table des énoncés) : (module, clé) → (occurrences BASE, occurrences CS6)
C5_ATTENDUS = {('journal_cs3', 'CS3-T-E01'): (1, 0),    # « Ann. D.4 » remplacé par Déf.~\ref{def:D-appropriation}
               ('journal_cs1', 'CS1-L2-E11'): (1, 2)}   # \ref{prop:B-bornitude-conditionnelle} aussi en dépendance


def c5():
    print('C5 formulations des chantiers antérieurs')
    import importlib
    ok, n = True, 0
    base = {f: norm_terme(lire(f, BASE)) for f in FR}
    cour = {f: norm_terme(lire(f)) for f in FR}
    for mod in ('journal_cs1', 'journal_cs2', 'journal_cs3', 'journal_cs5', 'journal_cs4'):
        meta = importlib.import_module(mod).META
        for m in meta:
            f, cle = m[0], m[1]
            if f not in base:
                continue
            k = norm_terme(cle[0] if isinstance(cle, tuple) else cle)
            n += 1
            if base[f].count(k) != cour[f].count(k):
                att = C5_ATTENDUS.get((mod, m[2])) == (base[f].count(k), cour[f].count(k))
                print('  %s %s : %d → %d %s' % (mod, m[2], base[f].count(k), cour[f].count(k),
                                                'attendu (A-CS-38)' if att else 'ÉCART'))
                ok &= att
    print('  clés examinées : %d ; nombre d\'occurrences conservé : %s' % (n, ok))
    return ok


def c6():
    print('C6 notations')
    ok = True
    for cmd in ([PY, '-I', 'notations/scripts/check_notations.py'],
                [PY, '-I', 'notations/scripts/render_registry.py', '--check'],
                [sys.executable, '-I', 'notations/scripts/check_macros_latex.py']):
        r = run(cmd)
        der = (r.stdout.strip().splitlines() or ['?'])[-1]
        print('  %-45s code %d ; %s' % (cmd[2], r.returncode, der))
        ok &= r.returncode == 0
    # différentiel sémantique du registre (A-CS-39)
    code = r'''
import sys, json, subprocess
sys.path.insert(0, 'notations/scripts')
import registry_io, yaml
a = yaml.safe_load(subprocess.run(['git', 'show', sys.argv[1] + ':notations/registry.yaml'], capture_output=True,
                                  text=True, check=True).stdout)
b = registry_io.load('notations/registry.yaml')
ia = {o['id']: o for o in a['objets']}; ib = {o['id']: o for o in b['objets']}
diff = sorted(k for k in set(ia) | set(ib) if ia.get(k) != ib.get(k))
oa, ob = ia[sys.argv[2]], ib[sys.argv[2]]
cles = sorted(k for k in set(oa) | set(ob) if oa.get(k) != ob.get(k))
print(json.dumps(dict(meta=a['_meta'] == b['_meta'], ordre=[o['id'] for o in a['objets']] == [o['id'] for o in b['objets']],
                      objets=diff, cles=cles, formes=[n['forme'] for n in ob['notations']],
                      rev=ob['revisions'][:-1] == oa['revisions'] and ob['revisions'][-1]['phase'] == 'CS6')))
'''
    import json
    r = run([PY, '-I', '-c', code, BASE, OBJ_G])
    try:
        d = json.loads(r.stdout)
    except ValueError:
        print('  registre : lecture impossible ' + r.stderr[-300:])
        return False
    bon = (d['meta'] and d['ordre'] and d['objets'] == [OBJ_G] and d['cles'] == ['notations', 'remarques', 'revisions']
           and d['formes'] == ['g_K=\\frac{\\Theta\\kappa_3\\lambda_\\chi}{\\kappa_\\chi\\sqrt2w}'] and d['rev'])
    print('  registre : objets modifiés %s ; champs %s ; forme %s ; _meta et ordre inchangés : %s %s'
          % (d['objets'], d['cles'], d['formes'], d['meta'] and d['ordre'], 'OK' if bon else 'ÉCART'))
    ok &= bon
    for f in ('notations/canonical.yaml', 'notations/NOTATIONS.md'):
        dl = [l for l in run(['git', 'diff', '-U0', BASE, '--', f]).stdout.splitlines()
              if l[:1] in '+-' and not l.startswith(('+++', '---'))]
        bon = len(dl) == 2 and all('0{,}03608' not in l or l.startswith('-') for l in dl) and \
            sum('\\kappa_\\chi\\sqrt2w' in l for l in dl) == 2
        print('  %-28s lignes modifiées : %d (forme de g_K seule) %s' % (f, len(dl), 'OK' if bon else 'ÉCART'))
        ok &= bon
    # suite G0 : échecs de BASE et échecs propres à CS6
    if run(['git', 'diff', '--quiet', '--', 'audits/G0']).returncode != 0:
        print('  audits/G0 modifié avant la suite G0 : arrêt')
        return False
    r = run([PY, '-I', '-W', 'ignore', '-m', 'unittest', 'discover', '-s', 'notations/scripts/tests'])
    subprocess.run(['git', 'checkout', '--', 'audits/G0'], check=True)
    echecs = set(re.findall(r'^(?:FAIL|ERROR): (\S+)', r.stderr, re.M))
    msg_cs6 = all(OBJ_G in bloc for bloc in re.split(r'^={50,}$', r.stderr, flags=re.M)
                  if any(('FAIL: %s ' % x) in bloc for x in G0_CS6))
    print('  suite G0 : %d échecs, dont propres à CS6 : %s (motif %s : %s)'
          % (len(echecs), sorted(echecs & G0_CS6), OBJ_G, msg_cs6))
    ok &= echecs == G0_CS6 | G0_AUTRES and msg_cs6
    return ok


def c7():
    print('C7 non-régression (ctrl_cs4.py, inchangé)')
    r = run([sys.executable, '-I', 'audits/CS/CS4/scripts/ctrl_cs4.py'])
    lignes = r.stdout.splitlines()
    sys.path.insert(0, os.path.join(HERE, '..', '..', 'CS4', 'scripts'))
    import cs4_corrections
    import journal_cs4
    import journal_cs2
    corpus = {f: norm_typo(lire(f)) for f in FR}
    classees, autres = [], []
    for l in lignes:
        s = l.strip()
        m = re.match(r'(Volume_I/\S+)\s+MODIFIÉ$', s)
        if m:
            (classees if m.group(1) in MODIFIABLES else autres).append(s)
            continue
        m = re.match(r'fichiers Volume_I modifiés depuis \w+ : (\[.*\]) ÉCART$', s)
        if m:
            (classees if set(eval(m.group(1), {})) <= MODIFIABLES else autres).append(s)
            continue
        m = re.match(r'lignes CS4 : 18 ; lignes antérieures : (\d+), identiques à (\w+) : False ÉCART$', s)
        if m:
            # attendu : lignes antérieures = lignes du journal à f362582 suivies des lignes CS6
            import csv
            import io
            anc = list(csv.reader(io.StringIO(run(['git', 'show', m.group(2) + ':audits/CS/JOURNAL_FR.csv']).stdout)))
            cour = list(csv.reader(open('audits/CS/JOURNAL_FR.csv', encoding='utf-8')))
            hors = [r for r in cour if not r[0].startswith(('CS4-', 'CS6-'))]
            cs4_base = list(csv.reader(io.StringIO(run(['git', 'show', BASE + ':audits/CS/JOURNAL_FR.csv']).stdout)))
            sans_cs6 = [r for r in cour if not r[0].startswith('CS6-')]
            bons = hors == anc and sans_cs6 == cs4_base and int(m.group(1)) == len(cour) - 1 - 18
            (classees if bons else autres).append(s)
            continue
        if s.startswith('branche :') and s.endswith('90c20bf : False'):
            classees.append(s)
            continue
        m = re.match(r"clés du journal : \d+ ; absentes ou multiples : (\[.*\])$", s)
        if m:
            ids = eval(m.group(1), {})
            bons = all(sum(corpus[x[0]].count(norm_typo(x[1][0] if isinstance(x[1], tuple) else x[1])) > 0
                           for x in journal_cs4.META if x[2] == i) == 1 for i in ids)
            (classees if bons else autres).append(s)
            continue
        m = re.match(r"corrections : \d+ ; non appliquées exactement une fois : (\[.*\])$", s)
        if m:
            ids = eval(m.group(1), {})
            bons = all(corpus['Volume_I/' + ('Annexes/' if 'ANNEXE' in c[1] and '/' not in c[1] else '') + c[1]].count(norm_typo(c[3]))
                       == 1 for c in cs4_corrections.CORRECTIONS if c[0] in ids)
            (classees if bons else autres).append(s)
            continue
        if s.startswith('ctrl_cs5 : code 1') and 'clés CS2 absentes' in s:
            m = re.search(r"clés CS2 absentes : (\[[^]]*\]) \(admises : (\[[^]]*\])\)", s)
            m0 = re.search(r"écarts C5 classés \(= différentiel CS4 déclaré\) : (\[[^]]*\]) ; autres écarts : (\[.*\])$", s)
            ids = set(eval(m.group(1), {})) - set(eval(m.group(2), {})) if m else {'?'}
            bons = m0 is not None and all(
                corpus[x[0]].count(norm_typo(x[1])) >= 1 for x in journal_cs2.META if x[2] in ids) and \
                ids <= {x[2] for x in journal_cs2.META}
            nb_autres = len(eval(m0.group(2), {})) if m0 else -1
            (classees if bons and nb_autres == 1 else autres).append(s)
            continue
        if s == 'notations                            MODIFIÉ'.strip() or re.fullmatch(r'notations\s+MODIFIÉ', s):
            mod = {f for f in run(['git', 'diff', '--name-only', BASE, '--', 'notations']).stdout.split()}
            (classees if mod <= NOTATIONS_MODIF else autres).append(s)
            continue
        if s == 'TABLE_ENONCES.tex inchangée : False':
            (classees if TABLE_OK[0] else autres).append(s)
            continue
        if (not s or re.match(r'C\d ', s) or s.endswith((' OK', 'inchangé', 'inchangée : True'))
                or s.startswith('labels : ') and s.endswith('renvois non résolus : aucun')
                or s == 'résultat : NON CONFORME'):
            continue
        autres.append(s)
    print('  ctrl_cs4 : code %d ; écarts classés (induits par CS6) : %d ; autres écarts : %d'
          % (r.returncode, len(classees), len(autres)))
    for s in classees:
        print('    classé : ' + s[:160])
    for s in autres:
        print('    AUTRE  : ' + s[:300])
    return not autres


def c8(pdf):
    print('C8 liens DOI du PDF compilé')
    import zlib
    if not pdf:
        print('  non exécuté (option --pdf absente)')
        return True
    d = open(pdf, 'rb').read()
    flux = [d] + [zlib.decompress(m.group(1)) for m in re.finditer(rb'stream\r?\n(.*?)endstream', d, re.S)
                  if _decomp(m.group(1))]
    uris = set()
    for s in flux:
        uris |= {re.sub(rb'\\(.)', rb'\1', u).decode() for u in re.findall(rb'/URI\s*\(((?:[^)\\]|\\.)*)\)', s)
                 if u.startswith(b'https://doi.org/')}
    dois = {'https://doi.org/' + x for x in re.findall(r'doi\s*=\s*\{([^}]*)\}', lire(BIB))}
    print('  DOI de la bibliographie : %d ; liens doi.org dans le PDF : %d ; identiques : %s'
          % (len(dois), len(uris), dois == uris))
    return dois == uris and len(dois) == 13


def _decomp(b):
    import zlib
    try:
        zlib.decompress(b)
        return True
    except zlib.error:
        return False


def main():
    pdf = sys.argv[sys.argv.index('--pdf') + 1] if '--pdf' in sys.argv else None
    res = [c() for c in (c0, c1, c2, c3, c4, c5, c6, c7)] + [c8(pdf)]
    print('résultat : %s' % ('conforme' if all(res) else 'NON CONFORME'))
    return 0 if all(res) else 1


if __name__ == '__main__':
    sys.exit(main())
