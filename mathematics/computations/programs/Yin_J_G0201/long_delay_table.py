"""Enumerate nonreciprocal Pisot minima at negative cyclotomic delays h >= 4.

Polynomial tuples list the integer coefficients in ascending order of degree.
"""

from collections import Counter, defaultdict


def trim(poly):
    coeffs = list(poly)
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    return tuple(coeffs)


def mul(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return trim(out)


def divide_monic(poly, divisor):
    out = list(poly)
    quotient = [0] * max(0, len(out) - len(divisor) + 1)
    for i in reversed(range(len(quotient))):
        lead = out[i + len(divisor) - 1]
        quotient[i] = lead
        for j, coeff in enumerate(divisor):
            out[i + j] -= lead * coeff
    return trim(quotient), trim(out)


def cyclotomics():
    polys = {}
    for n in range(1, 31):
        current = (-1,) + (0,) * (n - 1) + (1,)
        for divisor in range(1, n):
            if n % divisor:
                continue
            current, remainder = divide_monic(current, polys[divisor])
            assert not remainder
        polys[n] = current
    return polys


def parents(polys):
    choices = sorted(n for n, poly in polys.items() if n > 1 and len(poly) <= 10)
    current = []
    for multiplicity in (1, 3):
        poly = (1,)
        for _ in range(multiplicity):
            poly = mul(poly, polys[1])
        current.append((poly, (1,) * multiplicity))
    for n in choices:
        factor = polys[n]
        current += [(mul(poly, factor), orders + (n,))
                    for poly, orders in current if len(poly) + len(factor) - 2 <= 10]
    return current


def possible_seeds(parent, h):
    """Set the free low coefficients, solve for the rest, and verify the identity."""
    d = len(parent) - 1 - h
    t = d - h
    if t < 0:
        prefixes = [()]
    elif t < 2:
        prefixes = [(c,) for c in (-1, 1)]
    else:
        assert d == 6 and h == 4 and t == 2
        prefixes = [(c, b) for c in (-1, 1) for b in range(-10, 11)]
    for prefix in prefixes:
        coeffs = list(prefix)
        for i in range(len(prefix), d + 1):
            other = coeffs[t - i] if t >= i else 0
            coeffs.append(other - parent[d - i])
        if coeffs[-1] != 1 or abs(coeffs[0]) != 1 or sum(coeffs) >= 0:
            continue
        delayed = [0] * h + coeffs
        for i, coeff in enumerate(reversed(coeffs)):
            delayed[i] -= coeff
        if tuple(delayed) == parent:
            yield tuple(coeffs)


def outside_count(poly):
    """Count exterior roots by Graeffe iteration on an input without unit roots."""
    d = len(poly) - 1
    while True:
        total = sum(abs(a) for a in poly)
        for i, a in enumerate(poly):
            if 2 * abs(a) > total:
                return d - i
        even_square = mul(poly[::2], poly[::2])
        odd_square = mul(poly[1::2], poly[1::2])
        squared = [0] * (d + 1)
        for i, a in enumerate(even_square):
            squared[i] += a
        for i, a in enumerate(odd_square):
            squared[i + 1] -= a
        poly = tuple(-a for a in squared) if d % 2 else tuple(squared)


def main():
    polys = cyclotomics()
    results = defaultdict(list)
    candidates = Counter()
    coprime = Counter()
    for parent, orders in parents(polys):
        for h in range(4, 8):
            d = len(parent) - 1 - h
            if d < 2:
                continue
            for seed in possible_seeds(parent, h):
                candidates[h] += 1
                if any(not divide_monic(seed, polys[n])[1] for n in set(orders)):
                    continue
                coprime[h] += 1
                if outside_count(seed) == 1:
                    results[seed].append((h, orders))
    for poly in sorted(results, key=lambda a: (len(a), a)):
        print(poly, sorted(results[poly]))
    print("coefficient candidates", sorted(candidates.items()))
    print("coprime candidates", sorted(coprime.items()))
    print("seeds", len(results), "pairs", sum(map(len, results.values())))


if __name__ == "__main__":
    main()
