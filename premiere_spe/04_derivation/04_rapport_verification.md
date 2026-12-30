# Rapport de vérification — Première Spécialité Mathématiques : Chapitre 04 — Dérivation locale et globale

**Verdict global : VALIDÉ**

- **Dossier audité** : `premiere_spe/04_derivation/`
- **Date de vérification** : 30 décembre 2026
- **Référentiels** : `AGENTS.md`, `preambule.tex`, cadrage ÉTAPE 0 (`#2`) et programme officiel BO de Première Spécialité Mathématiques.
- **Livrables contrôlés** :
  - `01_cours.tex` (9 pages)
  - `02_exercices.tex` (5 pages) et `02_exercices_corriges.tex` (11 pages)
  - `03_tp_python.tex` (4 pages)
  - `scripts/tp_eleve.py`, `scripts/tp_corrige.py`, `scripts/test_tp.py`
  - `web/tp_interactif.html`

---

## 1. Tableau récapitulatif de `check_sequence.py`

Exécution finale post-corrections (`PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_sequence.py premiere_spe/04_derivation`) : **VALIDÉ**.

| Volet | Statut | Synthèse |
|---|---|---|
| Python (syntaxe & pytest) | **OK** | Syntaxe OK sur `tp_eleve.py`, `tp_corrige.py`, `test_tp.py` ; `pytest` : **17/17 tests passés** (`0.08 s`) |
| LuaLaTeX (statique & compilation) | **OK** | 0 package/macro interdit ; compilation 2 passes OK sur les 4 fichiers `.tex` ; **0 erreur, 0 `Overfull \hbox`** |
| HTML / DOM / KaTeX (`web/*.html`) | **OK** | `web/tp_interactif.html` : parsing `lxml.html` OK, 2 SVG vectoriels, 71 formules KaTeX conformes, 0 placeholder résiduel |
| Hygiène Git (artefacts temporaires) | **OK** | Aucun fichier auxiliaire LaTeX (`.aux`, `.log`, `.pdf`, etc.) ni cache Python (`__pycache__`, `.pytest_cache`) |

---

## 2. Bilan détaillé du contrôle mathématique formel (SymPy)

Un contrôle algébrique et numérique indépendant a été exécuté en mémoire avec Python 3.12 et SymPy (aucun script temporaire conservé dans le dépôt) sur l'ensemble des calculs de la séquence (**94 vérifications indépendantes, 100 % exactes**).

### A. Cours (`01_cours.tex`)
- **Activité d'introduction** ($d(t) = 5t^2$ sur $\left[0\,;\,4\right]$) : vitesses moyennes vérifiées ($25$, $22{,}5$ et $20{,}5\text{ m}\cdot\text{s}^{-1}$), taux de variation $\tau(h) = 20 + 5h$, limite $d'(2) = 20$, sécante $(AM_1) : y = 25t - 30$ et tangente $T_2 : y = 20t - 20$.
- **§ I — Dérivation locale** :
  - Exemple $f(x) = x^2 - 3x + 1$ en $a = 2$ : $f(2) = -1$, $f(2+h) = h^2 + h - 1$, $\tau(h) = h + 1$, $f'(2) = 1$, $T_2 : y = x - 3$.
  - Démonstration exigible de l'équation de tangente $T_a : y = f'(a)(x-a) + f(a)$ : exacte.
  - Non-dérivabilité en $0$ de $x \mapsto \sqrt{x}$ ($\tau(h) = \frac{1}{\sqrt{h}} \to +\infty$, demi-tangente verticale) et $x \mapsto |x|$ (limites à droite $+1$ et à gauche $-1$, point anguleux) : exacte.
