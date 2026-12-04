"""Check the degree-eight and degree-ten power-difference windows over Z."""

from fractions import Fraction

from sympy import Poly, ZZ, cyclotomic_poly, totient

from record_pair import F, G, X


def power_sums(poly, limit):
    """Use the original monic recurrence and Newton identities at small indices."""
    coeffs = [int(value) for value in poly.all_coeffs()]
    degree = poly.degree()
    sums = [degree]
    for k in range(1, limit + 1):
        total = sum(coeffs[j] * sums[k - j] for j in range(1, min(k - 1, degree) + 1))
        if k <= degree:
            total += k * coeffs[k]
        sums.append(-total)
    return sums


def powered_polynomial(degree, sums, exponent):
    coeffs = [1]
    for k in range(1, degree + 1):
        total = sum(coeffs[k - j] * sums[j * exponent] for j in range(1, k + 1))
        coefficient, remainder = divmod(-total, k)
        assert remainder == 0
        coeffs.append(coefficient)
    return Poly.from_list(coeffs, X, domain=ZZ)


def symmetric_sum(value):
    return value + 1 / value


def verify_window(poly, root_lower, house_lower, last):
    degree = poly.degree()
    width = degree - 2
    assert house_lower > 1 and house_lower ** (4 * width) < 2
    majorant = sum(abs(int(poly.nth(j))) * house_lower**j for j in range(degree + 1))
    bound = Fraction(5, 2) + majorant / (house_lower * (house_lower - 1) ** width)
    assert symmetric_sum(root_lower**last) <= bound < symmetric_sum(root_lower ** (last + 1))
    # Each eligible irreducible has degree at most width, and m <= 2*phi(m)^2.
    cyclotomics = {
        Poly(cyclotomic_poly(m, X), X, domain=ZZ)
        for m in range(1, 2 * width**2 + 1)
        if totient(m) <= width
    }
    sums = power_sums(poly, degree * last)
    assert powered_polynomial(degree, sums, 1) == poly
    unit_factors = []
    for exponent in range(2, last + 1):
        difference = powered_polynomial(degree, sums, exponent) - poly
        assert not difference.is_zero and difference.TC() == 0
        content, factors = difference.factor_list()
        reconstructed = Poly(content, X, domain=ZZ)
        for factor, multiplicity in factors:
            assert factor.is_irreducible
            reconstructed *= factor**multiplicity
            if factor.TC() == 0:
                assert factor == Poly(X, X, domain=ZZ)
                continue
            assert factor.degree() <= width
            if abs(factor.TC()) == 1 and factor.LC() == 1 and factor not in cyclotomics:
                unit_factors.append((exponent, multiplicity, factor))
        assert reconstructed == difference
        if degree == 8 and exponent == 9:
            assert difference.rem(Poly(2 * X**2 - X + 2, X, domain=ZZ)).is_zero
    print(f"degree {degree}, exponents 2..{last}, noncyclotomic unit factors: {unit_factors}")
    return unit_factors


if __name__ == "__main__":
    assert verify_window(F, Fraction(1280, 1000), Fraction(10293, 10000), 92) == []
    exceptional = Poly(X**6 + 2 * X**5 - X**4 - 3 * X**3 - X**2 + 2 * X + 1, X, domain=ZZ)
    assert verify_window(G, Fraction(1176, 1000), Fraction(102189, 100000), 202) == [
        (8, 1, exceptional)
    ]
