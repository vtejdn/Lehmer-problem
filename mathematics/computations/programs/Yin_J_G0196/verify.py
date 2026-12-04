"""Certify the positive-sign type IV Boyd endpoint gap on the Mos26b rows."""

import sys
from fractions import Fraction
from math import gcd
from pathlib import Path


PROGRAMS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROGRAMS / "Yin_J_G0173"))
from least_exponents import homogeneous_value, source_rows, trace_at_zero


def trace_numerator(half, point):
    """Evaluate q**d S(p/q) from the reciprocal half-polynomial."""
    p, q = point.numerator, point.denominator
    previous, current = 2, p
    value = half[-1]
    for coefficient in reversed(half[:-1]):
        value = q * value + coefficient * current
        previous, current = current, p * current - q * q * previous
    return value


def margin(x, y, residue):
    endpoint_test = (2 + x) * (y + 2) + 2 * residue * x * y
    return -3 * endpoint_test - 8 * (y - 2) * (2 - x)


def certify_row(rank, half):
    constant = abs(trace_at_zero(half)[0])
    if constant == 0 or constant != abs(trace_numerator(half, 0)):
        raise ValueError(f"Invalid trace constant at rank {rank}")
    residue = Fraction(gcd(2, constant), constant)
    left_value = trace_numerator(half, -2)
    if rank == 47:
        compact_bound = Fraction(-3993, 2000)
        exterior_bound = Fraction(206913, 100000)
    else:
        exterior_bound = Fraction(49, 37) + Fraction(37, 49)
        for j in range(-199, 0):
            compact_bound = Fraction(j, 100)
            if left_value * trace_numerator(half, compact_bound) < 0:
                break
    if left_value * trace_numerator(half, compact_bound) >= 0:
        raise ValueError(f"Missing compact-root sign change at rank {rank}")
    if not trace_numerator(half, 2) < 0 < trace_numerator(half, exterior_bound):
        raise ValueError(f"Missing exterior-root sign change at rank {rank}")
    lower = min(margin(x, y, residue) for x in (-2, compact_bound)
                for y in (2, exterior_bound))
    if lower <= 0:
        raise ValueError(f"Endpoint margin at rank {rank}: {lower}")
    return residue, compact_bound, exterior_bound, lower


def main():
    margins = []
    below = []
    above_degree_44 = []
    print("rank b_min compact_upper exterior_upper minimum_corner")
    for rank, degree, _, half in source_rows():
        residue, compact, exterior, lower = certify_row(rank, half)
        print(rank, residue, compact, exterior, lower)
        margins.append((lower, rank))
        cutoff = homogeneous_value(half, 13, 10)
        if cutoff == 0:
            raise ValueError(f"Rational Salem root at rank {rank}")
        if cutoff > 0:
            below.append(rank)
            if degree > 44:
                above_degree_44.append((rank, degree))
    if below != list(range(1, 48)) or above_degree_44 != [(40, 46)]:
        raise ValueError("Catalogue ranks below 13/10 differ from the stated range")
    smallest, rank = min(margins)
    print(f"{len(margins)} ranks, {len(below)} below 13/10")
    print(f"Smallest corner margin {smallest} at rank {rank}")


if __name__ == "__main__":
    main()
