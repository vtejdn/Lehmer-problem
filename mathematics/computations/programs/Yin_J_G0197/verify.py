"""Verify ten rational disks and the normalized doubled-pair separation."""

from itertools import combinations, product

from sympy import I, Rational, Symbol, expand, conjugate


def squared_modulus(value):
    return expand(value * conjugate(value))


def verify():
    x = Symbol("x")
    polynomial = x**10 + x**9 - x**7 - x**6 - x**5 - x**4 - x**3 + x + 1
    derivative = polynomial.diff(x)
    radius = Rational(1, 1000)
    centers = [850 * radius, 1176 * radius]
    for real, imag in [(-943, 332), (-734, 679), (-292, 956), (457, 890)]:
        centers.extend([(real + I * imag) * radius, (real - I * imag) * radius])

    outer = Rational(6, 5)
    second_bound = sum(
        abs(coefficient) * outer**degree
        for (degree,), coefficient in derivative.diff(x).as_poly(x).terms()
    )
    assert second_bound < 900
    for center in centers:
        assert squared_modulus(center) <= (1176 * radius) ** 2
        slope_squared = squared_modulus(expand(derivative.subs(x, center)))
        value_squared = squared_modulus(expand(polynomial.subs(x, center)))
        assert slope_squared > 9
        assert value_squared < (3 * radius / 5) ** 2 * slope_squared
    for left, right in combinations(centers, 2):
        assert squared_modulus(left - right) > (2 * radius) ** 2

    for left, right in product(centers, repeat=2):
        denominator_squared = max(1, squared_modulus(left)) ** 2 * max(
            1, squared_modulus(right)
        )
        assert 64 * squared_modulus(left**2 - right) > denominator_squared
    assert (Rational(1, 8) - Rational(34, 10000)) / (1 + radius) ** 3 > Rational(12, 100)
    print(f"Certified {len(centers)} root disks and {len(centers)**2} ordered pairs.")


if __name__ == "__main__":
    verify()
