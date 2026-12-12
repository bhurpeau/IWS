#!/usr/bin/env python3
"""CS8-final - manifeste bilingue de la version 1.0. Usage (racine) : python3 -I cs8f_manifeste.py COMMIT_SOURCES

Le SHA du commit documentaire qui contient ce manifeste n'y figure pas : il est donné par le tag iws-volI-v1.0.
"""
import hashlib
import subprocess
import sys

git = lambda *a: subprocess.check_output(['git', *a])  # noqa: E731
C = git('rev-parse', sys.argv[1]).decode().strip()
D = 'audits/CS/CS8/CS8-final/'
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
fic = lambda p: sha(open(p, 'rb').read())  # noqa: E731
fs = git('ls-tree', '-r', '--name-only', C, 'Volume_I').decode().split('\n')[:-1]
assert not git('diff', '--name-only', C, '--', 'Volume_I').strip()
pdf = dict(reversed(l.split()) for l in open(D + 'publication/SHA256SUMS'))
o = ['# IWS, volume I, version 1.0 - manifeste bilingue', '',
     'commit des sources (français et anglais) : ' + C,
     "commit documentaire : celui que désigne le tag iws-volI-v1.0 (non inscrit ici, car ce fichier en fait partie)",
     'chaîne : pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026) ; BibTeX 0.99e',
     'paramètres : git archive du commit des sources ; SOURCE_DATE_EPOCH=1796816233 ; FORCE_SOURCE_DATE=1 ; pdflatex, bibtex, pdflatex, pdflatex ; '
     'pour le français, _EN_ retiré (script audits/CS/CS8/scripts/cs8_compile.sh)',
     'compilations : 2 par langue, identiques octet pour octet', '',
     '## PDF', '%s  IWS_volI_v1.0_FR.pdf ; 337 pages' % pdf['IWS_volI_v1.0_FR.pdf'],
     '%s  IWS_volI_v1.0_EN.pdf ; 337 pages' % pdf['IWS_volI_v1.0_EN.pdf'], '']
for t, en in (('## Sources et ressources françaises (Volume_I hors _EN_), sha256', False), ('## Sources et ressources anglaises (Volume_I/_EN_), sha256', True)):
    L = [f for f in fs if f.startswith('Volume_I/_EN_/') == en]
    o += ['%s : %d fichiers' % (t, len(L))] + ['%s  %s' % (sha(git('show', C + ':' + f)), f) for f in L] + ['']
o += ['## Journaux, glossaire et référentiel notationnel, sha256']
for f in ('audits/CS/JOURNAL_FR.csv', 'audits/CS/JOURNAL_EN.csv', D + 'CS8F_glossaire.md', 'notations/registry.yaml', 'notations/canonical.yaml', 'notations/latex/iws-notations.sty'):
    o.append('%s  %s' % (fic(f), f))
o += ['état antérieur des journaux (commit 5382363) : FR %s ; EN %s' % tuple(sha(git('show', '5382363:audits/CS/JOURNAL_%s.csv' % x)) for x in ('FR', 'EN')), '',
      '## Manifestes historiques, conservés sans changement, sha256']
for f in ('audits/CS/CS6/reference_CS7/MANIFESTE_FR.txt', 'audits/CS/CS7/CS7c/reference_CS8/MANIFESTE_EN.txt', 'audits/G0/G0_09_final_manifest.md'):
    assert not git('diff', '--name-only', '5382363', '--', f).strip()
    o.append('%s  %s' % (fic(f), f))
o += ['', '## Tags historiques (annotés, à préserver)']
for t in git('tag').decode().split():
    o.append('%s -> %s' % (t, git('rev-parse', t + '^{commit}').decode().strip()))
o += ['', '## Concordance', 'labels : 541 dans chaque langue, mêmes clés, mêmes numéros imprimés ; citations : 17 clés ; DOI : 13 ; statuts de la table : 67 '
      '(53 PROP, 7 PROP-COND, 4 DEF, 2 PROP-NUM, 1 OUVERT)']
open(D + 'CS8F_MANIFESTE_BILINGUE.txt', 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print(len(o), 'lignes')
