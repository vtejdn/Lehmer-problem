"""Certify the first small Salem input with a descending power difference."""

from collections import defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path
import sys

from sympy import Poly

from power_difference_factors import X, power_sums, powered_polynomial

PROGRAMS = Path(__file__).resolve().parents[1]
for group in ("Yin_J_G0173", "Yin_J_G0188"):
    sys.path.insert(0, str(PROGRAMS / group))
from least_exponents import source_rows
from radial_cores import compare_measure, table_rows


def reflected(coefficients):
    return tuple(c if j % 2 == 0 else -c for j, c in enumerate(coefficients))


def binary_bits(coefficients):
    bits = 0
    for c in coefficients:
        bits = (bits << 1) | (c % 2)
    return bits


def binary_remainder(bits, divisor):
    while bits.bit_length() >= divisor.bit_length():
        bits ^= divisor << (bits.bit_length() - divisor.bit_length())
    return bits


def divides(divisor, coefficients):
    """Exact descending monic long division, including initial zeros."""
    remainder = list(coefficients)
    for i in range(len(remainder) - len(divisor) + 1):
        lead = remainder[i]
        if lead:
            for j in range(1, len(divisor)):
                remainder[i + j] -= lead * divisor[j]
    return not any(remainder[1 - len(divisor):])


def candidates(maximum_degree):
    by_bits = defaultdict(set)
    for _, degree, _, _, core in table_rows():
        for step in range(1, maximum_degree // degree + 1):
            for signed in (core, reflected(core)):
                substitution = [0] * (step * degree + 1)
                substitution[::step] = signed
                by_bits[binary_bits(substitution)].add(tuple(substitution))
    return by_bits


def reciprocal_difference(coefficients, sums, n):
    """Newton reconstruction of the leading half followed by reciprocity."""
    half = [1]
    for k in range(1, len(coefficients) // 2 + 1):
        total = sum(half[j] * sums[n * (k - j)] for j in range(k))
        coefficient, remainder = divmod(-total, k)
        assert not remainder
        half.append(coefficient)
    return [b-a for a, b in zip(coefficients, half + half[-2::-1], strict=True)]


def polynomial(half):
    return tuple(half) + tuple(half[-2::-1])


def verify():
    salem = {rank: polynomial(half) for rank, _, _, half in source_rows()}
    ratio = Fraction(201, 200)
    assert ratio ** 96 < 2 and 27 * ratio ** 26 < 32
    assert Fraction(117, 100) ** 900 > Fraction(5, 2) + 32 * 200 ** 24
    database = candidates(24)
    assert sum(map(len, database.values())) == 408

    # Each specified factor is given by its leading half.
    # The rational separator bounds input and factor on opposite sides.
    expected = {
        (2, 17): ((1, 0, 0, 0, -1, 1), Fraction(6, 5), 1),
        (12, 4): ((1, 0, 0, 1, -1), Fraction(5, 4), 1),
        (16, 3): ((1, 0, 1, 0, 0, -1, -1), Fraction(63, 50), 1),
        (17, 2): ((1, -1, -1, 2, 0, -2, 1, 1, -1, 0, 1), Fraction(31, 25), -1),
        (17, 11): ((1, 0, 0, -1, 1, -1, 1, -1), Fraction(1263, 1000), 1),
    }
    hits = set()
    exact_divisions = 0
    for rank in range(1, 18):
        coeffs = salem[rank]
        degree = len(coeffs) - 1
        p = Poly.from_list(coeffs, X)
        assert degree <= 26 and max(map(abs, coeffs)) == 1
        assert p.eval(Fraction(117, 100)) < 0
        sums = [int(s) for s in power_sums(p, 900 * (degree // 2))]
        eligible = [(bits, group) for bits, group in database.items()
                    if bits.bit_length() - 1 <= degree - 2]
        for n in range(2, 901):
            difference = reciprocal_difference(coeffs, sums, n)
            content = gcd(*difference)
            primitive = [c // content for c in difference]
            binary = binary_bits(primitive)
            for bits, group in eligible:
                if binary_remainder(binary, bits):
                    continue
                for candidate in group:
                    exact_divisions += 1
                    if divides(candidate, primitive):
                        hits.add((rank, n, candidate))
                        if (rank, n) == (17, 2):
                            assert difference == [0, 0] + [-2*c for c in candidate] + [0, 0]

    assert hits == {(rank, n, polynomial(half))
                    for (rank, n), (half, _, _) in expected.items()}
    for (rank, n), (half, separator, factor_side) in expected.items():
        factor = polynomial(half)
        assert Poly.from_list(factor, X).is_irreducible
        assert compare_measure(factor, separator)[0] == factor_side
        assert compare_measure(salem[rank], separator)[0] == -factor_side
        print(f"rank {rank}, n={n}, factor degree {len(factor)-1}, "
              f"separator {separator}, factor side {factor_side}")
    assert exact_divisions == 5454

    p = Poly.from_list(salem[43], X)
    lehmer_reflected = Poly.from_list(reflected(salem[1]), X)
    other = Poly.from_list(polynomial((2, 1, 1, 1, 2, 2, 1)), X)
    powered = powered_polynomial(34, power_sums(p, 136), 4)
    assert powered - p == (-2 * Poly(X*(X-1)**4*(X+1)**2, X)
                           * Poly(X**4+X**3+X**2+X+1, X) * lehmer_reflected * other)
    assert compare_measure(salem[1], Fraction(6, 5))[0] == -1
    assert compare_measure(salem[43], Fraction(6, 5))[0] == 1
    print("15283 input-exponent pairs; 408 candidate forms through degree 24;"
          " 5454 exact divisions; 5 sub-1.3 factors; 1 strict descent.")
    print("Rank 43, n=4: verified the product with the reflected Lehmer factor.")


if __name__ == "__main__":
    verify()
