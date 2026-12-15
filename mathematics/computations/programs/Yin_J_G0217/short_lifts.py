"""Short representatives of the residue 1 in two Salem orders. No imports beyond the standard library."""
from fractions import Fraction
from math import lcm


P8 = (1, 0, 0, -1, -1, -1, 0, 0, 1)
P10 = (1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1)


def powers(p, size):
    vector = (1,) + (0,) * (len(p) - 2)
    result = []
    for _ in range(size):
        result.append(vector)
        head = vector[-1]
        vector = tuple(a - head * c for a, c in zip((0,) + vector[:-1], p))
    return result


def invert_relation(x, n):
    d = len(x[0])
    rows = [[Fraction(x[n + j][i] - (j == i)) for j in range(d)]
            + [Fraction(j == i) for j in range(d)] for i in range(d)]
    det = Fraction(1)
    for i in range(d):
        pivot = next(j for j in range(i, d) if rows[j][i])
        if i != pivot:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            det = -det
        c = rows[i][i]
        det *= c
        rows[i] = [a / c for a in rows[i]]
        for j in range(d):
            if j != i:
                rows[j] = [a - rows[j][i]*b for a, b in zip(rows[j], rows[i])]
    assert det.denominator == 1
    inv = [r[d:] for r in rows]
    scale = lcm(*(a.denominator for r in inv for a in r))
    return abs(int(det)), scale, [[int(a*scale) for a in r] for r in inv]


def dot(a, b):
    return sum(c*d for c, d in zip(a, b))


def words(length, limit):
    # A deterministic list of binary strings. Existence uses the witnesses only.
    modulus = 2 ** 128
    state = 173
    for _ in range(limit):
        state = (state * 0x2360ED051FC65DA44385DF649FCCF645 + 157) % modulus
        yield state >> (128 - length)


def find_pair(p):
    d = len(p) - 1
    x = powers(p, 2*d*d + d)
    trials = []
    for n in range(d*d, 2*d*d + 1):
        order, scale, inv = invert_relation(x, n)
        trials.append((order, n, scale, inv))
    for order, n, scale, inv in sorted(trials)[:5]:
        length = n // 2 + 1
        table = {}
        for word in words(length, 60000):
            v = tuple(sum(x[i][j] for i in range(length) if word >> i & 1)
                      for j in range(d))
            u = tuple(dot(row, v) for row in inv)
            key = tuple(a % scale for a in u)
            if key not in table:
                table[key] = (word, u)
                continue
            prev, last = table[key]
            if u == last:
                continue
            g = tuple(((word >> i) & 1) - ((prev >> i) & 1) for i in range(length))
            q = tuple((a - b)//scale for a, b in zip(u, last))
            print("degree", d, "n", n, "order", order, "scale", scale)
            print("g", "".join("-0+"[a + 1] for a in g))
            print("quotient", q)
            return n, g, q
    raise AssertionError("Search ended without a certificate")


def reduce_poly(coefficients, p):
    # Independent of the vectors used in the search.
    r = list(coefficients)
    d = len(p) - 1
    for i in range(len(r) - 1, d - 1, -1):
        head = r[i]
        for j in range(d+1):
            r[i-d+j] -= head*p[j]
        assert r[i] == 0
    return tuple((r + [0]*d)[:d])


def check(p, n, g, q):
    d = len(p) - 1
    assert d*d <= n <= 2*d*d and len(g) == n//2 + 1 and len(q) == d
    assert all(c in (-1, 0, 1) for c in g)
    assert any(reduce_poly(g, p))
    # g = (X^n - 1) q in the power basis.
    r = list(g) + [0]*(n + d - len(g))
    for j in range(d):
        r[j] += q[j]
        r[j+n] -= q[j]
    assert not any(reduce_poly(r, p))
    words_seen = {reduce_poly([1], p)}
    top = 3*n//4 - n//2
    for shift in range(1, top+1):
        f = [1] + [0]*(shift-1) + list(g)
        assert len(f) - 1 <= 3*n//4 and all(c in (-1, 0, 1) for c in f)
        residue = reduce_poly(f, p)
        assert any(residue) and residue not in words_seen
        assert tuple(-t for t in residue) not in words_seen
        words_seen.add(residue)
    print("verified classes", len(words_seen))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for polynomial in (P8, P10):
        check(polynomial, *find_pair(polynomial))
