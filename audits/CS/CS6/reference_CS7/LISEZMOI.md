# Référence française pour CS7

Ce dossier fixe la version française du volume I, référence scientifique et notationnelle unique de CS7.

* `MANIFESTE_FR.txt` : commit de référence contenant les sources françaises définitives (commit CS6), empreintes
  sha256 des sources et ressources du volume (hors `_EN_`), du référentiel notationnel courant, du journal et de
  l'environnement, chaîne et paramètres de compilation, empreinte du PDF issu de deux compilations identiques.
  Produit par `../scripts/manifeste_cs6.sh <commit CS6> <dossier>` ; il ne cite pas le commit qui le contient.
* Journal des modifications françaises depuis CS1 : `audits/CS/JOURNAL_FR.csv` (colonnes `site_EN`,
  `traduction_requise`, `etat_EN`).
* Correspondance des numéros : `../CS6_correspondance_numeros.csv`.
* Tag annoté `iws-volI-fr-cs6` : commit documentaire final, qui contient ce manifeste et dont les sources
  françaises sont identiques à celles du commit de référence. Ni publié ni fusionné dans `main` avant CS8.
