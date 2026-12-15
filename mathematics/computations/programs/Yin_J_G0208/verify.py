"""
---
author: Yin
---
Verify the four labelled primes of Yin_J_G0208 with exact arithmetic.
"""

from fractions import Fraction
from itertools import product
from math import isqrt, prod

N = 128
D = N // 4
MASK = (1 << D) - 1
ANGLES = tuple(range(1, N // 2, 2))
ROWS = tuple(pow(3, j, N) for j in range(D))
# Each entry gives p, the image of t_N, and the expected character vector.
WITNESS = (
    (3583, 1147, 0xE892A110),
    (233983, 8486, 0xEE74EF8B),
    (20479, 2547, 0x10EC6A34),
    (152063, 114798, 0x160A24AF),
)


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def characters(p, t, expected):
    """Compute each prime above p directly and check the direction of translation."""
    check(p > 2 and p % (4 * N) == 4 * N - 1, (p, "congruence"))
    check(all(p % d for d in range(2, isqrt(p) + 1)), (p, "primality"))
    check(0 <= t < p, (p, "trace representative"))
    trace = [2, t]
    for _ in range(2, N + 1):
        trace.append((t * trace[-1] - trace[-2]) % p)
    check(trace[N // 2] == p - 2 and trace[N] == 2, (p, "order"))
    check(len({trace[b] for b in ANGLES}) == D, (p, "distinct traces"))

    squares = {x * x % p for x in range(p)}
    vectors = []
    labels = set()
    for i, exponent in enumerate(ROWS):
        # At sigma_(3^i) q one reduces sigma_(3^(-i)) u_a at q.
        b = pow(exponent, -1, N)
        labels.add(trace[b])
        v = 0
        for j, a in enumerate(ROWS):
            u = (1 + trace[(a * b) % N]) % p
            check(u != 0, (p, i, j, "vanishing unit"))
            v |= int(u not in squares) << j
        vectors.append(v)
    check(labels == {trace[b] for b in ANGLES}, (p, "prime orbit"))
    check(vectors[0] == expected, (p, "fixed label", hex(vectors[0])))
    check(vectors[0].bit_count() % 2 == 1, (p, "augmentation"))
    for i, v in enumerate(vectors):
        rotated = ((vectors[0] << i) | (vectors[0] >> (D - i))) & MASK
        check(v == rotated, (p, i, "translation"))
    return [0] + vectors  # Index 0 omits p. Index i+1 chooses sigma_(3^i) q.


def apply_rows(rows, x):
    return sum(((row & x).bit_count() % 2) << j for j, row in enumerate(rows))


def signature_matrices():
    """Form S with angular columns, then invert it by binary row reduction."""
    check({min(a, N - a) for a in ROWS} == set(ANGLES), "row representatives")
    rows = [
        sum(int(N < 3 * ((a * b) % N) < 2 * N) << h for h, b in enumerate(ANGLES))
        for a in ROWS
    ]
    augmented = [row | (1 << (D + j)) for j, row in enumerate(rows)]
    for j in range(D):
        bit = 1 << j
        pivot = next((h for h in range(j, D) if augmented[h] & bit), None)
        check(pivot is not None, ("singular signature matrix", j))
        augmented[j], augmented[pivot] = augmented[pivot], augmented[j]
        for h in range(D):
            if h != j and augmented[h] & bit:
                augmented[h] ^= augmented[j]
    inverse = [row >> D for row in augmented]
    for j in range(D):
        e = 1 << j
        check(apply_rows(rows, apply_rows(inverse, e)) == e, ("inverse", j))
    return rows, inverse


def verify_choices(fibers):
    rows, inverse = signature_matrices()
    signatures = [[apply_rows(inverse, v) for v in fiber] for fiber in fibers]
    targets = {
        apply_rows(rows, ((1 << h) - 1) ^ complement)
        for h in range(D + 1)
        for complement in (0, MASK)
    }
    check(len(targets) == 2 * D, "one-change character count")
    solutions = []
    count = 0
    for indices in product(range(D + 1), repeat=4):
        count += 1
        a, b, c, d = indices
        v = fibers[0][a] ^ fibers[1][b] ^ fibers[2][c] ^ fibers[3][d]
        s = signatures[0][a] ^ signatures[1][b] ^ signatures[2][c] ^ signatures[3][d]
        changes = ((s ^ (s >> 1)) & (MASK >> 1)).bit_count()
        check((changes <= 1) == (v in targets), ("angular comparison", indices))
        if changes <= 1:
            check(s == v == 0, ("nonzero signature", indices))
            solutions.append(indices)
    check(count == 1_185_921, "coverage")
    check(solutions == [(i,) * 4 for i in range(D + 1)], ("solutions", solutions))
    return count, len(targets), solutions


def log_bounds(x):
    """Bound log(x) for rational 1 < x <= 2 by integrating a geometric series."""
    check(1 < x <= 2, "log range")
    z = (x - 1) / (x + 1)
    terms = 20
    lower = sum(2 * z ** j / j for j in range(1, 2 * terms, 2))
    j = 2 * terms + 1
    return lower, lower + 2 * z ** j / (j * (1 - z * z))


def main():
    check(len(WITNESS) == len({p for p, _, _ in WITNESS}) == 4, "distinct primes")
    fibers = [characters(*row) for row in WITNESS]
    count, target_count, solutions = verify_choices(fibers)
    norm = prod(p for p, _, _ in WITNESS)
    check(norm == 2_610_738_738_922_634_753, "ideal norm")
    h = norm.bit_length() - 1
    lo2, hi2 = log_bounds(Fraction(2))
    lo, hi = log_bounds(Fraction(norm, 1 << h))
    price_lo = "1.32519265302848"
    price_hi = "1.32519265302849"
    check(Fraction(price_lo) < (h * lo2 + lo) / D, "lower price bound")
    check((h * hi2 + hi) / D < Fraction(price_hi), "upper price bound")

    print(f"N={N} D={D} k=1")
    for (p, t, _), fiber in zip(WITNESS, fibers):
        print(f"p={p} t={t} v={fiber[1]:08x} labels={len(fiber) - 1}")
    print(f"targets={target_count} choices={count} solutions={len(solutions)}")
    print("All solutions have s=0 and equal indices in all four fibers.")
    print("Common indices:", *(row[0] for row in solutions))
    print(f"Nonempty norm={norm}, {price_lo} < log(norm)/D < {price_hi}")


if __name__ == "__main__":
    main()
