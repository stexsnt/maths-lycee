"""Tests automatiques (pytest) pour le TP Python — Chapitre 04 : Dérivation."""

from __future__ import annotations

import math
from pathlib import Path
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pytest

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import tp_corrige as tp


# ==============================================================================
# Partie A — Taux de variation, sécantes et non-dérivabilité de |x| en 0
# ==============================================================================

def test_taux_variation_carre_valeurs_exactes():
    """Pour f(x) = x^2 en a = 1, tau(h) = 2 + h."""
    for h in [2.0, 1.0, 0.5, 0.1, 0.01, -0.5, -0.1]:
        assert tp.taux_variation(tp.f_carre, 1.0, h) == pytest.approx(2.0 + h, rel=1e-12)


def test_taux_variation_carre_convergence_vers_nombre_derive():
    """Lorsque h -> 0, le taux de variation de x^2 en a tend vers 2a."""
    for a in [-3.0, 0.0, 1.0, 2.5]:
        tau = tp.taux_variation(tp.f_carre, a, 1e-6)
        assert tau == pytest.approx(2.0 * a, abs=1e-5)


def test_taux_variation_h_nul_leve_erreur():
    """Un pas h = 0 doit lever ValueError (division par zéro interdite)."""
    with pytest.raises(ValueError):
        tp.taux_variation(tp.f_carre, 1.0, 0.0)


def test_taux_variation_valeur_absolue_en_zero():
    """Pour |x| en 0 : +1 à droite (h > 0) et -1 à gauche (h < 0)."""
    for h in [2.0, 0.5, 1e-4]:
        assert tp.taux_variation(tp.f_abs, 0.0, h) == pytest.approx(1.0)
    for h in [-2.0, -0.5, -1e-4]:
        assert tp.taux_variation(tp.f_abs, 0.0, h) == pytest.approx(-1.0)


def test_ordonnee_secante_passe_par_A_et_Mh():
    """La sécante (A M_h) passe exactement par A(a, f(a)) et M_h(a + h, f(a + h))."""
    a, h = 1.0, 0.5
    assert tp.ordonnee_secante(tp.f_carre, a, h, a) == pytest.approx(tp.f_carre(a))
    assert tp.ordonnee_secante(tp.f_carre, a, h, a + h) == pytest.approx(tp.f_carre(a + h))
    # Pour x^2 en a = 1 et h = 0.5 : pente = 2.5, donc y(3) = 2.5*(3 - 1) + 1 = 6
    assert tp.ordonnee_secante(tp.f_carre, a, h, 3.0) == pytest.approx(6.0)


def test_figures_partie_a_generation_et_export(tmp_path: Path):
    """Les deux figures matplotlib de la Partie A se génèrent et s'exportent sans erreur."""
    out_carre = tmp_path / "secantes_carre.png"
    fig1, ax1 = tp.tracer_secantes_carre(a=1.0, chemin_sortie=str(out_carre), afficher=False)
    try:
        assert out_carre.is_file() and out_carre.stat().st_size > 0
        # 1 courbe + 4 sécantes + 1 tangente + 2 axes = 8 lignes
        assert len(ax1.lines) >= 6
    finally:
        plt.close(fig1)

    out_abs = tmp_path / "secantes_abs.png"
    fig2, ax2 = tp.tracer_secantes_abs(chemin_sortie=str(out_abs), afficher=False)
    try:
        assert out_abs.is_file() and out_abs.stat().st_size > 0
        assert len(ax2.lines) >= 5
    finally:
        plt.close(fig2)


# ==============================================================================
# Partie B — Optimisation : boîte sans couvercle V(x) = x(20 - 2x)^2
# ==============================================================================

