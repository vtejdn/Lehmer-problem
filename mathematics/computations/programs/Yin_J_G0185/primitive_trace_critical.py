"""Evaluate the signed critical scalar and absolute primitive trace discriminant."""

import argparse
from math import gcd
import sys


def bezout(x, y):
    """Return d, h, j with d = gcd(x, y) = h*x + j*y for x,y >= 0."""
    h, next_h, j, next_j = 1, 0, 0, 1
    while y:
        quotient, remainder = divmod(x, y)
        x, y = y, remainder
        h, next_h = next_h, h - quotient * next_h
        j, next_j = next_j, j - quotient * next_j
    return x, h, j


def exact_quotient(numerator, denominator):
    quotient, remainder = divmod(numerator, denominator)
    if remainder:
        raise ArithmeticError("expected an exact integer division")
    return quotient


class QuadraticRing:
    """Pairs represent h+jZ, with Z^2 = aZ-b^2."""

    def __init__(self, a, b, modulus):
        self.modulus = modulus
        self.a = self.reduce(a)
        self.b_squared = self.reduce(self.reduce(b) ** 2)

    def reduce(self, value):
        return value if self.modulus is None else value % self.modulus

    def multiply(self, left, right):
        x0, x1 = left
        y0, y1 = right
        cross = x1 * y1
        return (self.reduce(x0*y0 - self.b_squared*cross),
                self.reduce(x0*y1 + x1*y0 + self.a*cross))

    def power(self, base, exponent):
        base = tuple(self.reduce(x) for x in base)
        result = (1, 0)
        while exponent:
            if exponent & 1:
                result = self.multiply(result, base)
            exponent >>= 1
            if exponent:
                base = self.multiply(base, base)
        return result


def evaluate(q, u, v, modulus=None):
    """Return (S, Delta) in exact mode, or S mod modulus in modular mode."""
    p, span = q + 1, 2*q + 1
    if q < 2 or u < 1 or gcd(u, v) != 1 or v <= span*u:
        raise ValueError("require q >= 2, u >= 1, gcd(u,v) = 1, and v > (2q+1)u")
    if modulus is not None and modulus < 2:
        raise ValueError("the modulus must be at least 2")
    c = gcd(u + v, 2)
    n = (u + v - c) // 2
    g0 = gcd(q, v-u) * gcd(p, v+u) * gcd(span, v)
    a = exact_quotient(v*(p*p + q*q) - u*span, g0)
    b = exact_quotient(v*p*q, g0)
    content = 2 if c == 2 and a % 2 == 0 else 1
    precision = None if modulus is None else content * modulus
    ring = QuadraticRing(a, b, precision)

    z = (0, 1)
    first = ring.multiply(ring.power(z, v), ring.power((p*b, -q), u))
    second = ring.power((-q*b, p), u)
    scale = pow(b, v, precision)
    numerator = tuple(ring.reduce(x - scale*y) for x, y in zip(first, second))
    zc = ring.power(z, c)
    denominator = ring.multiply((ring.reduce(pow(b, c, precision) - zc[0]), -zc[1]),
                                ring.power(z, n))

    if modulus is not None:
        # The denominator divided by its content is an integer primitive pair.
        x, y = (exact_quotient(value, content) for value in denominator)
        h, j = (exact_quotient(value, content) for value in numerator)
        d, left, right = bezout(x, y)
        if gcd(d, modulus) != 1:
            raise ArithmeticError("the reduced denominator coordinates do not determine a scalar")
        residue = (left*h + right*j) * pow(d, -1, modulus) % modulus
        if (x*residue - h) % modulus or (y*residue - j) % modulus:
            raise ArithmeticError("inconsistent scalar in the modular quadratic identity")
        return residue

    index = 0 if denominator[0] else 1
    if denominator[index] == 0:
        raise ArithmeticError("zero denominator in the exact quadratic identity")
    scalar = exact_quotient(numerator[index], denominator[index])
    if scalar >= 0 or numerator != tuple(scalar*x for x in denominator):
        raise ArithmeticError("inconsistent sign or coordinates in the exact quadratic identity")
    at_two = exact_quotient(span*u - v, c)
    if c == 2:
        at_minus_two_abs = exact_quotient(span*v - u, 2)
        divisor = q * span**((u-1)//2) * abs(at_two) * at_minus_two_abs
    else:
        divisor = q * span**((u+1)//2) * abs(at_two)
    delta = exact_quotient(g0**n * abs(scalar), divisor)
    return scalar, delta


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)  # Exact results and CLI inputs may exceed 4300 decimal digits.
    parser = argparse.ArgumentParser(description=__doc__)
    for argument in ("q", "u", "v"):
        parser.add_argument(argument, type=int)
    parser.add_argument("--modulus", type=int, help="compute only the signed scalar modulo M >= 2")
    args = parser.parse_args()
    try:
        result = evaluate(args.q, args.u, args.v, args.modulus)
    except (ValueError, ArithmeticError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
    if args.modulus is None:
        scalar, delta = result
        print(f"S={scalar}\nDelta={delta}")
    else:
        print(f"S_mod={result}")


if __name__ == "__main__":
    main()