- **§ II — Fonction dérivée et dérivées usuelles** : tableau complet vérifié (constante, affine, $x^2$, $x^3$, $x^n$ avec $n \in \mathbb{N}^*$, $\frac{1}{x}$ sur $\left]-\infty\,;\,0\right[$ et $\left]0\,;\,+\infty\right[$, $\sqrt{x}$ sur $\left]0\,;\,+\infty\right[$), démonstrations exigibles de $(x^2)' = 2x$ et $(1/x)' = -1/x^2$, exemples $x^5 \mapsto 5x^4$ et $T_4 : y = \frac{1}{4}x + 1$ pour $\sqrt{x}$.
- **§ III — Opérations sur les fonctions dérivables** : démonstrations de $(uv)' = u'v + uv'$, $(1/v)' = -v'/v^2$, $(u/v)' = (u'v - uv')/v^2$ ; exemples vérifiés :
  - $(2x^3 - 5x^2 + 4x - 7)' = 6x^2 - 10x + 4$ ;
  - $\bigl((2x+1)\sqrt{x}\bigr)' = \frac{6x+1}{2\sqrt{x}}$ sur $\left]0\,;\,+\infty\right[$ ;
  - $\left(\frac{3x-1}{x+2}\right)' = \frac{7}{(x+2)^2}$ sur $\left]-\infty\,;\,-2\right[$ et $\left]-2\,;\,+\infty\right[$ ;
  - $\bigl((3x-4)^5\bigr)' = 15(3x-4)^4$ et $\bigl(\sqrt{2x-6}\bigr)' = \frac{1}{\sqrt{2x-6}}$ sur $\left]3\,;\,+\infty\right[$.
- **§ IV — Applications** : contre-exemple $1/x$ sur $\mathbb{R}^*$ ($-1 < 1$ et $f(-1) = -1 < 1 = f(1)$), contre-exemple $x^3$ en $0$ ($f'(0) = 0$ sans changement de signe), étude complète de $f(x) = x^3 - 3x^2 - 9x + 5$ sur $\left[-2\,;\,5\right]$ ($f'(x) = 3(x+1)(x-3)$, valeurs $f(-2)=3$, $f(-1)=10$, $f(3)=-22$, $f(5)=10$, tableau `tkz-tab` et courbe TikZ exacts).

### B. Questions flash (`02_exercices.tex` & `02_exercices_corriges.tex`)
- **QF 1** : $f(x) = \frac{1}{3}x^3 - x^2 + 2$ sur $\left[-1\,;\,3{,}5\right]$, $A(0\,;\,2)$, $B(3\,;\,2)$, $(2\,;\,-1) \in T_3 : y = 3x - 7$ ; valeurs exactes $f(0)=2$, $f'(0)=0$, $f(3)=2$, $f'(3)=3$.
- **QF 2** : $(2x^3 - 5x + 4)' = 6x^2 - 5$, $f'(1) = 1$.
- **QF 3** : $T_2 : y = 4(x - 2) - 3 = 4x - 11$.
- **QF 4** : $g(x) = \sqrt{3x+1}$, $\mathcal{D}_{g'} = \left]-\frac{1}{3}\,;\,+\infty\right[$, $g'(x) = \frac{3}{2\sqrt{3x+1}}$, $g'(5) = \frac{3}{8}$.
- **QF 5** : tableau de signes de $f'$ (`+`, `0` en $1$, `-`, `0` en $4$, `-`) : strictement croissante sur $\left[-3\,;\,1\right]$, strictement décroissante sur $\left[1\,;\,6\right]$, maximum local en $1$, aucun extremum local en $4$ (absence de changement de signe).

### C. Exercices Parcours A, B et C (`02_exercices.tex` & `02_exercices_corriges.tex`)
- **Ex 1** : taux de variation de $x^2 - 3x + 1$ en $2$ ($\tau(h)=h+1$, $f'(2)=1$), de $\frac{2}{x+1}$ en $1$ ($\tau(h)=-\frac{1}{h+2}$, $g'(1)=-\frac{1}{2}$), et non-dérivabilité en $0$ de $|x| + 2x$ (limites à droite $3$ et à gauche $1$).
- **Ex 2** : tangentes $T_1 : y = -x + 3$ et $T_0 : y = 3$ pour $x^3 - 2x^2 + 3$ ; $T_4 : y = \frac{1}{4}x + 1$ pour $\sqrt{x}$ et $B(12\,;\,4) \in T_4$ ; $T_2 : y = -x + 4$ pour $\frac{4}{x}$ (intersections $(4\,;\,0)$ et $(0\,;\,4)$).
- **Ex 3** : ensembles $\mathcal{D}$, $\mathcal{D}'$ et dérivées exacts pour les 6 fonctions :
  $f_1' = -6x^2 + 5x - 4$ ($\mathbb{R}$),
  $f_2' = \frac{3(2x-1)}{2\sqrt{x}}$ ($\mathcal{D}=\left[0\,;\,+\infty\right[$, $\mathcal{D}'=\left]0\,;\,+\infty\right[$),
  $f_3' = \frac{17}{(2x+5)^2}$ ($\mathbb{R}\setminus\{-\frac{5}{2}\}$),
  $f_4' = -\frac{2x}{(x^2+4)^2}$ ($\mathbb{R}$),
  $f_5' = 12(4x-3)^2$ ($\mathbb{R}$),
  $f_6' = -\frac{1}{\sqrt{5-2x}}$ ($\mathcal{D}=\left]-\infty\,;\,\frac{5}{2}\right]$, $\mathcal{D}'=\left]-\infty\,;\,\frac{5}{2}\right[$).
