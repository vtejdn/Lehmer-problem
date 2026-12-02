"""Test every small-degree trace factor allocation at one good prime."""

from argparse import ArgumentParser
from itertools import product
from math import comb, gcd

from sympy import Poly, ZZ, isprime, sqrt_mod, symbols
from sympy.polys.factortools import dup_zz_hensel_lift


X = symbols("X")
ONE = Poly(1, X, domain=ZZ)
VARIABLE = Poly(X, X, domain=ZZ)
ROWS = [(2, 3, 134, 19, False), (5, 2, 45, 173, False),
        (57, 1, 221, 11, False), (2, 1, 13, 139, True)]


def trace_polynomial(q, u, v, reciprocal):
    span = u + v
    c = span % 2 if reciprocal else gcd(span, 2)
    n = (span - c) // 2
    if reciprocal:
        terms = [ONE if c else 2*ONE, VARIABLE - c]
    else:
        terms = [ONE, VARIABLE + int(c == 1)]
    while len(terms) <= n:
        terms.append(VARIABLE * terms[-1] - terms[-2])
    return q * terms[n] - (q + 1) * terms[n-u]


def reciprocal_lift(trace_factor, modulus):
    degree = trace_factor.degree()
    coefficients = [0] * (2 * degree + 1)
    for (power,), coefficient in trace_factor.terms():
        for j in range(power + 1):
            coefficients[degree - power + 2*j] += int(coefficient) * comb(power, j)
    return Poly.from_list([a % modulus for a in reversed(coefficients)], X, domain=ZZ)


def quadratic_choices(block, prime, digits):
    """Return one representative for each possible linear factor at this precision."""
    modulus = prime ** digits
    _, b, c = map(int, block.all_coeffs())
    delta = (b*b - 4*c) % (modulus*modulus)
    half = pow(2, -1, modulus)
    if not delta:
        root = (-b * half) % modulus
        return [VARIABLE - root], f">={2*digits}"
    valuation = 0
    while delta % prime == 0:
        valuation += 1
        delta //= prime
    if valuation % 2:
        return [], str(valuation)
    e = valuation // 2
    roots = sqrt_mod(delta, prime ** (digits-e), all_roots=True)
    lifted = [((-b + prime**e * int(r))*half) % modulus for r in roots]
    return [VARIABLE - a for a in sorted(set(lifted))], str(valuation)


def evaluate_row(q, u, v, prime, reciprocal=False):
    if not (q >= 2 and 0 < u and v > (2*q+1)*u and gcd(u, v) == 1):
        raise ValueError("the primitive steep direction conditions are required")
    if not isprime(prime) or gcd(prime, 2*q*(q+1)*(2*q+1)) != 1:
        raise ValueError("a good odd prime is required")
    sign = 1 if reciprocal else -1
    parent = q*(ONE + sign*VARIABLE**(u+v)) - (q+1)*(VARIABLE**u + sign*VARIABLE**v)
    trace = trace_polynomial(q, u, v, reciprocal)
    n = trace.degree()
    max_degree = 2*(n//2)
    digits = 1
    while prime**digits <= 8*(2*q+1)*max_degree:
        digits += 1
    modulus = prime**digits
    patterns = trace.set_modulus(prime).factor_list()[1]
    inputs = [(f**m).set_domain(ZZ).all_coeffs() for f, m in patterns]
    lifted = dup_zz_hensel_lift(prime, trace.all_coeffs(), inputs, 2*digits, ZZ)
    blocks = [Poly.from_list(f, X, domain=ZZ) for f in lifted]
    check = ONE
    for block in blocks:
        check = (check * block).trunc(modulus**2)
    assert (q*check - trace).trunc(modulus**2).is_zero

    options = []
    repeated = []
    depth = "0"
    for (residue, multiplicity), block in zip(patterns, blocks):
        if multiplicity == 1:
            options.append([ONE, block.trunc(modulus)])
        elif multiplicity == 2 and residue.degree() == 1 and not repeated:
            roots, depth = quadratic_choices(block, prime, digits)
            for root in roots:
                assert block.rem(root).trunc(modulus).is_zero
            repeated.append((len(options), len(roots)))
            options.append([ONE, *roots, block.trunc(modulus)])
        else:
            raise ValueError("unexpected repeated trace residue")

    attempts = crossing = box_passes = 0
    answers = []
    for indices in product(*(range(len(choices)) for choices in options)):
        h = sum(choices[i].degree() for choices, i in zip(options, indices))
        if not 0 < 2*h <= max_degree:
            continue
        attempts += 1
        if repeated:
            position, count = repeated[0]
            crossing += int(1 <= indices[position] <= count)
        selected = ONE
        for choices, i in zip(options, indices):
            selected = (selected * choices[i]).trunc(modulus)
        original = reciprocal_lift(selected, modulus)
        quotient, remainder = parent.div(original, auto=False)
        assert remainder.trunc(modulus).is_zero
        centered = (VARIABLE * quotient.trunc(modulus) * original.diff()).trunc(modulus)
        if max(map(abs, centered.all_coeffs())) > 4*(2*q+1)*(2*h):
            continue
        box_passes += 1
        recovered = parent.gcd(centered - VARIABLE*parent.diff()).primitive()[1]
        if recovered.degree() != 2*h:
            continue
        if recovered.LC() < 0:
            recovered = -recovered
        actual = recovered.all_coeffs()
        if actual != actual[::-1] or recovered.eval(1) == 0 or recovered.eval(-1) == 0:
            continue
        if (recovered - recovered.LC()*original).trunc(modulus).is_zero:
            if VARIABLE * parent.exquo(recovered) * recovered.diff() == centered:
                answers.append(tuple(map(int, actual)))

    # Reconstruct the whole reciprocal remainder as a positive control.
    if reciprocal:
        endpoint = (ONE + VARIABLE) ** ((u+v) % 2)
    else:
        endpoint = ONE - VARIABLE**gcd(u+v, 2)
    remainder = parent.exquo(endpoint)
    full = ONE
    for block in blocks:
        full = (full * block).trunc(modulus)
    lifted_full = reciprocal_lift(full, modulus)
    cofactor, error = parent.div(lifted_full, auto=False)
    assert error.trunc(modulus).is_zero
    full_centered = (VARIABLE * cofactor.trunc(modulus) * lifted_full.diff()).trunc(modulus)
    full_numerator = VARIABLE * endpoint * remainder.diff()
    assert full_centered == full_numerator.trunc(modulus)
    if max(map(abs, full_numerator.all_coeffs())) * 2 < modulus:
        assert parent.gcd(full_centered - VARIABLE*parent.diff()).monic() == remainder.monic()
    pattern = [(f.degree(), m) for f, m in patterns]
    return n, digits, depth, pattern, attempts, crossing, box_passes, sorted(set(answers))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--row", nargs=4, type=int, metavar=("Q", "U", "V", "PRIME"))
    parser.add_argument("--reciprocal", action="store_true", help="use the plus sign on the supplied row")
    args = parser.parse_args()
    if args.reciprocal and not args.row:
        parser.error("--reciprocal requires --row")
    for row in ([(*args.row, args.reciprocal)] if args.row else ROWS):
        print(row, evaluate_row(*row))
