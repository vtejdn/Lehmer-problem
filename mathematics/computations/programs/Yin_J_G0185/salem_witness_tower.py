"""Verify the finite-field degree certificates on the height-two Salem tower."""

import platform

import flint
from flint import fmpz, nmod_poly


# The entries are the reduction prime and the full list of irreducible degrees.
ROWS = {
    3: (11, (13,)),
    4: (29, (25,)),
    5: (83, (49,)),
    6: (11, (4, 43, 50)),
    7: (41, (4, 31, 158)),
    8: (59, (3, 382)),
    9: (11, (3, 47, 184, 535)),
    10: (13, (15, 45, 71, 87, 228, 247, 844)),
}


def subset_sums(degrees):
    sums = {0}
    for degree in degrees:
        sums |= {value + degree for value in sums}
    return sums


def verify(exponent, prime, degrees):
    width = 2**exponent
    trace_degree = 1 + 3 * width // 2
    if prime == 2 or not fmpz(prime).is_prime():
        raise ArithmeticError("The certificate needs an odd prime")
    variable = nmod_poly([0, 1], prime)
    previous, current = nmod_poly([2], prime), variable
    for _ in range(2, trace_degree + 1):
        previous, current = current, variable * current - previous
    trace = 2 * current - 3 * previous
    if trace.degree() != trace_degree or sum(degrees) != trace_degree:
        raise ArithmeticError("Trace degrees disagree")
    if trace.gcd(trace.derivative()).degree() != 0:
        raise ArithmeticError("The reduced trace must be squarefree")

    # Check every divisor of every claimed degree, including degree one.
    # These gcd degrees recover the exact factor counts by divisor inversion.
    needed = {j for degree in degrees for j in range(1, degree + 1) if degree % j == 0}
    frobenius = variable
    for j in range(1, max(needed) + 1):
        frobenius = frobenius.pow_mod(prime, trace)
        if j in needed:
            actual = trace.gcd(frobenius - variable).degree()
            expected = sum(degree for degree in degrees if j % degree == 0)
            if actual != expected:
                raise ArithmeticError(f"Incorrect degree pattern at a={exponent}, j={j}")

    dyadic = {d // 2 for d in subset_sums((2, width, 2 * width - 2)) if d >= 4}
    common = dyadic.intersection(subset_sums(degrees))
    if common:
        raise ArithmeticError(f"Surviving trace degrees at a={exponent}: {sorted(common)}")
    print(f"a={exponent}  prime={prime}  degQ={trace_degree}  degrees={degrees}  common=empty")


if __name__ == "__main__":
    print(f"Python {platform.python_version()}, python-flint {flint.__version__}, FLINT {flint.__FLINT_VERSION__}")
    for exponent, (prime, degrees) in ROWS.items():
        verify(exponent, prime, degrees)
