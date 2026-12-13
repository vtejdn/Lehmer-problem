"""Exact finite checks of the permutation boxes in Yin_C_G0930_v4."""

from collections import Counter
from itertools import permutations, product
from math import comb, factorial

NODES = (2, 3, 5, 7, 11)
PRIMES = (101, 103)
# Each row gives b, K and the ordinary, signed and even-permutation signed
# ranks in the earlier finite-field calculation. Recompute all three.
CASES = (
    (4, 2, 12, 15, 15),
    (4, 3, 23, 62, 62),
    (4, 4, 24, 130, 96),
    (5, 2, 27, 31, 31),
    (5, 3, 93, 207, 207),
)


def check(test, detail):
    if not test:
        raise ArithmeticError(detail)


def even_permutation(order):
    inversions = sum(a > b for i, a in enumerate(order) for b in order[i + 1 :])
    return inversions % 2 == 0


def even_signs(b):
    return [s for s in product((1, -1), repeat=b) if s.count(-1) % 2 == 0]


def ordinary_formula(b, width):
    return sum((-1) ** j * comb(b, j) * (width - j) ** b
               for j in range(min(width - 1, b) + 1))


def signed_coefficient(b, h):
    # Coefficient in (1-z)^2 (1-z^2)^(b-1) sum_(j>=0) (j+1)^b z^j.
    return sum((-1) ** (i + j) * comb(2, i) * comb(b - 1, j)
               * (h - i - 2 * j + 1) ** b
               for i in range(3) for j in range(b) if i + 2 * j <= h)


def chamber_counts(b):
    ordinary = Counter()
    signed = Counter()
    masks = even_signs(b)
    for order in permutations(range(b, 0, -1)):
        ordinary[sum(a < c for a, c in zip(order, order[1:]))] += 1
        for mask in masks:
            z = tuple(a * sign for a, sign in zip(order, mask))
            cost = 2 * sum(z[i] < z[i + 1] for i in range(b - 2))
            cost += int(z[-2] < z[-1]) + int(z[-2] + z[-1] < 0)
            signed[cost] += 1
    for width in range(1, b + 1):
        expected = ordinary_formula(b, width)
        check(sum(ordinary[h] for h in range(width)) == expected, (b, width, ordinary))
    for h in range(2 * b + 2):
        check(signed[h] == signed_coefficient(b, h), (b, h, signed))
    check(sum(signed.values()) == factorial(b) * 2 ** (b - 1), b)
    return signed


def evaluation(nodes, width, prime):
    row = [1]
    for node in nodes:
        powers = [pow(node, j, prime) for j in range(width)]
        row = [a * c % prime for a in row for c in powers]
    return row


class RowBasis:
    """Echelon basis over the specified prime field, indexed by first pivot."""

    def __init__(self, prime):
        self.prime = prime
        self.pivots = {}

    def add(self, values):
        row = values.copy()
        p = self.prime
        for j in range(len(row)):
            a = row[j] % p
            if a == 0:
                continue
            if j not in self.pivots:
                inv = pow(a, -1, p)
                self.pivots[j] = [(i, row[i] * inv % p)
                                  for i in range(j, len(row)) if row[i] % p]
                return
            # Earlier entries are never used again. The pivot coefficients
            # are reduced, so deferred reduction is exact in Python integers.
            for i, c in self.pivots[j]:
                row[i] -= a * c


def orbit_ranks(b, width, prime):
    nodes = NODES[:b]
    check(len(set(nodes) | {pow(z, -1, prime) for z in nodes}) == 2 * b, (nodes, prime))
    ordinary, signed, restricted = (RowBasis(prime) for _ in range(3))
    masks = even_signs(b)
    for order in permutations(nodes):
        even = even_permutation(order)
        ordinary.add(evaluation(order, width, prime))
        for mask in masks:
            values = [pow(z, sign, prime) for z, sign in zip(order, mask)]
            row = evaluation(values, width, prime)
            signed.add(row)
            if even:
                restricted.add(row)
    return tuple(len(space.pivots) for space in (ordinary, signed, restricted))


def main():
    counts = {b: chamber_counts(b) for b in sorted({case[0] for case in CASES})}
    results = []
    for prime in PRIMES:
        check(all(prime % j for j in range(2, prime)), prime)
        for b, width, a, d, restricted in CASES:
            ranks = orbit_ranks(b, width, prime)
            check(ranks == (a, d, restricted), (prime, b, width, ranks))
            check(ranks[0] == ordinary_formula(b, width), (prime, b, width, "ordinary"))
            check(ranks[1] == sum(counts[b][h] for h in range(width)),
                  (prime, b, width, "signed"))
            if b > width ** 2:
                check(ranks[1] == ranks[2], (prime, b, width, "restriction"))
            results.append((prime, b, width, *ranks))
    print("p b K ordinary signed restricted")
    for result in results:
        print(*result)
    print("All finite rank and chamber checks passed.")


if __name__ == "__main__":
    main()
