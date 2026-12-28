# Conventions du dépôt — Mathématiques Lycée (LuaLaTeX, Python & Diaporamas HTML)

Ce dépôt contient des cours, fiches d'exercices, évaluations, corrigés, TP Python et diaporamas web de mathématiques de lycée conformes aux programmes officiels français (BO). Toutes les règles ci-dessous s'appliquent à chaque agent (`@cours`, `@exos`, `@python`, `@diaporama`, `@verifier`).

---

## 1. Compilation et règles LaTeX (cible : LuaLaTeX / Overleaf TeX Live 2025)

- **Moteur obligatoire** : `lualatex` exclusivement (compatibilité stricte avec Overleaf TeX Live 2025). Première ligne des fichiers autonomes : `% !TEX program = lualatex`.
- **Encodage** : UTF-8 natif, sans `\usepackage[utf8]{inputenc}`, sans `\usepackage[T1]{fontenc}` et sans `\usepackage{lmodern}`.
- **Ordre obligatoire des packages mathématiques** : `\usepackage{amsmath}` → `\usepackage{fontspec}` → `\usepackage{unicode-math}` → `\usepackage[french]{babel}`.
- **Interdiction absolue** : ne JAMAIS charger `amssymb` ni `amsfonts` (conflit avec `unicode-math`). Utiliser les symboles natifs de `unicode-math` (`\mathbb`, `\leqslant`, `\geqslant`, `\varnothing`, `\nsubseteq`, `\left\Vert ... \right\Vert`).
- **Préambule modulaire** : inclure `\input{../../preambule.tex}` (en adaptant le chemin relatif) lorsqu'un préambule partagé existe à la racine.
- **Environnements et macros** :
  - Utiliser `boitecours` pour les définitions, propriétés et théorèmes, et `boitemethode` pour les méthodes.
  - Ne JAMAIS utiliser la macro obsolète `\titrepellule`.
  - Dans `tcolorbox`, toujours placer les valeurs de clés contenant un argument, une virgule, `=` ou `$...$` entre accolades (ex. `title={Méthode \thetcbcounter\ : #1}`).
  - Dans `listings`, l'environnement est `lstlisting` (au singulier) ; en texte hors bloc de code, toujours échapper `_`, `#`, `%`, `&`.

---

## 2. Mise en page papier et lisibilité photocopie (noir & blanc)

- **Tableaux de variations et de signes (`tkz-tab`)** : strictement en **noir sur blanc** (aucun fond coloré clair ou pastel). Calibrer `lgt` sur le libellé le plus long (~0,19 cm par caractère) et protéger toute virgule décimale dans une liste par des accolades (`-3{,}5`).
- **Figures TikZ** : traits nets, courbes différenciées par le style de trait (continu, tirets, pointillés) plutôt que par la seule couleur, étiquettes sans chevauchement.
- **Typographie mathématique française** :
  - Intervalles : `]a ; b[`, `[a ; +\infty[` (crochets sortants, point-virgule espacé).
  - Décimaux : virgule dans le texte français (`3,5`), point dans le code Python.
  - Inégalités larges : `\leqslant` et `\geqslant`.
  - Niveaux de rigueur : éviter les quantificateurs formels (`\forall`, `\exists`) et toute notion hors programme du niveau ciblé.

---

## 3. Règles Python (`@python`)

- **Version** : Python 3.10+, bibliothèque standard + `matplotlib` / `numpy` si pertinent pour le niveau.
- **Structure attendue pour un TP** :
  - `scripts/tp_eleve.py` : squelette syntaxiquement valide (`python3 -m py_compile` doit réussir), docstrings courtes et balises `# TODO`.
  - `scripts/tp_corrige.py` : solution claire lisible par un élève de lycée, protégée par `if __name__ == "__main__":`.
  - `scripts/test_tp.py` : tests `pytest` couvrant les cas nominaux, limites et valeurs numériques attendues.

---

## 4. Règles Diaporama HTML autonome (`@diaporama`)

Tout support de projection web (`web/diaporama_seance.html`) doit être un **fichier HTML unique autonome** (zéro étape de build), prévisualisable directement dans Antigravity et hébergeable sur GitHub Pages.

