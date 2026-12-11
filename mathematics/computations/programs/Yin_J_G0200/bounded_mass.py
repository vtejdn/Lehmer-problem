"""Certify the bounded-mass exclusions left by the strict Boyd census."""
import argparse
import csv
import runpy
from itertools import product
from math import ceil, floor, gcd, isqrt, lcm, prod
from pathlib import Path

from sympy import Poly, QQ, Rational

# Rational nodes for tangent bounds, grouped by Boyd label and conductor tuple.
NODES = {
    "23": {(3, 4, 7, 28): ("1.3772",), (3, 11, 22): ("1.2288",),
           (3, 12, 60): ("1.0983",), (3, 25): ("1.1407",),
           (5, 14, 42): ("1.0983",), (6, 8, 32): ("-0.7712",), (23,): ("1.1833",)},
    "27": {(3, 5, 10, 15, 30): ("0.9392",), (4, 5, 10, 20, 30): ("0.9817",),
           (5, 6, 10, 15, 30): ("-1.0825",), (5, 6, 10, 20, 30): ("-0.2096",),
           (6, 16, 48): ("-1.3745",)},
    "29": {(3, 6, 12, 14, 42): ("0.2900",)},
    "41.5": {(22, 66): ("-1.799196", "0.694030"), (62,): ("-1.810373", "-0.183706")},
    "42": {(3, 6, 18, 42): ("1.6110",), (12, 18, 36): ("1.0635",)},
}


def rational_sqrt(value):
    if value < 0:
        return None
    n, d = map(int, value.as_numer_denom())
    i, j = isqrt(n), isqrt(d)
    if i*i == n and j*j == d:
        return Rational(i, j)
    return None


def abs_lower(poly, interval):
    """Interval Horner lower bound for the absolute value."""
    low, high = interval
    left = right = poly.LC()
    for coeff in poly.all_coeffs()[1:]:
        corners = (left*low, left*high, right*low, right*high)
        left, right = min(corners) + coeff, max(corners) + coeff
    return max(0, left, -right)


def rationals(interval, max_denom):
    low, high = interval
    return {Rational(n, d) for d in range(1, max_denom + 1)
            for n in range(ceil(low*d), floor(high*d) + 1) if gcd(n, d) == 1}


def power_limit(limit, exponent):
    result = 0
    while (result + 1)**exponent <= limit:
        result += 1
    return result


def center_test(B, F, outer):
    alpha, beta = -F.eval(2)/B.eval(2), -F.eval(-2)/B.eval(-2)
    delta = min(beta * prod(-2-t for t in corners) - alpha * prod(2-t for t in corners)
                for corners in product(*outer))
    assert delta > 0
    cap = floor(2/delta)
    if cap:
        # In the only surviving central case gQ is integral and linear.
        assert cap == 1 and len(outer) == 1 and not rationals(outer[0], cap)


def rank_two(B, F, outer, inner, fmin, denom, cap):
    x = Poly(B.gens[0], *B.gens, domain=QQ)
    degree = F.degree()
    maxden = power_limit(denom * cap / fmin, degree - 1)
    nodes = sorted(rationals(outer, maxden))
    count = 0
    for s in nodes:
        assert inner[0] < s < inner[1]
        fs, bs = F.eval(s), B.eval(s)
        step = Rational(int(s.q)**(degree-1), denom)
        reduced = ((F-fs).exquo(x-s)*B).rem(F)
        common, integral = reduced.clear_denoms(convert=True)
        lattice = Rational(common, integral.content())
        step = Rational(lcm(int(step.p), int(lattice.p)), gcd(int(step.q), int(lattice.q)))
        sign = -1 if fs > 0 else 1
        for j in range(1, 1 + floor(cap/(abs(fs)*step))):
            scalar = sign*j*step
            lam = -scalar*fs
            if scalar*bs < 0:
                continue
            remainder = ((F*bs-B*fs).exquo(x-s))*scalar
            for mass in range(max(1, ceil(lam)), cap + 1):
                cross = rational_sqrt(4*(mass-lam)*scalar*bs)
                if cross is None:
                    continue
                for coeff in {cross, -cross}:
                    numerator = (mass-lam)*(x-s)*F + coeff*F + remainder
                    if not all(a.q == 1 for a in numerator.all_coeffs()):
                        continue
                    count += 1
                    alpha, beta = -numerator.eval(2)/B.eval(2), -numerator.eval(-2)/B.eval(-2)
                    norm = max(1, ceil(beta-1))
                    assert beta <= 0 or norm > alpha+1
    return len(nodes), count


def quadratic_candidates(F, outer, minima, denom, cap):
    radius = max(abs(s-t) for s in outer[0] for t in outer[1])
    determinant_cap = denom**2 * cap**2 * radius**2 / (4*prod(minima))
    limit = power_limit(determinant_cap, F.degree()-3)

    def possible_value(j):
        corners = [(s-j)*(t-j) for s, t in product(*outer)]
        return rationals((min(corners), max(corners)), limit)

    x = F.gens[0]
    choices = []
    for constant in possible_value(0):
        for at_one in possible_value(1):
            trace = 1 + constant - at_one
            q = Poly(x*x - trace*x + constant, x, domain=QQ)
            # True roots lie strictly inside these outer rational boxes.
            if any(q.eval(l)*q.eval(h) >= 0 for l, h in outer):
                continue
            if any(q.eval(j).q > limit for j in range(-10, 11)):
                continue
            choices.append((trace, constant, q))
    return limit, sorted(choices, key=lambda item: item[:2])


