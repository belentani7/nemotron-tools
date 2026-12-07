"""Tutor matematico."""

from __future__ import annotations

from fractions import Fraction


def add_frac(a, b):
    return str(Fraction(a) + Fraction(b))


def mul_frac(a, b):
    return str(Fraction(a) * Fraction(b))


def convert(value, frm, to):
    frm = frm.lower()
    to = to.lower()
    factors = {
        ("cm", "m"): 0.01, ("m", "cm"): 100,
        ("km", "m"): 1000, ("m", "km"): 0.001,
        ("kg", "g"): 1000, ("g", "kg"): 0.001,
        ("l", "ml"): 1000, ("ml", "l"): 0.001,
    }
    key = (frm, to)
    f = factors.get(key)
    if key == ("c", "f"):
        return value * 9 / 5 + 32
    if key == ("f", "c"):
        return (value - 32) * 5 / 9
    if f is None:
        raise ValueError(f"conversion {frm}->{to} no soportada")
    return value * f


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
