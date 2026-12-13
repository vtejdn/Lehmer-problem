"""Exact two-prime resultant checks for the McM02 Table 6, row 1 polynomial.

Yin, developed by a research delegate for C929 v2 on 2026-12-13 UTC.
All coefficient tuples below are monic and in descending degree order.
"""

from fractions import Fraction
from math import comb, gcd, isqrt, prod


P = (1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1)
TRACE = (1, 1, -5, -5, 4, 3)
PRIMES = (2, 3)
INDICES = (1, 10)

# Original absolute square roots and the radical after primitive reduction.
EXPECTED = {
    1: (32, 243, 69630),
    10: (30643035136, 214223000246829, 420019552458419291860784274372415775787330),
}


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def verify_lift():
    """Expand X^g f(X + 1/X) from the independently supplied trace input."""
    g = len(TRACE) - 1
    ascending = [0] * (2 * g + 1)
    for k, coefficient in enumerate(reversed(TRACE)):
        for j in range(k + 1):
            ascending[g + k - 2 * j] += coefficient * comb(k, j)
    require(tuple(reversed(ascending)) == P, "inconsistent trace lift")


def root_power_sums(last):
    """Use the logarithmic derivative of the reversed degree-ten polynomial."""
    d = len(P) - 1
    sums = [d]
    for k in range(1, last + 1):
        leading = k * P[k] if k <= d else 0
        sums.append(-leading - sum(P[j] * sums[k - j]
                                   for j in range(1, min(k - 1, d) + 1)))
    return sums


def powered_polynomial(sums, n):
    """Keep all d terms of the root list even when values coincide."""
    coefficients = [1]
    for k in range(1, len(P)):
        numerator = -sum(coefficients[k - j] * sums[n * j] for j in range(1, k + 1))
        value, remainder = divmod(numerator, k)
        require(remainder == 0, f"nonintegral coefficient at n={n}, k={k}")
        coefficients.append(value)
    return tuple(coefficients)


def sylvester_resultant(first, second):
    """Compute the 20 by 20 Sylvester determinant by rational elimination."""
    rows = []
    for polynomial, count in ((first, len(second) - 1), (second, len(first) - 1)):
        for shift in range(count):
            row = (0,) * shift + polynomial + (0,) * (count - 1 - shift)
            rows.append(list(map(Fraction, row)))
    size = len(rows)
    determinant = Fraction(1)
    for k in range(size):
        pivot = next((i for i in range(k, size) if rows[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            rows[k], rows[pivot] = rows[pivot], rows[k]
            determinant = -determinant
        determinant *= rows[k][k]
        for i in range(k + 1, size):
            if rows[i][k]:
                scale = rows[i][k] / rows[k][k]
                for j in range(k, size):
                    rows[i][j] -= scale * rows[k][j]
    require(determinant.denominator == 1, "nonintegral Sylvester determinant")
    return determinant.numerator


def times_t(vector):
    """Multiply ascending basis coordinates by t modulo TRACE(t)."""
    return [(vector[i - 1] if i else 0) - vector[-1] * TRACE[-1 - i]
            for i in range(len(vector))]


def trace_columns(n):
    """Columns of multiplication by C_n(t), with C_n(z + 1/z) = z^n + z^(-n)."""
    g = len(TRACE) - 1
    previous = [2] + [0] * (g - 1)
    current = [0, 1] + [0] * (g - 2)
    for _ in range(1, n):
        previous, current = current, [a - b for a, b in zip(times_t(current), previous)]
    columns = [current]
    for _ in range(1, g):
        columns.append(times_t(columns[-1]))
    return columns


def folded_determinant(p, n):
    """Compute det(C_pn tensor I - I tensor C_n) by integer row operations."""
    left, right = trace_columns(p * n), trace_columns(n)
    pairs = [(i, j) for i in range(len(left)) for j in range(len(right))]
    rows = [[left[k][i] * (j == l) - (i == k) * right[l][j] for k, l in pairs]
            for i, j in pairs]
    sign = 1
    for k in range(len(rows)):
        for i in range(k + 1, len(rows)):
            while rows[i][k]:
                # Subtraction and swap reduce the absolute lower entry by Euclidean division.
                quotient = rows[k][k] // rows[i][k]
                remainder = [a - quotient * b for a, b in zip(rows[k], rows[i])]
                rows[k], rows[i] = rows[i], remainder
                sign = -sign
    return sign * prod(row[i] for i, row in enumerate(rows))


def factor(value):
    """Complete trial division, with no cutoff before the residual square root."""
    require(value > 0, "positive factorization input required")
    remaining = value
    divisors = {}
    candidate = 2
    while candidate * candidate <= remaining:
        while remaining % candidate == 0:
            remaining //= candidate
            divisors[candidate] = divisors.get(candidate, 0) + 1
        candidate += 1
    if remaining > 1:
        divisors[remaining] = 1
    require(prod(p**e for p, e in divisors.items()) == value, "factor product mismatch")
    for p in divisors:
        require(p >= 2 and all(p % j for j in range(2, isqrt(p) + 1)),
                f"composite factor {p}")
    return divisors


def primitive_triple(x, y):
    """Combine overlapping prime factors of y-x and y+x only once in the radical."""
    require(0 < x < y and gcd(x, y) == 1, "invalid reduced square roots")
    a, b, c = x*x, y*y - x*x, y*y
    require(a + b == c and gcd(a, b) == 1, "triple is not primitive")
    powers = {}
    for value, multiplicity in ((x, 2), (y, 2), (y - x, 1), (y + x, 1)):
        for p, e in factor(value).items():
            powers[p] = powers.get(p, 0) + multiplicity * e
    require(prod(p**e for p, e in powers.items()) == a*b*c, "triple factorization mismatch")
    radical = prod(powers)
    require(radical > c, "radical comparison failed")
    return (a, b, c), radical, sorted(powers)


def verify_case(n, sums):
    base = powered_polynomial(sums, n)
    roots = []
    for p in PRIMES:
        full = sylvester_resultant(powered_polynomial(sums, p * n), base)
        folded = folded_determinant(p, n)
        require(full == folded**2 and full > 0, f"resultant mismatch at {(p, n)}")
        exponent, reduced = 1, n
        while reduced % p == 0:
            exponent += 1
            reduced //= p
        require(full % p**((len(P) - 1) * exponent) == 0, f"Frobenius floor at {(p, n)}")
        roots.append(abs(folded))
    common = gcd(*roots)
    x, y = sorted(root // common for root in roots)
    triple, radical, primes = primitive_triple(x, y)
    require((*roots, radical) == EXPECTED[n], f"calibration values differ at n={n}")
    return (f"n={n}  P_[n]={base}\n"
            f"roots (p=2,3)={tuple(roots)}  gcd={common}  (x,y)={(x, y)}\n"
            f"(a,b,c)={triple}\n"
            f"primes={primes}\n"
            f"rad(abc)={radical} > c={triple[2]}")


def main():
    verify_lift()
    sums = root_power_sums((len(P) - 1) * max(INDICES) * max(PRIMES))
    require(powered_polynomial(sums, 1) == P, "power-one polynomial mismatch")
    results = [verify_case(n, sums) for n in INDICES]
    print("\n\n".join(results))


if __name__ == "__main__":
    main()
