"""Verify the meeting-point contents and the separate Salem root-quotient example."""

from math import gcd

from sympy import Poly, Rational, ZZ, symbols

from record_pair import CELLS, F, G, T, X, power_minimum, verify_records


U = symbols("U")


def meeting_polynomial(first, reverse):
    """Return Res_X(first, reverse + U first' reverse') as an integer polynomial in U."""
    derivative_product = first.diff() * reverse.diff()
    ring = ZZ[U]
    pencil = Poly(reverse.as_expr() + U * derivative_product.as_expr(), X, domain=ring)
    resultant = first.set_domain(ring).resultant(pencil)
    return Poly(resultant, U, domain=ZZ)


def verify_record_contents():
    verify_records()
    # The earlier root interval in verify_records() gives the entire exponent window.
    assert Rational(1281, 1000)**2 < 2 < Rational(1280, 1000)**3
    reverse = Poly(sum(G.nth(i) * 2**i * X**(G.degree() - i)
                       for i in range(G.degree() + 1)), X, domain=ZZ)
    assert F.discriminant() == -11489547
    assert G.discriminant() == 1332031009
    expected_norms = {j: modulus for j, k, modulus, _, _ in CELLS if k == 1}
    assert set(expected_norms) == {1, 2}
    for j, expected_norm in sorted(expected_norms.items()):
        first = power_minimum(F, j)
        assert first.discriminant() == F.discriminant()
        pencil = meeting_polynomial(first, reverse)
        assert pencil.degree() == F.degree()
        assert pencil.eval(0) == first.resultant(reverse) == expected_norm
        assert gcd(expected_norm, abs(first.discriminant() * G.discriminant())) == 1
        assert pencil.content() == 1
        print(f"j={j}, Res(f_j,h)={expected_norm}, content={pencil.content()}")


def verify_root_quotient():
    f = Poly(X**14 - X**12 - X**11 + X**9 - X**7 + X**5 - X**3 - X**2 + 1, X)
    trace = Poly(T**7 - 8*T**5 - T**4 + 19*T**3 + 5*T**2 - 12*T - 5, T)
    lift = sum(trace.nth(i) * (X**2 + 1)**i * X**(7 - i) for i in range(8))
    assert Poly(lift, X) == f
    assert f.is_irreducible and trace.count_roots(-2, 2) == 6
    assert f.eval(1) == -1 and f.eval(-1) == 1
    assert f.eval(Rational(6, 5)) == Rational(-9827148179, 6103515625)
    assert f.eval(Rational(13, 10)) == Rational(330965246714189, 10**14)
    assert Rational(1177, 1000) < Rational(6, 5)
    assert Rational(13, 10)**2 < 2
    assert f.discriminant() == 1718589406192129 and f.discriminant() % 5 == 4
    reduced = f.set_modulus(5)
    reflected = Poly(f.as_expr().subs(X, -X), X, modulus=5)
    assert reduced.gcd(reflected) == Poly(X**2 + 1, X, modulus=5)
    for root in (2, 3):
        assert reduced.eval(root) == 0
        assert pow(root, 2, 5) == 4 and pow(root, 4, 5) == 1
    assert 2 * pow(3, -1, 5) % 5 == 4
    squared = power_minimum(f, 2)
    assert squared.discriminant() == 25 * f.discriminant()
    squared_mod = squared.set_modulus(5)
    assert squared_mod.gcd(squared_mod.diff()) == Poly(X + 1, X, modulus=5)
    print("Degree 14, p=5: the two order-four roots 2 and 3 have quotient -1.")
    print("disc(f_2)/disc(f)=25; the repeated squared root is -1.")


if __name__ == "__main__":
    verify_record_contents()
    verify_root_quotient()
