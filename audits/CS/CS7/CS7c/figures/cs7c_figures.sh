#!/bin/sh
# CS7c.3 — production et contrôle des figures anglaises (racine du dépôt IWS).
# Usage : sh audits/CS/CS7/CS7c/figures/cs7c_figures.sh CHEMIN_IWS_1 PYTHON_MATPLOTLIB SCRATCH
set -eu
H1="$1"; PY="$2"; T="$3"; R=$(pwd); F=audits/CS/CS7/CS7c/figures
O=Volume_I/_EN_/fig/scientifiques; E=$O/en
SOURCE_DATE_EPOCH=$(git log -1 --format=%ct ae032a1); FORCE_SOURCE_DATE=1; export SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
rm -rf "$T"; mkdir -p "$T/fr3" "$T/en2" "$E"
( cd "$T" && "$PY" -I "$R/$F/cs7c_figures_III.py" "$H1" fr3 fr && "$PY" -I "$R/$F/cs7c_figures_III.py" "$H1" "$R/$E" en )
python3 -I $F/cs7c_figures_II.py $O "$T/en2"
cp "$T/en2/figure_trois_seuils.pdf" "$T/en2/figure_duree_appropriation.pdf" "$E/"
mkdir -p $F/tome_II
cp "$T"/en2/*_en.tex "$T"/en2/*_sans_texte_fr.pdf "$T"/en2/*_blocs_retires.txt $F/tome_II/
python3 -I $F/cs7c_ctrl_figures.py $O "$T/fr3" "$T/en2" "$T"
shasum -a 256 $O/*.pdf $O/*.png $E/*
