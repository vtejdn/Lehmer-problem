"""Verify the finite degree records, the exact scalar quotients and the lifts at 59."""

from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path
import sys

from sympy import Poly, Rational, resultant, symbols

PROGRAMS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROGRAMS / "Yin_J_G0188"))
from radial_cores import compare_measure, table_rows, trace_from_half

X, T = symbols("X T")
F = Poly(X**8 - X**5 - X**4 - X**3 + 1, X)
G = Poly(X**10 + X**9 - X**7 - X**6 - X**5 - X**4 - X**3 + X + 1, X)
# Each row gives the two exponents, the whole norm, and images of A and B.
CELLS = (
    (1, 1, 700815879009288269134177, 335585679739870619822942, 687328924328544904829576),
    (2, 1, 96238098614201034109561, 4660950089745492091779, 29408560302604482769067),
    (1, 2, 399522583263179629051537, 127282421639600452867508, 144286199687293212571288),
)


def verify_records():
    rows = [(degree, coeffs) for _, degree, _, _, coeffs in table_rows() if degree <= 10]
    degree_eight = [c for d, c in rows if d <= 9]
    degree_ten = [c for d, c in rows if d == 10]
    assert degree_eight == [tuple(Poly(F.as_expr().subs(X, -X), X).all_coeffs())]
    assert len(degree_ten) == 7 and tuple(G.all_coeffs()) in degree_ten
    for coeffs in degree_ten:
        sign, _ = compare_measure(coeffs, Fraction(6, 5))
        assert sign == (-1 if coeffs == tuple(G.all_coeffs()) else 1)

    boxes = [(F, Rational(1280, 1000), Rational(1281, 1000)),
             (G, Rational(1176, 1000), Rational(1177, 1000))]
    for poly, lower, upper in boxes:
        trace = Poly.from_list(trace_from_half(poly.all_coeffs()[:poly.degree() // 2 + 1])[::-1], T)
        assert trace.count_roots(-2, 2) == trace.degree() - 1
        assert poly.eval(lower) < 0 < poly.eval(upper)
    (_, al, au), (_, bl, bu) = boxes
    assert au**2 * bu < 2 and au * bu**2 < 2
    assert min(al**3 * bl, al**2 * bl**2, al * bl**3) > 2
    assert Poly(F, X, modulus=167).is_irreducible
    assert G.eval(70) % 167 == 0 and G.diff().eval(70) % 167 != 0
    print("Catalogue: one row through degree 9, seven at degree 10; consecutive records verified.")


def power_minimum(poly, degree):
    return Poly(resultant(poly.as_expr(), T - X**degree, X).subs(T, X), X)


def verify_quotients():
    disc_product = abs(int(F.discriminant() * G.discriminant()))
    for j, h, modulus, a, b in CELLS:
        first = power_minimum(F, j)
        second = power_minimum(G, h)
        reverse = Poly(sum(second.nth(i) * 2**i * X**(second.degree() - i)
                           for i in range(second.degree() + 1)), X)
        assert abs(first.resultant(reverse)) == modulus
        assert gcd(modulus, disc_product) == 1
        assert F.eval(a) % modulus == G.eval(b) % modulus == 0
        assert pow(a, j, modulus) * pow(b, h, modulus) % modulus == 2
        print(j, h, modulus, a, b)
    assert all(gcd(left[2], right[2]) == 1 for left, right in combinations(CELLS, 2))


def verify_local_lifts():
    prime = 59
    rows = [(F, 11, 3079, 36), (F, 41, 2283, 43), (F, 36, 154, 16),
            (G, 54, 54, 13), (G, 47, 2643, 46)]
    fermat = {}
    for poly, root, lift, quotient in rows:
        assert lift % prime == root and poly.eval(lift) % (prime**2) == 0
        assert poly.diff().eval(root) % prime != 0
        assert (pow(lift, prime - 1, prime**2) - 1) // prime == quotient
        fermat[root] = quotient
    for j, h, shift, first, second, determinant in [
        (6, 9, 0, (11, 54), (41, 47), 35),
        (15, 1, -1, (41, 47), (36, 47), 3),
    ]:
        a, b = first
        u, v = second
        assert pow(a, j, prime) * pow(b, h, prime) % prime == 2
        assert pow(u, j + shift, prime) * pow(v, h, prime) % prime == 2
        assert (fermat[a] * fermat[v] - fermat[b] * fermat[u]) % prime == determinant
        print("59-adic starting exponents and determinant:", j, h, determinant)


if __name__ == "__main__":
    verify_records()
    verify_quotients()
    verify_local_lifts()
