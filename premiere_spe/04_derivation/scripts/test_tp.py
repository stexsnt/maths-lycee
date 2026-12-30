"""
Tests unitaires pytest pour le TP Python du Chapitre 04 : Dérivation.
Exécutable via :
    pytest -v scripts/test_tp.py
    python3 scripts/test_tp.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import pytest

# Permet l'import direct de tp_corrige quel que soit le répertoire d'appel
sys.path.insert(0, str(Path(__file__).resolve().parent))

import tp_corrige as tp  # noqa: E402


# ==============================================================================
# 1. Taux de variation : cas nominaux et erreurs de paramètres
# ==============================================================================

def test_taux_variation_activite_introduction() -> None:
    """Pour d(t) = 5t^2 en a = 2 : tau_d(h) = 20 + 5h et tau_c(h) = 20."""
    for h in (1.0, 0.5, 0.1, 1e-3):
        assert tp.taux_variation_droite(tp.d, 2.0, h) == pytest.approx(
            20.0 + 5.0 * h, rel=1e-11
        )
        assert tp.taux_variation_gauche(tp.d, 2.0, h) == pytest.approx(
            20.0 - 5.0 * h, rel=1e-11
        )
        assert tp.taux_variation_centre(tp.d, 2.0, h) == pytest.approx(
            20.0, rel=1e-11
        )


def test_taux_variation_cubique_precision_droite_vs_centre() -> None:
    """Pour f(x) = x^3 - 3x + 1 en a = 2 : tau_d(h) = 9 + 6h + h^2, tau_c(h) = 9 + h^2."""
    for h in (1.0, 0.1, 1e-2, 1e-3):
        td = tp.taux_variation_droite(tp.f, 2.0, h)
        tc = tp.taux_variation_centre(tp.f, 2.0, h)
        assert td == pytest.approx(9.0 + 6.0 * h + h**2, rel=1e-10)
        assert tc == pytest.approx(9.0 + h**2, rel=1e-10)
        assert abs(tc - 9.0) < abs(td - 9.0)


def test_taux_variation_fonctions_usuelles() -> None:
    """Vérifie les dérivées usuelles 1/x (en a = 2) et sqrt(x) (en a = 4)."""
    # (1/x)' en a = 2 vaut -1/4 = -0.25
    assert tp.taux_variation_centre(lambda x: 1.0 / x, 2.0, 1e-5) == pytest.approx(
        -0.25, abs=1e-8
    )
    # (sqrt(x))' en a = 4 vaut 1/(2*sqrt(4)) = 0.25
    assert tp.taux_variation_centre(math.sqrt, 4.0, 1e-5) == pytest.approx(
        0.25, abs=1e-8
    )


@pytest.mark.parametrize("h_invalide", [0.0, -1e-3, -1.0])
def test_taux_variation_h_invalide(h_invalide: float) -> None:
    """h <= 0 doit lever ValueError pour les trois fonctions de taux."""
    with pytest.raises(ValueError):
        tp.taux_variation_droite(tp.f, 2.0, h_invalide)
    with pytest.raises(ValueError):
        tp.taux_variation_gauche(tp.f, 2.0, h_invalide)
    with pytest.raises(ValueError):
        tp.taux_variation_centre(tp.f, 2.0, h_invalide)


def test_tableau_convergence() -> None:
    """Le taux centré est nettement plus précis que le taux à droite sur k = 1..5."""
    lignes = tp.tableau_convergence(tp.f, 2.0, 9.0, range(1, 7))
    assert len(lignes) == 6
    for ligne in lignes[:5]:
        assert ligne["err_c"] < ligne["err_d"]
    # À h = 1e-3, err_d ≈ 6e-3 et err_c ≈ 1e-6
    l3 = lignes[2]
    assert l3["h"] == pytest.approx(1e-3)
    assert l3["err_d"] == pytest.approx(6e-3 + 1e-6, rel=1e-4)
    assert l3["err_c"] == pytest.approx(1e-6, rel=1e-3)


# ==============================================================================
# 2. Sécantes et tangente T_a
# ==============================================================================

def test_coefficients_secante_valeurs_exactes() -> None:
    """Vérifie les sécantes (A M_h) pour f(x) = x^3 - 3x + 1 en a = 2."""
    attendus = [
        (1.0, 16.0, -29.0),
        (0.5, 12.25, -21.5),
        (0.2, 10.24, -17.48),
        (-1.0, 4.0, -5.0),  # sécante à gauche entre (1, -1) et (2, 3) : m = 4, p = -5
    ]
    for h, m_att, p_att in attendus:
        m, p = tp.coefficients_secante(tp.f, 2.0, h)
        assert m == pytest.approx(m_att, rel=1e-12)
        assert p == pytest.approx(p_att, rel=1e-12)


def test_coefficients_secante_h_nul() -> None:
    with pytest.raises(ValueError):
        tp.coefficients_secante(tp.f, 2.0, 0.0)


def test_coefficients_tangente() -> None:
    """Vérifie T_2 : y = 9x - 15 pour f et T_2 : y = 20t - 20 pour d."""
    m_f, p_f = tp.coefficients_tangente(tp.f, 2.0, h=1e-6)
    assert m_f == pytest.approx(9.0, abs=1e-8)
    assert p_f == pytest.approx(-15.0, abs=1e-8)

    m_d, p_d = tp.coefficients_tangente(tp.d, 2.0, h=1e-5)
    assert m_d == pytest.approx(20.0, abs=1e-8)
    assert p_d == pytest.approx(-20.0, abs=1e-8)

    with pytest.raises(ValueError):
        tp.coefficients_tangente(tp.f, 2.0, h=0.0)


# ==============================================================================
# 3. Non-dérivabilité en 0 de |x| et sqrt(x)
# ==============================================================================

def test_non_derivabilite_zero() -> None:
    """Vérifie les comportements en 0 : point anguleux (|x|) et pente infinie (sqrt)."""
    etude = tp.etudier_non_derivabilite_zero(range(1, 7))
    assert set(etude.keys()) == {"abs_droite", "abs_gauche", "abs_centre", "sqrt_droite"}

    for (_, td), (_, tg), (_, tc) in zip(
        etude["abs_droite"], etude["abs_gauche"], etude["abs_centre"]
    ):
        assert td == pytest.approx(1.0)
        assert tg == pytest.approx(-1.0)
        # Piège pédagogique : le taux centré vaut 0 malgré la non-dérivabilité !
        assert tc == pytest.approx(0.0)

    # Pour sqrt(x), tau_d(10^-k) = 10^(k/2) diverge vers +infini
    valeurs_sqrt = [val for _, val in etude["sqrt_droite"]]
    for k, (h, val) in zip(range(1, 7), etude["sqrt_droite"]):
        assert val == pytest.approx(1.0 / math.sqrt(h), rel=1e-12)
    assert all(valeurs_sqrt[i] < valeurs_sqrt[i + 1] for i in range(len(valeurs_sqrt) - 1))
    assert valeurs_sqrt[-1] == pytest.approx(1000.0, rel=1e-12)


def test_sqrt_erreur_domaine_a_gauche() -> None:
    """sqrt(0 - h) est hors du domaine de définition [0 ; +inf[."""
    with pytest.raises(ValueError):
        tp.taux_variation_gauche(math.sqrt, 0.0, 1e-2)


# ==============================================================================
# 4. Détection d'extrema locaux
# ==============================================================================

def test_detecter_extrema_cubique() -> None:
    """f(x) = x^3 - 3x + 1 a un maximum local (-1 ; 3) et un minimum local (1 ; -1)."""
    extrema = tp.detecter_extrema_locaux(tp.f, -2.0, 2.0, n=200, h=1e-5, tol=1e-7)
    assert len(extrema) == 2

    x1, y1, nat1 = extrema[0]
    x2, y2, nat2 = extrema[1]
    assert nat1 == "maximum"
    assert x1 == pytest.approx(-1.0, abs=1e-6)
    assert y1 == pytest.approx(3.0, abs=1e-6)

    assert nat2 == "minimum"
    assert x2 == pytest.approx(1.0, abs=1e-6)
    assert y2 == pytest.approx(-1.0, abs=1e-6)


@pytest.mark.parametrize("n_sub", [200, 201])
def test_detecter_extremum_parabole_symetrique(n_sub: int) -> None:
    """Gère aussi bien le cas où un nœud tombe exactement sur l'extremum (n pair) que non."""
    p = lambda x: -x**2 + 4.0
    extrema = tp.detecter_extrema_locaux(p, -2.0, 2.0, n=n_sub)
    assert len(extrema) == 1
    x0, y0, nat = extrema[0]
    assert nat == "maximum"
    assert x0 == pytest.approx(0.0, abs=1e-6)
    assert y0 == pytest.approx(4.0, abs=1e-6)


def test_contre_exemple_cube_et_monotones() -> None:
    """x |-> x^3 a f'(0) = 0 sans changement de signe : aucun extremum local."""
    assert tp.detecter_extrema_locaux(lambda x: x**3, -2.0, 2.0) == []
    assert tp.detecter_extrema_locaux(lambda x: 2.0 * x + 5.0, -3.0, 3.0) == []
    assert tp.detecter_extrema_locaux(lambda x: 7.0, -3.0, 3.0) == []


def test_detecter_extrema_parametres_invalides() -> None:
    with pytest.raises(ValueError):
        tp.detecter_extrema_locaux(tp.f, 2.0, 2.0)
    with pytest.raises(ValueError):
        tp.detecter_extrema_locaux(tp.f, 3.0, -1.0)
    with pytest.raises(ValueError):
        tp.detecter_extrema_locaux(tp.f, -2.0, 2.0, n=1)
    with pytest.raises(ValueError):
        tp.detecter_extrema_locaux(tp.f, -2.0, 2.0, h=0.0)
    with pytest.raises(ValueError):
        tp.detecter_extrema_locaux(tp.f, -2.0, 2.0, tol=-1e-5)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v", "-p", "no:cacheprovider"]))
