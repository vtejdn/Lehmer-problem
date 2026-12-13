"""Exact three-site trace packet checks for Yin_C_G0928_v7. No file I/O."""

from fractions import Fraction as F
from itertools import product
from math import comb, gcd, isqrt, lcm

LABELS = (0, 1, 3, 4)
K, M = len(LABELS), 10
TRIPLES = tuple(product(range(K), repeat=3))
Y = tuple(int(i == j == k) for i, j, k in TRIPLES)
PRECISIONS = (1, 8, 160, 512)
SCALE = 1 << 24
LEHMER = [1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1]
SEED = [-1, 0, -1, 1]  # x^3 - x^2 - 1, ascending order


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def completion(d):
    return SEED[::-1] + [0] * (d - 7) + SEED


# Each entry gives a prime, a denominator and points for alternating trace signs,
# and the lower endpoint numerator for an exterior interval of length 10^-10.
WITNESSES = {
    10: (2, 10, [-20, -18, -14, -5, 10], 11762808182),
    28: (7, 10, [-20, -19, -18, -16, -13, -9, -5, -2, 3, 7, 12, 16, 19, 20],
         14656439468),
    40: (107, 20, [-40, -39, -38, -36, -33, -29, -24, -19, -13, -8, -3,
                    4, 10, 16, 22, 28, 32, 36, 39, 40], 14655719732),
}


def evaluate(poly, x):
    result = 0
    for a in reversed(poly):
        result = result * x + a
    return result


def trace_polynomial(poly):
    g = (len(poly) - 1) // 2
    remainder = poly.copy()
    trace = [0] * (g + 1)
    for k in range(g, -1, -1):
        trace[k] = remainder[g + k]
        for j in range(k + 1):
            remainder[g - k + 2 * j] -= trace[k] * comb(k, j)
    check(not any(remainder) and trace[-1] == 1, "trace lift")
    return trace


def reduced(poly, p):
    result = [a % p for a in poly]
    while result and result[-1] == 0:
        result.pop()
    return result


def mod_poly(poly, divisor, p):
    remainder = reduced(poly, p)
    inverse = pow(divisor[-1], -1, p)
    while len(remainder) >= len(divisor):
        factor = remainder[-1] * inverse % p
        for i, a in enumerate(reversed(divisor), 1):
            remainder[-i] -= factor * a
        remainder = reduced(remainder, p)
    return remainder


def multiply_mod(left, right, modulus, p):
    result = [0] * (len(left) + len(right))
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return mod_poly(result, modulus, p)


