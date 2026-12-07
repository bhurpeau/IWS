# Référence anglaise historique du volume I (A-CS-09)

- **Statut** : référence anglaise **historique**, versionnée telle quelle dans un commit distinct
  sur `consolidation/cs`, avant toute modification du manuscrit français. **Aucune harmonisation
  avant CS7.** Contenu préservé à l'octet.
- **Emplacement** : `Volume_I/_EN_/` (le message de validation écrit « `Volume_I/EN/` » : les tirets
  bas ont été absorbés par la mise en forme ; le répertoire réel est `_EN_`).
- **Nature** : traduction anglaise antérieure à G0. Les annexes A–L sont identiques octet pour octet
  aux copies `iws-lean/tex/` (instantané du 23 septembre 2026, IWS-Lean `4bebae9`). Bibliographie
  et figures identiques à la version française.

## Sources et ressources nécessaires à la reconstruction

| Élément | Fichiers |
|---|---|
| Document maître | `main.tex` (moteur de référence : pdflatex ; branche LuaLaTeX non utilisée, cf. R-G0-24) |
| Livres | `IWS_PART_I.tex`, `IWS_PART_II.tex`, `IWS_PART_III.tex` |
| Annexes | `Annexes/IWS_ANNEXE_A.tex` … `IWS_ANNEXE_L.tex` (12) |
| Table des énoncés | `TABLE_ENONCES.tex` |
| Bibliographie | `IWS_TOME_I_II_REFERENCES.bib` (style `unsrt`, natbib) |
| Planches | `fig/planche_{I_sillon,II_reste,III_question}.{tex,pdf}` (les `.pdf` sont inclus ; les `.tex` sont leurs sources) |
| Figures scientifiques | `fig/scientifiques/` : `figure_trois_seuils.pdf`, `figure_duree_appropriation.pdf`, `figure_frontiere_reponse.png`, `figure_raccord_frontiere.png`, `figure_separabilite_budgets.png` (générateurs non versionnés : R-G0-04/05) |
| Paquet de notations | **non utilisé** (`iws-notations.sty` absent des sources anglaises) |
| Chaîne | TeX Live 2026, pdfTeX 1.40.29, BibTeX 0.99e ; paquets standard (amsmath, amsthm, tikz, tcolorbox, natbib, hyperref, microtype, lmodern, longtable, booktabs…) |

**Exclus du versionnement** : `.DS_Store`, fichiers auxiliaires et PDF de compilation
(`*.aux`, `*.log`, `*.out`, `*.toc`, `*.bbl`, `*.blg`, `main.pdf`…), via `.gitignore`.

## Compilation de contrôle (copie de travail hors dépôt, 8 décembre 2026)

Séquence `pdflatex ; bibtex ; pdflatex ; pdflatex` : 303 pages, 0 référence et 0 citation
indéfinies, 0 avertissement LaTeX. Empreinte du PDF obtenu (non versionné, non reproductible à
l'octet en raison des dates) : `31f99b5c…0f39ef6`.

## Empreintes SHA-256 des fichiers versionnés (avant versionnement)

```
ce1fdb340c870d6bb23900f2501d94c58234dc3312006e4d86f2c916feaf2ab9  Annexes/IWS_ANNEXE_A.tex
226ea7476e4276c29d5c62f17f74c715b5a377d20c44b52b95f00fede65c99af  Annexes/IWS_ANNEXE_B.tex
79dc837d0f1f2de58e535bf28c68ab1507a6ee3cf0a3e881459c95ea44ac9200  Annexes/IWS_ANNEXE_C.tex
505d1f1a2820a9af58282f988beead1ca31e2ff0d30b5b6d03f19fbba686421c  Annexes/IWS_ANNEXE_D.tex
7f8fcbc408704a428ace0a332d50e17ba9a48e61b4d8c27c46988580fd1bfd22  Annexes/IWS_ANNEXE_E.tex
a66d80aceab883c8bec0964187b9be90a56abd4e502274a064ac82475518acc2  Annexes/IWS_ANNEXE_F.tex
abd7fcd63490fb9837172e9322f71c883e75a9115c2e0f982c38366a3f9713b8  Annexes/IWS_ANNEXE_G.tex
fea772be1dc26d820581786e9e469b135e8a385012140a118136dd6af09e6489  Annexes/IWS_ANNEXE_H.tex
a3953481bae793e1b6ebd834b28ce1368d62e3d497aac3e5e3195df75c0f8e5a  Annexes/IWS_ANNEXE_I.tex
c8bcdc6156a6220a215d54634b8b760247d1e036696e25cb8df35edaccb829fa  Annexes/IWS_ANNEXE_J.tex
76bd1af44007d8f81716ab0a382248631bf0c50f92eff829fb8c2adcc1b44b42  Annexes/IWS_ANNEXE_K.tex
0010357b04d0c77b59a7c53e2fa84923a79933a7eb1a337110973a9172dd58bb  Annexes/IWS_ANNEXE_L.tex
1cdc47fb12fd1633af4999a29b8cf2bc42b35fc88fcdf6ced4d0b425e7df7873  IWS_PART_I.tex
85ee977ce9955e20bc740d87775a14205e662a434d343e8b838215b0b86467b9  IWS_PART_II.tex
43a2bb5cea88a7e2374cca361bac87c7b25e3d7a0143a49ea7ba0a2c56de7c5f  IWS_PART_III.tex
6476866181a9ed13e3a549d150b285bf35a665d2067b40450312a4d0c95d621f  IWS_TOME_I_II_REFERENCES.bib
f404d1c55d0367a8d760ac550a3bd2faf1866ab184f03d681fcbe3d06d987f41  TABLE_ENONCES.tex
5f3dac6393c37b2e5fdc23d84e96436626b2a5eecdcc166b561ffe4d8a9b8a8e  fig/planche_III_question.pdf
bbfb08c001d23cc6a66b41115480c9371aa5c8b96cf902d71d827ecfd8595ba4  fig/planche_III_question.tex
2e2874cae90c52a7edb04c7d6bfcc1f3e1feca375eb7632b28f8c42e99204dab  fig/planche_II_reste.pdf
4dd9af60e0aa8203f3b2b91ca4da6bb4b3135b67af49c3db1ee171286bd5f3a4  fig/planche_II_reste.tex
36adfc0a106f4f136069449972910f98188f022fbf0253569a619e5cc6c0d2ad  fig/planche_I_sillon.pdf
2a1908e2d4c05ad215957d0547be668bf510ba41dee20ca4272950b495531bbf  fig/planche_I_sillon.tex
b785c204f5966c63878fbba3d237ab2fef6ecb68d05a310166e4333c7bd1ae01  fig/scientifiques/figure_duree_appropriation.pdf
c22285ab19c8edd5bc8625d55e0609777a6a35bd50e966c1a7a5accc91920a85  fig/scientifiques/figure_frontiere_reponse.png
a24918f3ce4defa22a9e5be392f0437edd4b54a2fc4c1f26eaec45c29e4e27eb  fig/scientifiques/figure_raccord_frontiere.png
a112cd8b56dbbf7a0471d464400711691c8c4c50ce5e9497b105ff125a2b5041  fig/scientifiques/figure_separabilite_budgets.png
7a7cd54a962d829133937373775d6706a85d1df010c1dbec1098acaba47b829e  fig/scientifiques/figure_trois_seuils.pdf
693c988ef8f7eac4516df98134f9cef34baa26d03b82c998b2b0cd2d2749bd92  main.tex
```

La vérification après versionnement (`git show` de chaque blob) est consignée dans le rapport de clôture de CS0 (`CS1/CS1_rapport.md`, § 1).
