"""Verify the bounded trace census and all odd long exponents using integer power bases."""

from fractions import Fraction


CASES = {
    (-2, -2, 3, 1): (5, 120),
    (-1, -5, 3, 5): (3, 90),
    (-1, -4, 2, 3): (3, 52),
    (-1, -3, 1, 1): (3, 80),
    (0, -5, -1, 4): (11, 370),
    (0, -4, -1, 1): (3, 84),
}
SPECIAL = (-1, -4, 2, 3)


def value(poly, x):
    result = 0
    for coefficient in poly:
        result = result * x + coefficient
    return result


def remainder(dividend, divisor):
    work = list(map(Fraction, dividend))
    while work and len(work) >= len(divisor):
        scale = work[0] / divisor[0]
        for i, coefficient in enumerate(divisor):
            work[i] -= scale * coefficient
        while work and work[0] == 0:
            work.pop(0)
    return work


def three_inner(poly):
    chain = [poly, [c * (4 - i) for i, c in enumerate(poly[:-1])]]
    while True:
        rest = remainder(chain[-2], chain[-1])
        if not rest:
            break
        chain.append([-c for c in rest])

    def changes(t):
        values = [value(member, t) for member in chain]
        signs = [z > 0 for z in values if z]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    return changes(-2) - changes(2) == 3


def nonnegative_surd(i, j):
    if i >= 0 and j >= 0:
        return True
    if i < 0 and j <= 0:
        return False
    if j > 0:
        return 5 * j * j >= i * i
    return i * i >= 5 * j * j


def trace_census():
    cases = []
    for a in range(-8, 9):
        for b in range(-26, 27):
            for c in range(-35, 36):
                if a:
                    numerators = (sign - c * c + a * b * c for sign in (-1, 1))
                    constants = [t // (a * a) for t in numerators if t % (a * a) == 0]
                else:
                    constants = range(-17, 18) if abs(c) == 1 else ()
                for e in constants:
                    poly = (1, a, b, c, e)
                    if abs(e) > 17 or value(poly, -2) <= 0 or value(poly, 2) >= 0:
                        continue
                    if not nonnegative_surd(25 + 5 * b + e, 5 * a + c):
                        continue
                    if not three_inner(poly):
                        continue
                    if any(value(poly, t) == 0 for t in range(-2, 3)):
                        continue
                    if any(not remainder(poly, (1, j, k))
                           for j in range(-4, 5) for k in range(-5, 6)):
                        continue
                    cases.append((a, b, c, e))
    return sorted(cases)


def lift_columns(trace):
    a, b, c, e = trace
    return (1, a, b + 4, c + 3 * a, e + 2 * b + 6, c + 3 * a, b + 4, a)


def powers(coefficients, largest, modulus=None):
    vectors = [(1,) + (0,) * 7]
    for _ in range(largest):
        previous = vectors[-1]
        shifted = (0,) + previous[:-1]
        current = [z - previous[-1] * c for z, c in zip(shifted, coefficients)]
        if modulus:
            current = [z % modulus for z in current]
        vectors.append(tuple(current))
    return vectors


def columns(vectors, k, sign):
    top, bottom = list(vectors[k + 2]), list(vectors[k])
    top[0] += sign
    bottom[2] += sign
    return top, bottom


def classes(vectors, period, prime, sign):
    survivors = []
    for k in range(1, period, 2):
        a, b = columns(vectors, k, sign)
        if all((a[i] * b[j] - a[j] * b[i]) % prime == 0
               for i in range(8) for j in range(i)):
            survivors.append(k)
    return survivors


def main():
    assert trace_census() == sorted(CASES)
    for trace, (prime, period) in CASES.items():
        coefficients = lift_columns(trace)
        vectors = powers(coefficients, period + 2, prime)
        assert vectors[period] == vectors[0]
        minus = classes(vectors, period, prime, -1)
        plus = classes(vectors, period, prime, 1)
        assert minus == [] and plus == ([13, 39] if trace == SPECIAL else [])
        print(trace, prime, period, minus, plus)
    coefficients = lift_columns(SPECIAL)
    vectors = powers(coefficients, 93, 9)

    def minor(k):
        top, bottom = columns(vectors, k, 1)
        return top[0] * bottom[1] - top[1] * bottom[0]

    assert vectors[52] == (1, 0, 0, 6, 6, 0, 6, 0)
    for k in (13, 39):
        difference = (minor(k + 52) - minor(k)) % 9
        assert difference == 6
        print("first difference", k, difference // 3)
    numerator, denominator = columns(powers(coefficients, 15), 13, 1)
    assert numerator == [2 * z for z in denominator]
    print("exact denominator", denominator)


if __name__ == "__main__":
    main()
