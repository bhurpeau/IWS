#!/bin/sh
# CS7c — deux compilations reproductibles de l'anglais (arbre de travail), compilation du français 461e28e,
# comparaison des labels, puis écriture de reference_CS8/MANIFESTE_EN.txt.
# Usage (racine du dépôt IWS) : sh audits/CS/CS7/CS7c/scripts/compilation_cs7c.sh REPERTOIRE_TEMPORAIRE [COMMIT]
# Avec COMMIT : vérifie que Volume_I/_EN_ est identique à ce commit (aucune modification, aucun fichier non suivi)
# et le désigne dans le manifeste comme commit immuable des sources anglaises stabilisées.
set -eu
T="$1"; C="${2:-}"; S=audits/CS/CS7/CS7c
if [ -n "$C" ]; then
  C=$(git rev-parse "$C^{commit}")
  git diff --quiet "$C" -- Volume_I/_EN_ || { echo "Volume_I/_EN_ diffère de $C"; exit 1; }
  [ -z "$(git ls-files --others --exclude-standard -- Volume_I/_EN_)" ] || { echo "fichiers non suivis dans _EN_"; exit 1; }
  BASE="commit immuable des sources anglaises stabilisées : $C (Volume_I/_EN_ identique à ce commit, vérifié)"
else
  BASE="base : tag iws-volI-en-cs7b ($(git rev-parse iws-volI-en-cs7b^{commit})) + corrections CS7c de l'arbre de travail ; non commité à la date du manifeste"
fi
sh audits/CS/CS7/CS7b/scripts/compilation_cs7b.sh "$T" | tee $S/sorties/compilation_cs7c.txt
mkdir -p $S/reference_CS8
M=$S/reference_CS8/MANIFESTE_EN.txt
L=$(grep '^EN compilation 2' $S/sorties/compilation_cs7c.txt)
{
echo "# Référence anglaise du volume I pour CS8 (état CS7c)"
echo "$BASE"
echo "corrections CS7c : audits/CS/CS7/CS7c/sorties/cs7c_corrections.csv (depuis iws-volI-en-cs7b, $(git rev-parse iws-volI-en-cs7b^{commit}))"
echo "référence scientifique : français 461e28e (iws-volI-fr-cs6, MANIFESTE_FR.txt)"
echo "branche : consolidation/cs"
echo "chaîne : $(pdflatex --version | head -1) ; $(bibtex --version | head -1)"
echo "paramètres : SOURCE_DATE_EPOCH=$(git log -1 --format=%ct ae032a1) (date du commit ae032a1) ; FORCE_SOURCE_DATE=1 ; pdflatex, bibtex, pdflatex, pdflatex ; copie de Volume_I/_EN_"
echo "compilations : 2, $(grep '^EN :' $S/sorties/compilation_cs7c.txt | sed 's/^EN : //')"
echo "bilan : $(echo "$L" | sed 's/^EN compilation 2 : [0-9a-f]* ; //')"
echo "PDF sha256 : $(shasum -a 256 "$T/en/main.pdf" | cut -c1-64)"
echo "$(grep '^labels' $S/sorties/compilation_cs7c.txt)"
echo
echo "## Sources, ressources graphiques, macros (.sty) et style bibliographique (.bst) de Volume_I/_EN_, sha256"
find Volume_I/_EN_ -type f ! -name '.DS_Store' | LC_ALL=C sort | xargs shasum -a 256
} > $M
shasum -a 256 "$T/en/main.pdf" > $S/reference_CS8/IWS_volI_EN_CS7c.pdf.sha256.txt
echo "manifeste : $M ($(wc -l < $M) lignes)"
