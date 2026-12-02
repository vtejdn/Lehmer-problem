"""Verify squarefree trace discriminants for three short-exponent-one sections."""

import argparse
from hashlib import sha256

import flint
from flint import fmpz, fmpz_mod_poly_ctx, fmpz_poly


# Small discriminant factors, maximum trace degree, endpoint prime,
# irreducible reduction prime, and the digest of the decimal discriminant.
ROWS = {
    (3, 254): ((), 29, 13, 727, "84ac9064a915bbef976c31dc24664e6422af59f048bcc86349b2593e4b65c5c1"),
    (3, 432): ((), 50, 17, 2243, "0649077e8b2a48ced873606fa1b6f7b261d581dc38ef92c354d587eca3bd26ed"),
    (5, 430): ((599,), 23, 419, 3181, "4cdd83f371ba7c466de20c7ef3c7975f1e0194de7dc3d841208b693fce10e681"),
}


def verify(q, v):
    p, span, n = q + 1, 2 * q + 1, v // 2
    small_primes, expected_maximum, endpoint_prime, reduction_prime, expected_digest = ROWS[q, v]
    variable = fmpz_poly([0, 1])
    previous, current = fmpz_poly([1]), variable + int(v % 2 == 0)
    for _ in range(2, n + 1):
        previous, current = current, variable * current - previous
    trace = q * current - p * previous

    # Evaluate the linear resultant independently by a homogeneous recurrence.
    a = v * (p * p + q * q) - span
    b = v * p * q
    older, newer = 1, a + int(v % 2 == 0) * b
    for _ in range(2, n + 1):
        older, newer = newer, a * newer - b * b * older
    resultant = abs(q * newer - p * b * older)
    denominator = q * abs(int(trace(2) * trace(-2)))
    delta, remainder = divmod(resultant, denominator)
    if remainder or delta != abs(trace.discriminant()):
        raise ArithmeticError("The linear resultant and polynomial discriminant disagree")
    digest = sha256(str(delta).encode("ascii")).hexdigest()
    if digest != expected_digest:
        raise ArithmeticError("Unexpected trace discriminant")

    cofactor = delta
    for prime in small_primes:
        cofactor, remainder = divmod(cofactor, prime)
        if remainder:
            raise ArithmeticError("Listed small factor does not divide the discriminant")
    factors = (*small_primes, cofactor)
    if len(set(factors)) != len(factors) or not all(fmpz(r).is_prime() for r in factors):
        raise ArithmeticError("The displayed factors are not distinct proven primes")

    at_plus_two, at_minus_two = int(trace(2)), int(trace(-2))
    if not fmpz(endpoint_prime).is_prime() or at_plus_two % endpoint_prime:
        raise ArithmeticError("Missing prime divisor of Q(2)")
    if at_plus_two % endpoint_prime**2 == 0 or (2 * q * delta * at_minus_two) % endpoint_prime == 0:
        raise ArithmeticError("The endpoint valuation or coprimality test failed")

    # All three v are even, so dividing the parent by 1-X gives these coefficients.
    coefficients = [q] + [-1] * (v - 1) + [q]
    if not fmpz(reduction_prime).is_prime() or q % reduction_prime == 0:
        raise ArithmeticError("Invalid reduction prime")
    if not fmpz_mod_poly_ctx(reduction_prime)(coefficients).is_irreducible():
        raise ArithmeticError("The independent irreducible reduction test failed")

    # This is h < v log(p/q)/log(pq), using only positive integers.
    lower, upper = q**v, p**v
    maximum = 0
    while lower * p * q < upper:
        lower *= p * q
        maximum += 1
    if maximum != expected_maximum or maximum >= n:
        raise ArithmeticError("Unexpected trace-degree range")
    print(f"q={q} v={v} deg(Q)={n} Q(2)={trace(2)} Q(-2)={trace(-2)}")
    print(f"Delta={delta}")
    print(f"decimal digits={len(str(delta))} SHA-256={digest}")
    print(f"proven prime factor digits={[len(str(r)) for r in factors]}")
    print(f"endpoint prime={endpoint_prime} Q(2)/prime={at_plus_two // endpoint_prime} "
          f"Delta mod prime={delta % endpoint_prime} 2q*Delta mod prime={2 * q * delta % endpoint_prime}")
    print(f"irreducible reduction prime={reduction_prime}")
    print(f"square-divisor root=1 max trace degree={maximum} max primitive degree={2 * maximum}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", nargs=2, type=int, metavar=("Q", "V"))
    args = parser.parse_args()
    rows = [tuple(args.row)] if args.row else list(ROWS)
    if any(row not in ROWS for row in rows):
        parser.error(f"choose a retained row from {list(ROWS)}")
    print(f"python-flint {flint.__version__}, FLINT {flint.__FLINT_VERSION__}", flush=True)
    for q, v in rows:
        verify(q, v)


if __name__ == "__main__":
    main()
