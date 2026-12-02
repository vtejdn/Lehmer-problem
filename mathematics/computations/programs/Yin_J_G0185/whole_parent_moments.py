"""Compute an exact power moment of the complete short-square trace remainder."""

import argparse
from collections import Counter
from fractions import Fraction
from math import comb


def power_sum_coefficients(v: int, degree: int) -> Counter:
    """Coefficients in s=p/q of the degree-th root power sum after deleting -1."""
    coefficients = Counter({0: -((-1) ** degree)})
    for long_terms in range(degree // v + 1):
        remainder = degree - long_terms * v
        if remainder % 2:
            continue
        for last_terms in range(min(long_terms, remainder // 2) + 1):
            short_terms = remainder // 2 - last_terms
            terms = short_terms + long_terms
            arrangements = comb(terms, long_terms) * comb(long_terms, last_terms)
            weight = degree * arrangements // terms
            exponent = short_terms + long_terms - last_terms
            coefficients[exponent] += -weight if terms % 2 else weight
    return coefficients


def whole_parent_moment(q: int, v: int, m: int) -> Fraction:
    """Return A_m over all trace roots with multiplicity."""
    if q < 3 or v <= 2 or v % 2 == 0 or m < 1:
        raise ValueError("the inputs require q >= 3, odd v > 2, and m >= 1")
    p = q + 1
    trace_degree = (v + 1) // 2
    coefficients = Counter({0: trace_degree * comb(2 * m, m)})
    for j in range(1, m + 1):
        weight = comb(2 * m, m - j)
        for exponent, coefficient in power_sum_coefficients(v, j * (v + 2)).items():
            coefficients[exponent] += weight * coefficient

    max_exponent = max(coefficients)
    numerator = sum(coefficient * p**exponent * q ** (max_exponent - exponent)
                    for exponent, coefficient in coefficients.items() if coefficient)
    denominator = q**max_exponent * p ** (2 * m)
    return Fraction(numerator, denominator)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("q", type=int)
    parser.add_argument("v", type=int)
    parser.add_argument("m", type=int)
    args = parser.parse_args()
    try:
        moment = whole_parent_moment(args.q, args.v, args.m)
    except ValueError as error:
        parser.error(str(error))
    remainder = moment.numerator % moment.denominator
    print(f"q={args.q} v={args.v} m={args.m}")
    print(f"floor(1000 * frac(A_m)) = {1000 * remainder // moment.denominator}")


if __name__ == "__main__":
    main()
