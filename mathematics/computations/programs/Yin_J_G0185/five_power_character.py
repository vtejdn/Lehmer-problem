"""Check the eight base conductors for the height-seven quadratic character."""

from math import prod

from flint import nmod_poly
from sympy import cyclotomic_poly


def verify(order):
    x = nmod_poly([0, 1], 7)
    coefficients = cyclotomic_poly(order, polys=True).all_coeffs()
    modulus = nmod_poly([int(c) for c in reversed(coefficients)], 7)
    trace = (x + pow(x, order - 1, modulus)) % modulus
    degree = next(i for i in range(1, order) if pow(7, i, order) in (1, order - 1))
    value = prod(node - trace for node in (-3, -1, 0, 1, 2, 3)) % modulus
    remainder = pow(value, (7 ** degree - 1) // 2, modulus)
    if remainder != nmod_poly([1], 7):
        raise ArithmeticError(f"Nontrivial quadratic character at order {order}")
    return degree, modulus.degree() // (2 * degree)


if __name__ == "__main__":
    for m in (5, 25, 17, 85, 425, 37, 185, 925):
        degree, orbits = verify(m)
        print(f"order={m} trace_degree={degree} orbits={orbits} remainder=1")
