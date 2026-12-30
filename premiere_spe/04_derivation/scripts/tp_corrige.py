"""Corrigé du TP Python — Première Spécialité Mathématiques (Chapitre 04 : Dérivation).

Thème : De la droite sécante à la tangente — et un problème d'optimisation.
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
    if h == 0:
        raise ValueError("Le pas h doit être non nul.")
    return (f(a + h) - f(a)) / h


def ordonnee_secante(
    f: Callable[[float], float], a: float, h: float, x: float
) -> float:
    """Calcule l'ordonnée du point d'abscisse x sur la sécante (A M_h)."""
    pente = taux_variation(f, a, h)
    return pente * (x - a) + f(a)


def tracer_secantes_carre(
    a: float = 1.0,
    liste_h: list[float] | None = None,
    chemin_sortie: str | None = None,
    afficher: bool = False,
):
    """Trace f(x) = x^2, une suite de sécantes en a et la tangente T_a en N&B."""
    if liste_h is None:
        liste_h = [2.0, 1.0, 0.5, 0.1]

    fig, ax = plt.subplots(figsize=(7.5, 5.0))
    xs = [-0.5 + k * 4.0 / 200 for k in range(201)]
    ys = [f_carre(x) for x in xs]

    ax.plot(
        xs,
        ys,
        color="black",
        linestyle="-",
        linewidth=2.2,
        label=r"Courbe $\mathcal{C}_f$ ($f(x)=x^2$)",
    )

    styles = [":", "-.", "--", (0, (5, 2, 1, 2))]
    niveaux_gris = ["0.55", "0.40", "0.25", "0.15"]
    marqueurs = ["s", "^", "D", "v"]

    for idx, h in enumerate(liste_h):
        pente = taux_variation(f_carre, a, h)
        ys_sec = [ordonnee_secante(f_carre, a, h, x) for x in xs]
        style = styles[idx % len(styles)]
        gris = niveaux_gris[idx % len(niveaux_gris)]
        marqueur = marqueurs[idx % len(marqueurs)]

        ax.plot(
            xs,
            ys_sec,
            color=gris,
            linestyle=style,
            linewidth=1.3,
            label=f"Sécante $h = {h:g}$ (pente {pente:.2f})",
        )
        ax.scatter(
            [a + h],
            [f_carre(a + h)],
            color="white",
            edgecolor="black",
            marker=marqueur,
            s=36,
            zorder=4,
        )

    # Tangente exacte T_a : y = 2a(x - a) + a^2
    pente_tangente = 2.0 * a
    ys_tan = [pente_tangente * (x - a) + f_carre(a) for x in xs]
    ax.plot(
        xs,
        ys_tan,
        color="black",
        linestyle=(0, (8, 3)),
        linewidth=1.8,
        label=f"Tangente $T_{{{a:g}}}$ (pente {pente_tangente:g})",
    )
    ax.scatter([a], [f_carre(a)], color="black", marker="o", s=48, zorder=5, label=f"Point $A({a:g}\\,;\\,{f_carre(a):g})$")

    ax.axhline(0.0, color="0.4", linewidth=0.8)
    ax.axvline(0.0, color="0.4", linewidth=0.8)
    ax.set_xlim(-0.5, 3.5)
    ax.set_ylim(-1.5, 9.5)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title(f"Convergence des sécantes vers la tangente en $a = {a:g}$")
    ax.grid(True, linestyle=":", linewidth=0.6, color="0.75")
    ax.legend(loc="upper left", frameon=True, edgecolor="black", facecolor="white", fontsize=8.5)

    if chemin_sortie:
        fig.savefig(chemin_sortie, dpi=150, bbox_inches="tight")
    if afficher:
        plt.show()
    return fig, ax


def tracer_secantes_abs(
    liste_h: list[float] | None = None,
    chemin_sortie: str | None = None,
    afficher: bool = False,
):
    """Trace f(x) = |x| et les sécantes en a = 0 pour h > 0 et h < 0 en N&B."""
    if liste_h is None:
        liste_h = [1.5, 0.5, -0.5, -1.5]

    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    xs = [-2.0 + k * 4.0 / 200 for k in range(201)]
    ys = [f_abs(x) for x in xs]

    ax.plot(
        xs,
        ys,
        color="black",
        linestyle="-",
        linewidth=2.2,
        label=r"Courbe de $f(x)=|x|$",
    )

    droite_tracee = False
    gauche_tracee = False
    for h in liste_h:
        pente = taux_variation(f_abs, 0.0, h)
        ys_sec = [ordonnee_secante(f_abs, 0.0, h, x) for x in xs]
        if h > 0:
            etiquette = f"Sécantes pour $h > 0$ (pente {pente:+.0f})" if not droite_tracee else None
            droite_tracee = True
            ax.plot(xs, ys_sec, color="black", linestyle="--", linewidth=1.4, label=etiquette)
            ax.scatter([h], [f_abs(h)], color="white", edgecolor="black", marker="s", s=40, zorder=4)
        else:
            etiquette = f"Sécantes pour $h < 0$ (pente {pente:+.0f})" if not gauche_tracee else None
            gauche_tracee = True
            ax.plot(xs, ys_sec, color="0.35", linestyle=":", linewidth=1.7, label=etiquette)
            ax.scatter([h], [f_abs(h)], color="0.35", edgecolor="black", marker="^", s=44, zorder=4)

    ax.scatter([0.0], [0.0], color="black", marker="o", s=50, zorder=5, label="Point anguleux $O(0\\,;\\,0)$")
    ax.axhline(0.0, color="0.4", linewidth=0.8)
    ax.axvline(0.0, color="0.4", linewidth=0.8)
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-0.6, 2.2)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_title("Sécantes en $a = 0$ pour $f(x) = |x|$ : limites à gauche ($-1$) et à droite ($+1$) distinctes")
    ax.grid(True, linestyle=":", linewidth=0.6, color="0.75")
    ax.legend(loc="upper center", frameon=True, edgecolor="black", facecolor="white", fontsize=8.5)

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
    if x < 0.0 or x > 10.0:
        raise ValueError("x doit appartenir à l'intervalle [0 ; 10].")
    return x * (20.0 - 2.0 * x) ** 2


def derivee_volume(x: float) -> float:
    """Calcule la dérivée V'(x) = 12x^2 - 160x + 400."""
    return 12.0 * x ** 2 - 160.0 * x + 400.0


