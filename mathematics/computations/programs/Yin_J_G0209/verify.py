"""
---
author: Yin
---
Exact dyadic signatures, trace ideals and bounded norm searches for C933 v12.
Run with Python 3.10 or later. All inputs are here. No files are written.
"""

from functools import lru_cache
from math import comb, isqrt, prod


def check(condition, context):
    if not condition:
        raise ArithmeticError(context)


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x ^= low


def string(x, width):
    return format(x, f"0{width}b")[::-1]


def jumps(x, d):
    return ((x ^ (x >> 1)) & ((1 << (d - 1)) - 1)).bit_count()


def fold(x, d):
    """Fold 2d upper angular entries to d entries, pairing i and 2d-1-i."""
    return sum((((x >> i) ^ (x >> (2*d-1-i))) & 1) << i for i in range(d))


def representative(b, n):
    b %= n
    return min(b, n-b)


@lru_cache(None)
def group(n):
    a = tuple(representative(pow(3, j, n), n) for j in range(n//4))
    check(sorted(a) == list(range(1, n//2, 2)), (n, "generator"))
    return a


def angular(x, n):
    return sum(1 << (group(n)[i]//2) for i in bits(x))


def multiply(x, y):
    """Unreduced multiplication of binary polynomials."""
    if y.bit_count() > x.bit_count():
        x, y = y, x
    result = 0
    for i in bits(y):
        result ^= x << i
    return result


def cyclic(x, y, size):
    z = multiply(x, y)
    return (z & ((1 << size) - 1)) ^ (z >> size)


def inverse(x, size):
    check(size > 0 and size & (size-1) == 0 and x.bit_count() % 2, "nonunit")
    # x^size = 1 in the cyclic ring, so multiply x, x^2, ..., x^(size/2).
    acc, power = 1, x
    for _ in range(size.bit_length()-1):
        acc = cyclic(acc, power, size)
        power = cyclic(power, power, size)
    check(cyclic(acc, x, size) == 1, (size, "inverse"))
    return acc


def reverse_group(x, d):
    return sum(1 << (-i % d) for i in bits(x))


def substitute(q, n):
    """Evaluate q at Z + Z^(-1) modulo Z^n - 1."""
    t = 2 | (1 << (n-1))
    h = 0
    for digit in bin(q)[2:]:
        h = cyclic(h, t, n) ^ int(digit)
    return h


@lru_cache(None)
def B(r, n):
    h = substitute(r, n)
    odd = 2 * (((1 << n) - 1)//3)
    # Z d/dZ retains exactly the odd coefficients, also on the quotient.
    log_derivative = cyclic(h & odd, inverse(h, n), n)
    z = log_derivative & odd
    check(z == log_derivative ^ cyclic(log_derivative, log_derivative, n),
          (r, n, "odd part"))
    check(all(((z >> a) ^ (z >> (n-a))) & 1 == 0 for a in group(n)),
          (r, n, "symmetry"))
    return sum(((z >> a) & 1) << i for i, a in enumerate(group(n)))


@lru_cache(None)
def orbit_row(n):
    return sum(int(3*a > n) << i for i, a in enumerate(group(n)))


@lru_cache(None)
def denominator_inverse(n):
    expected = sum(int((a+n) % 3 != 0) << i for i, a in enumerate(group(n)))
    check(B(3, n) == expected, (n, "denominator coefficients"))
    return inverse(expected, n//4)


def transform(q, n):
    """Formula (A), used as a formal expression also beyond the degree cutoff."""
    g, d = q.bit_length()-1, n//4
    r = q >> ((q & -q).bit_length()-1)
    e = cyclic(B(r, n), denominator_inverse(n), d)
    # At b = 3^j the summand for a = 3^i uses the coefficient at i+j.
    signs = cyclic(reverse_group(e, d), orbit_row(n), d)
    return angular(signs, n) ^ (((g + e.bit_count()) % 2) * ((1 << d)-1))


def cumulative(m):
    prev, term, total = 0, 2, 1
    for _ in range((m-1)//2):
        total ^= term
        prev, term = term, (term << 1) ^ prev
    return total


Q1, Q2 = 0b10011, 0b11111
ORDER17 = (Q1, Q2, multiply(Q1, Q2))
VARIATION = {
    32: (3, 4, 7), 64: (7, 7, 8), 128: (16, 16, 8), 256: (32, 32, 8),
    512: (73, 71, 8), 1024: (129, 129, 8), 2048: (254, 258, 8),
    4096: (490, 490, 8), 8192: (983, 987, 8), 16384: (2024, 2018, 8),
}


def field_product(x, y):
    z = multiply(x, y)
    while z.bit_length() > 8:
        z ^= 0x139 << (z.bit_length()-9)
    return z


def check_orbits():
    # 0x139 is Z^8 + Z^5 + Z^4 + Z^3 + 1, the reduction of P.
    check(multiply(0x139, 0x1D7) == (1 << 17)-1, "order 17 factorization")
    check([k for k in range(1, 9) if pow(2, k, 17) == 1] == [8], "order of 2")
    check(ORDER17[2] == cumulative(17), "trace factorization")
    powers = [1]
    for _ in range(17):
        powers.append(field_product(powers[-1], 2))
    check(powers[17] == 1 and len(set(powers[:17])) == 17, "root of order 17")
    sets = []
    for q in (Q1, Q2):
        roots = []
        for k in range(1, 17):
            x = powers[k] ^ powers[17-k]
            value = 0
            for digit in bin(q)[2:]:
                value = field_product(value, x) ^ int(digit)
            if not value:
                roots.append(k)
        check(len(roots) == 8 and set(roots) == {roots[0]*2**i % 17 for i in range(8)},
              (q, "Frobenius orbit"))
        sets.append(roots)
        for n in VARIATION:
            row = [0]*17
            for k in roots:
                den = 1 ^ powers[-n*k % 17]
                inv = next(v for v in range(1, 256) if field_product(v, den) == 1)
                for b in range(17):
                    row[b] ^= field_product(powers[-b*k % 17], inv)
            check(set(row) <= {0, 1}, (q, n, "coefficient field"))
            check(B(q, n) == sum(row[a % 17] << i for i, a in enumerate(group(n))),
                  (q, n, "root formula"))
    check(sorted(sets[0]+sets[1]) == list(range(1, 17)), "orbit partition")
    return sets


def check_transform(report):
    report.append(f"Order 17 reciprocal root exponents: {check_orbits()}")
    for m in range(3, 78, 2):
        for n in (8, 16, 32, 64, 128, 256):
            expected = sum(((m*b//n) % 2) << (b//2) for b in range(1, n//2, 2))
            check(transform(cumulative(m), n) == expected, (m, n, "sine signs"))
    report.append("228 cumulative products matched the sine signs.")
    for q in range(1, 256):
        s = transform(q, 32)
        check(fold(transform(q, 64), 8) ^ s == (q.bit_length()-1) % 2 * 255,
              (q, "degree parity in projection"))
        for r in range(1, q+1):
            product = multiply(q, r)
            exponent = (product & -product).bit_length()-1
            product >>= exponent
            square = all(i % 2 == 0 for i in bits(product))
            difference = s ^ transform(r, 32)
            check((difference in (0, 255)) == square, (q, r, "injectivity"))
            if square:
                check(difference == (exponent % 2)*255, (q, r, "constant parity"))
    report.append("Projection for 255 monic inputs and 32640 unordered pairs at N=32 checked.")
    for n, expected in VARIATION.items():
        eta = tuple(transform(q, n) for q in ORDER17)
        check(eta[0] ^ eta[1] == eta[2], (n, "additivity"))
        js = tuple(jumps(x, n//4) for x in eta)
        check(js == expected, (n, js))
        if n > 32:
            check(all(fold(x, n//8) == transform(q, n//2)
                      for q, x in zip(ORDER17, eta)), (n, "projection"))
        report.append(f"N={n} jumps {js}")
        if n in (128, 256):
            report.extend(string(x, n//4) for x in eta)


def act(rows, x):
    return sum(((row & x).bit_count() & 1) << j for j, row in enumerate(rows))


@lru_cache(None)
def inverse_matrix(n):
    """Direct angular ordering on both axes, with no generator indexing."""
    d = n//4
    angles = range(1, n//2, 2)
    rows = [sum(int(n < 3*(a*b % n) < 2*n) << (b//2) for b in angles)
            for a in angles]
    aug = [r | (1 << (d+i)) for i, r in enumerate(rows)]
    for i in range(d):
        j = next(j for j in range(i, d) if (aug[j] >> i) & 1)
        aug[i], aug[j] = aug[j], aug[i]
        for k in range(d):
            if k != i and (aug[k] >> i) & 1:
                aug[k] ^= aug[i]
    inv = tuple(x >> d for x in aug)
    for i in range(d):
        check(act(inv, act(rows, 1 << i)) == 1 << i, (n, i, "angular inverse"))
    return inv


def prime(p):
    return p >= 2 and all(p % k for k in range(2, isqrt(p)+1))


def character(x, p):
    value = pow(x, (p-1)//2, p)
    check(value in (1, p-1), (p, x, "unit residue"))
    return int(value == p-1)


def traces(n, p, a):
    check(0 <= a < p, (p, a, "label"))
    t = [2, a]
    for _ in range(2, n+1):
        t.append((a*t[-1] - t[-2]) % p)
    check((t[n//4], t[n//2], t[n]) == (0, p-2, 2), (n, p, a, "order"))
    check(len(set(t[1:n//2:2])) == n//4, (n, p, a, "labels"))
    return t


def direct_signature(n, p, a):
    t = traces(n, p, a)
    c = sum(character(1+t[b], p) << (b//2) for b in range(1, n//2, 2))
    return act(inverse_matrix(n), c)


def square_quartic(f):
    """Monic quartic at +/- sqrt(X+2), multiplied. Coefficients ascend."""
    a, b, c, d, leading = f
    check(leading == 1, "monic quartic")
    coeff = (a*a, 2*a*c-b*b, c*c+2*a-2*b*d, 2*c-d*d, 1)
    return tuple(sum(coeff[i]*comb(i, k)*2**(i-k) for i in range(k, 5))
                 for k in range(5))


def evaluate(f, x):
    return sum(a*x**i for i, a in enumerate(f))


SCALE = 1 << 90


def trace_interval(n, b):
    """Return integer endpoints scaled by SCALE for 2*cos(2*pi*b/n)."""
    b = representative(b, n)
    if n == 4:
        return 0, 0
    lo, hi = trace_interval(n//2, b)
    l = isqrt((2*SCALE+lo)*SCALE)
    h = isqrt((2*SCALE+hi)*SCALE)+1
    return (l, h) if b < n//4 else (-h, -l)


def real_signs(f, n):
    result = 0
    for b in range(1, n//2, 2):
        x, y = trace_interval(n, b)
        lo = hi = f[-1]
        scale = 1
        for c in reversed(f[:-1]):
            products = (lo*x, lo*y, hi*x, hi*y)
            scale *= SCALE
            lo, hi = min(products)+c*scale, max(products)+c*scale
        check(hi < 0 or lo > 0, (f, n, b, "sign undecided"))
        result |= int(hi < 0) << (b//2)
    return result


# Signed norm, prime labels, and expected angular signatures of the products.
POLYNOMIAL = {
    32: (-7297, ((7297, 1770),), "00001010"),
    64: (-45643777, ((45643777, 13113325),), "1110101001011011"),
    128: (84691812974591, ((5119, 2090), (16544601089, 10046949646)),
          "11110001101111001101010010101000"),
}


def check_polynomial(report):
    q = (1, -1, -4, 0, 1)
    # Expand z^4 Q_1(z + z^(-1)) at the original degree, before reduction.
    coefficients = [0]*9
    for i, value in enumerate(q):
        for j in range(i+1):
            coefficients[4-i+2*j] += value*comb(i, j)
    check(coefficients == [1, 0, 0, -1, -1, -1, 0, 0, 1], "original polynomial")
    check(sum((a % 2) << i for i, a in enumerate(coefficients)) == 0x139, "P mod 2")
    check(sum((a % 2) << i for i, a in enumerate(q)) == Q1, "reduction")
    check([evaluate(q, x) for x in range(-2, 4)] == [3, -1, 1, -3, -1, 43],
          "real roots")
    q4 = square_quartic(square_quartic(q))
    check(q4 == (-1, 3, 2, -4, 1), "fourth powers")
    used = set()
    for top, (norm, labels, expected) in POLYNOMIAL.items():
        f = q4
        for _ in range((top//4).bit_length()-1):
            f = square_quartic(f)
        check(f[0] == norm and abs(norm) == prod(p for p, _ in labels),
              (top, f[0], "signed norm"))
        for p, a in labels:
            check(p not in used and prime(p) and p % (4*top) in (1, 4*top-1),
                  (top, p, "prime and progression"))
            used.add(p)
            t = traces(top, p, a)
            check([b for b in t[1:top//2:2] if evaluate(q4, b) % p == 0] == [a],
                  (top, p, "ideal in the divisor"))
        n, f, upper_s, upper_f = top, q4, None, None
        while n >= 32:
            s = 0
            for p, a in labels:
                check(evaluate(f, a) % p == 0, (n, p, a, "projected divisor"))
                s ^= direct_signature(n, p, a)
            angles = real_signs(f, n)
            eta = transform(Q1, n)
            check(s == eta ^ angles, (top, n, "reciprocity"))
            if n == top:
                check(string(s, n//4) == expected and jumps(angles, n//4) == 3,
                      (top, "angular signs"))
            else:
                check(fold(upper_s, n//4) == s and fold(upper_f, n//4) == angles,
                      (top, n, "projection of ideals and real signs"))
            report.append(f"Top {top} at {n}: {labels}, s={string(s, n//4)}, "
                          f"real={string(angles, n//4)}, J(s)={jumps(s, n//4)}")
            upper_s, upper_f = s, angles
            labels = tuple((p, (a*a-2) % p) for p, a in labels)
            n, f = n//2, square_quartic(f)


def progression_primes(n, bound):
    modulus = 4*n
    candidates = sorted(p for start in (modulus-1, modulus+1)
                        for p in range(start, bound+1, modulus))
    trial = [p for p in candidates if prime(p)]
    sieve = bytearray([1])*(bound+1)
    sieve[:2] = bytes(2)
    for i in range(2, isqrt(bound)+1):
        if sieve[i]:
            sieve[i*i::i] = bytes((bound-i*i)//i+1)
    other = [p for p in range(2, bound+1)
             if p % modulus in (1, modulus-1) and sieve[p]]
    check(trial == other and trial[0]**2 > bound, (n, "single-prime coverage"))
    return trial


def trace_power(x, exponent, p):
    a, b = 2, x
    for digit in bin(exponent)[2:]:
        middle = (a*b-x) % p
        if digit == "0":
            a, b = (a*a-2) % p, middle
        else:
            a, b = middle, (b*b-2) % p
    return a


def find_trace(n, p):
    sign = 1 if p % n == 1 else -1
    for x in range(3, p):
        t = trace_power(x, (p-sign)//n, p)
        if trace_power(t, n//4, p) == 0:
            return t
    raise ArithmeticError((p, n, "trace not found"))


def signatures(n, p):
    """Compare cyclic inversion and direct angular solutions on every label."""
    d = n//4
    t = traces(n, p, find_trace(n, p))
    chars = {a: character(t[a]+1, p) for a in range(1, n//2, 2)}
    c = sum(chars[a] << i for i, a in enumerate(group(n)))
    base = reverse_group(cyclic(inverse(orbit_row(n), d), c, d), d)
    inv = inverse_matrix(n)
    for h in group(n):
        # The label t[h] reads row a at exponent a*h. Its s shifts oppositely.
        actual = sum(chars[representative(a*h, n)] << (a//2) for a in range(1, n//2, 2))
        s = act(inv, actual)
        check(s == angular(base, n), (n, p, h, "cyclic and angular solutions"))
        yield t[h], s
        base = ((base << 1) & ((1 << d)-1)) ^ (base >> (d-1))


# Each result is (minimum, multiplicity, one attaining prime, trace).
SEARCH = {
    128: (2**17, 100, 3583,
          ((6, 1, 51713, 26312), (6, 2, 15359, 12371), (6, 2, 118273, 14296))),
    256: (2**24, 4206, 5119,
          ((14, 1, 14054399, 6565399), (13, 1, 1324033, 532397),
           (15, 4, 13754369, 2874745))),
}


def check_search(report):
    for n, (bound, count, least, expected) in SEARCH.items():
        d = n//4
        primes = progression_primes(n, bound)
        check((len(primes), primes[0]) == (count, least), (n, "prime count"))
        goals = (transform(Q1, n), transform(Q2, n), transform(1 << 4, n))
        check(goals[2] == 0, (n, "fourth power"))
        minima, witnesses, total = [d]*3, [[], [], []], 0
        for p in primes:
            for a, s in signatures(n, p):
                total += 1
                for i, target in enumerate(goals):
                    cost = jumps(s ^ target, d)
                    if cost < minima[i]:
                        minima[i], witnesses[i] = cost, []
                    if cost == minima[i]:
                        witnesses[i].append((p, a))
        check(total == count*d, (n, "prime label count"))
        report.append(f"N={n}, norm <= {bound}, primes={count}, least={least}, labels={total}")
        for i, (minimum, ties, p, a) in enumerate(expected):
            check(minima[i] == minimum and len(witnesses[i]) == ties and (p, a) in witnesses[i],
                  (n, i, "minimum", minima[i], witnesses[i]))
            for prime_value, trace in witnesses[i]:
                s = direct_signature(n, prime_value, trace)
                word = string(s ^ goals[i], d)
                check(sum(x != y for x, y in zip(word, word[1:])) == minimum,
                      (n, i, "direct witness"))
            report.append(f"Target {i+1}: minimum={minimum}, all minimizers={sorted(witnesses[i])}")


if __name__ == "__main__":
    lines = []
    check_transform(lines)
    check_polynomial(lines)
    check_search(lines)
    print(*lines, sep="\n")
