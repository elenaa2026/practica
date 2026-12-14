"""Pruebas del módulo simbolico (ejercicio 8.5)."""

import pytest
import sympy as sp

from t08_paquete.simbolico import (
    area_entre_curvas,
    extremos_locales,
    polinomio_taylor,
)

x = sp.symbols("x")


def iguales(a: sp.Expr, b: sp.Expr) -> bool:
    return sp.simplify(a - b) == 0


def test_taylor_exponencial():
    esperado = 1 + x + x**2 / 2 + x**3 / 6 + x**4 / 24
    assert iguales(polinomio_taylor(sp.exp(x), x, 0, 4), esperado)


def test_taylor_en_otro_punto():
    p = polinomio_taylor(sp.log(x), x, 1, 3)
    assert iguales(p, x**3 / 3 - sp.Rational(3, 2) * x**2 + 3 * x - sp.Rational(11, 6))


def test_taylor_grado_cero():
    assert iguales(polinomio_taylor(sp.cos(x), x, sp.pi, 0), -1)


def test_taylor_de_un_polinomio_es_el_mismo():
    f = 2 * x**3 - x + 5
    assert iguales(polinomio_taylor(f, x, 7, 3), f)


def test_taylor_precondicion():
    with pytest.raises(ValueError):
        polinomio_taylor(sp.exp(x), x, 0, -1)


def test_extremos_cubica():
    assert extremos_locales(x**3 - 3 * x, x) == [(-1, "máximo"), (1, "mínimo")]


def test_extremos_cuartica():
    assert extremos_locales(x**4 - 2 * x**2, x) == [
        (-1, "mínimo"),
        (0, "máximo"),
        (1, "mínimo"),
    ]


def test_extremos_indeterminado():
    assert extremos_locales(x**4, x) == [(0, "indeterminado")]


def test_extremos_no_polinomica():
    assert extremos_locales(x * sp.exp(-x), x) == [(1, "máximo")]


def test_extremos_ninguno():
    assert extremos_locales(x**3 + x, x) == []


def test_extremos_raices_irracionales():
    (a, tipo_a), (b, tipo_b) = extremos_locales(x**3 - 6 * x, x)
    assert iguales(a, -sp.sqrt(2)) and tipo_a == "máximo"
    assert iguales(b, sp.sqrt(2)) and tipo_b == "mínimo"


def test_area_parabola_recta():
    assert area_entre_curvas(x**2, x, x) == sp.Rational(1, 6)


def test_area_simetrica_respecto_al_orden():
    assert area_entre_curvas(x, x**2, x) == sp.Rational(1, 6)


def test_area_tres_cortes():
    # x**3 - x cambia de signo en 0: sin valor absoluto, las dos partes se anularían
    assert area_entre_curvas(x**3, x, x) == sp.Rational(1, 2)


def test_area_parabolas():
    assert area_entre_curvas(4 - x**2, x + 2, x) == sp.Rational(9, 2)


def test_area_precondicion():
    with pytest.raises(ValueError):
        area_entre_curvas(x**2, x - 5, x)  # no se cortan
