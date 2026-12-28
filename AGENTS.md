# Conventions du dépôt — Mathématiques Lycée (LuaLaTeX & Python)

Ce dépôt contient des cours, fiches d'exercices, évaluations, corrigés et TP Python de mathématiques de lycée conformes aux programmes officiels français (BO). Toutes les règles ci-dessous s'appliquent à chaque agent (`@cours`, `@exos`, `@python`, `@verifier`).

---

## 1. Compilation et règles LaTeX (cible : LuaLaTeX / Overleaf TeX Live 2025)

- **Moteur obligatoire** : `lualatex` exclusivement (compatibilité stricte avec Overleaf TeX Live 2025).
- **Encodage** : UTF-8 natif, sans `\usepackage[utf8]{inputenc}` ni `\usepackage[T1]{fontenc}`.
- **Packages autorisés et standards** : `amsmath`, `mathtools`, `fontspec`, `unicode-math`, `babel` (`french`), `tcolorbox`, `tikz`, `tkz-tab`, `listings`, `beamer`, `enumitem`, `geometry`, `fancyhdr`, `booktabs`.
- **Interdiction absolue** : ne JAMAIS charger `amssymb` (conflit avec `unicode-math`). Utiliser les commandes natives de `unicode-math` (`\mathbb`, `\leqslant`, `\geqslant`, `\varnothing`, etc.).
- **Préambule modulaire** : si un préambule partagé existe dans le dépôt (ex. `preambule.tex`), l'inclure via `\input{...}` plutôt que de dupliquer les réglages. Ne produire un préambule autonome que sur demande explicite.
- **Environnements de cours** :
  - Utiliser l'environnement `boitecours` pour les encadrés de définitions, propriétés et théorèmes.
  - Ne JAMAIS utiliser la macro obsolète `\titrepellule`.

---

## 2. Mise en page et lisibilité photocopie (noir & blanc)

- **Tableaux de variations et de signes (`tkz-tab`)** : strictement en **noir sur blanc**. Interdiction totale d'ajouter des fonds colorés clairs, dégradés ou nuances pastel dans les cellules (illisibles à la photocopie N&B).
- **Figures TikZ** : traits nets, styles différenciés par le tracé (continu, tirets, pointillés) plutôt que par la seule couleur, étiquettes lisibles sans chevauchement.
- **Typographie mathématique française** :
  - Intervalles : `]a ; b[`, `[a ; +\infty[` (crochets sortants, point-virgule espacé).
  - Décimaux : virgule dans le texte et les énoncés français (`3,5`), point uniquement dans le code Python.
  - Inégalités larges : `\leqslant` et `\geqslant` (jamais `\le` / `\ge` en style anglo-saxon).
  - Fonctions et ensembles : `f(x)`, `\mathcal{C}_f`, `\mathbb{R}`, `\mathbb{N}`, `\mathbb{Z}`, `\mathbb{Q}`.
  - Niveaux de rigueur : ne pas introduire de quantificateurs formels (`\forall`, `\exists`) ni de notions hors programme du niveau ciblé.

---

## 3. Règles Python (`@python`)

- **Version** : Python 3.10+, uniquement bibliothèque standard + `matplotlib` / `numpy` si pertinent pour le niveau.
- **Structure attendue pour un TP** :
  - `scripts/tp_eleve.py` : squelette syntaxiquement valide (`python3 -m py_compile` doit réussir), avec docstrings courtes et balises `# TODO`.
  - `scripts/tp_corrige.py` : solution claire, lisible par un élève de lycée (éviter les syntaxes cryptiques hors programme), sans effets de bord bloquants à l'import (`if __name__ == "__main__":`).
  - `scripts/test_tp.py` : tests `pytest` couvrant les cas nominaux, les cas limites et les valeurs exactes/approchées attendues.

---

## 4. Protocole obligatoire de vérification (`@verifier`)

Avant de marquer une tâche comme validée, `@verifier` DOIT exécuter ces trois contrôles dans le terminal cloud :

### A. Contrôle mathématique formel (SymPy)
Ne pas se fier à une relecture purement textuelle. Pour chaque exemple du cours et chaque exercice corrigé :
- Écrire et exécuter un script temporaire Python utilisant `sympy` (supprimé avant le commit final) pour vérifier indépendamment : dérivées, primitives, limites, racines, factorisations, tableaux de signes, équations de tangentes et valeurs numériques.
- Vérifier systématiquement les ensembles de définition, les valeurs interdites, les cas limites et la validité des équivalences (`\iff` vs `\implies`).

### B. Tests Python
Exécuter depuis le dossier du chapitre :
```bash
python3 -m py_compile scripts/tp_eleve.py scripts/tp_corrige.py
pytest -v scripts/test_tp.py
