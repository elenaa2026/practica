# simbolico.py
"""Polinomios de Taylor, extremos locales y áreas con SymPy (ejercicio 8.5)."""

import sympy as sp


def polinomio_taylor(f: sp.Expr, x: sp.Symbol, x0: sp.Expr, n: int) -> sp.Expr:
    """Polinomio de Taylor de grado n de f en x0, desarrollado (8.5.1)."""
    pass


def extremos_locales(f: sp.Expr, x: sp.Symbol) -> list[tuple[sp.Expr, str]]:
    """Puntos críticos reales de f, ordenados y clasificados (8.5.2)."""
    pass


def area_entre_curvas(f: sp.Expr, g: sp.Expr, x: sp.Symbol) -> sp.Expr:
    """Área exacta de la región encerrada entre las gráficas de f y g (8.5.3)."""
    pass
