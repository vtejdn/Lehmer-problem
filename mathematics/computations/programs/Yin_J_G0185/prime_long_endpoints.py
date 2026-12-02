"""Recompute the two prime-long-exponent Cayley endpoint certificates."""

import platform
from math import lcm
from time import perf_counter

import flint
from flint import fmpz, fmpz_mod_poly_ctx, nmod_poly


# Monic irreducible factors are recorded by (degree, value at one).
EXPECTED_ORBITS = {
    911: (
        (1, 262), (3, 221), (4, 498), (6, 764), (8, 753),
        (22, 655), (30, 614), (87, 540), (295, 379),
    ),
    9901: (
        (1, 1802), (1, 8103), (3, 6035), (8, 4119), (8, 5791),
        (11, 4548), (217, 4274), (447, 1762), (513, 8667),
        (981, 2548), (2761, 5027),
    ),
}

EXPECTED_911_PRODUCTS = (
    29, 39, 58, 84, 128, 149, 208, 212, 240, 248, 375, 414,
    507, 615, 660, 664, 665, 716, 718, 761, 807, 838, 863,
)


def multiplicative_order(base, modulus):
    value = 1
    for exponent in range(1, modulus):
        value = value * base % modulus
        if value == 1:
            return exponent
    raise ArithmeticError(f"No unit order for {base} modulo {modulus}")


def cayley_orbits(q, prime):
    if prime == 2 or not fmpz(prime).is_prime():
        raise ArithmeticError(f"The long exponent {prime} must be an odd prime")
    variable = nmod_poly([0, 1], prime)
    coefficient_sum = 2 * q + 1
    polynomial = variable ** ((prime - 1) // 2) * (1 + variable)
    polynomial -= 2 * pow(coefficient_sum, -1, prime)
    if polynomial.gcd(polynomial.derivative()).degree() != 0:
        raise ArithmeticError(f"The Cayley polynomial at {prime} is not squarefree")

    leading, factors = polynomial.factor()
    product = nmod_poly([1], prime)
    orbits = []
    field_polynomials = fmpz_mod_poly_ctx(prime)
    for factor, exponent in factors:
        if exponent != 1 or factor.leading_coefficient() != 1:
            raise ArithmeticError(f"Unexpected factor normalization at {prime}")
        if not field_polynomials([int(c) for c in factor]).is_irreducible():
            raise ArithmeticError(f"Reducible orbit polynomial at {prime}")
        product *= factor
        orbits.append((factor.degree(), int(factor(1))))
    if leading != 1 or product != polynomial:
        raise ArithmeticError(f"Incomplete factorization at {prime}")
    return tuple(sorted(orbits))


def candidate_products(orbits, prime, divisor, upper_bound):
    # Keep one entry per subset, including distinct orbits of equal degree.
    states = [(0, 1, ())]
    for degree, endpoint in orbits:
        weight = endpoint * pow(4, -degree, prime) % prime
        extra = [
            (h + degree, value * weight % prime, chosen + (degree,))
            for h, value, chosen in states
            if h + degree <= upper_bound
        ]
        states.extend(extra)
    return [entry for entry in states if entry[0] > 0 and entry[0] % divisor == 0]


def verify(q, prime):
    coefficient_sum = 2 * q + 1
    if not fmpz(coefficient_sum).is_prime() or coefficient_sum % 4 != 3:
        raise ArithmeticError("These two rows require the signed prime -L")
    divisor = lcm(
        multiplicative_order(2, coefficient_sum**2),
        multiplicative_order(-coefficient_sum, prime),
    )
    orbits = cayley_orbits(q, prime)
    if orbits != EXPECTED_ORBITS[prime]:
        raise ArithmeticError(f"Incorrect orbit degrees or endpoints at {prime}: {orbits}")
    # The 911 certificate tests every positive degree. At 9901 C370 gives h < r/4.
    upper_bound = (prime + 1) // 2 if prime == 911 else prime // 4
    rows = candidate_products(orbits, prime, divisor, upper_bound)
    products = tuple(sorted(value for _, value, _ in rows))
    if prime == 911:
        if divisor != 21 or products != EXPECTED_911_PRODUCTS:
            raise ArithmeticError(f"Incorrect degree-filtered products at {prime}")
    else:
        expected = [(1650, 7070, (1, 1, 3, 217, 447, 981))]
        if divisor != 1650 or rows != expected:
            raise ArithmeticError(f"Incorrect degree-filtered selection at {prime}: {rows}")
    if 1 in products:
        raise ArithmeticError(f"A subset satisfies the endpoint condition at {prime}")
    print(f"q={q} r={prime} degree_divisor={divisor} orbits={orbits}")
    print(f"  degree_selections={len(rows)} normalized_products={products} survivors=0")
    if len(rows) == 1:
        print(f"  unique_degree_selection={rows[0][2]}")


if __name__ == "__main__":
    print(f"Python {platform.python_version()}, python-flint {flint.__version__}, FLINT {flint.__FLINT_VERSION__}", flush=True)
    started = perf_counter()
    for q, prime in ((3, 911), (5, 9901)):
        verify(q, prime)
    print(f"Both certificates verified in {perf_counter() - started:.2f} seconds.")
