"""Exact finite calculations for Yin_C_G0858_v20. Coefficients ascend throughout."""

from itertools import product
from math import comb, gcd, lcm

P = [1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1]
PERIOD = 1_339_816_678_200
PRIME = 131
G = 9
N = lcm(*range(1, 2 * (2 * G) ** 2 + 1))

# Monic moduli, in extension degrees 1, 2, 3, 4.
FIELDS = {
    5: [[0, 1], [2, 0, 1], [1, 1, 0, 1], [2, 0, 0, 0, 1]],
    7: [[0, 1], [1, 0, 1], [2, 0, 0, 1], [1, 1, 0, 0, 1]],
}


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def trim(a, p):
    b = [v % p for v in a]
    while b and not b[-1]:
        b.pop()
    return b


def rem(a, f, p):
    """Polynomial remainder over F_p. The zero polynomial is the empty list."""
    b = trim(a, p)
    inverse = pow(f[-1], -1, p)
    for k in range(len(b) - len(f), -1, -1):
        c = b[k + len(f) - 1] * inverse % p
        for j, v in enumerate(f):
            b[k + j] = (b[k + j] - c * v) % p
    return trim(b, p)


def poly_gcd(a, b, p):
    a, b = trim(a, p), trim(b, p)
    while b:
        a, b = b, rem(a, b, p)
    return [v * pow(a[-1], -1, p) % p for v in a]


def derivative(f):
    return [i * f[i] for i in range(1, len(f))]


def binary_power(base, n, multiply, one):
    result = one
    while n:
        if n & 1:
            result = multiply(result, base)
        n //= 2
        if n:
            base = multiply(base, base)
    return result


def poly_power(a, n, f, p):
    return binary_power(a, n, lambda x, y: rem(mul(x, y), f, p), [1])


def squared_roots(f):
    h = mul(f, [v * (-1) ** i for i, v in enumerate(f)])
    check(not any(h[1::2]), "odd coefficient in power identity")
    return h[::2]


def trace_polynomial(f):
    """Strip off x^m times powers of (x + 1/x), highest powers first."""
    m = (len(f) - 1) // 2
    residual = f[:]
    t = [0] * (m + 1)
    for i in range(m, -1, -1):
        t[i] = residual[m + i]
        for j in range(i + 1):
            residual[m - i + 2 * j] -= t[i] * comb(i, j)
    check(not any(residual), "trace polynomial reconstruction failed")
    return t


def determinant(matrix, p):
    a = [row[:] for row in matrix]
    det = 1
    for j in range(len(a)):
        k = next((i for i in range(j, len(a)) if a[i][j] % p), None)
        if k is None:
            return 0
        if k != j:
            a[k], a[j] = a[j], a[k]
            det = -det
        det = det * a[j][j] % p
        inverse = pow(a[j][j], -1, p)
        for i in range(j + 1, len(a)):
            c = a[i][j] * inverse % p
            a[i] = [(x - c * y) % p for x, y in zip(a[i], a[j])]
    return det


def resultant(a, b, p):
    m, n = len(a) - 1, len(b) - 1
    rows = [[0] * i + a[::-1] + [0] * (n - 1 - i) for i in range(n)]
    rows += [[0] * j + b[::-1] + [0] * (m - 1 - j) for j in range(m)]
    return determinant(rows, p)


def good_reduction(f, p):
    check(f[-1] == 1 and len(f) % 2 == 1, "wrong even-degree model")
    r = resultant(f, derivative(f), p)
    check(r and poly_gcd(f, derivative(f), p) == [1], "singular model")
    return r


def mat_mul(a, b, p):
    cols = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) % p for col in cols] for row in a]


def interpolate_char(a, p):
    """Recover det(tI-A) by Lagrange interpolation at 0,...,dim(A)."""
    n = len(a)
    out = [0] * (n + 1)
    for t in range(n + 1):
        mat = [[t * (i == j) - x for j, x in enumerate(row)] for i, row in enumerate(a)]
        term = [determinant(mat, p)]
        for u in range(n + 1):
            if u != t:
                c = pow(t - u, -1, p)
                term = mul(term, [-u * c, c])
        out = [(x + y) % p for x, y in zip(out, term)]
    return out


def newton_char(a, p):
    n = len(a)
    b = a
    sums, coefficients = [0], [1]
    for k in range(1, n + 1):
        sums.append(sum(b[i][i] for i in range(n)) % p)
        total = sum(coefficients[k - j] * sums[j] for j in range(1, k + 1))
        coefficients.append(-total * pow(k, -1, p) % p)
        b = mat_mul(a, b, p)
    return coefficients[::-1]