### A. Palettes éditoriales de référence
Choisir une des 4 palettes ci-dessous selon le chapitre (ou respecter celle indiquée dans le prompt) et alterner les surfaces (sombre, clair, diapositive phare d'accent) pour rythmer la séance :

| Palette | Usage conseillé | Polices | Tokens clés (`--bg-dark` / `--bg-light` / `--accent` / `--accent-deep` / `--accent-cool`) |
|---|---|---|---|
| **Obsidienne & Or** *(défaut)* | Grands théorèmes, chapitres clés | `Instrument Serif` · `Geist` · `Geist Mono` | `#10131c` · `#f3efe7` · `#d9b36c` · `#7a5718` · `#8fbfd0` |
| **Encre & Terracotta** | Salles très éclairées, approches concrètes | `Instrument Serif` / `Fraunces` · `Geist` · `Geist Mono` | `#162133` · `#f7f4ee` · `#c95b40` · `#8f351f` · `#2c6e82` |
| **Forêt & Laiton** | Analyse, géométrie, démonstrations longues | `Instrument Serif` / `Newsreader` · `Geist` · `Geist Mono` | `#11221d` · `#f4f2ec` · `#c9a45c` · `#745920` · `#6ea390` |
| **Bleu de Prusse & Cobalt** | Probabilités, algorithmique, Python, IAI | `Instrument Serif` · `Geist` · `Geist Mono` | `#0f172a` · `#f5f7fb` · `#60a5fa` · `#1d4ed8` · `#f59e0b` |

### B. Double mode responsive (zéro bande noire + mobile natif)
- **Mode scène plein écran** (`@media screen and (min-width: 1024px) and (min-aspect-ratio: 4/3)`) :
  - Appliquer la **même classe de thème (`theme-...`)** sur `<section class="deck-slide theme-...">` ET sur `.slide` afin que le fond remplisse `100vw × 100dvh` sans bandes noires latérales (y compris sur écrans 21:9 ou 32:9).
  - Étendre dynamiquement `--deck-w` jusqu'à `2560px` en JS :
    ```js
    var s = Math.min(root.clientWidth / 1920, root.clientHeight / 1080);
    if (!(s > 0)) s = 1;
    var logicalW = Math.max(1920, Math.min(2560, Math.round(root.clientWidth / s)));
    root.style.setProperty('--deck-s', String(s));
    root.style.setProperty('--deck-w', logicalW + 'px');
    ```
  - **Budget vertical strict (`1080px`)** : conserver ~`900px` utiles au-dessus du pied de page (`bottom: 38px`, `padding: 0 120px`). Ne jamais empiler 3 blocs denses dans une même colonne ; plafonner les SVG à `max-height: 520px` (`185px` pour les mini-SVG dans un corrigé déplié).
- **Mode fluide natif sur mobile et tablette** (`@media screen and (max-width: 1023px), screen and (max-aspect-ratio: 4/3)`) :
  - **Ne jamais réduire une diapositive 1920×1080 par `transform: scale(...)` sur téléphone.**
  - Basculer en flux vertical natif (`width: 100%`, `height: auto`, `transform: none`), grilles en 1 colonne, corps de texte `16-17px` (interligne `1.55`), cibles tactiles d'au moins `44px`, tableaux convertis en cartes empilées.
- **Impression PDF 16:9** : `@page { size: 1920px 1080px; margin: 0; }` et `@media print` forçant le format `1920px × 1080px`, masquant les contrôles de navigation et révélant automatiquement tous les corrigés et étapes masqués.

### C. Interactivité, SVG et règles KaTeX sûres
- **Navigation & confort classe** : barre de progression fine en haut, barre flottante en bas (Précédent, compteur ouvrant un tiroir sommaire issu des `data-title`, Suivant), ancres `#diapo-N`, raccourcis clavier (`ArrowLeft`, `ArrowRight`, `Space`, `R` pour révéler la réponse), minuteur discret sur les questions flash, boutons « Afficher / Masquer la réponse » et « Mode pas-à-pas ».
- **Figures SVG calculées en Python** : tracer chaque courbe, suite ou schéma à partir de coordonnées exactes calculées en Python (`viewBox` calibré, polices `18px–24px`, traits `2–3.6`, légendes sans chevauchement). Interdiction absolue de laisser une zone vide « Insérer un schéma ».
- **Génération sans f-string** : construire le HTML via un script Python temporaire utilisant des chaînes brutes `r'''...'''` et `.replace("__TOKEN__", valeur)` (jamais de f-string Python sur du LaTeX), puis supprimer ce script temporaire avant commit.
- **Syntaxe KaTeX sûre (`auto-render` avec `\(...\)` et `\[...\]`)** :
  - Toujours échapper les inégalités strictes dans le HTML : `\(x &lt; a\)` et `\(a &gt; 0\)`, jamais `<` ni `>` bruts dans une formule.
  - Toujours placer une base vide `{}` avant un exposant ou indice suivant une commande d'espacement (`\,`, `\;`, `\:`, `\!`) ou en début de formule : `\(90\,{}^\circ\)` et `\({}^\circ\text{C}\)`, jamais `\(90\,^\circ\)`.

---

## 5. Protocole obligatoire de vérification (`@verifier`)

Avant de marquer une tâche comme validée, `@verifier` DOIT exécuter ces 5 contrôles dans le terminal cloud et le navigateur distant :

### A. Contrôle mathématique formel (SymPy)
Écrire et exécuter un script temporaire Python utilisant `sympy` (supprimé avant commit) pour recalculer indépendamment chaque résultat du cours, des 5 questions flash, de l'activité d'introduction et des corrigés d'exercices (dérivées, limites, racines, tableaux de signes, tangentes, valeurs numériques, ensembles de définition).

### B. Tests Python
```bash
python3 -m py_compile scripts/tp_eleve.py scripts/tp_corrige.py
pytest -v scripts/test_tp.py
