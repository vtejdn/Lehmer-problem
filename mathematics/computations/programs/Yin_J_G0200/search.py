"""Enumerate one-direction integral complements for Boyd's fixed trace inputs."""

import argparse
import csv
import runpy
from bisect import bisect_left
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import ceil, floor, prod
from pathlib import Path

from sympy import Poly, cyclotomic_poly, totient


INPUT_DIR = Path("mathematics/computations/programs/Yin_J_G0164")
SOURCE = runpy.run_path(str(INPUT_DIR / "search.py"))
X = SOURCE["X"]


@cache
def torsion_factor(order):
    if order == 1:
        return SOURCE["PLUS_TWO"]
    if order == 2:
        return SOURCE["MINUS_TWO"]
    reciprocal = Poly(cyclotomic_poly(order, X), X)
    coefficients = reciprocal.all_coeffs()
    return SOURCE["trace_polynomial"](coefficients[:reciprocal.degree() // 2 + 1])


@cache
def possible_orders(trace_degree):
    degree_limit = 2 * (trace_degree - 1)
    return (1, 2, *(n for n in range(3, 2 * degree_limit**2 + 1)
                    if totient(n) <= degree_limit))


@dataclass(frozen=True)
class Factor:
    order: int
    gaps: int
    at_plus: int
    at_minus: int


def gap_factors(parent):
    degree = parent.degree()
    usable = []
    for order in possible_orders(degree):
        factor = torsion_factor(order)
        gaps = 0
        for index in range(factor.degree()):
            # The fixed comparator refines exact rational isolating intervals.
            insertion = bisect_left(
                range(degree), 0,
                key=lambda i: SOURCE["compare"](parent, i, factor, index),
            )
            if insertion == 0 or insertion == degree:
                break
            bit = 1 << (insertion - 1)
            if gaps & bit:
                break
            gaps |= bit
        else:
            usable.append(Factor(order, gaps, int(factor.eval(2)), int(factor.eval(-2))))
    return usable


def interlacers(usable, gap_count):
    by_gap = [[factor for factor in usable if factor.gaps >> i & 1]
              for i in range(gap_count)]

    def cover(remaining, selected):
        if remaining == 0:
            yield tuple(sorted(selected, key=lambda factor: factor.order))
            return
        first = (remaining & -remaining).bit_length() - 1
        for factor in by_gap[first]:
            if factor.gaps & remaining == factor.gaps:
                yield from cover(remaining ^ factor.gaps, selected + [factor])

    yield from cover((1 << gap_count) - 1, [])


def first_norms(alpha, beta):
    """Smallest content, then smallest norm, in each endpoint class."""
    assert alpha >= 0 and beta > 0
    if alpha == 0:
        return None, None
    # For alpha >= beta a strict witness exists at g=1; the first equality
    # can only occur at a multiple of beta.denominator giving g*beta >= 2.
    if alpha >= beta:
        maximum = beta.denominator * max(1, ceil(Fraction(2, beta.numerator)))
    else:
        maximum = ceil(2 / (beta - alpha)) - 1
    strict = boundary = None
    for content in range(1, maximum + 1):
        negative_threshold = content * beta - 1
        positive_threshold = content * alpha + 1
        norm = max(1, floor(negative_threshold) + 1)
        if strict is None and norm < positive_threshold:
            strict = content, norm
        if (boundary is None and negative_threshold.denominator == 1
                and 1 <= negative_threshold < positive_threshold):
            boundary = content, int(negative_threshold)
    return strict, boundary


def format_pair(value):
    return "-" if value is None else ",".join(map(str, value))


def process_row(row, details):
    parent = SOURCE["certify_input"](row)
    b_plus, b_minus = int(parent.eval(2)), int(parent.eval(-2))
    counts = dict.fromkeys(("total", "strict", "unit", "boundary", "boundary_unit"), 0)
    for factors in interlacers(gap_factors(parent), parent.degree() - 1):
        alpha = Fraction(-prod(f.at_plus for f in factors), b_plus)
        beta = Fraction(-prod(f.at_minus for f in factors), b_minus)
        strict, boundary = first_norms(alpha, beta)
        unit = alpha > 0 and beta < 2
        boundary_unit = alpha > 0 and (2 / beta).denominator == 1
        counts["total"] += 1
        for key, test in (("strict", strict), ("unit", unit), ("boundary", boundary),
                          ("boundary_unit", boundary_unit)):
            counts[key] += bool(test)
        if details:
            orders = ",".join(str(f.order) for f in factors)
            print(row["number"], orders, -alpha, -beta, format_pair(strict), format_pair(boundary),
                  int(unit), int(boundary_unit), sep="\t")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", help="select a single Boyd row")
    parser.add_argument("--details", action="store_true",
                        help="list every interlacer, its exact endpoint ratios and witnesses")
    args = parser.parse_args()
    with (INPUT_DIR / "inputs/boyd.tsv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert len(rows) == 45 and len({r["number"] for r in rows}) == 45
    if args.row:
        rows = [row for row in rows if row["number"] == args.row]
        if not rows:
            parser.error("unrecognized Boyd row")
    if args.details:
        print("row\torders\tR(2)\tR(-2)\tstrict(g,n)\tboundary(g,n)\tunit\tboundary_unit")
    else:
        print("row\ttotal\tstrict\tunit\tboundary\tboundary_unit")
    totals = {}
    for row in rows:
        counts = process_row(row, args.details)
        for key, count in counts.items():
            totals[key] = totals.get(key, 0) + count
        if not args.details:
            print(row["number"], *counts.values(), sep="\t")
    if not args.details:
        print("total", *totals.values(), sep="\t")


if __name__ == "__main__":
    main()
