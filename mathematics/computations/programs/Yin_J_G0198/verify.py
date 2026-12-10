"""Verify the unique signed cyclotomic correction below squared norm 71/50."""

from fractions import Fraction

SCALE = 1 << 90
LIMIT = 65536
TARGET = ((1, 1), (2, -1))
LEHMER = (1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1)
TRACE = (1, 1, -5, -5, 4, 3)


def ceildiv(num, den):
    return -((-num) // den)


def sign_at(poly, num):
    value = poly[0]
    weight = 1
    for coefficient in poly[1:]:
        weight *= SCALE
        value = value * num + coefficient * weight
    return (value > 0) - (value < 0)


def isolate(poly, left, right):
    lo, hi = int(SCALE * left), int(SCALE * right)
    left_sign = sign_at(poly, lo)
    assert left_sign * sign_at(poly, hi) == -1
    while hi - lo > 1:
        middle = (lo + hi) // 2
        sign = sign_at(poly, middle)
        if sign == 0:
            return middle, middle
        if sign == left_sign:
            lo = middle
        else:
            hi = middle
    return lo, hi


def multiply(x, y):
    products = [a*b for a in x for b in y]
    return min(products) // SCALE, ceildiv(max(products), SCALE)


def trace_values():
    intervals = [(-2, Fraction(-7, 4)), (Fraction(-3, 2), Fraction(-5, 4)),
                 (Fraction(-3, 4), Fraction(-1, 2)), (Fraction(3, 4), 1)]
    isolate(TRACE, 2, Fraction(9, 4))
    totals = [(0, 0)] * (LIMIT + 1)
    for left, right in intervals:
        root = isolate(TRACE, left, right)
        values = [(2*SCALE, 2*SCALE), root]
        for n in range(2, LIMIT + 1):
            k = n // 2
            if n % 2:
                lo, hi = multiply(values[k], values[k+1])
                values.append((lo-root[1], hi-root[0]))
            else:
                lo, hi = multiply(values[k], values[k])
                values.append((lo-2*SCALE, hi-2*SCALE))
        totals = [(a+c, b+d) for (a, b), (c, d) in zip(totals, values)]
    small_root = isolate(LEHMER, Fraction(3, 4), Fraction(7, 8))
    power = (SCALE, SCALE)
    for n in range(1, LIMIT + 1):
        power = multiply(power, small_root)
        lo, hi = totals[n]
        totals[n] = lo + 2*power[0], hi + 2*power[1]
    return totals


def normalized_coefficient(n, offsets, traces):
    shift = SCALE * sum(j*b for j, b in offsets if n % j == 0)
    lo, hi = traces[n]
    return (lo+shift) // n, ceildiv(hi+shift, n)


def lower_energy(lo, hi):
    distance = max(0, lo, -hi)
    return distance**2 // (2*SCALE)


def above_threshold(value):
    return 50*value > 71*SCALE


def enumerate_corrections(traces):
    admissible = []
    nodes = 0
    furthest_branch = 0

    def resolve_zero_extension(offsets, start, partial):
        if offsets == TARGET:
            admissible.append(offsets)
            return
        for n in range(start, LIMIT + 1):
            partial += lower_energy(*normalized_coefficient(n, offsets, traces))
            if above_threshold(partial):
                return
        raise ArithmeticError("The zero extension was not decided.")

    def visit(offsets, start, partial):
        nonlocal nodes, furthest_branch
        nodes += 1
        numerator_bound = 10 + sum(j*abs(b) for j, b in offsets)
        for n in range(start, LIMIT + 1):
            furthest_branch = max(furthest_branch, n)
            lo, hi = normalized_coefficient(n, offsets, traces)
            # A candidate coefficient at this frequency has modulus less than 2.
            for b in range((-hi)//SCALE-2, ceildiv(-lo, SCALE)+3):
                if b == 0:
                    continue
                next_sum = partial + lower_energy(lo+b*SCALE, hi+b*SCALE)
                if not above_threshold(next_sum):
                    visit(offsets+((n, b),), n+1, next_sum)
            partial += lower_energy(lo, hi)
            if above_threshold(partial):
                return
            # At the next occupied index the integer shift has modulus at least one.
            gap = max(0, SCALE-ceildiv(numerator_bound*SCALE, n+1))
            if above_threshold(partial + lower_energy(gap, gap)):
                resolve_zero_extension(offsets, n+1, partial)
                return
        raise ArithmeticError("A possible new exponent was not decided.")

    visit((), 1, 0)
    assert admissible == [TARGET]
    return nodes, furthest_branch


def main():
    traces = trace_values()
    lower = upper = 0
    for n in range(1, LIMIT + 1):
        lo, hi = normalized_coefficient(n, TARGET, traces)
        lower += lower_energy(lo, hi)
        upper += ceildiv(max(abs(lo), abs(hi))**2, 2*SCALE)
    upper += ceildiv(13**2*SCALE, 2*LIMIT)
    assert 1409*SCALE < lower*1000 <= upper*1000 < 1412*SCALE
    assert not above_threshold(upper)
    nodes, last = enumerate_corrections(traces)
    print(f"Squared minimum in (1.409, 1.412); unique exponents {TARGET}.")
    print(f"Visited {nodes} prefixes; largest branching position {last}.")


if __name__ == "__main__":
    main()
