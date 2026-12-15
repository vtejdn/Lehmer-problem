# ---
# author: Yin
# ---
"""Construct and verify the integer majorant for the Lehmer polynomial."""

from fractions import Fraction as Q
from math import factorial


N = 10_000
M = 12 * N
A, B, DEN = 117_628_081_825, 117_628_081_826, 10**11


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def check_constants():
    """Check all numerical separations by rational arithmetic."""
    def polynomial(z):
        return z**10 + z**9 - sum(z**i for i in range(3, 8)) + z + 1

    a, b = Q(A, DEN), Q(B, DEN)
    require(1 < a < b and polynomial(a) < 0 < polynomial(b), "root bracket")
    require(12 * a - 2 > 12, "escape at either endpoint")

    # Lower Taylor bound for exp(.163), upper Taylor bound for exp(.60).
    m = Q("0.163")
    require(b < sum(m**j / factorial(j) for j in range(4)), "log beta")
    u = Q("0.60")
    upper = sum(u**j / factorial(j) for j in range(5))
    upper += u**5 / factorial(5) / (1 - u / 6)
    require(upper < Q("1.84"), "log(1.84)")

    r, delta, scale = Q(3, 40), Q("0.00016"), Q("1.0058")
    require(2 * r**3 / (6 * (1 - r) * (1 - r / 4)) < delta, "Fourier tail")
    require(1 + r**2 + r**4 / 4 + delta < scale, "constant coefficient")
    require(r + r**3 / 2 < scale * r, "first coefficient")
    require((3200 * r, 3200 * r**2 / 2) == (240, 9), "digit weights")
    require(scale - 1 + Q(626, 625) - 1 == Q("0.0074"), "pressure bound")

    h, tmax, curvature = Q(1, 8), Q("0.24"), Q(17, 4)
    require(tmax <= 2 * (h - Q(1, 200)), "truncation for n >= 200")
    z = tmax**2 / 4
    require(z == Q("0.0144") and 2 * z / ((1 + z) * (h - Q(1, 200))) < Q(1, 2),
            "binomial tail for n >= 200")
    t0, t1, t2, t3 = map(Q, ("0.08", "0.12", "0.15", "0.23"))
    require(2 * r == t2 and t0 < t1 < h < t2 < t3 < tmax, "tilt range")
    require(Q(1, 11) > h / 4 and 0 < (t0 / 8)**9 <= (tmax / 2)**9 < 1,
            "number and weight ratios of eligible blocks")
    x = t1**2 / 4
    require(x - x**2 / 2 > Q("0.0035"), "lower bound at .12")
    g2 = Q("0.0074")
    q1 = g2 / (t1 - t0) + curvature * (t1 - t0) / 2
    require(q1 == Q("0.270") and (q1 + curvature * (t2 - t1)) * t2 < h,
            "first continuation")
    q2 = (g2 - Q("0.0035")) / (t2 - t1) + curvature * (t2 - t1) / 2
    require(q2 == Q("0.19375") < Q("0.194"), "slope at .15")
    slope = Q("0.194") + curvature * (t3 - t2)
    require(slope == Q("0.534") and slope * t3 < h, "second continuation")
    g3 = g2 + Q("0.194") * (t3 - t2) + curvature * (t3 - t2)**2 / 2
    require(t3 / h == Q("1.84") and g3 == Q("0.03652") < Q("0.037")
            == h * (1 + u) - m, "final separation")


def construct():
    """Use moving maxima over two or three cells to construct a candidate."""
    windows = []
    for i in range(M):
        lo = A * i // DEN
        hi = B * (i + 1) // DEN
        require(hi - lo in (1, 2), "unexpected cell span")
        windows.append((lo, hi - lo - 1))

    def transfer(f):
        # Position 0 represents signed cell -2N.  Cells outside [-M,M) are zero.
        padded = f[:2*N][::-1] + f + [0] * (windows[-1][0] + 2*N + 3 - M)
        pairs = [x if x >= y else y for x, y in zip(padded, padded[1:])]
        triples = [x if x >= y else y for x, y in zip(pairs, pairs[1:])]
        rows = (pairs, triples)
        result = []
        for j, wide in windows:
            v = rows[wide]
            result.append(9 * (v[j] + v[j+4*N]) + 240 * (v[j+N] + v[j+3*N])
                          + 3200 * v[j+2*N])
        return result

    f = [10**9] * M
    for _ in range(250):
        f = [(z + 3199) // 3200 for z in transfer(f)]
    changes = []
    den = 626 * 3200
    for _ in range(2):
        new = [max(y, (625 * z + den - 1) // den) for y, z in zip(f, transfer(f))]
        changes.append(sum(x != y for x, y in zip(new, f)))
        f = new
    return f, changes


def verify(f):
    """Check every inequality directly without the moving-maxima implementation."""
    require(len(f) == M and all(type(x) is int and x >= 0 for x in f), "vector")
    require(f[0] >= 1, "initial indicator at zero")
    minimum = None
    positive_minimum = None
    for i, x in enumerate(f):
        total = 0
        for d, w in zip(range(-2, 3), (9, 240, 3200, 240, 9)):
            lo = (A * i + DEN * N * d) // DEN
            hi = (B * (i + 1) + DEN * N * d) // DEN
            largest = 0
            for j in range(lo, hi + 1):
                k = j if j >= 0 else -j - 1
                if k < M:
                    largest = max(largest, f[k])
            total += w * largest
        margin = 626 * 3200 * x - 625 * total
        require(margin >= 0, f"cell {i} has margin {margin}")
        if minimum is None or margin < minimum:
            minimum = margin
        if x and (positive_minimum is None or margin < positive_minimum):
            positive_minimum = margin
    return minimum, positive_minimum


def main():
    check_constants()
    f, changes = construct()
    minimum, positive_minimum = verify(f)
    print("cells", len(f), "positive", sum(x > 0 for x in f))
    print("changes", *changes)
    print("f[0]", f[0], "max", max(f))
    print("sum", sum(f), "weighted", sum(i * x for i, x in enumerate(f, 1)))
    print("minimum margin", minimum, "on positive cells", positive_minimum)
    print("Exact rational comparisons and all cell inequalities verified.")


if __name__ == "__main__":
    main()