def balayer_maximum(
    f: Callable[[float], float], a: float, b: float, n: int
) -> tuple[float, float]:
    """Estime le maximum de f sur [a ; b] par balayage régulier de n subdivisions.

    Parcourt x_k = a + k * (b - a) / n pour k = 0, 1, ..., n et retourne (x_max, y_max).
    """
    if a >= b:
        raise ValueError("Il faut vérifier a < b.")
    if n <= 0:
        raise ValueError("Le nombre de subdivisions n doit être strictement positif.")

    pas = (b - a) / n
    x_max = a
    y_max = f(a)

    for k in range(1, n + 1):
        xk = a + k * pas
        if k == n:
            xk = b  # évite un léger dépassement dû aux arrondis flottants
        yk = f(xk)
        if yk > y_max:
            x_max = xk
            y_max = yk

    return x_max, y_max


def tracer_volume_et_derivee(
    n: int = 400,
    chemin_sortie: str | None = None,
    afficher: bool = False,
):
    """Trace V(x) et V'(x) sur [0 ; 10] en noir et blanc pour relier maximum et signe."""
    if n <= 0:
        raise ValueError("Le nombre de subdivisions n doit être strictement positif.")

    xs = [10.0 * k / n for k in range(n + 1)]
    ys_v = [volume_boite(x) for x in xs]
    ys_dv = [derivee_volume(x) for x in xs]
    x_est, v_est = balayer_maximum(volume_boite, 0.0, 10.0, n)
    x_exact = 10.0 / 3.0

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.5, 6.5), sharex=True)

    # Graphique supérieur : volume V(x)
    ax1.plot(xs, ys_v, color="black", linestyle="-", linewidth=2.0, label="Volume $V(x)=x(20-2x)^2$")
    ax1.hlines(v_est, x_est - 1.4, x_est + 1.4, color="black", linestyle="--", linewidth=1.4, label="Tangente horizontale au sommet")
    ax1.axvline(x_exact, color="0.35", linestyle=":", linewidth=1.2)
    ax1.scatter([x_est], [v_est], color="black", marker="o", s=45, zorder=5, label=f"Maximum estimé ({x_est:.2f} cm ; {v_est:.1f} cm$^3$)")
    ax1.set_ylabel("Volume $V(x)$ (cm$^3$)")
    ax1.set_ylim(-20.0, 680.0)
    ax1.set_title("Optimisation du volume de la boîte et lien avec le signe de $V'(x)$")
    ax1.grid(True, linestyle=":", linewidth=0.6, color="0.75")
    ax1.legend(loc="upper right", frameon=True, edgecolor="black", facecolor="white", fontsize=8.5)

    # Graphique inférieur : dérivée V'(x)
    ax2.plot(xs, ys_dv, color="black", linestyle="-.", linewidth=1.9, label="Dérivée $V'(x)=12x^2-160x+400$")
    ax2.axhline(0.0, color="0.3", linestyle="-", linewidth=1.0)
    ax2.axvline(x_exact, color="0.35", linestyle=":", linewidth=1.2, label=r"$x = \frac{10}{3} \approx 3,33$ cm ($V'(x)=0$)")
    ax2.scatter([x_exact], [0.0], color="white", edgecolor="black", marker="o", s=50, zorder=5)
    ax2.text(1.5, 170.0, "$V'(x) > 0$\n($V$ croissante)", ha="center", fontsize=9)
    ax2.text(6.6, -110.0, "$V'(x) < 0$\n($V$ décroissante)", ha="center", fontsize=9)
    ax2.set_xlim(0.0, 10.0)
    ax2.set_xlabel("Côté du carré découpé $x$ (cm)")
    ax2.set_ylabel("Dérivée $V'(x)$")
    ax2.grid(True, linestyle=":", linewidth=0.6, color="0.75")
    ax2.legend(loc="upper right", frameon=True, edgecolor="black", facecolor="white", fontsize=8.5)

    fig.tight_layout()
    if chemin_sortie:
        fig.savefig(chemin_sortie, dpi=150, bbox_inches="tight")
    if afficher:
        plt.show()
    return fig, (ax1, ax2)


