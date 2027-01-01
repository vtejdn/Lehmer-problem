"""Exact coefficient checks for the deletion of the central exponent."""

from math import gcd


EXCEPTIONS = {0: 19, 1: 44, 5: 78, 8: 114}
S_LIMIT = 50
H_LIMIT = 10
J_SMALL = 30
J_LARGE = 10


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def log_derivative(terms, order, target):
    """Return [t^target] t A'(t)/A(t) in Z[Q]/(Q^order - 1)."""
    # Each triple (d,e,x) contributes x t^d Q^e to A.
    require([term for term in terms if term[0] == 0] == [(0, 0, 1)], terms)
    shifts = [(d, e % order, x) for d, e, x in terms if d > 0]
    rows = [[0] * order for _ in range(target + 1)]
    for n in range(1, target + 1):
        row = rows[n]
        for d, e, x in shifts:
            if d == n:
                row[e] += n * x
            elif d < n:
                for i, y in enumerate(rows[n - d]):
                    if y:
                        row[(i + e) % order] -= x * y
    return rows[target]


def fixed_s():
    checks = []
    for s in range(S_LIMIT):
        n = EXCEPTIONS.get(s, 12 * (s + 1) + 5)
        require(1 <= n <= 25 * (s + 1), (s, n))
        terms = []
        j = 0
        while True:
            d = j * (s + 1) + j * (j - 1) // 2
            if d > n:
                break
            terms.append((d, 0, (-1) ** j))
            j += 1
        value, = log_derivative(terms, 1, n)
        excess = abs(value) - 12 * n
        require(excess > 0, (s, n, value))
        checks.append((excess, s, n, value))
    return checks


def numerator(h, b, c):
    """Expand A at w=t^b, v=Q^c t^(h-b), zeta=Q^b."""
    a = h - b
    terms = []
    for j in range(5):
        row = [(b * j, b * (j * (j + 1) // 2), (-1) ** j)]
        for ell in range(4):
            if ell < j:
                d, e = a, c - ell * b
            else:
                d, e = a + 2 * b, c + (ell + 2) * b
            row += [(u + d, v + e, -x) for u, v, x in row]
        terms.extend(row)
    require(max(d for d, e, x in terms) <= 4 * (h + b), (h, b, c))
    return terms


def square_sum(row):
    """Sum the four squared absolute values at primitive fifth roots."""
    require(len(row) == 5, row)
    return 5 * sum(x * x for x in row) - sum(row) ** 2


def check_radius(total, degree_bound, j):
    require(total * 5 ** (2 * j) > 4 * degree_bound ** 2 * 6 ** (2 * j),
            (total, degree_bound, j))


def large_h():
    # The v-free part uses b=1 after taking out the common multiplier b.
    terms = [(j, j * (j + 1) // 2, (-1) ** j) for j in range(5)]
    row = log_derivative(terms, 5, J_LARGE)
    total = square_sum(row)
    check_radius(total, 28, J_LARGE)
    return row, total


def small_h():
    checks = []
    for h in range(2, H_LIMIT + 1):
        for b in range(1, h):
            if h > 6 * b or gcd(h, b) != 1:
                continue
            for c in range(5):
                terms = numerator(h, b, c)
                row = log_derivative(terms, 5 * b, J_SMALL * b)
                require(all(x == 0 for i, x in enumerate(row) if i % b),
                        (h, b, c, row))
                total = square_sum(row[::b])
                check_radius(total, 4 * (h + b), J_SMALL)
                checks.append((total, h, b, c))
    require(len(checks) == 135, len(checks))
    return checks


def main():
    fixed = fixed_s()
    row, total = large_h()
    coupled = small_h()
    print("fixed s cases", len(fixed))
    print("minimum (excess, s, N, coefficient)", min(fixed))
    print("large h vector", row)
    print("large h square sum", total)
    print("small h cases", len(coupled))
    print("minimum (square sum, h, b, c)", min(coupled))


if __name__ == "__main__":
    main()
