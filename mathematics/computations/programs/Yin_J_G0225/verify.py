"""Exact trace representatives and norms for Lehmer's polynomial."""

from itertools import product
from math import gcd


# Coefficients in the power basis are in ascending order.
P = (1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1)
D = len(P) - 1
DERIVATIVE = tuple(i * P[i] for i in range(1, D + 1))
SUPPORTS = ("12367", "246", "1259", "478", "356", "2349", "28", "8", "5679", "35679")
# The coefficients of the polynomial in T are in descending order.
CERTIFICATE = (1332031009, 0, -43759903, 7262903, -929514, 264973,
               -14046, 1295, -113, 8, -1)


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def shift(f):
    """Multiply by X in Z[X]/(P)."""
    return tuple(a - f[-1] * b for a, b in zip((0,) + f[:-1], P[:-1]))


def norm(f):
    """Sum the signed determinant products for the rows X^i f modulo P."""
    sums = [0] * (1 << D)
    sums[0] = 1
    for i in range(D):
        for mask, value in enumerate(sums):
            if not value or mask.bit_count() != i:
                continue
            for j, a in enumerate(f):
                bit = 1 << j
                if a and not mask & bit:
                    inversions = (mask >> (j + 1)).bit_count()
                    sums[mask | bit] += (-1)**inversions * value * a
        f = shift(f)
    return sums[-1]


def main():
    powers = [(1,) + (0,) * (D - 1)]
    for _ in range(4 * D - 2):
        powers.append(shift(powers[-1]))
    traces = [sum(powers[j + i][i] for i in range(D)) for j in range(3 * D)]
    delta = abs(norm(DERIVATIVE))
    check(delta == 36497**2, "Unexpected absolute discriminant")

    shifted = [DERIVATIVE]
    for _ in range(2 * D):
        shifted.append(shift(shifted[-1]))
    count, residue, witness = 0, 1, None
    supports = []
    for k in range(1, D + 1):
        active = [j for j in range(D) if (traces[j + 2*k] - traces[j + k]) % 2]
        supports.append("".join(map(str, active)))
        for signs in product((-1, 1), repeat=len(active)):
            b = tuple(sum(s * P[i + j + 1] for j, s in zip(active, signs)
                          if i + j < D) for i in range(D))
            check(all((u - v - w) % 2 == 0
                      for u, v, w in zip(shifted[2*k], shifted[k], b)),
                  "Nonintegral correction numerator")
            residue = residue * norm(b) % delta
            count += 1
            if k == 8 and signs == (1,):
                witness = b
    check(tuple(supports) == SUPPORTS and count == 142, "Wrong scope")
    check(residue == 807069879 and gcd(residue, delta) == 1, "Norm product")
    check(witness == (1, 1) + (0,) * (D - 2), "Wrong numerator at k = 8")

    # Equality at D + 1 integers identifies the degree-at-most-D determinant.
    check(len(CERTIFICATE) == D + 1, "Wrong degree")
    for t in range(D + 1):
        value = 0
        for c in CERTIFICATE:
            value = t * value + c
        f = tuple(t * u - v for u, v in zip(DERIVATIVE, witness))
        check(value == -norm(f), "Polynomial identity failed")
    tail = sum(abs(c) * 3**j for j, c in enumerate(CERTIFICATE) if j)
    check(tail == 743646186 and tail < CERTIFICATE[0] == delta, "Radius bound")

    print("Supports", *supports)
    print("Choices", count, "absolute discriminant", delta)
    print("Product modulo discriminant", residue, "gcd", gcd(residue, delta))
    print("Coefficients", *CERTIFICATE)
    print("Weighted tail", tail)


if __name__ == "__main__":
    main()