def moment_lattice(B, F, q, trace, constant, denom, cap, minima):
    x = F.gens[0]
    degree = F.degree()
    assert q.is_irreducible and trace.q == 1
    den = int(constant.q)
    assert den > 1
    n0, n1 = Poly(x-trace, x, domain=QQ), Poly(1, x, domain=QQ)
    # C mod F is the displayed rational linear function of D*M0 and D*M1.
    bases = [((F*term).quo(q)*B).rem(F).mul_ground(1/denom) for term in (n0, n1)]
    congruences = []
    for k in range(degree):
        a, b = (term.nth(k) for term in bases)
        mod = int(lcm(a.q, b.q))
        congruences.append((int(a*mod), int(b*mod), mod))
    congruences.sort(key=lambda form: -form[2])
    vcap = ceil(denom*cap/min(minima))
    steps = den**((degree-1)//2), den**((degree-2)//2)
    norm_b = q.resultant(B)
    count = 0
    for i in range(-(vcap//steps[0]), vcap//steps[0]+1):
        for j in range(-((2*vcap)//steps[1]), (2*vcap)//steps[1]+1):
            v, w = i*steps[0], j*steps[1]
            if (v, w) == (0, 0) or any((a*v+b*w) % m for a, b, m in congruences):
                continue
            count += 1
            N = (n0*v+n1*w).mul_ground(1/denom)
            assert rational_sqrt(norm_b*q.resultant(N)) is None
    return count


def verify(row, partial, strict):
    fixed, source = partial["FIXED"], partial["SOURCE"]
    label = row["number"]
    B = source["certify_input"](row).set_domain(QQ)
    x, degree = B.gens[0], B.degree()
    roots = source["real_roots"](B)
    assert roots[0][0] > -2 and all(h < 2 or l > 2 for l, h in roots)
    abs_gap = min(abs(4-u*u) for interval in roots for u in interval)
    factors = fixed["gap_factors"](B)
    rank = 3 if label == "41.5" else 2
    listed = NODES[label]
    interior = {}
    endpoint_count = 0
    for mask, orders in partial["products_at"](factors, degree-rank):
        if 1 in orders:
            assert not partial["positive_endpoint_possible"](B, factors, mask, orders, roots)
            endpoint_count += 1
        else:
            interior[orders] = mask
    assert set(interior) == set(listed)
    print(label, "endpoint products excluded", endpoint_count, sep="\t")
    finer = [B.refine_root(l, h, steps=15) for l, h in roots]
    for orders, raw_points in listed.items():
        F = prod(fixed["torsion_factor"](n).set_domain(QQ) for n in orders)
        gaps = [i for i in range(degree-1) if not interior[orders] >> i & 1]
        inner = [(roots[i][1], roots[i+1][0]) for i in gaps]
        outer = [(roots[i][0], roots[i+1][1]) for i in gaps]
        assert all(-2 < l < h < 2 for l, h in outer)
        minima = [min(abs_lower(F, finer[i]), abs_lower(F, finer[i+1])) for i in gaps]
        assert min(minima) > 0
        points = tuple(map(Rational, raw_points))
        assert all(l < t < h for t, (l, h) in zip(points, inner))
        numerator = (B*Poly(4-x*x, x, domain=QQ).invert(F)).rem(F)
        value, gradient = strict["value_gradient"](numerator, F, points)
        eps = value-1 + sum(min(s*(l-t), s*(h-t))
                            for s, t, (l, h) in zip(gradient, points, outer))
        assert eps > 0
        cap = floor(abs(B.eval(2)*B.eval(-2)) /
                    (2*eps*abs(F.eval(2)*F.eval(-2))*abs_gap**(rank-1)))
        denom = B.invert(F).clear_denoms()[0]
        center_test(B, F, outer)
        label_orders = ",".join(map(str, orders))
        if rank == 2:
            nodes, candidates = rank_two(B, F, outer[0], inner[0], minima[0], denom, cap)
            print(label, label_orders, cap, "nodes", nodes, "integer trials", candidates, sep="\t")
        else:
            for interval, fmin in zip(outer, minima):
                limit = power_limit(denom*cap/fmin, F.degree()-1)
                assert not rationals(interval, limit)
            limit, choices = quadratic_candidates(F, outer, minima, denom, cap)
            for trace, constant, q in choices:
                count = moment_lattice(B, F, q, trace, constant, denom, cap, minima)
                print(label, label_orders, cap, "Q constant", constant, "trace", trace,
                      "denominator cap", limit, "moment pairs", count, sep="\t")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--partial-search", type=Path, default=Path(__file__).with_name("partial_search.py"))
    parser.add_argument("--strict", type=Path, default=Path(__file__).with_name("certificates.py"))
    args = parser.parse_args()
    partial, strict = runpy.run_path(str(args.partial_search)), runpy.run_path(str(args.strict))
    path = partial["FIXED"]["INPUT_DIR"] / "inputs/boyd.tsv"
    with path.open(encoding="utf-8", newline="") as stream:
        rows = [r for r in csv.DictReader(stream, delimiter="\t") if r["number"] in NODES]
    assert len(rows) == len(NODES)
    for row in rows:
        verify(row, partial, strict)


if __name__ == "__main__":
    main()
