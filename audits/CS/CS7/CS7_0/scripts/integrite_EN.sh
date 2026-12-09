#!/bin/sh
# CS7.0 — intégrité et compilabilité de la référence anglaise historique (lecture seule).
# Usage : sh audits/CS/CS7/CS7_0/scripts/integrite_EN.sh REPERTOIRE_TEMPORAIRE   (depuis la racine du dépôt IWS)
# 1. extrait e6d9c77:Volume_I/_EN_ par git archive ; 2. compare les 29 empreintes sha256 à CS0/EN_reference.md ;
# 3. vérifie que _EN_ est inchangé entre e6d9c77 et HEAD ; 4. compile deux fois (pdflatex, bibtex, pdflatex ×2)
#    avec SOURCE_DATE_EPOCH du commit ae032a1 et compare les PDF.
set -eu
T="$1"; R=$(pwd)
rm -rf "$T"; mkdir -p "$T"
git archive e6d9c77 Volume_I/_EN_ | tar -x -C "$T"
cd "$T/Volume_I/_EN_"
find . -type f | sed 's|^\./||' | LC_ALL=C sort | xargs shasum -a 256 | LC_ALL=C sort -k2 > "$T/h_extrait.txt"
grep -E '^[0-9a-f]{64}  ' "$R/audits/CS/CS0/EN_reference.md" | LC_ALL=C sort -k2 > "$T/h_ref.txt"
diff "$T/h_ref.txt" "$T/h_extrait.txt" && echo "empreintes : $(wc -l < "$T/h_extrait.txt" | tr -d ' ') identiques à EN_reference.md"
git -C "$R" diff --quiet e6d9c77 HEAD -- Volume_I/_EN_ && echo "_EN_ inchangé entre e6d9c77 et HEAD (arbre $(git -C "$R" rev-parse e6d9c77:Volume_I/_EN_))"
SOURCE_DATE_EPOCH=$(git -C "$R" log -1 --format=%ct ae032a1); FORCE_SOURCE_DATE=1; export SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
for c in 1 2; do
  rm -f main.aux main.bbl main.pdf
  pdflatex -interaction=nonstopmode main.tex >/dev/null || true
  bibtex main >/dev/null
  pdflatex -interaction=nonstopmode main.tex >/dev/null || true
  pdflatex -interaction=nonstopmode main.tex >/dev/null || true
  echo "compilation $c : $(shasum -a 256 main.pdf | cut -c1-64) ; $(grep 'Output written' main.log | sed 's/.*(\([0-9]*\) pages.*/\1/') pages ; erreurs $(grep -c '^!' main.log || true) ; indéfinis $(grep -c 'undefined' main.log || true) ; overfull $(grep -c Overfull main.log || true) ; underfull $(grep -c Underfull main.log || true)"
done
