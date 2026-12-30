"""TP Python — Première Spécialité Mathématiques (Chapitre 04 : Dérivation).

Thème : De la droite sécante à la tangente — et un problème d'optimisation.
Squelette élève à compléter aux emplacements marqués `# TODO`.
"""

from __future__ import annotations

from collections.abc import Callable
import matplotlib.pyplot as plt


# ==============================================================================
# Partie A — De la droite sécante à la tangente
# ==============================================================================

def f_carre(x: float) -> float:
    """Retourne l'image de x par la fonction carré x -> x^2."""
    return x ** 2


def f_abs(x: float) -> float:
    """Retourne l'image de x par la fonction valeur absolue x -> |x|."""
    return abs(x)


def taux_variation(f: Callable[[float], float], a: float, h: float) -> float:
    """Calcule le taux de variation (f(a + h) - f(a)) / h pour h != 0."""
    # TODO 1 : lever ValueError si h == 0, puis retourner (f(a + h) - f(a)) / h
    raise NotImplementedError("Compléter taux_variation")


def ordonnee_secante(
    f: Callable[[float], float], a: float, h: float, x: float
) -> float:
    """Calcule l'ordonnée du point d'abscisse x sur la sécante (A M_h)."""
    # TODO 2 : utiliser taux_variation(f, a, h) pour calculer
    #          tau(h) * (x - a) + f(a)
    raise NotImplementedError("Compléter ordonnee_secante")


def tracer_secantes_carre(
    a: float = 1.0,
    liste_h: list[float] | None = None,
    chemin_sortie: str | None = None,
    afficher: bool = True,
):
    """Trace f(x) = x^2, une suite de sécantes en a et la tangente T_a en N&B."""
    if liste_h is None:
        liste_h = [2.0, 1.0, 0.5, 0.1]

    fig, ax = plt.subplots(figsize=(7.5, 5.0))
    xs = [-0.5 + k * 4.0 / 200 for k in range(201)]
    ys = [f_carre(x) for x in xs]
    ax.plot(xs, ys, color="black", linestyle="-", linewidth=2.0, label="Courbe de $f(x)=x^2$")

    # TODO 3 : pour chaque h de liste_h, tracer la sécante (A M_h) sur xs
    #          avec un style de trait distinct (lisible en noir et blanc)
    #          et placer le point M_h(a + h, f(a + h)).
    # TODO 4 : tracer la tangente T_a d'équation y = 2a(x - a) + a^2
    #          et placer le point A(a, f(a)).

    ax.set_xlim(-0.5, 3.5)
    ax.set_ylim(-1.0, 9.5)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title("Suite de sécantes se rapprochant de la tangente en $a = 1$")
    ax.grid(True, linestyle=":", linewidth=0.6, color="0.7")
    ax.legend()

    if chemin_sortie:
        fig.savefig(chemin_sortie, dpi=150, bbox_inches="tight")
    if afficher:
        plt.show()
    return fig, ax


def tracer_secantes_abs(
    liste_h: list[float] | None = None,
    chemin_sortie: str | None = None,
    afficher: bool = True,
):
    """Observe les sécantes en a = 0 pour la fonction valeur absolue f(x) = |x|."""
    if liste_h is None:
        liste_h = [1.5, 0.5, -0.5, -1.5]

    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    xs = [-2.0 + k * 4.0 / 200 for k in range(201)]
    ys = [f_abs(x) for x in xs]
    ax.plot(xs, ys, color="black", linestyle="-", linewidth=2.0, label="Courbe de $f(x)=|x|$")

    # TODO 5 : calculer taux_variation(f_abs, 0.0, h) pour chaque h de liste_h,
    #          tracer les sécantes à droite (h > 0) et à gauche (h < 0)
    #          avec des styles de trait distincts en noir et blanc.

    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-0.5, 2.2)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title("Sécantes en $a = 0$ pour $f(x) = |x|$ : pas de tangente unique")
    ax.grid(True, linestyle=":", linewidth=0.6, color="0.7")
    ax.legend()

    if chemin_sortie:
        fig.savefig(chemin_sortie, dpi=150, bbox_inches="tight")
    if afficher:
        plt.show()
    return fig, ax


# ==============================================================================
# Partie B — Problème d'optimisation : la boîte sans couvercle
# ==============================================================================

def volume_boite(x: float) -> float:
    """Calcule le volume V(x) = x * (20 - 2x)^2 (en cm^3) pour x dans [0 ; 10]."""
    # TODO 6 : lever ValueError si x < 0 ou x > 10, puis retourner x * (20 - 2*x)**2
    raise NotImplementedError("Compléter volume_boite")


def derivee_volume(x: float) -> float:
    """Calcule la dérivée V'(x) = 12x^2 - 160x + 400."""
    # TODO 7 : retourner l'expression de V'(x) établie dans le cours
    raise NotImplementedError("Compléter derivee_volume")


def balayer_maximum(
    f: Callable[[float], float], a: float, b: float, n: int
) -> tuple[float, float]:
    """Estime le maximum de f sur [a ; b] par balayage régulier de n subdivisions.

    Retourne le couple (x_max, y_max) obtenu sur les n + 1 points réguliers.
    """
    # TODO 8 : vérifier que a < b et n > 0 (sinon lever ValueError),
    #          puis parcourir x_k = a + k * (b - a) / n pour k = 0..n
    #          en mémorisant la plus grande valeur rencontrée.
    raise NotImplementedError("Compléter balayer_maximum")


def tracer_volume_et_derivee(
    n: int = 400,
    chemin_sortie: str | None = None,
    afficher: bool = True,
):
    """Trace V(x) et V'(x) sur [0 ; 10] en noir et blanc pour relier maximum et signe."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.5, 6.5), sharex=True)

    # TODO 9 : calculer les listes xs, ys_v = [volume_boite(x) ...],
    #          ys_dv = [derivee_volume(x) ...], estimer le maximum avec
    #          balayer_maximum(volume_boite, 0.0, 10.0, n), puis tracer V et V'
    #          avec des styles de trait lisibles en noir et blanc.

    ax1.set_ylabel("Volume $V(x)$ (cm$^3$)")
    ax1.set_title("Optimisation du volume de la boîte et signe de $V'(x)$")
    ax1.grid(True, linestyle=":", linewidth=0.6, color="0.7")

    ax2.set_xlabel("Côté du carré découpé $x$ (cm)")
    ax2.set_ylabel("Dérivée $V'(x)$")
    ax2.grid(True, linestyle=":", linewidth=0.6, color="0.7")

    if chemin_sortie:
        fig.savefig(chemin_sortie, dpi=150, bbox_inches="tight")
    if afficher:
        plt.show()
    return fig, (ax1, ax2)


if __name__ == "__main__":
    print("TP Python — Compléter les fonctions marquées # TODO puis exécuter ce script.")
    # Exemple d'essais à décommenter une fois les fonctions complétées :
    # for h in [2.0, 1.0, 0.5, 0.1, 0.01]:
    #     print(f"h = {h:>5} -> tau(h) = {taux_variation(f_carre, 1.0, h):.4f}")
    # tracer_secantes_carre(a=1.0)
    # tracer_secantes_abs()
    # x_m, v_m = balayer_maximum(volume_boite, 0.0, 10.0, 1000)
    # print(f"Maximum estimé : x ≈ {x_m:.3f} cm, V(x) ≈ {v_m:.2f} cm^3")
    # tracer_volume_et_derivee()