- **Ex 4** : $2x^3 - 3x^2 - 12x + 5$ sur $\left[-3\,;\,4\right]$ ($f'=6(x+1)(x-2)$, valeurs $-40, 12, -15, 37$, distinction locaux/globaux exacte) ; $\frac{x^2+3}{x-1}$ sur $\mathbb{R}\setminus\{1\}$ ($g'=\frac{x^2-2x-3}{(x-1)^2}$, racines $-1$ et $3$, $g(-1)=-2$, $g(3)=6$, contre-exemple $g(0)=-3 < 7=g(2)$).
- **Ex 5** : $x^3 - 3x^2 + 4$ ($f'=3x(x-2)$, extrema $(0\,;\,4)$ et $(2\,;\,0)$, $T_1 : y=-3x+5$, $f(x)-(-3x+5)=(x-1)^3$, tangentes parallèles à $y=9x-2$ en $P(-1\,;\,0)$ avec $T_{-1}:y=9x+9$ et $Q(3\,;\,4)$ avec $T_3:y=9x-23$).
- **Ex 6** : $\frac{4x}{x^2+1}$ ($f'=\frac{4(1-x^2)}{(x^2+1)^2}$, valeurs $-\frac{16}{17}, -2, 2, \frac{16}{17}$, encadrement global rigoureux $-2 \leqslant f(x) \leqslant 2$ sans recourir aux limites à l'infini, $T_0 : y = 4x$, $f(x)-4x = \frac{-4x^3}{x^2+1}$, inéquation $f(x) \geqslant \frac{8}{5} \iff x \in \left[\frac{1}{2}\,;\,2\right]$).
- **Ex 7** : optimisation boîte sans couvercle $V=32\text{ dm}^3$ : $h=\frac{32}{x^2}$, $S(x)=x^2+\frac{128}{x}$, $S'(x)=\frac{2(x-4)(x^2+4x+16)}{x^2}$, $\Delta=-48<0$, minimum en $x=4\text{ dm}$, $h=2\text{ dm}$, $S(4)=48\text{ dm}^2$.
- **Ex 8** : modélisation économique sur $\left[1\,;\,12\right]$ : $C'(x)=3x^2-30x+88$ ($\Delta=-156<0$), $B(x)=-x^3+15x^2-48x-20$, $B'(x)=-3(x-2)(x-8)$, valeurs $B(1)=-54$, $B(2)=-64$, $B(8)=44$, $B(12)=-164$, bénéfice maximal $44\,000\text{ €}$ pour $8$ tonnes, $C'(8)=40$, $B(10)=0$.
- **Ex 9** : système linéaire unique menant à $f(x)=2x^3-9x^2+12x-1$, $f'(x)=6(x-1)(x-2)$, extrema $(1\,;\,4)$ et $(2\,;\,3)$, seconde tangente issue de $A(0\,;\,-1)$ en $a=\frac{9}{4}$ ($f'(\frac{9}{4})=\frac{15}{8}$, $f(\frac{9}{4})=\frac{103}{32}$, $T_{9/4} : y = \frac{15}{8}x - 1$).
- **Ex 10** : famille $f_m(x)=x^3-3mx+2$ : point fixe $I(0\,;\,2)$, $f_m'(x)=3(x^2-m)$, discussion $m \leqslant 0$ (strictement croissante sur $\mathbb{R}$) vs $m > 0$ ($M_m(-\sqrt{m}\,;\,2+2m\sqrt{m})$, $N_m(\sqrt{m}\,;\,2-2m\sqrt{m})$), milieu $I(0\,;\,2)$, appartenance à $\Gamma : y = -2x^3+2$, minimum nul pour $m=1$, tangente $T_1 : y=(3-3m)x$ passant par $O(0\,;\,0)$.

