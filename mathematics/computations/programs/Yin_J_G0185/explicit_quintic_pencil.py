"""Rebuild the integral quintic pencil and verify its local and real certificates."""

import argparse

import sympy as sp


X = sp.Symbol("X")
x = sp.Poly(X, X, domain=sp.ZZ)
one = x**0
F_PLUS = x**2 + x - 1
F_MINUS = x**2 - x - 1
C = x**5 - 5*x**3 + 5*x
K_PLUS, K_MINUS = C - 2, C + 2
H = 6*K_PLUS - 1
D = 51
V_LONG = 7501
SAMPLE_N = 10**40


def build_pencil():
    """Return (base, direction) as ZZ[X] polynomials, with P_N = base - N*direction."""
    initial = (x + 2)*(x - 2)**40*F_PLUS**5
    residues = x + 2 + (6*x - 13)*F_PLUS**2*F_MINUS**2
    difference = initial - residues
    plus = difference.rem(K_PLUS)
    minus = difference.rem(K_MINUS).exquo(25*one)
    correction = plus + K_PLUS*(plus - minus).exquo(4*one)
    kernel = H*K_PLUS*K_MINUS
    base = initial + H*correction + kernel*(x + 1)
    previous, current = 2*one, x
    for _ in range(2, 35):
        previous, current = current, x*current - previous
    direction = 2*kernel*(25*(x - 2) - 1)*current
    assert base.degree() == D and base.LC() == 1
    assert direction.degree() == D - 1 and direction.LC() == 300
    assert (base - initial).rem(H).is_zero
    for divisor in (K_PLUS, K_MINUS):
        assert (base - residues).rem(divisor).is_zero
    return base, direction


def pole_certificate(polynomial):
    """Evaluate V^D P(2+1/V) by homogeneous Horner in the quintic order."""
    V = sp.Symbol("V")
    v = sp.Poly(V, V, domain=sp.ZZ)
    epsilon = 1 + 5*v + 5*v**2
    defining = v**5 - 6*epsilon**2
    target = ((1 + 4*v)*epsilon**5).rem(defining)
    value, power = 0*v, v**0
    for coefficient in polynomial.all_coeffs():
        value = ((2*v + 1)*value + coefficient*power).rem(defining)
        power = (power*v).rem(defining)
    assert value == target
    assert defining.resultant(target) == 25
    return tuple(reversed(value.all_coeffs()))


def resultant_with_monic(divisor, polynomial):
    """Res(divisor, polynomial), via its remainder and fixed argument order."""
    assert divisor.LC() == 1
    return divisor.resultant(polynomial.rem(divisor))


