"""
---
author: Yin
---
Verify the binary ranks in C933 v25 using only integer arithmetic.
All inputs are here. No files are read or written.
"""

from hashlib import sha256
from math import gcd


N = 16384
LIMIT = 4095
REVERSED = bytes(int(f"{j:08b}"[::-1], 2) for j in range(256))


def check(ok, context):
    if not ok:
        raise ArithmeticError(context)


def fold(a, modulus):
    b = a % modulus
    return min(b, modulus - b)


def rotate(x, shift, width):
    """Multiply by T^shift modulo T^width - 1."""
    shift %= width
    return ((x << shift) & ((1 << width) - 1)) | (x >> (width - shift))


def reflect(x, width):
    """Send bit i to bit -i modulo width."""
    word = x.to_bytes(width // 8, "little")
    y = int.from_bytes(word.translate(REVERSED), "big")
    return rotate(y, 1, width)


def angular_prefixes(n):
    """Compute B* times each angular prefix, in generator order."""
    width = n // 4
    reps = [fold(pow(3, i, n), n) for i in range(width)]
    odds = range(1, n // 2, 2)
    check(sorted(reps) == list(odds), "generator")
    log = {b: i for i, b in enumerate(reps)}
    bstar = sum(1 << (-i % width) for i, b in enumerate(reps) if (b + n) % 3)
    check(bstar.bit_count() % 2, "unit")

    inv3 = pow(3, -1, n)
    prefixes = [0]
    for a in odds:
        delta = rotate(bstar, log[a], width)
        # Directly compute the reflected column at s as B(a*s).
        # By B(3b) = [3b < n] for angular b, this uses no discrete logs.
        digits = bytes(49 if 3 * fold(a * s * inv3, n) < n else 48
                       for s in reversed(reps))
        check(reflect(delta, width) == int(digits, 2), ("column", n, a))
        prefixes.append(prefixes[-1] ^ delta)
    check(prefixes[-1] == (1 << width) - 1, "constant vector")
    return prefixes, log


def primitive_columns(m, n, prefixes):
    """Each folded orbit on reduced fractions of denominator m occurs once."""
    seen = set()
    for start in range(1, m // 2 + 1):
        if start in seen or gcd(start, m) != 1:
            continue
        a, z = start, 0
        while a not in seen:
            seen.add(a)
            k = (a * n // m + 1) // 2
            check((2 * k - 1) * m < a * n < (2 * k + 1) * m, ("cut", m, a))
            z ^= prefixes[k]
            a = fold(2 * a, m)
        check(a == start, ("orbit", m, start))
        yield z


def all_orbit_count(d):
    """Count directly on all nonzero pairs, without splitting by divisor."""
    seen = set()
    count = 0
    for start in range(1, d, 2):
        if start not in seen:
            count += 1
            a = start
            while a not in seen:
                seen.update((a, d - a))
                a = 2 * a % d
    check(len(seen) == d - 1, ("coverage", d))
    return count


def rank(columns, high):
    pivots = {}
    for x in columns:
        while x:
            key = x.bit_length() if high else x & -x
            if key not in pivots:
                pivots[key] = x
                break
            x ^= pivots[key]
    return len(pivots)


def rows(n, limit):
    width = n // 4
    check(n >= 32 and n & (n - 1) == 0 and 1 <= limit <= width, "range")
    prefixes, log = angular_prefixes(n)
    cache = {}
    for d in range(1, limit + 1, 2):
        cache[d] = list(primitive_columns(d, n, prefixes))
        divisors = [m for m in range(3, d + 1, 2) if d % m == 0]
        left = [z for m in divisors for z in cache[m]]
        r = all_orbit_count(d)
        check(len(left) == r == rank(left, True), ("basis", d, r))

        shift = -log[fold(3 * d, n)] % width
        check(fold(3 * d * pow(3, shift, n), n) == 1, ("shift", d))
        right = [rotate(reflect(z, width), shift, width) for z in left]
        # The full set of nonzero d-th fractions is its own Fourier partner.
        difference = 0
        for x, y in zip(left, right):
            difference ^= x ^ y
        check(difference == 0, ("cumulative identity", d))
        cols = left + right
        actual = rank(cols, True)
        check(actual == rank(reversed(cols), False), ("elimination", d))
        yield d, n, r, len(divisors) + 1, actual


def main():
    data = list(rows(N, LIMIT))
    check([row[0] for row in data] == list(range(1, LIMIT + 1, 2)), "odd range")
    failures = [row for row in data if row[4] != 2 * row[2] - row[3] + 1]
    check(not failures, ("d, N, orbit count, divisor count, rank", failures))
    payload = "".join(",".join(map(str, row)) + "\n" for row in data)
    print("verified odd d through", LIMIT, "at N =", N, "rows =", len(data))
    print("sum of orbit counts, divisor counts, ranks:",
          *(sum(row[i] for row in data) for i in (2, 3, 4)))
    print("maximum rank row:", max(data, key=lambda row: row[4]))
    print("SHA-256:", sha256(payload.encode("ascii")).hexdigest())


if __name__ == "__main__":
    main()