### D. TP Python (`03_tp_python.tex`, `scripts/*.py`, `web/tp_interactif.html`)
- Formules exactes vérifiées pour $d(t)=5t^2$ en $a=2$ ($\tau_d(h)=20+5h$, $\tau_g(h)=20-5h$, $\tau_c(h)=20$, $T_2:y=20t-20$) et $f(x)=x^3-3x+1$ en $a=2$ ($f(2)=3$, $f'(2)=9$, $\tau_d(h)=9+6h+h^2$, $\tau_c(h)=9+h^2$, $T_2:y=9x-15$, sécantes pour $h \in \{1\,;\,0{,}5\,;\,0{,}2\,;\,-1\}$).
- Extrema de $f(x)=x^3-3x+1$ sur $\left]-2\,;\,2\right[$ : maximum local $(-1\,;\,3)$ et minimum local $(1\,;\,-1)$ ; contre-exemple $g(x)=x^3$ renvoyant `[]`.
- Cohérence parfaite entre tous les énoncés de `02_exercices.tex` et les corrigés de `02_exercices_corriges.tex`.

---

## 3. Contrôle pédagogique, conformité BO et lisibilité photocopie

- **Alignement sur le cadrage `#2`** : plan exact I à IV, macros et notations homogènes sur toute la séquence (`\R`, `\Cf`, `\Cg`, `\interff`/`\interoo`/`\interfo`/`\interof`, `\le`/`\ge` = `\leqslant`/`\geqslant`, $\tau(h)$, $T_a$, $\mathcal{D}_f$ vs $\mathcal{D}_{f'}$, `boitecours`, `boitemethode`).
- **Conformité stricte au programme BO de Première Spécialité** :
  - Scan statique et lecture intégrale confirmant l'absence absolue de $\exp$, $\ln$, $\sin$, $\cos$, $\tan$, TVI, convexité, dérivée seconde $f''$, point d'inflexion, `\forall` et `\exists`.
  - Précautions théoriques systématiquement respectées : distinction $\mathcal{D}_f / \mathcal{D}_{f'}$ (notamment pour $\sqrt{\cdot}$), hypothèse d'**intervalle** dans le lien signe de $f'$ / monotonie, nécessité du **changement de signe** de $f'$ pour conclure à un extremum local.
  - Aucune notion utilisée dans les exercices ou le TP qui ne soit définie dans le cours.
- **Photocopie noir & blanc et typographie française** :
  - Les 11 tableaux `tkz-tab` (1 dans le cours, 1 dans les exercices, 9 dans les corrigés) sont strictement noir sur blanc (`\tkzTabColors[color=black, backgroundcolor=white]`), correctement calibrés (`lgt` entre `2.2` et `3.2`) avec doubles barres nettes (`\tkzTabSetup[doubledistance=2pt]`).
  - Les figures TikZ différencient courbes, sécantes et tangentes par les styles de traits (`courbe`, `asymptote`, `tangente`), sans chevauchement d'étiquettes.
  - Virgules décimales protégées par `{,}` en mode mathématique dans l'ensemble des 4 fichiers `.tex` après correction de `03_tp_python.tex`.

---

## 4. Contrôle technique Python, LuaLaTeX et Web

### A. Python (`scripts/`)
- `tp_eleve.py` : squelette syntaxiquement valide (`compile()` OK), balises `# TODO`, bloc `if __name__ == "__main__":` protégé contre `NotImplementedError`.
- `tp_corrige.py` : exécuté directement (`PYTHONDONTWRITEBYTECODE=1 python3 premiere_spe/04_derivation/scripts/tp_corrige.py`) → sortie console propre, exacte et non bloquante. Fonction bonus `tracer_secantes_tangente` testée vers `/tmp` (génération PNG `matplotlib` OK). Tests supplémentaires sur un polynôme de degré 4 ($(x^2-1)^2$) : détection exacte des 3 extrema pour $n=200$ et $n=201$.
- `test_tp.py` : **17/17 tests passés** aussi bien par `python3 premiere_spe/04_derivation/scripts/test_tp.py` que par `pytest` (via `check_sequence.py`).

### B. LuaLaTeX (`*.tex`)
- Double passe `lualatex` isolée en `/tmp` sans erreur sur `01_cours.tex` (9 p.), `02_exercices.tex` (5 p.), `02_exercices_corriges.tex` (11 p.) et `03_tp_python.tex` (4 p.).
- **0 `Overfull \hbox`** (même mineur) et **0 référence indéfinie** sur l'ensemble des 4 documents.

### C. Application web autonome (`web/tp_interactif.html`)
- **Structure & syntaxe** : parsing HTML valide (`lxml.html`), palette Bleu de Prusse & Cobalt respectée, mode responsive mobile/tablette (`@media screen and (max-width: 960px)`) et règle `@media print` présentes ; vérification du bloc `<script>` inline par `node --check` (`returncode = 0`).
- **KaTeX & SVG** : 71 formules KaTeX toutes conformes (aucun `<` ou `>` brut, aucun `^`/`_` sans base vide), 2 figures SVG dont les coordonnées clés ont été recalculées et confirmées exactes ($A(2\,;\,20)$, $M_h$ pour $h \in \{0{,}5\,;\,1\,;\,1{,}5\}$, extrema $(-1\,;\,3)$ et $(1\,;\,-1)$).
- **Cohérence du code Python embarqué** :
  - `STARTER_CODE` est strictement identique à `scripts/tp_eleve.py` (au remplacement `# TODO` → `# A completer` près, imposé par `check_sequence.py`) ;
  - `SOLUTION_CODE` est identique au cœur calculatoire de `scripts/tp_corrige.py` (sans la fonction optionnelle `matplotlib`), compile, s'exécute proprement en `__main__` et passe **10/10 tests** de `TEST_HARNESS` ;
  - `STARTER_CODE` s'exécute proprement face à `TEST_HARNESS` (seul le test 3 sur `ValueError` pour $h \leqslant 0$ passe déjà, les 9 autres échouent proprement sur `NotImplementedError`).

---

## 5. Journal des anomalies détectées et corrigées

Deux anomalies mineures (typographique et graphique) ont été relevées lors de l'audit initial et corrigées immédiatement par les agents responsables, puis re-vérifiées :

1. **`03_tp_python.tex` (`@python`) — Virgules décimales non protégées en mode mathématique** :
   - *Anomalie* : 4 virgules décimales nues (`$M_{1,5}$` L56, `$h = 0,5$` et `$h = 0,2$` L137, `$h = 0,01$` L160) produisaient une espace typographique après la virgule (absence d'`icomma` dans `preambule.tex`).
   - *Correction* : remplacées par `{,}` (`$M_{1{,}5}$`, `$h = 0{,}5$`, `$h = 0{,}2$`, `$h = 0{,}01$`) et recompilées sans erreur ni `Overfull \hbox` (message `#15`).
2. **`02_exercices.tex` (`@exos`) — Domaine de tracé TikZ en Question flash 1** :
   - *Anomalie* : l'énoncé L34 annonçait $f$ « définie et dérivable sur $\left[-1\,;\,3{,}5\right]$ » tandis que le tracé TikZ L52 utilisait `domain=-1.15:3.42` (débordant à gauche de $-1$ et s'arrêtant avant $3{,}5$).
   - *Correction* : tracé aligné sur `domain=-1:3.5` et étiquette $\mathcal{C}_f$ repositionnée proprement à `(3.25,3.7)` sans chevauchement, recompilé en 2 passes sans erreur ni `Overfull \hbox` (message `#14`).

Aucune erreur mathématique ni non-conformité BO n'a été détectée sur l'ensemble de la séquence.

---

## 6. Points mineurs éventuels à arbitrer par l'enseignant

- **Reprise de deux fonctions exemples du cours dans le Parcours A** : l'exercice 1 question 1 ($f(x) = x^2 - 3x + 1$ en $a = 2$) et l'exercice 2 question 2a ($T_4$ pour $g(x) = \sqrt{x}$) reprennent les mêmes expressions que deux exemples rédigés de `01_cours.tex` (§ I.1 et § II.2). En parcours d'automatismes, cela peut être conservé tel quel pour favoriser la mémorisation par réactivation, ou légèrement modifié (par exemple $f(x) = x^2 - 5x + 2$ en $a = 3$ et $T_9$ pour $\sqrt{x}$) si l'enseignant préfère des données inédites.
- **Notation $\tau_c(x_i, h)$ dans le TP Python** : dans la partie 4 de `03_tp_python.tex` (L175) et de `web/tp_interactif.html` (L743), le taux centré en $x_i$ est noté $\tau_c(x_i, h)$ (deux arguments), alors que la partie 1 le note $\tau_c(h)$ à $a$ fixé. La notation reste parfaitement lisible pour des élèves de Première, mais peut être harmonisée en $\tau_{c, x_i}(h)$ si souhaité.
- **Avertissement de police bénin dans `03_tp_python.tex`** : `Latin Modern Mono` ne possède pas de variante grasse (`b/n`), ce qui génère un avertissement de substitution de police sans impact dans le log LuaLaTeX pour `keywordstyle=\bfseries` défini dans `preambule.tex`.
