"""Census of nontorsion units in signed sections at bounded nonunit degree."""

import argparse
from math import gcd

from flint import fmpz_poly


def parent(q, u, v, epsilon, sigma):
    """q (X^(u+v) + epsilon) - sigma (q+1) (X^v + epsilon X^u)."""
    coefficients = [0] * (u + v + 1)
    coefficients[0] = epsilon * q
    coefficients[u] = -epsilon * sigma * (q + 1)
    coefficients[v] = -sigma * (q + 1)
    coefficients[u + v] = q
    return fmpz_poly(coefficients)


def factor_data(polynomial):
    """Check the integer factorization; count multiplicities in both outputs."""
    content, factors = polynomial.factor()
    product = fmpz_poly([content])
    nonunit_degree = 0
    nontorsion = []
    for factor, exponent in factors:
        product *= factor**exponent
        if abs(factor.leading_coefficient()) != 1 or abs(factor[0]) != 1:
            nonunit_degree += exponent * factor.degree()
        elif not factor.is_cyclotomic():
            coefficients = tuple(int(entry) for entry in factor.coeffs())
            nontorsion.append((coefficients, exponent))
    if product != polynomial or abs(content) != 1:
        raise ArithmeticError("The factors do not reconstruct the primitive parent.")
    return nonunit_degree, sorted(nontorsion)


def primitive_directions(q, limit):
    difference = 1
    upper = (2 * q + 1)**limit
    while q**difference <= upper:
        difference += 1
    # For q >= 7, ((q+1)/2)^(2q) <= exp(3 W) < 3^(3 W).
    height_numerator = (q + 1)**(2 * q)
    height_denominator = 2**(2 * q)
    for u in range(1, limit // 2 + 1):
        for gap in range(1, difference):
            v = u + gap
            if gcd(u, v) != 1:
                continue
            if q >= 7 and height_numerator >= height_denominator * 3**(3 * (u + v)):
                continue
            yield u, v


def census(limit):
    primitive_count = 0
    pullback_count = 0
    largest_q = 0
    hits = []
    for q in range(2, max(6, 5 * limit) + 1):
        for u, v in primitive_directions(q, limit):
            largest_q = q
            for epsilon in (-1, 1):
                for sigma in (-1, 1):
                    polynomial = parent(q, u, v, epsilon, sigma)
                    degree, unit_factors = factor_data(polynomial)
                    primitive_count += 1
                    if degree < 2 * u or degree % 2:
                        raise ArithmeticError("Unexpected primitive nonunit degree.")
                    if degree > limit or not unit_factors:
                        continue
                    for g in range(1, limit // degree + 1):
                        if g == 1:
                            factors = unit_factors
                        else:
                            inflated = parent(q, g * u, g * v, epsilon, sigma)
                            pulled_degree, factors = factor_data(inflated)
                            pullback_count += 1
                            if inflated != polynomial.inflate(g) or pulled_degree != g * degree:
                                raise ArithmeticError("Inconsistent power substitution.")
                            if not factors:
                                raise ArithmeticError("A nontorsion unit disappeared on pullback.")
                        hits.append((q, g * u, g * v, epsilon, sigma, g * degree, factors))
    return primitive_count, pullback_count, largest_q, sorted(hits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=32, help="maximum total nonunit degree")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    primitive, pullbacks, largest_q, hits = census(args.limit)
    print(f"D <= {args.limit}: {primitive} primitive signed parents factored, "
          f"{pullbacks} additional signed pullbacks factored, largest tested q={largest_q}.")
    print(f"{len(hits)} successful original rows; factors are printed in ascending powers.")
    for q, u, v, epsilon, sigma, degree, factors in hits:
        print(f"q={q} u={u} v={v} epsilon={epsilon:+} sigma={sigma:+} "
              f"D={degree} unit_factors={factors}")


if __name__ == "__main__":
    main()