def spectra(f):
    p = PRIME
    check(len(f) == 2 * G + 3 and f[0] == 1, "wrong Frobenius input")
    r = good_reduction(f, p)
    coefficients = [1]
    for _ in range((p - 1) // 2):
        coefficients = [v % p for v in mul(coefficients, f)]
    h = [[coefficients[p * i - j] for j in range(1, G + 1)] for i in range(1, G + 1)]
    char = newton_char(h, p)
    check(char[0] and char == interpolate_char(h, p), "unit spectrum check failed")
    identity = [[int(i == j) for j in range(G)] for i in range(G)]
    hn = binary_power(h, N, lambda a, b: mat_mul(a, b, p), identity)
    powered = newton_char(hn, p)

    # A second calculation uses multiplication by t^N in F_p[t]/char(t).
    t_power = poly_power([0, 1], N, char, p)
    cols = [rem([0] * j + t_power, char, p) for j in range(G)]
    transpose = [col + [0] * (G - len(col)) for col in cols]
    check(powered == interpolate_char(transpose, p), "powered spectrum mismatch")
    return r, char, powered


def check_modulus(f, n, p):
    check(len(f) == n + 1 and f[-1] == 1, "wrong field degree")
    for j in range(1, 1 + n // 2):
        for lo in product(range(p), repeat=j):
            check(rem(f, list(lo) + [1], p), "reducible field modulus")


def count_points(pair, n, f, p):
    check_modulus(f, n, p)
    q = p ** n
    elements = [trim(a, p) for a in product(range(p), repeat=n)]
    squares = {tuple(rem(mul(x, x), f, p)) for x in elements}
    check(len(squares) == (q + 1) // 2, "wrong square count")
    counts = [2, 2]  # Two points at infinity on each monic even-degree model.
    for x in elements:
        for i, t in enumerate(pair):
            y = []
            for v in reversed(t):
                y = rem(mul(y, x), f, p) or [0]
                y[0] = (y[0] + v) % p
            y = trim(y, p)
            value = 0 if not y else (1 if tuple(y) in squares else -1)
            check(poly_power(y, (q - 1) // 2, f, p) == trim([value], p),
                  "square enumeration and Euler criterion disagree")
            counts[i] += 1 + value
    return counts


def jacobian_order(counts, p):
    sums = [0] + [1 + p ** n - count for n, count in enumerate(counts, 1)]
    c = [1]
    for k in range(1, 5):
        total = -sum(c[k - j] * sums[j] for j in range(1, k + 1))
        check(total % k == 0, "nonintegral Newton coefficient")
        c.append(total // k)
    return sum(c) + sum(c[i] * p ** (4 - i) for i in range(4))


def infinity_minor(t):
    p = 7
    f = t[::-1] + [0] * 18
    g = [1]
    for k in range(1, 29):
        g.append((f[k] - sum(g[j] * g[k - j] for j in range(1, k))) * 4 % p)
    check(trim(mul(g, g)[:29], p) == trim(f, p), "wrong square root at infinity")
    return determinant([[g[k - j] for j in range(12)] for k in range(17, 29)], p)


def main():
    check(trace_polynomial(P) == [3, 4, -5, -5, 1, 1], "wrong Lehmer input")
    p2 = squared_roots(P)
    p4 = squared_roots(p2)
    p8 = squared_roots(p4)
    pair = [mul(p2, p4), mul(p4, p8)]
    traces = [trace_polynomial(f) for f in pair]
    check(all(len(t) == 11 for t in traces), "wrong quotient degree")
    results = []
    for i, t in enumerate(traces, 1):
        results.append(f"T{i} = {t}")
    data = [spectra(f) for f in pair]
    for i, (r, char, powered) in enumerate(data, 1):
        results += [f"F{i} mod {PRIME}: resultant {r}", f"char = {char}",
                    f"powered = {powered}"]
    a, b = (entry[2] for entry in data)
    check(poly_gcd(a, b, PRIME) == [1], "common powered eigenvalue")
    sep = resultant(a, b, PRIME)
    check(sep, "zero powered resultant")
    results.append(f"powered gcd = [1], resultant = {sep}")

    orders = {}
    for p, moduli in FIELDS.items():
        reduction = [good_reduction(t, p) for t in traces]
        results.append(f"p = {p}, quotient resultants = {reduction}")
        rows = [count_points(traces, n, moduli[n - 1], p) for n in range(1, 5)]
        orders[p] = []
        for i, counts in enumerate(zip(*rows), 1):
            order = jacobian_order(counts, p)
            orders[p].append(order)
            results.append(f"T{i}: counts {counts}, order {order}")
    for i, (u, v) in enumerate(zip(orders[5], orders[7]), 1):
        check(u % 7 and v % 5 and 16 % gcd(u, v) == 0, "torsion bound failed")
        value = infinity_minor(traces[i - 1])
        check(value, "singular infinity minor")
        results.append(f"T{i}: gcd {gcd(u, v)}, infinity minor mod 7 = {value}")
    for p in (5, 7, PRIME):
        residue = poly_power([0, 1], PERIOD, P, p)
        check(residue == [1], "period check failed")
        results.append(f"x^{PERIOD} mod (P,{p}) = {residue}")
    print(*results, sep="\n")


if __name__ == "__main__":
    main()
