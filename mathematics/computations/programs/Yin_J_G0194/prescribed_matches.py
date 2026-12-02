"""Verify simple matches and Smith losses on prescribed cells of a fixed Salem list."""

from dataclasses import dataclass
from math import gcd

from sympy import Poly, Rational, ZZ, isprime

from record_pair import T, X, table_rows, trace_from_half


@dataclass
class SalemRow:
    line: int
    degree: int
    minimum: Poly
    reverse: Poly
    lower: Rational
    upper: Rational
    discriminant: int


def source_rows():
    rows = []
    for line, degree, decimal, exterior, coefficients in table_rows():
        if exterior != 1:
            continue
        f = Poly.from_list(coefficients, X, domain=ZZ)
        if f.eval(1) > 0:
            f = Poly(f.as_expr().subs(X, -X), X, domain=ZZ)
        trace = Poly.from_list(trace_from_half(f.all_coeffs()[:degree // 2 + 1])[::-1], T)
        lower = Rational(decimal) - Rational(1, 10**12)
        upper = Rational(decimal) + Rational(1, 10**12)
        assert 1 < lower < upper and f.eval(lower) < 0 < f.eval(upper)
        assert f.is_irreducible and trace.count_roots(-2, 2) == degree // 2 - 1
        assert trace.eval(-2) != 0 and trace.eval(2) != 0
        reverse = Poly.from_list([f.nth(i) * 2**i for i in range(degree + 1)], X, domain=ZZ)
        rows.append(SalemRow(line, degree, f, reverse, lower, upper, int(f.discriminant())))
    assert len(rows) == 47
    return rows


def prescribed(earlier, later):
    if earlier.degree >= later.degree or earlier.upper < later.lower:
        return False
    assert earlier.lower > later.upper
    if earlier.lower**2 * later.lower > 2:
        return False
    assert earlier.upper**2 * later.upper < 2 < earlier.lower**3 * later.lower
    return True


def rectangle(earlier, later):
    f, h = earlier.minimum, later.reverse
    norm = abs(int(f.resultant(h)))
    assert norm % 2 == 1
    inverse = (h.invert(f) * norm).set_domain(ZZ)
    assert (h * inverse).rem(f) == Poly(norm, X, domain=ZZ)
    divisor = gcd(norm, *map(int, inverse.all_coeffs()))
    bad_reduction = gcd(norm, earlier.discriminant * later.discriminant)
    return norm, divisor, bad_reduction


def check_exception(earlier, later, norm, prime, middle):
    f, g = earlier.minimum, later.minimum
    fp, hp = f.set_modulus(prime), later.reverse.set_modulus(prime)
    common = fp.gcd(hp)
    assert isprime(prime)
    assert common == Poly(X**2 + middle*X + 4, X, modulus=prime)
    assert common.is_irreducible and common.gcd(fp.diff()).degree() == 0
    assert common.gcd(hp.diff()).degree() == 0
    assert norm % prime**2 == 0 and norm % prime**3 != 0
    coprime_traces = gcd(earlier.degree // 2, later.degree // 2) == 1
    if not coprime_traces:
        assert (earlier.line, later.line) == (182, 223)
        assert g.set_modulus(41).is_irreducible
        assert f.eval(7) % 41 == 0 and f.diff().eval(7) % 41 != 0
    print(f"lines {earlier.line},{later.line}: degrees {earlier.degree},{later.degree}; "
          f"p={prime}, t^2+({middle})t+4; full norm={norm}")


def main():
    rows = source_rows()
    expected = {(157, 168): (13, 6), (168, 195): (19, -3),
                (170, 223): (151, 34), (182, 223): (107, 6)}
    seen = set()
    singular = []
    earliest = []
    count = 0
    for earlier in rows:
        for later in rows:
            if not prescribed(earlier, later):
                continue
            count += 1
            key = earlier.line, later.line
            norm, divisor, bad = rectangle(earlier, later)
            if earlier.degree == 8:
                earliest.append(later.line)
            if bad != 1:
                assert key == (170, 203) and bad == 5 and norm % 25 == 5
                singular.append(key)
            if divisor != 1:
                prime, middle = expected[key]
                assert divisor == prime and bad == 1
                check_exception(earlier, later, norm, prime, middle)
                seen.add(key)
    assert count == 65 and seen == set(expected) and singular == [(170, 203)]
    assert earliest == [154, 155, 168, 169, 195]
    print(f"{len(rows)} Salem rows; {count} prescribed pairs, all a=1; "
          f"{count-len(seen)} scalar and {len(seen)} quadratic local exceptions.")
    print(f"Degree-eight later lines: {earliest}.")


if __name__ == "__main__":
    main()
