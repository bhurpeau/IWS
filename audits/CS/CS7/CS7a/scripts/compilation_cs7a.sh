#!/bin/sh
# CS7a — compilations : anglais de l'arbre de travail (deux fois, PDF comparés) et français iws-notations-v1.0
# (référence des labels et numéros imprimés). SOURCE_DATE_EPOCH du commit ae032a1, comme en CS6 et CS7.0.
# Usage (racine du dépôt IWS) : sh audits/CS/CS7/CS7a/scripts/compilation_cs7a.sh REPERTOIRE_TEMPORAIRE
set -eu
T="$1"; R=$(pwd)
rm -rf "$T"; mkdir -p "$T/en" "$T/fr"
cp -R Volume_I/_EN_/. "$T/en/"
git archive iws-notations-v1.0 Volume_I | tar -x -C "$T/fr"; rm -rf "$T/fr/Volume_I/_EN_"
SOURCE_DATE_EPOCH=$(git log -1 --format=%ct ae032a1); FORCE_SOURCE_DATE=1; export SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
compiler() {
  ( cd "$1"
    rm -f main.aux main.bbl main.pdf
    pdflatex -interaction=nonstopmode main.tex >/dev/null || true
    bibtex main >/dev/null
    pdflatex -interaction=nonstopmode main.tex >/dev/null || true
    pdflatex -interaction=nonstopmode main.tex >/dev/null || true
    echo "$2 : $(shasum -a 256 main.pdf | cut -c1-64) ; $(grep 'Output written' main.log | sed 's/.*(\([0-9]*\) pages.*/\1/') pages ; erreurs $(grep -c '^!' main.log || true) ; indéfinis $(grep -c -i 'undefined' main.log || true) ; avertissements LaTeX $(grep -c 'LaTeX Warning' main.log || true) ; overfull $(grep -c Overfull main.log || true) ; underfull $(grep -c Underfull main.log || true)" )
}
compiler "$T/en" "EN compilation 1"; cp "$T/en/main.pdf" "$T/en1.pdf"; cp "$T/en/main.aux" "$T/en1.aux"
compiler "$T/en" "EN compilation 2"
cmp -s "$T/en1.pdf" "$T/en/main.pdf" && echo "EN : deux PDF identiques" || echo "EN : PDF DIFFÉRENTS"
compiler "$T/fr/Volume_I" "FR iws-notations-v1.0"
python3 -I - "$T/fr/Volume_I/main.aux" "$T/en/main.aux" <<'PY'
import re, sys
NL = re.compile(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}')
def lire(p):
    with open(p, encoding='utf-8', errors='replace') as fh:
        return {m.group(1): m.group(2) for m in map(NL.match, fh) if m and not m.group(1).endswith('@cref')}
fr, en = lire(sys.argv[1]), lire(sys.argv[2])
d = sorted(k for k in fr if k in en and fr[k] != en[k])
print('labels : FR v1.0 %d, EN %d ; absents EN %s ; en plus EN %s ; numéros imprimés différents : %d %s'
      % (len(fr), len(en), sorted(set(fr) - set(en)), sorted(set(en) - set(fr)), len(d), d[:5]))
PY
grep -i -E "undefined|multiply" "$T/en/main.log" | sort | uniq -c | head || true
