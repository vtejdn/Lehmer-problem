"""Reproduce the degree-192 long Salem norm control at q = 40."""

import argparse
import hashlib
import json
import math

import sympy as sp


Q, P, L = 40, 41, 81
M = P * Q
D, J = 96, 24
DEGREE = 2 * D
MODULUS = L**J
X = sp.Symbol("X")
x = sp.Poly(X, X, domain=sp.ZZ)
one = x**0


def rounded_trace():
    """Return R_0, the rounded quotient and N. Round ties toward +infinity."""
    chebyshev = [2 * one, x]
    for _ in range(2, D + 1):
        chebyshev.append(x * chebyshev[-1] - chebyshev[-2])
    ratio = sp.Rational(P, Q)
    target = (4 + sp.Rational(1, M))**D / L**2
    parameter = (target - ratio**D - ratio**-D) / (ratio**(D-1) + ratio**(1-D))
    model = chebyshev[D].to_field() - parameter * chebyshev[D-1]
    base = (x + 2) * (x - 2)**(D-1)
    direction = MODULUS * (M * x + 2*M + 1)
    remaining = (model - base).exquo(direction.to_field())
    rounded = 0 * x
    for j in range(D-2, -1, -1):
        basis = chebyshev[j] if j else one
        coefficient = remaining.nth(j)
        integer = int(sp.floor(coefficient + sp.Rational(1, 2)))
        assert 2 * abs(coefficient - integer) <= 1
        remaining -= coefficient * basis
        rounded += integer * basis
    assert remaining.is_zero
    return base, rounded, parameter


def reciprocal_lift(trace):
    """Evaluate X^D R(X+1/X) by homogeneous Horner in ZZ[X]."""
    value, power = 0 * x, one
    for coefficient in trace.all_coeffs():
        value = (x**2 + 1) * value + coefficient * power
        power *= x
    return value


def homogeneous_value(polynomial, numerator, denominator):
    """Return denominator^degree times polynomial(numerator/denominator)."""
    value, power = 0, 1
    for coefficient in polynomial.all_coeffs():
        value = numerator * value + int(coefficient) * power
        power *= denominator
    return value


def eligible_cyclotomic_orders(degree):
    # phi(n)^2 >= n/2, by the prime-power product for the totient.
    limit = 2 * degree**2
    totients = list(range(limit + 1))
    for prime in range(2, limit + 1):
        if totients[prime] == prime:
            for multiple in range(prime, limit + 1, prime):
                totients[multiple] -= totients[multiple] // prime
    return [n for n in range(1, limit + 1) if totients[n] <= degree]


def valuation_at_three(number):
    number = abs(int(number))
    if not number:
        raise ValueError("the endpoint must be nonzero")
    depth = 0
    while number % 3 == 0:
        number //= 3
        depth += 1
    return depth


def interior_brackets(trace, denominator):
    """Return left numerators of consecutive grid points with opposite signs."""
    scaled = [int(c) * denominator**j for j, c in enumerate(trace.all_coeffs())]
    left_numerators = []
    previous_sign = 0
    for numerator in range(-2*denominator, 2*denominator + 1):
        value = 0
        for coefficient in scaled:
            value = value * numerator + coefficient
        assert value != 0, "a rational grid point is a root"
        sign = 1 if value > 0 else -1
        if previous_sign and sign != previous_sign:
            left_numerators.append(numerator - 1)
        previous_sign = sign
    return left_numerators


def coefficient_digest(coefficients):
    return hashlib.sha256(",".join(map(str, coefficients)).encode("ascii")).hexdigest()


def certificate():
    base, rounded, parameter = rounded_trace()
    # Make the factor after removing U*L^2 a 3-adic unit.
    k = (1 - int(rounded.eval(2))) % 3
    trace = base + MODULUS * (M*x + 2*M + 1) * (rounded + k)
    long_minimum = reciprocal_lift(trace)
    assert trace.degree() == D and trace.LC() == 1
    coefficients = list(map(int, long_minimum.all_coeffs()))
    assert long_minimum.degree() == DEGREE and coefficients[0] == 1
    assert coefficients == coefficients[::-1]

    # Uniform sign control at the D extrema of C_(D-1).
    error_bound = MODULUS * L**2 * (D + abs(k))
    assert 2 * parameter > 2 + error_bound
    trace_sum = -int(trace.nth(D-1))
    exterior_lower = trace_sum - 2*(D-1) - 1
    exterior_upper = trace_sum + 2*(D-1)
    assert exterior_lower > 1
    assert abs(trace_sum - parameter) <= sp.Rational(M * MODULUS, 2)
    denominator = 1024
    brackets = interior_brackets(trace, denominator)
    assert len(brackets) == D-1 and trace.eval(2) < 0

    boundary = (x + 1)**2 * (x - 1)**(DEGREE-2)
    assert reciprocal_lift(base) == boundary
    assert all(c % MODULUS == 0 for c in (trace-base).all_coeffs())
    difference = [int(c) for c in (long_minimum-boundary).all_coeffs()]
    assert all(c % MODULUS == 0 for c in difference)
    coefficient_content = math.gcd(*difference)
    assert coefficient_content == MODULUS
    norm = homogeneous_value(long_minimum, -P, Q)
    assert norm == L**(DEGREE-2)
    assert (-1)**D * homogeneous_value(trace, -2*M-1, M) == norm

    orders = eligible_cyclotomic_orders(DEGREE)
    for order in orders:
        cyclotomic = sp.Poly(sp.cyclotomic_poly(order, X), X, domain=sp.ZZ)
        assert not long_minimum.rem(cyclotomic).is_zero, f"cyclotomic order {order}"

    endpoint = int(long_minimum.eval(1))
    assert endpoint == trace.eval(2) == MODULUS * L**2 * (rounded.eval(2) + k)
    depth = valuation_at_three(endpoint)
    required = valuation_at_three(norm)
    assert depth == 4*(J+2) < required == 4*(DEGREE-2)
    report = {
        "q": Q, "trace_degree": D, "degree": DEGREE, "J": J, "U": MODULUS, "k": k,
        "N_floor": int(sp.floor(parameter)), "rounding_error_bound": error_bound,
        "exterior_lower": exterior_lower, "exterior_upper": exterior_upper,
        "trace_roots_in_(-2,2)": D-1, "roots_on_unit_circle": DEGREE-2,
        "grid_denominator": denominator, "grid_sign_changes": len(brackets),
        "first_and_last_left_numerators": [brackets[0], brackets[-1]],
        "grid_left_numerators_sha256": coefficient_digest(brackets),
        "eligible_orders": len(orders), "largest_eligible_order": orders[-1],
        "cyclotomic_divisors": 0, "homogeneous_norm": f"{L}^{DEGREE-2}",
        "boundary_difference_content": coefficient_content,
        "v3_boundary_difference_content": valuation_at_three(coefficient_content),
        "S(1)": endpoint, "v3_S(1)": depth, "required_v3": required,
        "S_sha256": coefficient_digest(coefficients),
        "S_mod_U_sha256": coefficient_digest([c % MODULUS for c in coefficients]),
    }
    return trace, long_minimum, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coefficients", action="store_true",
                        help="print R, S and the residues of S modulo U, leading first")
    args = parser.parse_args()
    trace, long_minimum, report = certificate()
    report["sympy"] = sp.__version__
    if args.coefficients:
        report["R"] = list(map(int, trace.all_coeffs()))
        report["S"] = list(map(int, long_minimum.all_coeffs()))
        report["S_mod_U"] = [c % MODULUS for c in report["S"]]
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
