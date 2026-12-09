#!/bin/zsh
# CS6.6 — compilations de contrôle reproductibles et manifeste de la référence française pour CS7.
# Usage (racine du dépôt IWS) :
#   audits/CS/CS6/scripts/manifeste_cs6.sh REF DOSSIER
# REF : commit immuable contenant les sources françaises définitives (le manifeste ne cite pas le commit qui le
#       contient) ; « arbre » pour l'arbre de travail (vérification avant commit, manifeste non écrit).
# Le volume est extrait de REF (git archive, sans _EN_) et compilé deux fois, dans DOSSIER/c1 et DOSSIER/c2, avec la
# même chaîne et les mêmes paramètres : pdflatex, bibtex, pdflatex ×2 ; SOURCE_DATE_EPOCH = date du commit ae032a1,
# FORCE_SOURCE_DATE=1. Les deux PDF doivent être identiques octet pour octet.
set -e
REF=${1:?commit de référence ou « arbre »}
D=${2:?dossier de compilation}
R=$(pwd)
OUT=$R/audits/CS/CS6/reference_CS7/MANIFESTE_FR.txt
export SOURCE_DATE_EPOCH=$(git log -1 --format=%ct ae032a1) FORCE_SOURCE_DATE=1
rm -rf $D; mkdir -p $D
for c in c1 c2; do
  mkdir -p $D/$c
  if [ "$REF" = arbre ]; then
    rsync -a --exclude '_EN_' Volume_I/ $D/$c/
  else
    git archive $REF Volume_I | tar -x -C $D/$c --strip-components=1 --exclude 'Volume_I/_EN_'
  fi
  (cd $D/$c && pdflatex -interaction=nonstopmode main.tex >/dev/null; bibtex main >bib.log; \
   pdflatex -interaction=nonstopmode main.tex >/dev/null; pdflatex -interaction=nonstopmode main.tex >/dev/null)
done
H1=$(shasum -a 256 $D/c1/main.pdf | cut -d' ' -f1); H2=$(shasum -a 256 $D/c2/main.pdf | cut -d' ' -f1)
echo "PDF c1 $H1"; echo "PDF c2 $H2"
[ "$H1" = "$H2" ] || { echo "compilations non identiques"; exit 1; }
[ "$REF" = arbre ] && { echo "arbre de travail : manifeste non écrit"; exit 0; }
SHA=$(git rev-parse $REF)
L=$D/c1/main.log
lister() { git ls-tree -r --name-only $SHA -- "$@" | LC_ALL=C sort; }
empreinte() { git show $SHA:"$1" | shasum -a 256 | cut -d' ' -f1; }
{
  echo "# Référence française du volume I pour CS7 (état CS6)"
  echo "commit de référence (sources françaises définitives) : $SHA"
  echo "branche : consolidation/cs ; tag proposé : iws-volI-fr-cs6 (sur le commit documentaire final qui contient ce manifeste)"
  echo "chaîne : $(pdflatex --version | head -1) ; $(bibtex --version | head -1)"
  echo "paramètres : SOURCE_DATE_EPOCH=$SOURCE_DATE_EPOCH (date du commit ae032a1) ; FORCE_SOURCE_DATE=1 ; pdflatex, bibtex, pdflatex, pdflatex ; _EN_ exclu ; sources extraites par git archive du commit de référence"
  echo "compilations : 2, PDF identiques octet pour octet"
  echo "bilan : pages $(grep 'Output written' $L | sed 's/.*(\([0-9]*\) pages.*/\1/') ; erreurs $(grep -c '^!' $L) ; références indéfinies $(grep -c 'undefined' $L) ; overfull $(grep -c Overfull $L) ; underfull $(grep -c Underfull $L) ; avertissements bibtex $(grep -c Warning $D/c1/bib.log || true)"
  echo "PDF sha256 : $H1"
  echo
  echo "## Sources et ressources du volume (Volume_I hors _EN_), sha256 au commit de référence"
  lister Volume_I | grep -v '^Volume_I/_EN_/' | while read f; do echo "$(empreinte $f)  $f"; done
  echo
  echo "## Référentiel notationnel courant, sha256 au commit de référence"
  for f in notations/registry.yaml notations/canonical.yaml notations/conventions.yaml notations/forbidden_patterns.yaml \
           notations/policy_G06.yaml notations/NOTATIONS.md notations/latex/iws-notations.sty notations/requirements-g0.txt; do
    echo "$(empreinte $f)  $f"
  done
  echo
  echo "## Journal et environnement, sha256 au commit de référence"
  for f in audits/CS/JOURNAL_FR.csv audits/CS/requirements-cs.txt audits/CS/CS6/CS6_correspondance_numeros.csv; do
    echo "$(empreinte $f)  $f"
  done
} > $OUT
echo "manifeste écrit : $OUT"
