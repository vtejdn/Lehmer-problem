"""Verify the two below-two exponents for all sources selected from the Mos26 table."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import comb, gcd

from flint import arb, ctx, fmpz_mat, fmpz_poly
from sympy import Poly, Rational, oo, symbols

from record_pair import table_rows, trace_from_half


X = fmpz_poly([0, 1])
T = symbols("T")
F = X**8 - X**5 - X**4 - X**3 + 1
LOWER = Rational(121947, 100000)
UPPER = Rational(12195, 10000)
TABLE_ONE = {
    1115: "+00+0+00+000000-00-0-00-",
    1223: "++00++0--00--0++00++0----",
    1304: "++0000000000000000000000--",
    1381: "++0--00--0++00++0--00--0+++",
    1448: "+0+000-+-+00+-+-00-+-+-00-+-",
}


@cache
def binomials(n):
    return tuple(comb(n, i) for i in range(n // 2 + 1))


def coarse_step(f):
    """Return a Graeffe step proving M > 2^(287/1000), or None."""
    for k in range(13):
        coeffs = f.coeffs()
        shift = (287 * 2**k + 999) // 1000
        if any(abs(int(c)) > b << shift for c, b in zip(coeffs, binomials(f.degree()))):
            return k
        if k != 12:
            f = fmpz_poly(coeffs[::2])**2 - X * fmpz_poly(coeffs[1::2])**2
    return None


def measure_ball(f):
    product = arb(1)
    roots = f.complex_roots()
    assert sum(m for _, m in roots) == f.degree()
    for z, m in roots:
        product *= arb(1).max(abs(z))**m
    return product


def select_rows():
    al, au = Rational(1280638, 10**6), Rational(1280639, 10**6)
    sf = Poly.from_list(list(map(int, F.coeffs()[::-1])), T)
    assert sf.eval(al) < 0 < sf.eval(au) and al**3 > 2
    assert au**2 * LOWER < 2 < al**2 * UPPER
    assert 2**287 * int(UPPER.q)**1000 > int(UPPER.p)**1000
    selected, reconsidered, coarse = [], [], Counter()
    minimum_steps = {}
    lo = arb(int(LOWER.p)) / int(LOWER.q)
    hi = arb(int(UPPER.p)) / int(UPPER.q)
    for line, degree, _, exterior, coefficients in table_rows():
        f = fmpz_poly(list(reversed(coefficients)))
        if line == 152:
            assert f(-X) == F
        step = coarse_step(f)
        if line in TABLE_ONE:
            half = coefficients[:degree // 2 + 1]
            assert "".join({-1: "-", 0: "0", 1: "+"}[c] for c in half) == TABLE_ONE[line]
            assert step is not None
            minimum_steps[line] = step
        if step is not None:
            coarse[step] += 1
            continue
        reconsidered.append(line)
        value = measure_ball(f)
        if value > hi:
            continue
        assert value > 1 and value < lo
        selected.append((line, degree, exterior, coefficients, f))
    assert sum(coarse.values()) + len(reconsidered) == 10236
    assert len(reconsidered) == 16 and len(selected) == 14
    assert set(minimum_steps) == set(TABLE_ONE)
    print("Graeffe exclusions by step:", sorted(coarse.items()))
    print("Second-stage rows:", reconsidered)
    print("MRW Table 1 witnesses by native line and exclusion step:", minimum_steps)
    return selected


def signature(coefficients):
    d = len(coefficients) - 1
    trace = Poly.from_list(trace_from_half(coefficients[:d // 2 + 1])[::-1], T)
    assert trace.eval(-2) != 0 and trace.eval(2) != 0
    negative = int(trace.count_roots(-oo, -2))
    positive = int(trace.count_roots(2, oo))
    interior = int(trace.count_roots(-2, 2))
    missing = d // 2 - negative - positive - interior
    assert missing >= 0 and missing % 2 == 0
    return negative, positive, missing // 2, interior


def power_sums(f, last):
    d = f.degree()
    c = list(map(int, f.coeffs()[::-1]))
    sums = [d]
    for n in range(1, last + 1):
        value = -sum(c[j] * sums[n - j] for j in range(1, min(n - 1, d) + 1))
        sums.append(value - (n * c[n] if n <= d else 0))
    return sums


def exact_quotient(a, b):
    q, r = divmod(a, b)
    assert not r
    return q


def measure_minimum(f, shape):
    negative, positive, pairs, _ = shape
    k = negative + positive + 2 * pairs
    if k == 1:
        minimal = f
    else:
        assert k in (2, 3)
        d = f.degree()
        degree = comb(d, k)
        source = power_sums(f, k * degree)
        sums = [degree]
        for i in range(1, degree + 1):
            a, b = source[i], source[2*i]
            numerator, denominator = (a*a-b, 2) if k == 2 else (a**3-3*a*b+2*source[3*i], 6)
            assert numerator % denominator == 0
            sums.append(numerator // denominator)
        coeffs = [1]
        for i in range(1, degree + 1):
            numerator = -sum(sums[j] * coeffs[i-j] for j in range(1, i + 1))
            assert numerator % i == 0
            coeffs.append(numerator // i)
        compound = fmpz_poly(coeffs[::-1])
        removed = (X - 1)**(d // 2) if k == 2 else f**(d // 2 - 1)
        minimal = exact_quotient(compound, removed)
    assert minimal.factor() == (1, [(minimal, 1)])
    if negative % 2:
        minimal = (-1)**minimal.degree() * minimal(-X)
    return minimal


def measure_signature(shape, degree):
    """Count real conjugates and neutral conjugates among the distinct surviving products."""
    negative, positive, pairs, circle = shape
    c, inv = [], []
    for copies, conjugation, inversion in (
        (negative + positive, (0, 1), (1, 0)),
        (pairs, (1, 0, 3, 2), (2, 3, 0, 1)),
        (circle, (1, 0), (1, 0)),
    ):
        for _ in range(copies):
            start = len(c)
            c.extend(start + j for j in conjugation)
            inv.extend(start + j for j in inversion)
    k = negative + positive + 2*pairs
    total = real = neutral = 0
    for subset in combinations(range(len(c)), k):
        labels = set(subset)
        if any(inv[j] in labels for j in subset):
            continue
        total += 1
        real += {c[j] for j in subset} == labels
        neutral += {inv[c[j]] for j in subset} == labels
    assert total == degree and (degree - neutral - real) % 4 == 0
    return real, (degree - real)//2, real//2, (degree - neutral - real)//4


def columns(a, f):
    current = a % f
    result = []
    for _ in range(f.degree()):
        result.append([current[i] for i in range(f.degree())])
        current = (X * current) % f
    return result


def rectangle_at_two(f, g):
    c = g.coeffs()
    h = fmpz_poly([a * 2**i for i, a in enumerate(c)][::-1])
    dot = fmpz_poly([0 if i == 0 else i*a*2**(i-1) for i, a in enumerate(c)][::-1])
    base, change = columns(h, f), columns(dot, f)
    value = int(fmpz_mat(base).det())
    derivative = 0
    for i, altered in enumerate(change):
        derivative += int(fmpz_mat(base[:i] + [altered] + base[i+1:]).det())
    assert value == f.resultant(h)
    return value, derivative, h


def main():
    ctx.prec = 192
    selected = select_rows()
    f_squared = fmpz_poly((F * F(-X)).coeffs()[::2])
    assert f_squared.degree() == 8 and f_squared.factor() == (1, [(f_squared, 1)])
    exceptional = []
    minima = set()
    for line, d, outside, coefficients, f in selected:
        assert f.factor() == (1, [(f, 1)])
        shape = signature(coefficients)
        assert shape[0] + shape[1] + 2*shape[2] == outside
        g = measure_minimum(f, shape)
        minima.add(tuple(map(int, g.coeffs())))
        measure_counts = measure_signature(shape, g.degree())
        assert d > 8 and g.degree() > 8
        divisors = []
        for j, earlier in enumerate((F, f_squared), 1):
            value, derivative, h = rectangle_at_two(earlier, g)
            common = gcd(value, derivative)
            divisors.append(common)
            if common > 1:
                assert (line, j, common) == (169, 2, 17**2)
                assert value % 17**2 == 0 and value % 17**3 != 0
                ef = Poly.from_list(list(map(int, earlier.coeffs()[::-1])), T)
                gg = Poly.from_list(list(map(int, g.coeffs()[::-1])), T)
                hh = Poly.from_list(list(map(int, h.coeffs()[::-1])), T)
                assert gcd(int(ef.discriminant() * gg.discriminant()), 17) == 1
                meet = ef.set_modulus(17).gcd(hh.set_modulus(17))
                assert meet == Poly(T**2 - 3*T + 4, T, modulus=17) and meet.is_irreducible
                assert ef.set_modulus(11).is_irreducible
                assert gg.eval(3) % 11 == 0 and gg.diff().eval(3) % 11 == 7
                exceptional.append((line, j))
        print(f"line={line} source_degree={d} trace_counts={shape} "
              f"product_sign={(-1)**shape[0]:+} measure_degree={g.degree()} "
              f"measure_real_pairs_exterior={measure_counts} gcds={divisors}")
    assert exceptional == [(169, 2)] and len(minima) == 14


if __name__ == "__main__":
    main()
