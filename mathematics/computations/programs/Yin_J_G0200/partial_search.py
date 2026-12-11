"""Exact partial torsion-trace covers for the 45 Boyd trace minima."""
import argparse
import csv
import runpy
from fractions import Fraction
from itertools import combinations, product
from math import ceil, floor, prod
from pathlib import Path

from sympy import Poly, QQ, Rational

BASE = Path("mathematics/computations/programs/Yin_J_G0200")
FIXED = runpy.run_path(str(BASE / "search.py"))
SOURCE = FIXED["SOURCE"]
X = FIXED["X"]
WITNESSES = {
    "17": ((10, 15, 30), Rational(1, 2), Rational(4336, 4495)),
    "21.5": ((19,), Rational(9, 5), Rational(146942510, 151013539)),
}


def covers(factors):
    """One representative per attainable gap mask suffices for the maxima."""
    reached = {0: ()}
    for factor in factors:
        for mask, orders in list(reached.items()):
            if not mask & factor.gaps:
                reached.setdefault(mask | factor.gaps, orders + (factor.order,))
    return reached


def products_at(factors, degree):
    """Endpoint checks need every distinct product of the target degree."""
    if degree == 0:
        yield 0, ()
        return
    for i, factor in enumerate(factors):
        remaining = degree - factor.gaps.bit_count()
        if remaining < 0:
            continue
        for mask, orders in products_at(factors[i + 1:], remaining):
            if not mask & factor.gaps:
                yield mask | factor.gaps, (factor.order,) + orders


def full_tests(parent, factors):
    negative = positive = scalable = False
    for selected in FIXED["interlacers"](factors, parent.degree() - 1):
        alpha = Fraction(-prod(f.at_plus for f in selected), int(parent.eval(2)))
        beta = Fraction(-prod(f.at_minus for f in selected), int(parent.eval(-2)))
        strict, boundary = FIXED["first_norms"](alpha, beta)
        negative |= strict is not None or boundary is not None
        positive |= alpha.denominator * (beta - alpha) <= 2
        scalable |= alpha > beta
    return negative or positive, negative, scalable


def sign_at_node(poly, parent, interval):
    low, high = interval
    while True:
        lower = upper = poly.LC()
        for term in poly.all_coeffs()[1:]:
            corners = (lower*low, lower*high, upper*low, upper*high)
            lower, upper = min(corners) + term, max(corners) + term
        if lower > 0 or upper < 0:
            return 1 if lower > 0 else -1
        low, high = parent.refine_root(low, high, steps=1)


def positive_endpoint_possible(parent, factors, mask, orders, roots):
    """With a root at two the mass is at most eight for this input panel."""
    degree = parent.degree()
    gaps = [i for i in range(degree - 1) if not (mask >> i) & 1]
    assert 1 in orders and roots[-1][1] < Rational(5, 2) and gaps
    left = [roots[i][0] + 2 for i in gaps]
    right = [roots[i + 1][1] + 2 for i in gaps]
    assert min(left) >= 0
    bounds = [(sum(prod(v) for v in combinations(left, j)),
               sum(prod(v) for v in combinations(right, j)))
              for j in range(1, len(gaps) + 1)]
    beta = -prod(f.at_minus for f in factors if f.order in orders) / parent.eval(-2)
    for mass in range(1, 9):
        ranges = [range(ceil(mass*l), floor(mass*h) + 1) for l, h in bounds]
        for unsigned in product(*ranges):
            constant = (-1)**len(gaps) * unsigned[-1]
            if not 0 < beta * constant <= 2:
                continue
            trial = Poly(mass, X)
            for j, coeff in enumerate(unsigned, 1):
                trial = trial * Poly(X + 2, X) + (-1)**j * coeff
            if all(sign_at_node(trial, parent, roots[i])
                   != sign_at_node(trial, parent, roots[i + 1]) for i in gaps):
                return True
    return False


def verify_two_plane(row, parent, factors, roots):
    orders, point, expected = WITNESSES[row]
    poly = prod(FIXED["torsion_factor"](n).set_domain(QQ) for n in orders)
    selection = [f for f in factors if f.order in orders]
    mask = 0
    for factor in selection:
        assert not mask & factor.gaps
        mask |= factor.gaps
    assert len(selection) == len(orders) and mask.bit_count() == poly.degree()
    empty, = [i for i in range(parent.degree() - 1) if not (mask >> i) & 1]
    assert roots[empty][1] < point < roots[empty + 1][0]
    weight = Poly(4 - X**2, X, domain=QQ)
    reduced = (parent * weight.invert(poly)).rem(poly)
    assert reduced.eval(point) / poly.eval(point) == expected < 1


def row_result(row):
    label = row["number"]
    parent = SOURCE["certify_input"](row)
    degree = parent.degree()
    roots = SOURCE["real_roots"](parent)
    assert roots[-1][1] < Rational(5, 2)
    factors = FIXED["gap_factors"](parent)
    reached = covers(factors)
    last_bit = 1 << (degree - 2)
    best = max(reached, key=int.bit_count)
    empty_last = max((m for m in reached if not m & last_bit), key=int.bit_count)
    lower, upper = degree - best.bit_count(), degree - empty_last.bit_count()
    upper_bounds = [upper] * 3
    lower_bounds = [lower] * 3
    for mode, success in enumerate(full_tests(parent, factors)):
        if success:
            lower_bounds[mode] = upper_bounds[mode] = 1
        else:
            lower_bounds[mode] = max(2, lower)
    if label in WITNESSES:
        verify_two_plane(label, parent, factors, roots)
        upper_bounds = [min(n, 2) for n in upper_bounds]
    for rank in range(max(2, lower), upper):
        if all(not (l <= rank < u) for l, u in zip(lower_bounds, upper_bounds)):
            continue
        target = degree - rank
        choices = list(products_at(factors, target))
        if any(1 not in orders for _, orders in choices):
            continue
        for mode in (1, 2):
            if lower_bounds[mode] == rank:
                lower_bounds[mode] += 1
        if lower_bounds[0] == rank and not any(
                positive_endpoint_possible(parent, factors, m, orders, roots)
                for m, orders in choices):
            lower_bounds[0] += 1
    assert all(l <= u for l, u in zip(lower_bounds, upper_bounds))
    intervals = [str(l) if l == u else f"{l}-{u}"
                 for l, u in zip(lower_bounds, upper_bounds)]
    return (label, degree, best.bit_count(), empty_last.bit_count(), *intervals,
            ",".join(map(str, reached[best])), ",".join(map(str, reached[empty_last])))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", help="select a Boyd row")
    args = parser.parse_args()
    with (FIXED["INPUT_DIR"] / "inputs/boyd.tsv").open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    if args.row:
        rows = [row for row in rows if row["number"] == args.row]
        if not rows:
            parser.error("unknown Boyd row")
    print("row", "d", "max", "empty-last", "either", "negative", "scalable",
          "max-witness", "empty-last-witness", sep="\t")
    for row in rows:
        print(*row_result(row), sep="\t", flush=True)


if __name__ == "__main__":
    main()
