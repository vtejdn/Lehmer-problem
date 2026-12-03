"""Certify the signed trace quartet product on the supplied Boyd coefficient rows."""

import argparse
import csv
import itertools
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from sympy import Poly, Rational, Symbol

T = Symbol("T")
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parents[1] / "outputs" / HERE.name / "quartets.json"


def trace_polynomial(row):
    half = [int(c) for c in row["half_polynomial"].split()]
    g = len(half) - 1
    if g * 2 != int(row["degree"]):
        raise ValueError("Inconsistent coefficient count")
    if row["number"] == "39.5":
        half = [(-1)**j * c for j, c in enumerate(half)]
    previous, current = Poly(2, T), Poly(T, T)
    trace = Poly(half[-1], T)
    for coefficient in reversed(half[:-1]):
        trace += coefficient * current
        previous, current = current, Poly(T, T) * current - previous
    return trace


def round_out(lower, upper, exponent, bits):
    shift = max(0, max(abs(lower), abs(upper)).bit_length() - bits)
    return lower >> shift, -((-upper) >> shift), exponent + shift


def unique_integer(lower, upper, exponent):
    if exponent < 0:
        first = -((-lower) >> -exponent)
        last = upper >> -exponent
    else:
        first, last = lower << exponent, upper << exponent
    return first if first == last else None


def quartet_at_centers(centers, scale):
    a, b, c, e = centers
    linear1, linear2 = a*b, c*e
    const1 = a*a + b*b - 4*scale**2
    const2 = c*c + e*e - 4*scale**2
    difference = const1 - const2
    numerator = difference**2 * scale**2 + (linear2-linear1)*(const1*linear2-linear1*const2)

    # Independently evaluate the symmetric expression at the same rational centers.
    s1 = a+b+c+e
    s2 = a*b+a*c+a*e+b*c+b*e+c*e
    s3 = a*b*(c+e)+c*e*(a+b)
    s4 = a*b*c*e
    symmetric = (s1**4-4*s1**2*s2+8*s1*s3)*scale**2-s1**2*s4+s3**2
    if symmetric != numerator:
        raise ArithmeticError("The resultant and symmetric evaluations disagree")
    return numerator


def enclose_product(trace, intervals, bits):
    scale = 1 << bits
    centers = []
    for lower, upper in intervals:
        lower, upper = trace.refine_root(lower, upper, eps=Rational(1, 4*scale))
        center = int((lower*scale).floor())
        if not (-3*scale <= center and upper*scale <= min(3*scale, center+2)):
            raise ArithmeticError("Trace box exceeds the certified derivative region")
        centers.append(center)
    # On [-3,3]^4 each partial derivative has modulus at most 4096.
    # Each true coordinate differs from its center by at most 2/scale.
    error = (1 << 15) * scale**5
    lo, hi, power = 1, 1, 0
    for choice in itertools.combinations(centers, 4):
        value = quartet_at_centers(choice, scale)
        bounds = (lo*(value-error), lo*(value+error), hi*(value-error), hi*(value+error))
        lo, hi, power = round_out(min(bounds), max(bounds), power-6*bits, bits)
    return unique_integer(lo, hi, power)


def certify(row, max_bits):
    trace = trace_polynomial(row)
    boxed = trace.intervals(eps=Rational(1, 64))
    if len(boxed) != trace.degree() or any(m != 1 or lo >= hi for (lo, hi), m in boxed):
        raise ValueError("The supplied trace polynomial needs distinct irrational real roots")
    intervals = [box for box, _ in boxed]
    bits = 96
    while bits <= max_bits:
        value = enclose_product(trace, intervals, bits)
        if value is not None:
            return {"row": row["number"], "degree": int(row["degree"]), "D4": str(value), "bits": bits}
        bits *= 2
    raise ArithmeticError(f"Precision exhausted on Boyd row {row['number']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--max-bits", type=int, default=3072)
    args = parser.parse_args()
    with args.input.open(encoding="utf-8-sig", newline="") as source:
        results = [certify(row, args.max_bits) for row in csv.DictReader(source, delimiter="\t")]
    if len(results) != 45 or len({row["row"] for row in results}) != 45:
        raise ValueError("Expected the 45 distinct Boyd rows")
    if any(int(row["D4"]) == 0 for row in results):
        raise ArithmeticError("A listed Salem trace quartet vanished")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", dir=OUTPUT.parent, suffix=".tmp", delete=False, encoding="utf-8") as work:
        json.dump(results, work, ensure_ascii=False, indent=2)
        work.write("\n")
    os.replace(work.name, OUTPUT)
    units = [row["row"] for row in results if abs(int(row["D4"])) == 1]
    print(f"Certified {len(results)} rows. Unit rows ({len(units)}): {', '.join(units)}")


if __name__ == "__main__":
    main()
