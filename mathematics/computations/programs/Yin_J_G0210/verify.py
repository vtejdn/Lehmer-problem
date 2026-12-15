"""---
author: Yin
---
Verify the finite certificate of Yin_C_G0917_v190 by two integer calculations.
"""

import argparse
from functools import lru_cache
from math import gcd, isqrt, prod


# Coefficients in ascending powers throughout.
P = (1, -5, 7, -5, 1)
N = 16
J = 16
K = tuple(range(1, N, 2))
MODULUS = 5233
RESIDUES = (532, 2064, 3822, 5128, 2379, 1727, 4891, 2315)


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def add(a, b, scale=1):
    out = list(a) + [0] * max(0, len(b) - len(a))
    for i, x in enumerate(b):
        out[i] += scale * x
    return out


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def fourth(a):
    square = mul(a, a)
    return mul(square, square)


def halve(f, df):
    """Pair evaluations at opposite roots, keeping the scalar derivative."""
    a, b = f[::2], f[1::2]
    da, db = df[::2], df[1::2]
    value = add(mul(a, a), [0] + mul(b, b), -1)
    linear = add(mul(a, da), [0] + mul(b, db), -1)
    return value, [2 * x for x in linear]


def full_norm(f):
    """Return the norm of f+z on X^16=-1 and its derivative at z=0."""
    df = [1] + [0] * (len(f) - 1)
    size = N
    while size > 1:
        f, df = halve(f, df)
        size //= 2
    return tuple(sum(a[::2]) - sum(a[1::2]) for a in (f, df))


def full_powers():
    f = list(P)
    for _ in range(3):
        f, _ = halve(f, [0] * len(f))
    a, _ = halve(f, [0] * len(f))
    return a, f


def trace_powers():
    """Power the two roots of T^2-sT+b by the map t -> t^2-2."""
    s, b = 5, 5
    require(P == (1, -s, b + 2, -s, 1), "initial trace lift")
    traces = []
    for _ in range(4):
        s, b = s * s - 2 * b - 4, (b + 2) ** 2 - 2 * s * s
        traces.append([b, -s, 1])
    return traces[3], traces[2]


def lift(q):
    return [1, q[1], q[0] + 2, q[1], 1]


def trace_basis():
    c = [[2], [0, 1]]
    for _ in range(2, 8 + 2 * N):
        c.append(add([0] + c[-1], c[-2], -1))
    require(c[8] == [2, 0, -16, 0, 20, 0, -8, 0, 1], "trace modulus")
    return c


def multiplication_columns(f, modulus):
    """Columns in the power basis of the monic trace quotient."""
    degree = len(modulus) - 1
    columns = []
    for j in range(degree):
        a = [0] * j + list(f)
        while len(a) > degree:
            lead = a[-1]
            start = len(a) - len(modulus)
            for i, x in enumerate(modulus):
                a[start + i] -= lead * x
            a.pop()
        columns.append(a + [0] * (degree - len(a)))
    return columns


def determinant(columns):
    """Expand along successive columns, reusing each ordered row subset."""
    @lru_cache(maxsize=None)
    def minor(rows):
        if not rows:
            return 1
        col = columns[len(columns) - len(rows)]
        return sum((-1) ** i * col[row] * minor(rows[:i] + rows[i + 1:])
                   for i, row in enumerate(rows))

    return minor(tuple(range(len(columns))))


def trace_norm(u, v, k, c):
    """Pair inverse roots and differentiate the trace determinant by columns."""
    u4, v4 = fourth(u), fourth(v)
    constant = add(add(mul(u4, u4), mul(v4, v4)), mul(c[k], mul(u4, v4)), -1)
    linear = add(mul(c[8], u4), mul(c[8 + k], v4), -1)
    m = multiplication_columns(constant, c[8])
    h = multiplication_columns(linear, c[8])
    derivative = sum(determinant(m[:i] + [h[i]] + m[i + 1:]) for i in range(len(m)))
    return determinant(m), derivative


def main():
    parser = argparse.ArgumentParser(description="Check all eight pairs of oriented shifts.")
    parser.add_argument("--full", action="store_true", help="print exact resultants and derivatives")
    args = parser.parse_args()
    require((J, N, K) == (16, 16, (1, 3, 5, 7, 9, 11, 13, 15)), "parameters")
    a, b = full_powers()
    u, v = trace_powers()
    c = trace_basis()
    require(a == lift(u) == [1, -214242719, 400896961, -214242719, 1], "A")
    require(b == lift(v) == [1, -14639, 28801, -14639, 1], "B")
    ab = full_norm(mul(a, b))[0]
    trace_ab = determinant(multiplication_columns(mul(u, v), c[8]))
    require(ab == trace_ab ** 2 and ab != 0, "denominator and numerator norm")
    print("A =", a, " B =", b)
    print("Res(X^16+1,AB) =", ab)

    rows = {}
    for k in range(1, 2 * N, 2):
        f = add(fourth(a), [0] * k + fourth(b), -1)
        result = full_norm(f)
        require(result == trace_norm(u, v, k, c), f"two norm computations at {k}")
        rows[k] = result
        if args.full:
            print("k, R(0), R'(0) =", k, *result)
    for k in K:
        value, derivative = rows[k]
        require(rows[2 * N - k] == (value, -derivative), f"inverse orientation at {k}")
        require(value > 0 and value % 4 == 2, f"exact dyadic valuation at {k}")

    odd = {k: rows[k][0] // 2 for k in K}
    cutoff = N * N * J
    small = prod(1 + 8 * N * i for i in range(1, cutoff // (8 * N) + 1))
    require(all(MODULUS % i for i in range(2, isqrt(MODULUS) + 1)), "prime modulus")
    squares = {i * i % MODULUS for i in range(MODULUS)}
    print("k digits v2 gcd residue nonsquare mod512")
    residues = []
    for k in K:
        d = odd[k]
        other = prod(odd[l] for l in K if l != k)
        common = gcd(d, rows[k][1] * ab * small * other)
        residue = d % MODULUS
        residues.append(residue)
        require(common == 1, f"small primes, common factors or repeated grid points at {k}")
        require(residue not in squares, f"nonsquare at {k}")
        require(d % (8 * N * 4) == 1, f"norm congruence at {k}")
        print(k, len(str(d)), 1, common, residue, residue not in squares, d % 512)
    require(tuple(residues) == RESIDUES, "certificate residues")
    print("Verified 16 oriented resultants and derivatives by both methods and 8 certificates.")


if __name__ == "__main__":
    main()
