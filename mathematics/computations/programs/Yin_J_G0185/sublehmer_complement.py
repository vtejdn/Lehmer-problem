"""Exhaust the signed parents that could have a sub-Lehmer unit at bounded nonunit degree."""

import argparse
from bisect import bisect_left
from collections import defaultdict
from functools import cache
from math import comb, gcd

from flint import fmpz_poly


X = fmpz_poly([0, 1])
ONE = fmpz_poly([1])
MIN_DEGREE = 56


def directions(limit):
    """Keep original integer bounds before grouping their common dilations."""
    groups = defaultdict(list)
    for p in range(3, 32):
        span_min = 0
        numerator, denominator = 2**MIN_DEGREE, p**MIN_DEGREE
        while numerator <= denominator:
            numerator *= 1177
            denominator *= 1000
            span_min += 1
        for q in range(2, p):
            if gcd(q, p) != 1:
                continue
            denominator_powers = [(p + q)**i for i in range(limit + 1)]
            difference = 1
            difference_power = q
            while difference_power <= denominator_powers[-1]:
                lower = bisect_left(denominator_powers, difference_power)
                for U in range(1, limit // 2 + 1):
                    V = U + difference
                    W = V + U
                    if W < span_min or W - max(2 * U, lower) < MIN_DEGREE:
                        continue
                    g = gcd(U, V)
                    groups[q, p, U // g, V // g].append(g)
                difference += 1
                difference_power *= q
    return groups


def trace_sequences(last):
    """Return D_i, U_i(t/2), and the even-parent sequences with initial t-epsilon."""
    starts = {"D": (2 * ONE, X), "E": (ONE, X),
              "+": (ONE, X - 1), "-": (ONE, X + 1)}
    sequences = {}
    for key, initial in starts.items():
        seq = list(initial)
        while len(seq) <= last:
            seq.append(X * seq[-1] - seq[-2])
        sequences[key] = seq
    return sequences


def trace_parent(q, p, u, v, epsilon, sigma, sequences):
    span, gap = v + u, v - u
    if span % 2:
        seq = sequences["+" if epsilon == 1 else "-"]
        large, small = (span - 1) // 2, (gap - 1) // 2
    elif epsilon == 1:
        seq = sequences["D"]
        large, small = span // 2, gap // 2
    else:
        seq = sequences["E"]
        large, small = span // 2 - 1, gap // 2 - 1
    return q * seq[large] - sigma * p * seq[small]


def lift(t):
    """X^d t(X+1/X) by Horner, retaining the exact powers of X."""
    n = t.degree()
    value = fmpz_poly([t[n]])
    for j in range(n - 1, -1, -1):
        value = value * (X * X + 1) + fmpz_poly([t[j]]).left_shift(n - j)
    return value


def factor_exact(polynomial):
    content, factors = polynomial.factor()
    reconstructed = fmpz_poly([content])
    for factor, exponent in factors:
        reconstructed *= factor**exponent
    if reconstructed != polynomial or abs(content) != 1:
        raise ArithmeticError("Integer factors failed reconstruction or primitivity.")
    return factors


def coeffs(polynomial):
    return tuple(int(c) for c in polynomial.coeffs())


def compressed(polynomial):
    """Keep the original coefficients while removing a common exponent."""
    cs = coeffs(polynomial)
    step = 0
    for i, c in enumerate(cs):
        if c:
            step = gcd(step, i)
    return cs[::step], step


def canonical(cs):
    """Identify the monic associates at X and -X only for the measure bound."""
    sign = (-1)**(len(cs) - 1)
    return min(cs, tuple(c * sign * (-1)**i for i, c in enumerate(cs)))


@cache
def lower_certificate(cs):
    """Bound M strictly above 1177/1000 by an integer Graeffe coefficient."""
    t = fmpz_poly(list(cs))
    n = t.degree()
    binomials = [comb(n, j) for j in range(n + 1)]
    num, den = 1177, 1000
    for k in range(15):
        for j, c in enumerate(t.coeffs()):
            if abs(c) * den > binomials[j] * num:
                return k, j
        if sum(int(c)**2 for c in t.coeffs()) * den**2 < num**2:
            raise ArithmeticError(f"Measure below 1177/1000; inspect against Lehmer: {cs}")
        values = t.coeffs()
        even, odd = fmpz_poly(values[::2]), fmpz_poly(values[1::2])
        t = (-1)**n * (even**2 - X * odd**2)
        num, den = num**2, den**2
    raise ArithmeticError(f"Unresolved measure after Graeffe iteration: {cs}")


@cache
def qualifying_factors(trace_coeffs, g, reflect):
    primitive_lift = lift(fmpz_poly(list(trace_coeffs)))
    if primitive_lift.is_cyclotomic():
        return ()
    if reflect:
        primitive_lift = primitive_lift(-X)
    results = []
    for factor, exponent in factor_exact(primitive_lift.inflate(g)):
        if factor.degree() >= MIN_DEGREE and not factor.is_cyclotomic():
            cs, step = compressed(factor)
            certificate = lower_certificate(canonical(cs))
            results.append((cs, step, exponent, certificate))
    return tuple(results)


def census(limit, show_rows=False):
    groups = directions(limit)
    sequences = trace_sequences(max(((v + u) // 2 for q, p, u, v in groups), default=0))
    print(f"D <= {limit}: {len(groups)} primitive magnitude/direction groups, "
          f"{sum(map(len, groups.values()))} original magnitude/direction rows.", flush=True)
    factorizations = 0
    successful = []
    for (q, p, u, v), dilations in sorted(groups.items()):
        signatures = ((1, 1), (-1, 1)) if u % 2 else ((1, 1), (1, -1))
        for epsilon, sigma in signatures:
            t = trace_parent(q, p, u, v, epsilon, sigma, sequences)
            factors = factor_exact(t)
            factorizations += 1
            degree = 2 * sum(f.degree() * e for f, e in factors if f.leading_coefficient() != 1)
            if degree < 2 * u:
                raise ArithmeticError("Computed primitive nonunit degree violates the local bound.")
            for f, multiplicity in factors:
                if f.leading_coefficient() != 1:
                    continue
                for g in dilations:
                    if degree * g > limit or 2 * f.degree() * g < MIN_DEGREE:
                        continue
                    for reflect in (False, True):
                        eps = epsilon * (-1)**(u + v) if reflect else epsilon
                        sig = sigma * (-1)**u if reflect else sigma
                        for cs, step, exponent, cert in qualifying_factors(coeffs(f), g, reflect):
                            successful.append((q, p, g*u, g*v, eps, sig, degree*g, cs, step,
                                               multiplicity*exponent, cert))
    print(f"{factorizations} signed primitive traces factored, "
          f"{len(successful)} signed degree-qualified nontorsion factor occurrences.")
    summary = defaultdict(list)
    for row in sorted(successful):
        summary[canonical(row[7]), row[10]].append(row)
        if show_rows:
            q, p, U, V, eps, sig, degree, cs, step, exponent, cert = row
            print(f"q={q} p={p} U={U} V={V} eps={eps:+} sigma={sig:+} D={degree} "
                  f"factor_degree={step*(len(cs)-1)} multiplicity={exponent} "
                  f"factor_core={cs} power={step}")
    for (cs, cert), rows in sorted(summary.items()):
        print(f"core {cs}: {len(rows)} signed occurrences; Graeffe k={cert[0]}, j={cert[1]}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=128)
    parser.add_argument("--rows", action="store_true", help="print the original signed occurrences")
    args = parser.parse_args()
    if not 1 <= args.limit <= 128:
        parser.error("--limit must lie between 1 and 128")
    census(args.limit, args.rows)


if __name__ == "__main__":
    main()
