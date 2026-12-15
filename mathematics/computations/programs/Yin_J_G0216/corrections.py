"""Exact test of all congruent corrections for consecutive powers of two Salem roots.

Run under Python 3.10+ without -O. No third-party dependencies or data files.
"""

from bisect import bisect_left
from fractions import Fraction
from itertools import product
from math import gcd, prod


TRACES = {8: (1, -1, -4, 0, 1), 10: (3, 4, -5, -5, 1, 1)}
BITS = 184
FOLDS = 56
LAST = 64
ONE = 2 ** BITS


def evaluation_sign(coefficients, numerator):
    """Sign of the polynomial at numerator / ONE by homogeneous Horner steps."""
    value, scale = 0, 1
    for coefficient in reversed(coefficients):
        value = value * numerator + coefficient * scale
        scale *= ONE
    assert value
    return 1 if value > 0 else -1


def isolate(coefficients):
    """All simple real trace roots in disjoint rational intervals of width 1/ONE."""
    def sign(x):
        return evaluation_sign(coefficients, x)
    splits = [i * (ONE // 64) for i in range(-128, 193)]
    result = []
    for lo, hi in zip(splits, splits[1:]):
        left = sign(lo)
        if left == sign(hi):
            continue
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if sign(mid) == left:
                lo = mid
            else:
                hi = mid
        result.append((lo, hi))
    assert len(result) == len(coefficients) - 1
    assert result[-1][0] > 2 * ONE
    assert all(-2 * ONE < lo < hi < 2 * ONE for lo, hi in result[:-1])
    return result[:-1]


def angle_interval(lo, hi):
    """Lift the itinerary of x -> x^2-2 to an interval in turns."""
    branches = []
    for _ in range(FOLDS):
        assert hi < 0 or lo > 0
        branches.append(lo > 0)
        low, high = sorted((lo * lo, hi * hi))
        lo = low // ONE - 2 * ONE
        hi = (high + ONE - 1) // ONE - 2 * ONE
    a, b = Fraction(0), Fraction(1, 2)
    for left in reversed(branches):
        if left:
            a, b = a / 2, b / 2
        else:
            a, b = (1 - b) / 2, (1 - a) / 2
    return a, b


def powered(interval, exponent):
    a, b = (t * exponent for t in interval)
    k = a // 1
    a, b = a - k, b - k
    if a > Fraction(1, 2):
        a, b = 1 - b, 1 - a
    assert 0 < a < b < Fraction(1, 2)
    return a, b


def raw_list(roots, h):
    # Sort from trace +2 down to trace -2. Exterior counts agree.
    events = sorted((*powered(root, mult * h), label)
                    for mult, label in ((4, 1), (2, -1)) for root in roots)
    assert all(prev[1] < nxt[0] for prev, nxt in zip(events, events[1:]))
    return events


def forbidden_order_bound(events, parity):
    """A rational subinterval of the longest gap with even corrected count."""
    ends = [Fraction(0)] + [b for _, b, _ in events]
    starts = [a for a, _, _ in events] + [Fraction(1, 2)]
    width = max(v - u for i, (u, v) in enumerate(zip(ends, starts))
                if (i + parity) % 2 == 0)
    assert width > 0
    return int(30 / (width * width))


def tower(n, a, ends, upper, parity):
    """Interior jumps for one odd part with sign +1, or None if parity forbids it."""
    m = n * (2 ** a)
    # First check open subintervals of all forbidden gaps. This avoids
    # constructing the whole list for an order that fails the parity test.
    for i in range(parity, len(ends) + 1, 2):
        left = upper[i - 1] if i else Fraction(0)
        right = ends[i] if i < len(ends) else Fraction(1, 2)
        first = (m * left.numerator) // left.denominator + 1
        last = (m * right.numerator - 1) // right.denominator
        if any(gcd(j, n) == 1 for j in range(first, last + 1)):
            return None
    jumps = []
    for j in range(1, m // 2):
        if gcd(j, n) != 1:
            continue
        t = Fraction(j, m)
        i = bisect_left(ends, t)
        assert i == 0 or upper[i - 1] < t
        assert i == len(ends) or t < ends[i]
        if (i + parity) % 2 == 0:
            return None
        jumps.append((t, -2 if j % 2 else 2))
    if n == 1:
        jumps.extend([(Fraction(0), 1), (Fraction(1, 2), -1 if a == 1 else 1)])
    assert sum(w for _, w in jumps) == 0
    return jumps


def candidates(events, parity):
    left = [a for a, _, _ in events]
    right = [b for _, b, _ in events]
    bound = forbidden_order_bound(events, parity)
    groups = {}
    if parity == 1:
        groups[1] = []
    for n in range(1 if parity else 3, bound // 2 + 1, 2):
        a = 1
        while n * (2 ** a) <= bound:
            jumps = tower(n, a, left, right, parity)
            if jumps is None:
                # The set of interior nodes is nested for this odd part.
                break
            for sign in (-1, 1):
                slot = groups.setdefault(n, [(None, [])])
                slot.append(((n, a, sign), [(t, sign * w) for t, w in jumps]))
            a += 1
    return list(groups.values()), bound


def passes(jumps):
    jumps = sorted(jumps)
    assert all(a[0] < b[0] for a, b in zip(jumps, jumps[1:]))
    net = 0
    for _, step in jumps:
        net += step
        if abs(net) > 1:
            return False
    assert net == 0
    return True


def exhaust(events):
    source = [(a, w) for a, _, w in events]
    answers, bounds, counts = [], [], []
    for parity in (0, 1):
        choices, bound = candidates(events, parity)
        bounds.append(bound)
        count = prod(map(len, choices))
        counts.append(count)
        assert count <= 10_000_000, (events, count, bound)
        for option in product(*choices):
            jumps = source + [item for _, group in option for item in group]
            if passes(jumps):
                answers.append(tuple(term for term, _ in option if term is not None))
    assert (tuple() in answers) == passes(source)
    assert len(answers) == len(set(answers))
    return answers, max(bounds), sum(counts)


def run():
    assert __debug__
    for degree, coefficients in TRACES.items():
        roots = [angle_interval(*c) for c in isolate(coefficients)]
        records = [exhaust(raw_list(roots, h)) for h in range(1, LAST + 1)]
        print("degree", degree, "multipliers", LAST,
              "max order bound", max(b for _, b, _ in records),
              "tuples tested", sum(c for _, _, c in records))
        print("h=1", records[0])
        for kind in ("empty", "added", "failed"):
            selected = []
            for h, (options, _, _) in enumerate(records, 1):
                category = "empty" if () in options else "added" if options else "failed"
                if category == kind:
                    selected.append(h)
            print(kind, len(selected), selected)
        print("total feasible pairs", sum(len(a) for a, _, _ in records))
        for h, (options, _, _) in enumerate(records, 1):
            if options and () not in options:
                print("first improvement", h, options)
                break


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    run()