if __name__ == "__main__":
    print("=== Partie A : Taux de variation de f(x) = x^2 en a = 1 ===")
    for h_val in [2.0, 1.0, 0.5, 0.1, 0.01, 0.001]:
        tau = taux_variation(f_carre, 1.0, h_val)
        print(f"  h = {h_val:<7g} -> tau(h) = {tau:.6f}  (valeur exacte f'(1) = 2)")

    print("\n=== Partie A : Taux de variation de f(x) = |x| en a = 0 ===")
    for h_val in [1.0, 0.1, 0.001, -0.001, -0.1, -1.0]:
        tau = taux_variation(f_abs, 0.0, h_val)
        print(f"  h = {h_val:+7g} -> tau(h) = {tau:+.1f}")

    print("\n=== Partie B : Optimisation de la boîte sans couvercle ===")
    for n_sub in [10, 100, 1000, 10000]:
        x_m, v_m = balayer_maximum(volume_boite, 0.0, 10.0, n_sub)
        print(
            f"  n = {n_sub:<5d} (pas = {10.0 / n_sub:<6g}) -> "
            f"x_max ≈ {x_m:.4f} cm, V(x_max) ≈ {v_m:.4f} cm^3, V'(x_max) ≈ {derivee_volume(x_m):+.4f}"
        )

    x_exact = 10.0 / 3.0
    v_exact = 16000.0 / 27.0
    print(f"  Valeur exacte : x = 10/3 ≈ {x_exact:.6f} cm, V(10/3) = 16000/27 ≈ {v_exact:.6f} cm^3")
