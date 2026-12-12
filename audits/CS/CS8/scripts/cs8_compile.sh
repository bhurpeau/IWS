#!/bin/sh
# CS8.1 - compilation propre d'une référence : $1 = commit, $2 = sous-dossier (Volume_I ou Volume_I/_EN_), $3 = répertoire de travail
set -eu
REPO=$(git rev-parse --show-toplevel)
C=$1; SUB=$2; W=$3
rm -rf "$W"; mkdir -p "$W"
git -C "$REPO" archive "$C" "$SUB" | tar -x -C "$W"
cd "$W/$SUB"
[ "$SUB" = "Volume_I" ] && rm -rf _EN_
export SOURCE_DATE_EPOCH=1796816233 FORCE_SOURCE_DATE=1
unset TEXINPUTS BIBINPUTS BSTINPUTS || true
for step in 1 b 2 3; do
  if [ $step = b ]; then bibtex main > bibtex.out 2>&1; else pdflatex -interaction=nonstopmode -halt-on-error main > pdflatex$step.out 2>&1; fi
done
shasum -a 256 main.pdf
