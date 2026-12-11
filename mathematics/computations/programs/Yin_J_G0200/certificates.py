"""Verify the remaining strict endpoint optima for the fixed Boyd inputs."""
import argparse
import csv
import runpy
from math import prod
from pathlib import Path

from sympy import Poly, QQ, Rational


# Every entry gives a conductor tuple and rational nodes in its empty gaps.
POINTS = {
    "4": {(3, 16): ("3/2",)},
    "15": {(3, 15): ("-1/2",)},
    "23": {(3, 4, 7, 28): ("7/5",), (3, 11, 22): ("5/4",),
           (3, 12, 60): ("5/4",), (3, 25): ("5/4",),
           (5, 14, 42): ("5/4",), (6, 8, 32): ("-2/3",), (23,): ("6/5",)},
    "27": {(3, 5, 10, 15, 30): ("1",), (4, 5, 10, 20, 30): ("1",),
           (5, 6, 10, 15, 30): ("-11/10",), (5, 6, 10, 20, 30): ("-1/4",),
           (6, 16, 48): ("-4/3",)},
    "29": {(3, 6, 12, 14, 42): ("1/3",)},
    "41": {(4, 6, 12, 60): ("-4/3",)},
    "41.5": {(22, 66): ("-9/5", "4/5"), (62,): ("-9/5", "-1/5")},
    "42": {(3, 6, 18, 42): ("5/3",), (12, 18, 36): ("1",)},
}
FEASIBLE = {"4", "15", "41"}


def value_gradient(numerator, factor, nodes):
    values, slopes = [], []
    for point in nodes:
        denom = factor.eval(point)
        value = numerator.eval(point) / denom
        slope = (numerator.diff().eval(point) - value * factor.diff().eval(point)) / denom
        values.append(value)
        slopes.append(slope)
    if len(nodes) == 1:
        return values[0], slopes
    left, right = nodes
    divided = (values[0] - values[1]) / (left - right)
    return divided, ((slopes[0] - divided) / (left - right),
                     (divided - slopes[1]) / (left - right))


def verify(row, partial):
    fixed = partial["FIXED"]
    source = partial["SOURCE"]
    label = row["number"]
    parent = source["certify_input"](row)
    degree = parent.degree()
    rank = 3 if label == "41.5" else 2
    roots = source["real_roots"](parent)
    products = {orders: mask for mask, orders in
                partial["products_at"](fixed["gap_factors"](parent), degree - rank)
                if 1 not in orders}
    supplied = POINTS[label]
    if label not in FEASIBLE:
        assert set(supplied) == set(products)
    for orders, raw in supplied.items():
        mask = products[orders]
        gaps = [i for i in range(degree - 1) if not (mask >> i) & 1]
        nodes = tuple(map(Rational, raw))
        assert len(gaps) == len(nodes) == rank - 1
        for i, node in zip(gaps, nodes):
            assert roots[i][1] < node < roots[i + 1][0]
        factor = prod(fixed["torsion_factor"](n).set_domain(QQ) for n in orders)
        var = fixed["X"]
        weight = Poly(4 - var**2, var, domain=QQ)
        numerator = (parent * weight.invert(factor)).rem(factor)
        value, gradient = value_gradient(numerator, factor, nodes)
        # Minimize the tangent on a rational outer box for the entire closed cell.
        lower = value + sum(min(slope * (end - node) for end in
                                (roots[i][0], roots[i + 1][1]))
                            for i, node, slope in zip(gaps, nodes, gradient))
        if label in FEASIBLE:
            assert value < 1
            bound, test = value, "upper"
        else:
            assert lower > 1
            bound, test = lower, "lower"
        print(label, ",".join(map(str, orders)), ",".join(raw), test, bound, sep="\t")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--partial-search", type=Path, default=Path(__file__).with_name("partial_search.py"))
    args = parser.parse_args()
    partial = runpy.run_path(str(args.partial_search))
    path = partial["FIXED"]["INPUT_DIR"] / "inputs/boyd.tsv"
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    selected = [row for row in rows if row["number"] in POINTS]
    assert len(selected) == len(POINTS)
    print("row", "conductors", "interpolation nodes", "bound", "value", sep="\t")
    for row in selected:
        verify(row, partial)


if __name__ == "__main__":
    main()
