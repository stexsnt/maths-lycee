"""
TP Python — Première Spécialité Mathématiques
Chapitre 04 : Dérivation locale et globale (squelette élève).

Thème : Approximation numérique du nombre dérivé, convergence des sécantes
vers la tangente, non-dérivabilité en 0 et recherche d'extrema locaux.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Iterable


# ==============================================================================
# Fonctions de référence du chapitre (programme de Première Spécialité)
# ==============================================================================

def d(t: float) -> float:
    """Distance parcourue (en m) de l'activité d'introduction : d(t) = 5t^2."""
    return 5.0 * t**2


def f(x: float) -> float:
    """Fonction polynomiale fil rouge : f(x) = x^3 - 3x + 1."""
    return x**3 - 3.0 * x + 1.0


def f_prime_exacte(x: float) -> float:
    """Fonction dérivée exacte de f : f'(x) = 3x^2 - 3."""
    return 3.0 * x**2 - 3.0


# ==============================================================================
# Partie 1 : Taux de variation à droite, à gauche et centré
# ==============================================================================

def taux_variation_droite(
    func: Callable[[float], float], a: float, h: float
) -> float:
    """Calcule le taux de variation à droite (f(a + h) - f(a)) / h pour h > 0."""
    if h <= 0:
        raise ValueError("Le pas h doit être strictement positif.")
    # TODO : renvoyer (func(a + h) - func(a)) / h
    raise NotImplementedError("Compléter taux_variation_droite.")


def taux_variation_gauche(
    func: Callable[[float], float], a: float, h: float
) -> float:
    """Calcule le taux de variation à gauche (f(a - h) - f(a)) / (-h) pour h > 0."""
    if h <= 0:
        raise ValueError("Le pas h doit être strictement positif.")
    # TODO : renvoyer (func(a) - func(a - h)) / h
    raise NotImplementedError("Compléter taux_variation_gauche.")


def taux_variation_centre(
    func: Callable[[float], float], a: float, h: float
) -> float:
    """Calcule le taux de variation centré (f(a + h) - f(a - h)) / (2h) pour h > 0."""
    if h <= 0:
        raise ValueError("Le pas h doit être strictement positif.")
    # TODO : renvoyer (func(a + h) - func(a - h)) / (2.0 * h)
    raise NotImplementedError("Compléter taux_variation_centre.")


def tableau_convergence(
    func: Callable[[float], float],
    a: float,
    derivee_exacte: float,
    exposants: Iterable[int] = range(1, 9),
) -> list[dict[str, float]]:
    """Compare les erreurs des taux à droite et centré pour h = 10**(-k)."""
    resultats: list[dict[str, float]] = []
    # TODO : pour chaque k dans exposants, calculer h = 10.0 ** (-k),
    # tau_d, tau_c, err_d = abs(tau_d - derivee_exacte), err_c = abs(tau_c - derivee_exacte),
    # puis ajouter le dictionnaire {"k": k, "h": h, "tau_d": tau_d, "err_d": err_d,
    # "tau_c": tau_c, "err_c": err_c} dans resultats.
    raise NotImplementedError("Compléter tableau_convergence.")


# ==============================================================================
# Partie 2 : Sécantes et tangente T_a
# ==============================================================================

def coefficients_secante(
    func: Callable[[float], float], a: float, h: float
) -> tuple[float, float]:
    """Renvoie (m, p) de la sécante (A M_h) : y = m*x + p pour h != 0."""
    if h == 0:
        raise ValueError("Le pas h doit être non nul.")
    # TODO : calculer la pente m et l'ordonnée à l'origine p = func(a) - m * a
    raise NotImplementedError("Compléter coefficients_secante.")


def coefficients_tangente(
    func: Callable[[float], float], a: float, h: float = 1e-6
) -> tuple[float, float]:
    """Renvoie une approximation (m, p) de la tangente T_a : y = m*x + p."""
    if h <= 0:
        raise ValueError("Le pas h doit être strictement positif.")
    # TODO : approcher f'(a) par taux_variation_centre(func, a, h), puis calculer p
    raise NotImplementedError("Compléter coefficients_tangente.")


# ==============================================================================
# Partie 3 : Étude numérique de la non-dérivabilité en 0 (|x| et sqrt(x))
# ==============================================================================

def etudier_non_derivabilite_zero(
    exposants: Iterable[int] = range(1, 7),
) -> dict[str, list[tuple[float, float]]]:
    """Étudie les taux de variation en a = 0 pour x |-> |x| et x |-> sqrt(x)."""
    # TODO : construire et renvoyer un dictionnaire avec les clés :
    # "abs_droite", "abs_gauche", "abs_centre", "sqrt_droite",
    # chacune associée à la liste des couples (h, taux) pour h = 10**(-k).
    raise NotImplementedError("Compléter etudier_non_derivabilite_zero.")


# ==============================================================================
# Partie 4 : Détection d'extrema locaux par changement de signe de f'
# ==============================================================================

def detecter_extrema_locaux(
    func: Callable[[float], float],
    a: float,
    b: float,
    n: int = 200,
    h: float = 1e-5,
    tol: float = 1e-7,
) -> list[tuple[float, float, str]]:
    """
    Détecte les extrema locaux de func sur ]a ; b[ par balayage en n pas
    et affinement par dichotomie sur le changement de signe de la dérivée approchée.

    Renvoie une liste de triplets (x0, func(x0), nature) où nature vaut
    "maximum" ou "minimum".
    """
    if a >= b:
        raise ValueError("Il faut a < b.")
    if n < 2:
        raise ValueError("Le nombre de subdivisions n doit être au moins égal à 2.")
    if h <= 0 or tol <= 0:
        raise ValueError("Les paramètres h et tol doivent être strictement positifs.")
    # TODO :
    # 1. Construire les abscisses x_i = a + i * (b - a) / n pour i = 0..n
    #    et les dérivées approchées d_i = taux_variation_centre(func, x_i, h).
    # 2. Repérer chaque changement de signe strict (+ vers - : "maximum",
    #    - vers + : "minimum") et affiner x0 par dichotomie jusqu'à largeur <= tol.
    # 3. Gérer le cas d'un nœud intérieur où d_i == 0 avec d_{i-1} et d_{i+1}
    #    de signes contraires (sans compter un point sans changement de signe).
    raise NotImplementedError("Compléter detecter_extrema_locaux.")


if __name__ == "__main__":
    print("=== TP Python — Chapitre 04 : Dérivation (squelette élève) ===")
    try:
        print("Test rapide sur d(t) = 5t^2 en t = 2 (attendu : 20) :")
        print("  tau_d(1e-3) =", taux_variation_droite(d, 2.0, 1e-3))
        print("  tau_c(1e-3) =", taux_variation_centre(d, 2.0, 1e-3))
        print("Extrema locaux de f sur ]-2 ; 2[ :", detecter_extrema_locaux(f, -2.0, 2.0))
    except NotImplementedError as err:
        print(f"Fonction non encore complétée : {err}")
        print("Complétez les blocs # TODO puis lancez pytest scripts/test_tp.py.")
