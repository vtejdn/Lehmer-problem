"""Test the full coefficient-sum congruence on the original degree progression."""

import argparse
from math import gcd


def factor(value):
    factors = {}
    prime = 2
    while prime * prime <= value:
        while value % prime == 0:
            factors[prime] = factors.get(prime, 0) + 1
            value //= prime
        prime = 3 if prime == 2 else prime + 2
    if value > 1:
        factors[value] = 1
    return factors


def order_four(modulus):
    order = modulus
    for prime in factor(modulus):
        order = order // prime * (prime - 1)
    for prime in factor(order):
        while order % prime == 0 and pow(4, order // prime, modulus) == 1:
            order //= prime
    return order


def endpoint_class(x, prime, exponent):
    """Solve (1+x)^D = 1+2x to the precision determining D modulo prime^exponent."""
    scale = prime
    while x % (scale * prime) == 0:
        scale *= prime
    degree, step = 0, 1
    for _ in range(exponent):
        modulus = scale * step * prime
        value = pow(1 + x, degree, modulus)
        ratio = (1 + 2 * x) * pow(value, -1, modulus) % modulus
        slope = (pow(1 + x, step, modulus) - 1) // (scale * step)
        assert (ratio - 1) % (scale * step) == 0
        digit = ((ratio - 1) // (scale * step)) * pow(slope, -1, prime) % prime
        degree += digit * step
        step *= prime
    assert pow(1 + x, degree, scale * step) == (1 + 2 * x) % (scale * step)
    return degree


def degree_class(q, period):
    p = q + 1
    degree, step = 0, 1
    for prime, exponent in factor(period).items():
        if q % prime == 0 or p % prime == 0:
            x = q if q % prime == 0 else -p
            # The original endpoint modulus contains the (J+1)-st power of x.
            assert exponent <= q // 2 + 1
            modulus = prime ** exponent
            residue = endpoint_class(x, prime, exponent)
        else:
            assert prime <= q
            modulus = prime
            residue = q // 2 + 2
        degree += step * ((residue - degree) * pow(step, -1, modulus) % modulus)
        step *= modulus
    return degree, step


def passing_classes(nu):
    if nu < 2 or nu % 2:
        raise ValueError("nu must be positive and even")
    q = 3 ** nu - 1
    modulus = 2 * q + 1
    period = order_four(modulus)
    assert period <= q and pow(4, period, modulus) == 1
    degree, step = degree_class(q, period)
    assert period % step == 0 and gcd(4, modulus) == 1
    highest_h = (nu & -nu).bit_length()
    result = []
    for residue in range(degree, period, step):
        trace = (pow(4, 1 - residue, modulus) - 2) % modulus
        for h in range(1, highest_h + 1):
            if trace == 0:
                result.append((residue, h))
            trace = (trace * trace - 2) % modulus
    return period, period // step, result


def short_exponent_two_passes(nu):
    """Compatibility of h=1 with the degree progression, without factoring L."""
    p = 3 ** nu
    modulus = 2 * p - 1
    # Every possible order is smaller than the modulus.
    exponent = 3 * (p + 2) ** modulus.bit_length()
    return pow(2, exponent, modulus) == 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("last_even_nu", type=int, nargs="?", default=36)
    parser.add_argument("--short-exponent-two", action="store_true",
                        help="test only h=1, without factoring the coefficient sum")
    args = parser.parse_args()
    if args.last_even_nu < 2 or args.last_even_nu % 2:
        parser.error("last_even_nu must be positive and even")
    heights = range(2, args.last_even_nu + 1, 2)
    if args.short_exponent_two:
        passing = [nu for nu in heights if short_exponent_two_passes(nu)]
        print(f"tested={len(heights)} passing_nu={passing}")
    else:
        for nu in heights:
            period, candidates, survivors = passing_classes(nu)
            assert any(h == 1 for _, h in survivors) == short_exponent_two_passes(nu)
            print(f"nu={nu} period={period} degree_classes={candidates} passing={survivors}")
