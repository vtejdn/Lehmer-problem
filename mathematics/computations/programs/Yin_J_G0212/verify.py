"""
---
author: Yin
---
Check the seven primitive character tests of C933 v29 by period blocks.
The inputs are embedded, all arithmetic is integral and output goes to stdout.
"""

from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod


# d, t, order of 2 modulo t, P, Q, P_1, Q_1
WITNESSES = (
    (17, 7, 3, 1, 0, 0, 0),
    (257, 23, 11, 0, 1, 0, 0),
    (4369, 47, 23, 0, 1, 0, 0),
    (65537, 47, 23, 1, 0, 0, 0),
    (1114129, 23, 11, 0, 1, 0, 0),
    (16843009, 49, 21, 0, 1, 0, 0),
    (286331153, 73, 9, 1, 0, 0, 0),
)


def check(ok, context):
    if not ok:
        raise ArithmeticError(context)


def order_two(n):
    x = 1
    for j in range(1, n):
        x = 2 * x % n
        if x == 1:
            return j
    raise ArithmeticError(("order", n))


def subsets(primes):
    for size in range(len(primes) + 1):
        yield from combinations(primes, size)


@cache
def nonsquares(p):
    # At zero the auxiliary extension of the local bit is zero.
    bits = bytearray([1]) * p
    for a in range(p):
        bits[a * a % p] = 0
    check(sum(bits) == (p - 1) // 2, ("squares", p))
    return bits


@cache
def prefix(p, step):
    # Prefix XORs of two periods.  The caller uses a nonzero step mod p.
    bit = nonsquares(p)
    sums = bytearray(2 * p + 1)
    for i in range(2 * p):
        sums[i + 1] = sums[i] ^ bit[i * step % p]
    check(sums[p] == sums[2 * p] == 0, ("period", p, step))
    return sums


def progression(first, last, primes, divisors):
    """Count units and XOR their character bits for first, first+4, ..., <= last."""
    count = parity = 0
    for b, sign in divisors:
        # k = b*m, m >= ceil(first/b), m = b*first (mod 4).
        m = (first + b - 1) // b
        m += (b * first - m) % 4
        start = b * m
        if start > last:
            continue
        n = 1 + (last - start) // (4 * b)
        count += sign * n
        # The inclusion-exclusion signs all equal one in characteristic two.
        for p in primes:
            if b % p == 0:
                continue
            step = 4 * b % p
            offset = start * pow(step, -1, p) % p
            sums = prefix(p, step)
            parity ^= sums[offset + n % p] ^ sums[offset]
    check(0 <= count <= 1 + (last - first) // 4, ("count", first, last))
    return count, parity


def V(a, d):
    return (a % d // 2) % 2


def blocks(d, t, primes):
    h = (d - 1) // 2
    divisors = [(prod(s), (-1) ** len(s)) for s in subsets(primes)]
    twist = sum(nonsquares(p)[2 * t % p] for p in primes) % 2
    P = Q = P1 = Q1 = before = count = 0
    left = 1
    while left <= h:
        # Maximal interval with both floor quotients fixed.
        u = (2 * left - 1) * t // d
        v = left * t // d
        right = min(h, ((u + 1) * d - 1 + t) // (2 * t), ((v + 1) * d - 1) // t)
        check(left <= right and (2 * right - 1) * t // d == u
              and right * t // d == v, ("block", d, left, right))
        length = right - left + 1
        S = before
        for k in range(left, left + min(4, length)):
            S ^= V((2 * k - 1) * t, d)
            B = S ^ V(k * t, d)
            C = (V(k, d) ^ V(2 * k, d)) & (v % 2)
            n, bit = progression(k, right, primes, divisors)
            count += n
            P ^= B & (bit ^ (twist & (n % 2)))
            Q ^= C & bit
            P1 ^= B & (n % 2)
            Q1 ^= C & (n % 2)
        # Advance through all k, including nonunits.  Four increments cancel.
        for k in range(left, left + length % 4):
            before ^= V((2 * k - 1) * t, d)
        left = right + 1
    check(2 * count == prod(p - 1 for p in primes), ("unit pairs", d, count))
    return P, Q, P1, Q1


def small_convolution(d, t, p):
    """Direct cyclic product and angular sum for the two smallest cases."""
    half = range(1, (d + 1) // 2)
    values = [((a * pow(2, -1, d) % d) ^ a) & 1 for a in range(d)]
    bit = nonsquares(p)
    P = Q = P1 = Q1 = 0
    for a in half:
        B = sum(values[j] * values[(a - t * j) % d] for j in range(d)) % 2
        B ^= values[a * pow(2, -1, d) % d]
        C = (values[a] ^ values[2 * a]) & ((t * a % d) ^ a) & 1
        P ^= B & bit[a]
        Q ^= C & bit[a]
        P1 ^= B
        Q1 ^= C
    return P, Q, P1, Q1


def main():
    primes = tuple(1 + 2**j for j in (1, 2, 4, 8, 16))
    for p in primes:
        check(all(p % a for a in range(2, isqrt(p) + 1)), ("prime", p))
        j = (p - 1).bit_length() - 1
        check(order_two(p) == 2 * j and (2**(2 * j) - 1) == p * (p - 2),
              ("order and valuation", p))
    cases = {}
    for factors in subsets(primes):
        if not factors:
            continue
        if all(sum(nonsquares(p)[a % p] for p in factors) % 2 == 0 for a in (-1, 2)):
            cases[prod(factors)] = factors
    check(len(cases) == len(WITNESSES) == 7 and set(cases) == {row[0] for row in WITNESSES},
          ("coverage", cases))
    results = []
    for row in WITNESSES:
        d, t = row[:2]
        check(d % 8 == 1 and t > 1 and t % 2 and gcd(t, d) == 1, ("inputs", d, t))
        order = order_two(t)
        check(order % 2 == 1, ("auxiliary order", t))
        result = blocks(d, t, cases[d])
        if d in (17, 257):
            check(result == small_convolution(d, t, d), ("cyclic product", d))
        check(result[0] != result[1] and result[2:] == (0, 0), ("witness", d, result))
        actual = (d, t, order, *result)
        check(actual == row, ("row", actual, row))
        results.append(actual)
    print("d t ord_t(2) P Q P1 Q1")
    for row in results:
        print(*row)


if __name__ == "__main__":
    main()