def check_irreducible(trace, p):
    check(p >= 2 and all(p % i for i in range(2, isqrt(p) + 1)), "prime")
    modulus = reduced(trace, p)
    power = [0, 1]
    for j in range(1, (len(trace) - 1) // 2 + 1):
        base, power = power, [1]
        for _ in range(p):
            power = multiply_mod(power, base, modulus, p)
        difference = power + [0, 0]
        difference[1] -= 1
        a, b = modulus, reduced(difference, p)
        while b:
            a, b = b, mod_poly(a, b, p)
        check(len(a) == 1, ("modular factor", p, j))


def certified_root(poly):
    d = len(poly) - 1
    prime, denom, points, lower = WITNESSES[d]
    check(poly[0] == poly[-1] == 1 and poly == poly[::-1], "reciprocity")
    trace = trace_polynomial(poly)
    check_irreducible(trace, prime)
    grid = [F(n, denom) for n in points]
    check(len(grid) == d // 2 and -2 <= grid[0] and grid[-1] <= 2, "grid")
    for x, y in zip(grid, grid[1:]):
        check(x < y and evaluate(trace, x) * evaluate(trace, y) < 0, "signs")
    lo, hi = F(lower, 10**10), F(lower + 1, 10**10)
    check(F(8, 7) < lo and evaluate(poly, lo) < 0 < evaluate(poly, hi), "root")
    for _ in range(600):
        mid = (lo + hi) / 2
        value = evaluate(poly, mid)
        check(value != 0, "unexpected rational root")
        if value < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def traces(poly, nmax):
    d = len(poly) - 1
    values = [d]
    for n in range(1, nmax + 1):
        total = sum(poly[d - j] * values[n - j] for j in range(1, min(n, d + 1)))
        values.append(-total - (n * poly[d - n] if n <= d else 0))
    # Compare against diagonal coefficients of multiplication by x^n modulo P.
    powers = [[1] + [0] * (d - 1)]
    for _ in range(nmax + d - 1):
        v = powers[-1]
        powers.append([a - v[-1] * b for a, b in zip([0] + v[:-1], poly[:-1])])
    diagonal = [sum(powers[j + n][j] for j in range(d)) for n in range(nmax + 1)]
    check(diagonal == values, "Newton and multiplication traces")
    return values


def increments(poly):
    values = traces(poly, 4 * (M - 1))
    delta = [values[2 * n] - values[n] for n in range(2 * M - 1)]
    check(all(a % 2 == 0 for a in delta), "dyadic divisibility")
    return [a // 2 for a in delta]


def hankel(g):
    return [g[i:i + M] for i in range(M)]


def eliminate(matrix):
    # Reduce [H | J] where J selects the four columns indexed by 2a_k.
    rows = [[F(x) for x in row] + [F(i == 2 * a) for a in LABELS]
            for i, row in enumerate(matrix)]
    rank, det = 0, F(1)
    for j in range(M):
        pivot = next((i for i in range(rank, M) if rows[i][j]), None)
        if pivot is None:
            continue
        if pivot != rank:
            rows[pivot], rows[rank] = rows[rank], rows[pivot]
            det = -det
        scale = rows[rank][j]
        det *= scale
        rows[rank] = [x / scale for x in rows[rank]]
        for i in range(M):
            if i != rank:
                c = rows[i][j]
                rows[i] = [x - c * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    if rank < M:
        return rank, 0, None
    check(det.denominator == 1, "integer determinant")
    return rank, int(det), [row[M:] for row in rows]


def decoder(c, q):
    mod = 1 << q
    half = mod // 2
    return [[(v.numerator * pow(v.denominator, -1, mod) + half) % mod - half
             for v in row] for row in c]


def check_columns(h, b, modulus=None):
    for i, row in enumerate(h):
        for k, a in enumerate(LABELS):
            delta = sum(row[t] * b[t][k] for t in range(M)) - int(i == 2 * a)
            check((delta if modulus is None else delta % modulus) == 0, "decoder equation")


def packet(g, b):
    return tuple(sum(b[t][k] * g[LABELS[i] + LABELS[j] + t] for t in range(M))
                 for i, j, k in TRIPLES)


def unique_round(lo, hi, scale):
    n = round(lo * scale)
    check(2 * n - 1 < 2 * lo * scale <= 2 * hi * scale < 2 * n + 1,
          "rounding interval meets a tie")
    return n


def rounded_legs(interval, b, power):
    lo, hi = interval
    v = [unique_round(lo**(power * a), hi**(power * a), SCALE) for a in LABELS]
    w = []
    for k in range(K):
        lower = sum(row[k] * (lo if row[k] >= 0 else hi)**(power * t)
                    for t, row in enumerate(b))
        upper = sum(row[k] * (hi if row[k] >= 0 else lo)**(power * t)
                    for t, row in enumerate(b))
        w.append(unique_round(lower, upper, SCALE))
    return v, w


def independent(a, b):
    return any(a[i] * b[j] != b[i] * a[j] for i, j in product(range(K), repeat=2))


def exterior(interval, b):
    v1, w1 = rounded_legs(interval, b, 1)
    v2, w2 = rounded_legs(interval, b, 2)
    check(independent(v1, v2) and independent(w1, w2), "two independent columns")
    numerators = tuple(v2[i] * v2[j] * w2[k] - v1[i] * v1[j] * w1[k]
                       for i, j, k in TRIPLES)
    denominator = 2 * SCALE**3
    check(gcd(denominator, *numerators) == 1, "minimal common denominator")
    return numerators, denominator


def compare_square(square, multiplier=10**6):
    n = isqrt(square.numerator * multiplier**2 // square.denominator)
    check(n**2 <= square * multiplier**2 < (n + 1)**2, "square root enclosure")
    return n


def unrounded_error(interval, b, u):
    # For z>1, (z^(2n)-z^n)/2 is nondecreasing. Enclose each signed contraction.
    lo, hi = interval
    pairs = [((lo**(2 * n) - lo**n) / 2, (hi**(2 * n) - hi**n) / 2)
             for n in range(2 * M - 1)]
    lower_sum, upper_sum = F(0), F(0)
    for (i, j, k), target in zip(TRIPLES, u):
        offset = LABELS[i] + LABELS[j]
        lower, upper = F(target), F(target)
        for t, row in enumerate(b):
            a, z = (row[k] * x for x in pairs[offset + t])
            lower, upper = lower - max(a, z), upper - min(a, z)
        lower_sum += 0 if lower <= 0 <= upper else min(lower**2, upper**2)
        upper_sum += max(lower**2, upper**2)
    result = compare_square(lower_sum / K)
    check(result == compare_square(upper_sum / K), "unrounded error enclosure")
    return result


def eight_bit_test(interval, b, u):
    t = F(unique_round(*interval, 256), 256)
    moments = [(t**(2 * n) - t**n) / 2 for n in range(2 * M - 1)]
    z = packet(moments, b)
    check(lcm(*(x.denominator for x in z)) == 1 << 273, "eight-bit denominator")
    return t, compare_square(sum((x - y)**2 for x, y in zip(u, z)) / K)


def padding(g, b, u):
    shift = [n % 2 for n in range(len(g))]
    change = packet(shift, b)
    sums = [sum(row[k] for row in b) for k in range(K)]
    check(sums == [-4, -4, -2, -3] and not any(any(row) for row in b[::2]),
          "odd rows and their sums")
    check(sum(v * v for v in change) == 90 * K, "normalized shift")
    for count in (2, 4, 8, 16, 128):
        padded = [v + count * w for v, w in zip(g, shift)]
        _, det, rational = eliminate(hankel(padded))
        check(det % 2 == 1 and decoder(rational, 1) == b, "padded decoder")
        check(packet(padded, b) == tuple(x + count * y for x, y in zip(u, change)),
              "padded packet")


def calibrate(poly):
    degree = len(poly) - 1
    interval = certified_root(poly)
    g = increments(poly)
    h = hankel(g)
    rank, det, rational = eliminate(h)
    result = [f"d={degree} rank={rank} det={det} g={g}"]
    if degree == 40:
        check(rank == 6 and g == increments(SEED), "singular completion")
        # A linear functional killing all columns but taking value 1 on e_0.
        relation = (1, 2, 2, 0, -1, -2, 1)
        for start in range(M - 6):
            for t in range(M):
                check(sum(a * h[start + i][t] for i, a in enumerate(relation)) == 0,
                      "degree-six recurrence")
        check(relation[0] == 1 and set(range(7)) <= {i + j for i in LABELS for j in LABELS},
              "inconsistent diagonal equations modulo two")
        return result
    expected = {10: -4940116089, 28: -11226440937}
    check(det == expected[degree] and det % 2, "decoder determinant")
    check_columns(h, rational)
    check(packet(g, rational) == Y, "exact rational restriction")
    common = lcm(*(x.denominator for row in rational for x in row))
    check(common == abs(det), "minimal rational decoder denominator")
    max_num = max(abs(x * common) for row in rational for x in row)
    real_floor = unrounded_error(interval, rational, Y)
    result.append(f"rational denominator={common} max_numerator={max_num} "
                  f"unrounded_micro={real_floor}")
    for q in PRECISIONS:
        b = decoder(rational, q)
        check_columns(h, b, 1 << q)
        u = packet(g, b)
        check(all((y - x) % (1 << q) == 0 for x, y in zip(u, Y)), "G congruence")
        z, den = exterior(interval, b)
        check(den == 1 << 73, "24-bit denominator")
        error = F(sum((den * x - y)**2 for x, y in zip(u, z)), K * den**2)
        shift = 0 if q <= 8 else q
        scaled = compare_square(error / (1 << (2 * shift)))
        alpha = (1 + isqrt((9 * error.numerator) // error.denominator)).bit_length() - 1
        check((2**alpha - 1)**2 <= 9 * error < (2**(alpha + 1) - 1)**2, "alpha")
        check(error > 1 and (q != 512 or error > 10**310), "relative error")
        bits = [max(abs(x).bit_length() for x in values)
                for values in ([x for row in b for x in row], u, z)]
        result.append(f"q={q} bits(B,U,2^73 Z)={bits} shift={shift} "
                      f"scaled_micro={scaled} floor_alpha={alpha} beta={F(73, 73 + q)}")
        if q == 1:
            t, coarse = eight_bit_test(interval, b, u)
            result.append(f"q=1 root8={t} coarse_micro={coarse} "
                          f"unrounded_micro={unrounded_error(interval, b, u)}")
            if degree == 10:
                padding(g, b, u)
                result.append("padding: squared normalized coefficient=90")
    return result


def main():
    check(sum(Y) == K and len(Y) == K**3, "diagonal dimensions")
    check(all((LABELS[i] + LABELS[j] == 2 * LABELS[k]) == (i == j == k)
              for i, j, k in TRIPLES), "label isolation")
    report = []
    for poly in (LEHMER, completion(28), completion(40)):
        report.extend(calibrate(poly))
    print("\n".join(report))


if __name__ == "__main__":
    main()
