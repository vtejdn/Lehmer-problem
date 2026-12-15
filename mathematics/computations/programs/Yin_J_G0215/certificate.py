"""Yin's exact certificates for the mixed determinant in C917 v198."""

from fractions import Fraction
from itertools import permutations
from math import gcd, isqrt, prod


def require(condition, message):
    if not condition:
        raise ValueError(message)


def multiply(f, g):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i + j] += a * b
    return h


def lift(f, prime):
    """Divide f(z**prime) by f(z) exactly for the prescribed cyclotomic inputs."""
    remainder = [0] * (prime * (len(f) - 1) + 1)
    remainder[::prime] = f
    quotient = [0] * (len(remainder) - len(f) + 1)
    require(f[-1] == 1, "nonmonic divisor")
    for i in reversed(range(len(quotient))):
        quotient[i] = remainder[i + len(f) - 1]
        for k, a in enumerate(f):
            remainder[i + k] -= quotient[i] * a
    require(not any(remainder), "cyclotomic remainder")
    return quotient


def determinant(matrix):
    """Eliminate over the integers, recording each change of determinant."""
    rows = [row[:] for row in matrix]
    factor = Fraction(1)
    for i in range(len(rows)):
        pivot = next((r for r in range(i, len(rows)) if rows[r][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            factor = -factor
        p = rows[i][i]
        for r in range(i + 1, len(rows)):
            a = rows[r][i]
            if a:
                tail = [p * x - a * y for x, y in zip(rows[r][i + 1:], rows[i][i + 1:])]
                content = gcd(*tail)
                if content == 0:
                    return 0
                rows[r][i:] = [0] + [x // content for x in tail]
                factor *= Fraction(content, p)
    value = factor * prod(row[i] for i, row in enumerate(rows))
    require(value.denominator == 1, "nonintegral determinant")
    return value.numerator


def rational_determinant(matrix):
    """Use rational row additions and the product of pivots."""
    rows = [list(map(Fraction, row)) for row in matrix]
    value = Fraction(1)
    while rows:
        i = max(range(len(rows)), key=lambda r: abs(rows[r][0]))
        pivot = rows.pop(i)
        if not pivot[0]:
            return 0
        value *= (-1) ** i * pivot[0]
        for r, row in enumerate(rows):
            ratio = row[0] / pivot[0]
            rows[r] = ([x - ratio * y for x, y in zip(row[1:], pivot[1:])]
                       if ratio else row[1:])
    return value


def evaluate(f, t):
    return sum(a * t**i for i, a in enumerate(f))


def verify_power(f, powered, j):
    """Evaluate the norm of f(w) modulo w**j - t by permutation expansion."""
    require(len(f) == len(powered), "degree of the full power")
    for t in range(1, len(f) + 1):
        matrix = [[0] * j for _ in range(j)]
        for c in range(j):
            for h, a in enumerate(f):
                e, r = divmod(c + h, j)
                matrix[r][c] += a * t**e
        norm = 0
        for s in permutations(range(j)):
            inversions = sum(s[r] > s[c] for r in range(j) for c in range(r + 1, j))
            norm += (-1) ** inversions * prod(matrix[r][s[r]] for r in range(j))
        require(norm == evaluate(powered, t), f"full power at {t}")


def circulant(f, q):
    column = f + [0] * (q - len(f))
    return [[column[(r - c) % q] for c in range(q)] for r in range(q)]


def gram_column(f, q):
    d = len(f) - 1
    coefficients = multiply(f, f) + [0] * (q - 2 * d - 1)
    return coefficients[d:] + coefficients[:d]


def certify(f, powered, j, q):
    d = len(f) - 1
    for prime in (j, q):
        require(prime >= 2 and all(prime % r for r in range(2, isqrt(prime) + 1)),
                "nonprime parameter")
    require(q > 2 * d and d >= 2 and d % 2 == 0, "degree or period")
    for g in (f, powered):
        require(g == g[::-1] and g[0] == 1, "reciprocity or normalization")
    verify_power(f, powered, j)
    residues = {r * r % q for r in range(1, q)}
    require(len(residues) == (q - 1) // 2, "residue count")
    b, a = circulant(f, q), circulant(powered, q)
    b_cols, a_cols = list(zip(*b)), list(zip(*a))
    mixed = []
    for c in range(q):
        cols = a_cols if c in residues else b_cols
        mixed.append([sum(x * y for x, y in zip(col, cols[c])) for col in cols])
    mixed = [list(row) for row in zip(*mixed)]
    # Rebuild the shifts and the autocorrelations by polynomial multiplication.
    for matrix, g in ((b, f), (a, powered)):
        coeffs = g + [0] * (q - len(g))
        for c in range(q):
            require([row[c] for row in matrix] == coeffs[-c:] + coeffs[:-c],
                    "circulant column")
    bg, ag = gram_column(f, q), gram_column(powered, q)
    for c in range(q):
        square = any((s * s - c) % q == 0 for s in range(1, (q + 1) // 2))
        col = ag if square else bg
        require([row[c] for row in mixed] == col[-c:] + col[:-c], "mixed column")
    values = tuple(determinant(m) for m in (b, a, mixed))
    require(values == tuple(rational_determinant(m) for m in (b, a, mixed)),
            "determinant mismatch")
    require(values[0] and values[1] and values[2] > 0, "nonsingularity or sign")
    return values


def main():
    cases = [
        ("Phi12", [1, 0, -1, 0, 1], [1, -2, 3, -2, 1], 11, (1, 1, 542945)),
        ("Lehmer", [1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1],
         [1, -1, 0, -1, 1, -1, 1, -1, 0, -1, 1], 37,
         (-1, -1, 45913993702060581183681)),
    ]
    results = []
    for name, f, powered, q, expected in cases:
        values = certify(f, powered, 2, q)
        require(values == expected and abs(values[0] * values[1]) == 1 < values[2],
                name + " witness")
        if name == "Lehmer":
            require(10**10 * evaluate(f, Fraction(11, 10)) == -10741979489,
                    "Lehmer endpoint")
        results.append((name, 2, q, values))

    base = [1, -3, 1]
    v = lift([1, -1, 1], 7)
    f = multiply(base, lift(v, 5))
    powered = [1, -123, 1]
    for _ in range(4):
        powered = multiply(powered, v)
    require(len(f) == 51 and len(v) == 13 and v[1] == 1, "squarefree example")
    values = certify(f, powered, 5, 101)
    # The unpadded determinants are 2 - (lambda**n + lambda**(-n)).
    traces = [2, 3]
    for _ in range(2, 506):
        traces.append(3 * traces[-1] - traces[-2])
    require(values[:2] == (2 - traces[101], 2 - traces[505]), "endpoint determinants")
    require(10**472 <= values[2] < 10**473 and values[2] % 1000000007 == 276215454,
            "mixed determinant summary")
    results.append(("base*Phi210", 5, 101, values))
    for name, j, q, values in results:
        print(f"{name} j={j} q={q} detB={values[0]} detA={values[1]} Delta={values[2]}")


if __name__ == "__main__":
    main()
