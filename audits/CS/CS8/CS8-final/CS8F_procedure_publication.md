# Volume I, version 1.0 — Procédure de publication

**Rien de ce qui suit n'a été exécuté.** Chaque bloc attend l'autorisation finale de publication. À exécuter depuis la racine du dépôt IWS, dans l'ordre.

## 1. Vérifications préalables (lecture seule)

```bash
git status --short
```
Attendu : aucune ligne.

```bash
git ls-remote origin refs/heads/main 'refs/tags/iws-volI*'
```
Attendu : `a129eb64b7668b79f55de3c7ab2b2a5d90533bae refs/heads/main`, et rien d'autre. Sinon, s'arrêter.

```bash
(cd audits/CS/CS8/CS8-final/publication && shasum -a 256 -c SHA256SUMS)
```
Attendu : `OK` pour les deux PDF. S'ils manquent, les recompiler avec `audits/CS/CS8/scripts/cs8_compile.sh` au commit `2761422`.

## 2. Fusion en avance rapide

```bash
git switch main
```
```bash
git merge --ff-only consolidation/cs
```

## 3. Tag unique, annoté, sur le commit documentaire devenu la tête de `main`

```bash
git tag -a iws-volI-v1.0 -F audits/CS/CS8/CS8-final/publication/MESSAGE_TAG.txt
```

## 4. Push (sans `--force`)

```bash
git push origin main
```
```bash
git push origin consolidation/cs
```
```bash
git push origin iws-volI-fr-cs6 iws-volI-en-cs7a iws-volI-en-cs7b iws-volI-en-cs7c iws-volI-v1.0
```

## 5. Release GitHub

```bash
cat audits/CS/CS8/CS8-final/publication/NOTES_DE_VERSION_FR.md audits/CS/CS8/CS8-final/publication/NOTES_DE_VERSION_EN.md > "$TMPDIR/notes_v1.0.md"
```
```bash
gh release create iws-volI-v1.0 --repo bhurpeau/IWS --verify-tag --title "IWS — Volume I, version 1.0 (français et anglais)" --notes-file "$TMPDIR/notes_v1.0.md" audits/CS/CS8/CS8-final/publication/IWS_volI_v1.0_FR.pdf audits/CS/CS8/CS8-final/publication/IWS_volI_v1.0_EN.pdf audits/CS/CS8/CS8-final/publication/SHA256SUMS
```

## 6. Vérification après publication

```bash
git ls-remote origin
```
Attendu : `main`, `consolidation/cs` et le tag `iws-volI-v1.0^{}` sur le même commit ; les tags historiques inchangés.
Télécharger ensuite les trois fichiers de la release dans un répertoire vide et y lancer `shasum -a 256 -c SHA256SUMS`.

## Date de publication

La couverture porte « Version 1.0 — décembre 2026 ». Le jour exact sera celui du tag et de la release. **Si la publication a lieu après le 31 décembre 2026**, la ligne
`\date` des deux `main.tex` doit être corrigée, puis les PDF, les empreintes et le manifeste refaits.
