"""Verify the two plastic Salem–Boyd delay sieves with exact integer arithmetic."""

import argparse
from dataclasses import dataclass
from math import isqrt, prod


@dataclass(frozen=True)
class Case:
    sign: int
    prime: int
    order: int
    delay: int
    labels: tuple
    quartet: tuple
    excluded: tuple
    short_places: tuple


CASES = (
    Case(-1, 359, 179, 80, (4, 47, 68), (0, 1, 4, 5),
         (15, 34, 35, 41, 105, 107, 135, 177, 210, 216, 222, 231, 245,
          311, 330, 350, 356),
         ((29, 14), (97, 10), (61, 17), (17, 3), (17, 11), (41, 11),
          (53, 8), (29, 2), (29, 3), (53, 12), (41, 6), (41, 17),
          (29, 18), (53, 35))),
    Case(1, 467, 233, 50, (39, 49, 54), (0, 1, 2, 3),
         (84, 92, 108, 165, 204, 216, 240, 255, 273, 291, 300, 333, 439,
          442),
         ((17, 10), (29, 2), (17, 11), (41, 17), (29, 18), (61, 7),
          (109, 30), (17, 3), (29, 14), (157, 29), (37, 17))),
)


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def evaluate(n, sign, x, modulus):
    seed = x**3 - x - 1
    reverse = 1 - x**2 - x**3
    return (pow(x, n, modulus) * seed + sign * reverse) % modulus


def derivative(n, sign, x, prime):
    seed = x**3 - x - 1
    return (n * pow(x, n - 1, prime) * seed
            + pow(x, n, prime) * (3*x*x - 1) - sign * (2*x + 3*x*x)) % prime


def invariant(values, p, at_zero=False):
    disc = prod((x-y)**2 % p for i, x in enumerate(values) for y in values[:i])
    denominator = prod((-2*x if at_zero else 1-x*x) % p for x in values)
    return disc * pow(denominator, 1-len(values), p) % p


def derivative_weights(values, p):
    """The normalized logarithmic derivative is the dot product with the slopes."""
    weights = []
    for i, x in enumerate(values):
        differences = sum(pow(x-y, -1, p) for j, y in enumerate(values) if j != i)
        endpoint = (len(values)-1) * x*x * pow(1-x*x, -1, p)
        weights.append(2 * (x*differences + endpoint) % p)
    return weights


def sublist(values, indices):
    return [values[i] for i in indices]


def dot(weights, values, p):
    return sum(x*y for x, y in zip(weights, values, strict=True)) % p


def slopes(case, n, lifts):
    p = case.prime
    result = []
    for z in lifts:
        value = evaluate(n, case.sign, z, p*p)
        require(value % p == 0, "missing residual root")
        tangent = z * derivative(n, case.sign, z, p) % p
        if not tangent:
            return []
        result.append(-(value // p) * pow(tangent, -1, p) % p)
    require(all((result[i] + result[i+1]) % p == 0 for i in (0, 2, 4)),
            "inverse slopes disagree")
    return result


def short_check(case, n, place):
    ell, x = place
    require(is_prime(ell) and ell % 4 == 1, "invalid auxiliary prime")
    require(pow(x, (ell-1)//2, ell) == ell-1, "square residual value")
    require(evaluate(n, case.sign, x, ell) == 0 and derivative(n, case.sign, x, ell),
            "auxiliary root is not simple")
    require(evaluate(n, case.sign, pow(x, ell, ell*ell), ell*ell) != 0,
            "auxiliary root might be torsion")


def verify(case, show_table):
    p, r = case.prime, case.order
    require(is_prime(p) and is_prime(r) and p == 2*r+1 and pow(4, r, p) == 1,
            "wrong primes or order")
    labels = [s for a in case.labels for s in (a, -a)]
    roots = [pow(4, a, p) for a in labels]
    lifts = [pow(x, p, p*p) for x in roots]
    residues = []
    weights = []
    for a in range(1, (r+1)//2):
        values = [pow(x, a, p) for x in roots]
        four = sublist(values, case.quartet)
        residues.append((invariant(values, p), invariant(four, p)))
        weights.append((derivative_weights(values, p), derivative_weights(four, p)))
    require(len(set(residues)) == len(residues), "joint nonzero branches coincide")

    bad = []
    for step in range(p):
        n = case.delay + step*r
        d = slopes(case, n, lifts)
        if len(set(d)) != 6 or 0 in d:
            bad.append(n % p)
            continue
        four = sublist(d, case.quartet)
        zero = (invariant(d, p, True), invariant(four, p, True))
        zero_derivatives = (sum(x*x for x in d) % p, sum(x*x for x in four) % p)
        derivatives = [(dot(w, d, p), dot(v, four, p)) for w, v in weights]
        if zero in residues or zero_derivatives == (0, 0) or (0, 0) in derivatives:
            bad.append(n % p)
            continue
        if step == 0:
            print(f"sign={case.sign:+d} n={n} mod {p*r} roots={roots} slopes={d}")
            print(f"zero={zero} sums_of_squares={zero_derivatives} "
                  f"nonzero_branches={len(residues)}")
            if show_table:
                for a, (values, slopes_at_a) in enumerate(zip(residues, derivatives), 1):
                    print(a, *values, *slopes_at_a)

    require(sorted(bad) == list(case.excluded), "delay exclusions differ")
    small = [n for n in range(case.delay, 2560, r) if n % p not in case.excluded]
    for n, place in zip(small, case.short_places, strict=True):
        short_check(case, n, place)
    print(f"n={case.delay} mod {r}: {p-len(bad)} of {p} residues pass; "
          f"{len(small)} small-delay places checked")
    print("omitted residues", *sorted(bad))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tables", action="store_true", help="print both complete branch tables at the first delays")
    options = parser.parse_args()
    for item in CASES:
        verify(item, options.tables)
