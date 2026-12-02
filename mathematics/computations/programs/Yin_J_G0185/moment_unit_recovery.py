"""Recover the unit part of a signed section using lifted, rounded power sums."""

from argparse import ArgumentParser
from math import gcd

from sympy import Matrix, Poly, QQ, cyclotomic_poly, symbols, totient

X = symbols("X")
ONE = Poly(1, X, domain=QQ)
VARIABLE = Poly(X, X, domain=QQ)


def remove_torsion(poly):
    degree = poly.degree()
    for conductor in range(1, 2 * degree**2 + 1):
        if totient(conductor) > poly.degree():
            continue
        factor = Poly(cyclotomic_poly(conductor, X), X, domain=QQ)
        while poly.rem(factor).is_zero:
            poly = poly.exquo(factor)
        if poly.degree() == 0:
            break
    return poly


def power_mod(base, exponent, poly):
    value = ONE
    while exponent:
        if exponent % 2:
            value = (value * base).rem(poly)
        exponent //= 2
        if exponent:
            base = (base * base).rem(poly)
    return value


def circle_only(poly):
    if poly.degree() == 0:
        return True
    poly = poly.monic()
    size = poly.degree()
    coeffs = poly.all_coeffs()
    if size % 2 or coeffs != coeffs[::-1]:
        return False
    half = size // 2
    trace = coeffs[half] * ONE
    previous, current = 2 * ONE, VARIABLE
    for i in range(1, half + 1):
        trace += coeffs[half - i] * current
        previous, current = current, VARIABLE * current - previous
    distinct = trace.sqf_part()
    return distinct.count_roots(-2, 2) == distinct.degree()


def recover(poly, coefficient, exponent, sign, lift):
    """Use a certified congruence sign*alpha**exponent == 1 mod coefficient."""
    poly = poly.set_domain(QQ).monic()
    degree = poly.degree()
    if degree <= 0 or degree % 2 or poly.all_coeffs() != poly.all_coeffs()[::-1]:
        raise ValueError("Supply a nonconstant reciprocal remainder with no torsion roots.")
    if coefficient < 2 or exponent < 1 or lift < 1 or sign not in (-1, 1):
        raise ValueError("Invalid congruence or lift parameters.")
    part = lift
    while gcd(part, coefficient) > 1:
        part //= gcd(part, coefficient)
    modulus = (coefficient * lift)**2
    if part != 1 or modulus <= 2 * degree:
        raise ValueError("The lift needs supported prime divisors and a sufficiently large modulus.")

    # Traces of the power basis, counting the original roots with multiplicity.
    coefficients = poly.all_coeffs()
    traces = [degree]
    for k in range(1, degree):
        traces.append(-k * coefficients[k] - sum(coefficients[i] * traces[k-i]
                                                   for i in range(1, k)))
    powered = sign**lift * power_mod(VARIABLE, exponent * lift, poly)
    power = ONE
    floors = []
    for _ in range(2 * degree + 1):
        power = (power * powered).rem(poly)
        sample = sum(c * traces[i] for (i,), c in power.terms())
        value = (degree - sample) / modulus
        integer = int(value // 1)
        if value - integer > QQ(2 * degree, modulus):
            return None
        floors.append(integer)
    moments = [-modulus * (b-a) for a, b in zip(floors, floors[1:])]
    hankel = Matrix(degree, degree, lambda i, j: moments[i+j])
    rank = hankel.rank()
    if rank == 0:
        return None
    leading = hankel[:rank, :rank]
    if leading.det() == 0:
        return None
    next_column = Matrix([-moments[rank+i] for i in range(rank)])
    recurrence = Poly.from_list([1, *reversed(list(leading.inv() * next_column))], X, domain=QQ)
    if any(c.q != 1 for c in recurrence.all_coeffs()) or abs(recurrence.TC()) != 1:
        return None
    composed = Poly(0, X, domain=QQ)
    for c in recurrence.all_coeffs():
        composed = (composed * powered + c).rem(poly)
    unit_part = poly.gcd(power_mod(composed, degree, poly)).monic()
    if unit_part.degree() == 0 or not circle_only(poly.exquo(unit_part)):
        return None
    return unit_part, recurrence, floors[:2]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("section", nargs="*", type=int, help="a b sign u v (default: 2 -3 1 1 13)")
    args = parser.parse_args()
    data = args.section or [2, -3, 1, 1, 13]
    if len(data) != 5:
        parser.error("Supply all five section parameters.")
    a, b, sign, u, v = data
    if not (0 < abs(a) < abs(b) and gcd(a, b) == 1 and sign in (-1, 1)
            and 0 < u < v and gcd(u, v) == 1):
        parser.error("Use primitive coefficients and exponents, larger middle coefficient and sign ±1.")
    poly = Poly(a*(1+sign*X**(u+v)) + b*(X**u+sign*X**v), X, domain=QQ)
    poly = remove_torsion(poly)
    if poly.degree() <= 0:
        print("No nontorsion root.")
        return
    coefficient = abs(b)
    lift = 1
    while (coefficient * lift)**2 <= 2 * poly.degree():
        lift *= coefficient
    result = recover(poly, coefficient, v+u, -sign, lift)
    if result is None:
        print("Rejected: no nonempty unit part covering all off-circle roots.")
        return
    unit_part, recurrence, initial = result
    print("Initial floors:", initial)
    print("Recurrence:", recurrence.as_expr())
    print("Original unit part:", unit_part.as_expr())
    if not args.section:
        assert initial == [364592, -10767109170304]
        assert unit_part == Poly(X**6-X**5-X**3-X+1, X, domain=QQ)


if __name__ == "__main__":
    main()
