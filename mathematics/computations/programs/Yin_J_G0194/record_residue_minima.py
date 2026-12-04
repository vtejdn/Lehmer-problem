"""Isolate the two shortest signed trace numerators at both Salem records."""

from fractions import Fraction as Q
from itertools import product
from math import floor


def value(polynomial, point):
    result = 0
    for coefficient in reversed(polynomial):
        result = result * point + coefficient
    return result


def bounds(polynomial, interval):
    low = high = 0
    for coefficient in reversed(polynomial):
        products = [a * b for a in (low, high) for b in interval]
        low, high = min(products) + coefficient, max(products) + coefficient
    return low, high


def roots(polynomial, lower_millis):
    intervals = []
    for start in lower_millis:
        low, high = Q(start, 1000), Q(start + 1, 1000)
        left_sign = value(polynomial, low)
        assert left_sign * value(polynomial, high) < 0
        for _ in range(48):
            mid = (low + high) / 2
            side = left_sign * value(polynomial, mid)
            assert side != 0
            if side > 0:
                low = mid
            else:
                high = mid
        intervals.append((low, high))
    assert len(intervals) == len(polynomial) - 1
    assert all(a[1] < b[0] for a, b in zip(intervals, intervals[1:]))
    return intervals


def absolute(interval):
    low, high = interval
    if low <= 0 <= high:
        return 0, max(-low, high)
    return min(abs(low), abs(high)), max(abs(low), abs(high))


def variation(numerator, intervals, denominators):
    lower = upper = 0
    for interval, (d_low, d_high) in zip(intervals, denominators):
        n_low, n_high = absolute(bounds(numerator, interval))
        lower += n_low / d_high
        upper += n_high / d_low
    return lower, upper


def moment_rows(polynomial):
    degree = len(polynomial) - 1
    chebyshev = [[2], [0, 1]]
    while len(chebyshev) < degree:
        row = [0] + chebyshev[-1]
        for i, coefficient in enumerate(chebyshev[-2]):
            row[i] -= coefficient
        chebyshev.append(row)
    chebyshev[0] = [1]
    rows = []
    for j, basis in enumerate(chebyshev):
        rem = basis + [0] * (degree - len(basis))
        row = []
        for _ in range(degree):
            leading = rem[-1]
            row.append(leading)
            rem = [0] + rem[:-1]
            rem = [c - leading * p for c, p in zip(rem, polynomial)]
        assert row[:degree - j] == [0] * (degree - j - 1) + [1]
        rows.append(row)
    return chebyshev, rows


def reconstruct(rows, moments):
    degree = len(rows)
    numerator = [0] * degree
    for j, (row, moment) in enumerate(zip(rows, moments)):
        numerator[degree - j - 1] = moment - sum(a*b for a, b in zip(row, numerator))
    return tuple(numerator)


def certify(polynomial, lower_millis, cutoff, expected):
    intervals = roots(polynomial, lower_millis)
    degree = len(intervals)
    derivative = [i * polynomial[i] for i in range(1, degree + 1)]
    denominators = [absolute(bounds(derivative, interval)) for interval in intervals]
    assert all(low > 0 for low, _ in denominators)
    chebyshev, rows = moment_rows(polynomial)
    assert cutoff < 1 and intervals[0][0] > -2 and intervals[-2][1] < 2
    assert intervals[-1][0] > 2
    for basis in chebyshev[1:]:
        assert cutoff * max(2, absolute(bounds(basis, intervals[-1]))[1]) < 2
    candidates = []
    for tail in product((-1, 0, 1), repeat=degree-1):
        if next((entry for entry in tail if entry), 0) != 1:
            continue
        numerator = reconstruct(rows, (0,) + tail)
        low, high = variation(numerator, intervals, denominators)
        candidates.append((low, high, numerator, tail))
    candidates.sort()
    assert len(candidates) == (3**(degree-1)-1)//2
    for i, expected_numerator in enumerate(expected):
        low, high, numerator, tail = candidates[i]
        assert numerator == expected_numerator
        assert high < min(cutoff, candidates[i+1][0])
        digits = floor(low * 10**8)
        assert Q(digits, 10**8) < low <= high < Q(digits+1, 10**8)
        print(f"degree={2*degree} candidates={len(candidates)} rank={i+1} "
              f"moments={tail} numerator={numerator} floor(1e8*V)={digits}")


if __name__ == "__main__":
    certify([1, -1, -4, 0, 1], [-1765, -694, 396, 2061], Q(18, 25),
            [(0, 1, 0, 0), (1, 1, 0, 0)])
    certify([3, 4, -5, -5, 1, 1], [-1887, -1469, -585, 913, 2026], Q(69, 100),
            [(1, 1, 0, 0, 0), (-1, 1, 1, 0, 0)])