def global_certificate(polynomial):
    """Check all short endpoint values, their first derivatives and the pole norm."""
    assert K_PLUS == (x - 2)*F_PLUS**2
    assert K_MINUS == (x + 2)*F_MINUS**2
    a, b = polynomial.eval(-2), polynomial.eval(2)
    assert (a, b) == (-625, -21)
    derivative = polynomial.diff()
    assert derivative.eval(-2) % 5 == 1
    for factor in (F_PLUS, F_MINUS):
        assert (polynomial - (x + 2)).rem(factor**2).is_zero
        assert (derivative - 1).rem(factor).is_zero
    values = tuple(resultant_with_monic(g, polynomial) for g in
                   (x-2, x+2, F_PLUS, F_MINUS, K_PLUS, K_MINUS))
    assert values == (-21, -625, 1, 5, -21, -15625)
    # A monic degree-D P gives Res(H,P) = (-1)^(5D) Res(P,H).
    assert -polynomial.resultant(H) == 25
    assert (V_LONG-1) % (2*a) == (25-V_LONG) % (2*b) == 0
    assert ((V_LONG-1)//a * 12*derivative.eval(-2) - 1) % 5 == 0
    # At theta^2-theta-1=0, (theta+2)(3-theta)=5.
    assert ((x+2)*(3-x) - 5).rem(F_MINUS).is_zero
    kv = -2*(x+2)
    assert (5 - kv*(3-x)*derivative - 15).rem(F_MINUS).is_zero
    return values


def reciprocal_resultants(polynomial):
    """Direct resultants of Z^D P(Z+Z^-1) in the reciprocal variable."""
    lift, power = 0*x, one
    for coefficient in polynomial.all_coeffs():
        lift = (x**2 + 1)*lift + coefficient*power
        power *= x
    assert lift.degree() == 2*D and lift.all_coeffs() == lift.all_coeffs()[::-1]
    phi5, phi10 = (x**5 - 1).exquo(x - 1), (x**5 + 1).exquo(x + 1)
    factors = (x-1, x+1, phi5, phi10, x**5-1, x**5+1, 3-2*x**5, 3*x**5-2)
    values = tuple(lift.resultant(factor) for factor in factors)
    assert values == (-21, 625, 1, 25, -21, 15625, 25, 25)
    return values


def binary_certificate(polynomial):
    f = polynomial.set_modulus(2)
    z = x.set_modulus(2)
    mask = sum((int(c) % 2) << i for i, c in enumerate(reversed(f.all_coeffs())))
    assert mask == 0xeee0000000ddf
    power = z
    for k in range(1, D + 1):
        power = (power*power).rem(f)
        if k in (3, 17):
            assert (power - z).gcd(f).degree() == 0
    assert power == z
    return hex(mask)


def trace_difference(index, trace, modulus):
    """D_j(t) for D_0=0, D_1=1, D_{j+1}=t D_j-D_{j-1}."""
    previous, current = 0, 1
    for _ in range(index):
        previous, current = current, (trace*current - previous) % modulus
    return previous


def ramified_certificate(base, direction, polynomial):
    """The unique trace over -2 and its odd graph polynomial, modulo 5^12."""
    assert base.diff().eval(-2) % 5 == 1 and direction.diff().eval(-2) % 5 == 0
    common_modulus = 5**8
    assert base.eval(623) % common_modulus == direction.eval(623) % common_modulus == 0
    d = (V_LONG - 5)//2
    common_graph = (2*trace_difference(d + 5, 623, common_modulus)
                    - 3*trace_difference(d, 623, common_modulus)) % common_modulus
    assert common_graph == 5**6
    trace, modulus = -2, 5
    derivative = int(polynomial.diff().eval(-2) % 5)
    inverse = pow(derivative, -1, 5)
    for _ in range(1, 12):
        error = int(polynomial.eval(trace) % (5*modulus))
        assert error % modulus == 0
        trace += modulus*(-(error//modulus)*inverse % 5)
        modulus *= 5
    trace %= modulus
    assert polynomial.eval(trace) % modulus == 0
    assert (trace + 2) % 3125 == 625
    graph = (2*trace_difference(d + 5, trace, modulus)
             - 3*trace_difference(d, trace, modulus)) % modulus
    assert trace % common_modulus == 623 and graph % common_modulus == common_graph
    return trace, graph


def primitive_sturm(polynomial):
    chain = [polynomial, polynomial.diff().primitive()[1]]
    while chain[-1].degree() > 0:
        divisor = chain[-1]
        positive = divisor if divisor.LC() > 0 else -divisor
        remainder = -chain[-2].prem(positive)
        if remainder.is_zero:
            raise ValueError("the polynomial has a multiple root")
        chain.append(remainder.primitive()[1])
    return chain


def sign_variations(chain, point):
    signs = []
    for term in chain:
        if point == "-inf":
            value = (-1)**term.degree()*term.LC()
        elif point == "+inf":
            value = term.LC()
        else:
            value = term.eval(point)
        if value:
            signs.append(1 if value > 0 else -1)
    return sum(a != b for a, b in zip(signs, signs[1:]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--N", type=int, default=SAMPLE_N)
    args = parser.parse_args()
    if args.N < 4:
        parser.error("use N >= 4 for the ordered Sturm endpoints")
    base, direction = build_pencil()
    polynomial = base - args.N*direction
    print("SymPy", sp.__version__, "N", args.N)
    print("pole power basis (constant first)", pole_certificate(polynomial))
    print("endpoint resultants", global_certificate(polynomial))
    print("reciprocal resultants", reciprocal_resultants(polynomial))
    print("mod 2 irreducible mask", binary_certificate(polynomial))
    print("trace and graph modulo 5^12", ramified_certificate(base, direction, polynomial))
    chain = primitive_sturm(polynomial)
    points = ["-inf", -2, 2, 10, 300*args.N-1000, 300*args.N+1000, "+inf"]
    assert all(polynomial.eval(t) for t in points[1:-1])
    changes = [sign_variations(chain, t) for t in points]
    print("Sturm variations", changes)
    print("real root counts", [a-b for a, b in zip(changes, changes[1:])])
    if args.N == SAMPLE_N:
        assert changes == [47, 47, 7, 5, 5, 4, 4]


if __name__ == "__main__":
    main()