def test_volume_boite_valeurs_remarquables_et_bornes():
    """Vérifie V(x) = x(20 - 2x)^2 sur des valeurs exactes et aux bornes 0 et 10."""
    assert tp.volume_boite(0.0) == pytest.approx(0.0)
    assert tp.volume_boite(10.0) == pytest.approx(0.0)
    assert tp.volume_boite(1.0) == pytest.approx(324.0)
    assert tp.volume_boite(2.0) == pytest.approx(512.0)
    assert tp.volume_boite(3.0) == pytest.approx(588.0)
    assert tp.volume_boite(5.0) == pytest.approx(500.0)
    assert tp.volume_boite(10.0 / 3.0) == pytest.approx(16000.0 / 27.0, rel=1e-12)


@pytest.mark.parametrize("x_invalide", [-1.0, -1e-6, 10.0001, 15.0])
def test_volume_boite_hors_domaine_leve_erreur(x_invalide: float):
    """Toute valeur hors de [0 ; 10] doit lever ValueError."""
    with pytest.raises(ValueError):
        tp.volume_boite(x_invalide)


def test_derivee_volume_signe_et_racines():
    """V'(x) = 12x^2 - 160x + 400 s'annule en 10/3 et 10, > 0 avant 10/3, < 0 après."""
    assert tp.derivee_volume(0.0) == pytest.approx(400.0)
    assert tp.derivee_volume(10.0 / 3.0) == pytest.approx(0.0, abs=1e-12)
    assert tp.derivee_volume(10.0) == pytest.approx(0.0, abs=1e-12)
    assert tp.derivee_volume(2.0) > 0.0
    assert tp.derivee_volume(5.0) < 0.0


def test_balayer_maximum_boite_precision():
    """Le balayage approche x_max = 10/3 et V_max = 16000/27 à la précision du pas."""
    x_exact = 10.0 / 3.0
    v_exact = 16000.0 / 27.0

    x_100, v_100 = tp.balayer_maximum(tp.volume_boite, 0.0, 10.0, 100)
    assert math.isclose(x_100, 3.3, abs_tol=1e-9)
    assert abs(x_100 - x_exact) <= 0.1
    assert v_100 <= v_exact + 1e-9

    x_10000, v_10000 = tp.balayer_maximum(tp.volume_boite, 0.0, 10.0, 10000)
    assert abs(x_10000 - x_exact) <= 0.001
    assert abs(v_10000 - v_exact) <= 1e-3


def test_balayer_maximum_cas_limites_et_erreurs():
    """Vérifie le cas où le maximum est atteint à une borne et les entrées invalides."""
    # Maximum atteint à la borne gauche pour une fonction décroissante
    x_g, y_g = tp.balayer_maximum(lambda x: -2.0 * x + 5.0, 0.0, 4.0, 20)
    assert x_g == pytest.approx(0.0)
    assert y_g == pytest.approx(5.0)

    # Maximum atteint à la borne droite pour une fonction croissante
    x_d, y_d = tp.balayer_maximum(lambda x: 3.0 * x - 1.0, 0.0, 4.0, 20)
    assert x_d == pytest.approx(4.0)
    assert y_d == pytest.approx(11.0)

    with pytest.raises(ValueError):
        tp.balayer_maximum(tp.volume_boite, 5.0, 5.0, 10)
    with pytest.raises(ValueError):
        tp.balayer_maximum(tp.volume_boite, 6.0, 2.0, 10)
    with pytest.raises(ValueError):
        tp.balayer_maximum(tp.volume_boite, 0.0, 10.0, 0)
    with pytest.raises(ValueError):
        tp.balayer_maximum(tp.volume_boite, 0.0, 10.0, -5)


def test_figure_partie_b_generation_et_export(tmp_path: Path):
    """La figure matplotlib double V(x) / V'(x) se génère et s'exporte sans erreur."""
    out_boite = tmp_path / "volume_boite.png"
    fig, (ax1, ax2) = tp.tracer_volume_et_derivee(n=200, chemin_sortie=str(out_boite), afficher=False)
    try:
        assert out_boite.is_file() and out_boite.stat().st_size > 0
        assert len(ax1.lines) >= 2
        assert len(ax2.lines) >= 3
    finally:
        plt.close(fig)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
