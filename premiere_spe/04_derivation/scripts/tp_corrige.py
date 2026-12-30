"""
TP Python — Première Spécialité Mathématiques
Chapitre 04 : Dérivation locale et globale (corrigé complet).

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
    return (func(a + h) - func(a)) / h


def taux_variation_gauche(
    func: Callable[[float], float], a: float, h: float
) -> float:
    """Calcule le taux de variation à gauche (f(a - h) - f(a)) / (-h) pour h > 0."""
    if h <= 0:
        raise ValueError("Le pas h doit être strictement positif.")
    return (func(a) - func(a - h)) / h


def taux_variation_centre(
    func: Callable[[float], float], a: float, h: float
) -> float:
    """Calcule le taux de variation centré (f(a + h) - f(a - h)) / (2h) pour h > 0."""
    if h <= 0:
        raise ValueError("Le pas h doit être strictement positif.")
    return (func(a + h) - func(a - h)) / (2.0 * h)


def tableau_convergence(
    func: Callable[[float], float],
    a: float,
    derivee_exacte: float,
    exposants: Iterable[int] = range(1, 9),
) -> list[dict[str, float]]:
    """Compare les erreurs des taux à droite et centré pour h = 10**(-k)."""
    resultats: list[dict[str, float]] = []
    for k in exposants:
        h = 10.0 ** (-k)
        td = taux_variation_droite(func, a, h)
        tc = taux_variation_centre(func, a, h)
        resultats.append(
            {
                "k": float(k),
                "h": h,
                "tau_d": td,
                "err_d": abs(td - derivee_exacte),
                "tau_c": tc,
                "err_c": abs(tc - derivee_exacte),
            }
        )
    return resultats


# ==============================================================================
# Partie 2 : Sécantes et tangente T_a
# ==============================================================================

def coefficients_secante(
    func: Callable[[float], float], a: float, h: float
) -> tuple[float, float]:
    """Renvoie (m, p) de la sécante (A M_h) : y = m*x + p pour h != 0."""
    if h == 0:
        raise ValueError("Le pas h doit être non nul.")
    m = (func(a + h) - func(a)) / h
    p = func(a) - m * a
    return (m, p)


def coefficients_tangente(
    func: Callable[[float], float], a: float, h: float = 1e-6
) -> tuple[float, float]:
    """Renvoie une approximation (m, p) de la tangente T_a : y = m*x + p."""
    if h <= 0:
        raise ValueError("Le pas h doit être strictement positif.")
    m = taux_variation_centre(func, a, h)
    p = func(a) - m * a
    return (m, p)


# ==============================================================================
# Partie 3 : Étude numérique de la non-dérivabilité en 0 (|x| et sqrt(x))
# ==============================================================================

def etudier_non_derivabilite_zero(
    exposants: Iterable[int] = range(1, 7),
) -> dict[str, list[tuple[float, float]]]:
    """Étudie les taux de variation en a = 0 pour x |-> |x| et x |-> sqrt(x)."""
    abs_droite: list[tuple[float, float]] = []
    abs_gauche: list[tuple[float, float]] = []
    abs_centre: list[tuple[float, float]] = []
    sqrt_droite: list[tuple[float, float]] = []

    for k in exposants:
        h = 10.0 ** (-k)
        abs_droite.append((h, taux_variation_droite(abs, 0.0, h)))
        abs_gauche.append((h, taux_variation_gauche(abs, 0.0, h)))
        abs_centre.append((h, taux_variation_centre(abs, 0.0, h)))
        sqrt_droite.append((h, taux_variation_droite(math.sqrt, 0.0, h)))

    return {
        "abs_droite": abs_droite,
        "abs_gauche": abs_gauche,
        "abs_centre": abs_centre,
        "sqrt_droite": sqrt_droite,
    }


# ==============================================================================
# Partie 4 : Détection d'extrema locaux par changement de signe de f'
# ==============================================================================

def _affiner_zero_dichotomie(
    func: Callable[[float], float],
    gauche: float,
    droite: float,
    d_gauche: float,
    h: float,
    tol: float,
) -> float:
    """Affine par dichotomie un changement de signe de taux_variation_centre."""
    while droite - gauche > tol:
        milieu = 0.5 * (gauche + droite)
        if milieu == gauche or milieu == droite:
            break
        d_milieu = taux_variation_centre(func, milieu, h)
        if d_milieu == 0.0:
            return milieu
        if (d_gauche > 0 and d_milieu > 0) or (d_gauche < 0 and d_milieu < 0):
            gauche = milieu
            d_gauche = d_milieu
        else:
            droite = milieu
    return 0.5 * (gauche + droite)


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

    pas = (b - a) / n
    xs = [a + i * pas for i in range(n + 1)]
    ds = [taux_variation_centre(func, x, h) for x in xs]

    extrema: list[tuple[float, float, str]] = []
    for i in range(n):
        if ds[i] > 0.0 and ds[i + 1] < 0.0:
            x0 = _affiner_zero_dichotomie(func, xs[i], xs[i + 1], ds[i], h, tol)
            extrema.append((x0, func(x0), "maximum"))
        elif ds[i] < 0.0 and ds[i + 1] > 0.0:
            x0 = _affiner_zero_dichotomie(func, xs[i], xs[i + 1], ds[i], h, tol)
            extrema.append((x0, func(x0), "minimum"))
        elif ds[i] == 0.0 and i > 0:
            if ds[i - 1] > 0.0 and ds[i + 1] < 0.0:
                extrema.append((xs[i], func(xs[i]), "maximum"))
            elif ds[i - 1] < 0.0 and ds[i + 1] > 0.0:
                extrema.append((xs[i], func(xs[i]), "minimum"))

    return extrema


# ==============================================================================
# Bonus graphique optionnel (matplotlib, non bloquant si chemin_image fourni)
# ==============================================================================

def tracer_secantes_tangente(
    func: Callable[[float], float],
    a: float,
    valeurs_h: Iterable[float] = (1.0, 0.5, 0.2),
    fenetre: tuple[float, float] = (0.0, 3.5),
    chemin_image: str | None = None,
) -> None:
    """Trace la courbe, des sécantes (A M_h) et la tangente T_a avec matplotlib."""
    import matplotlib

    if chemin_image is not None:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    x_min, x_max = fenetre
    nb_pts = 300
    xs = [x_min + i * (x_max - x_min) / (nb_pts - 1) for i in range(nb_pts)]
    ys = [func(x) for x in xs]

    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    ax.plot(xs, ys, color="#0f172a", linewidth=2.2, label="Courbe représentative")

    styles = [(":", "#64748b"), ("--", "#3b82f6"), ("-.", "#1d4ed8")]
    for idx, hv in enumerate(valeurs_h):
        m_s, p_s = coefficients_secante(func, a, hv)
        ls, col = styles[idx % len(styles)]
        ax.plot(
            xs,
            [m_s * x + p_s for x in xs],
            linestyle=ls,
            color=col,
            linewidth=1.4,
            label=f"Sécante h = {hv:g} (m = {m_s:.2f})",
        )
        ax.scatter([a + hv], [func(a + hv)], color=col, s=30, zorder=4)

    m_t, p_t = coefficients_tangente(func, a)
    ax.plot(
        xs,
        [m_t * x + p_t for x in xs],
        color="#d97706",
        linewidth=2.2,
        label=f"Tangente T_{a:g} (y = {m_t:.2f}x + {p_t:+.2f})",
    )
    ax.scatter([a], [func(a)], color="#d97706", s=55, zorder=5)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title(f"Convergence des sécantes vers la tangente en a = {a:g}")
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(fontsize=8.5)
    fig.tight_layout()

    if chemin_image is not None:
        fig.savefig(chemin_image, dpi=150)
        plt.close(fig)
    else:
        plt.show()


# ==============================================================================
# Programme principal (résumé numérique propre dans le terminal)
# ==============================================================================

if __name__ == "__main__":
    print("=== TP Python — Chapitre 04 : Dérivation locale et globale ===\n")

    # 1. Activité d'introduction : d(t) = 5t^2 en t = 2
    print("1) Activité d'introduction : d(t) = 5t^2 en a = 2 (d'(2) = 20)")
    for k in (1, 2, 3, 4):
        hv = 10.0 ** (-k)
        td = taux_variation_droite(d, 2.0, hv)
        tc = taux_variation_centre(d, 2.0, hv)
        print(f"   h = 1e-{k} | tau_d = {td:10.6f} | tau_c = {tc:10.6f}")

    # 2. Tableau de convergence sur f(x) = x^3 - 3x + 1 en a = 2 (f'(2) = 9)
    print("\n2) Convergence sur f(x) = x^3 - 3x + 1 en a = 2 (f'(2) = 9)")
    print("   k |    h    |    tau_d    |   err_d    |    tau_c    |   err_c")
    print("   --+---------+-------------+------------+-------------+-----------")
    for ligne in tableau_convergence(f, 2.0, f_prime_exacte(2.0), range(1, 9)):
        print(
            f"   {int(ligne['k'])} | 1e-{int(ligne['k']):<4} | "
            f"{ligne['tau_d']:11.8f} | {ligne['err_d']:10.2e} | "
            f"{ligne['tau_c']:11.8f} | {ligne['err_c']:10.2e}"
        )

    # 3. Sécantes et tangente T_2
    print("\n3) Sécantes (A M_h) vers la tangente T_2 pour f en a = 2")
    for hv in (1.0, 0.5, 0.2):
        ms, ps = coefficients_secante(f, 2.0, hv)
        print(f"   h = {hv:3.1f} -> y = {ms:6.2f}x {ps:+7.2f}")
    mt, pt = coefficients_tangente(f, 2.0)
    print(f"   Tangente T_2 approchée -> y = {mt:.6f}x {pt:+.6f} (exacte : y = 9x - 15)")

    # 4. Non-dérivabilité en 0
    print("\n4) Comportement en a = 0 pour |x| et sqrt(x)")
    etude = etudier_non_derivabilite_zero(range(1, 7))
    for idx in range(len(etude["abs_droite"])):
        hv, ad = etude["abs_droite"][idx]
        _, ag = etude["abs_gauche"][idx]
        _, ac = etude["abs_centre"][idx]
        _, sd = etude["sqrt_droite"][idx]
        print(
            f"   h = {hv:.0e} | |x| : tau_d={ad:+.1f}, tau_g={ag:+.1f}, "
            f"tau_c={ac:+.1f} | sqrt(x) : tau_d={sd:8.2f}"
        )

    # 5. Extrema locaux
    print("\n5) Détection des extrema locaux sur ]-2 ; 2[")
    for x0, y0, nat in detecter_extrema_locaux(f, -2.0, 2.0):
        print(f"   f(x) = x^3 - 3x + 1 -> {nat} local en x0 ≈ {x0:+.6f}, f(x0) ≈ {y0:+.6f}")
    ext_cube = detecter_extrema_locaux(lambda x: x**3, -2.0, 2.0)
    print(f"   Contre-exemple g(x) = x^3 sur ]-2 ; 2[ -> {ext_cube} (aucun extremum)")
