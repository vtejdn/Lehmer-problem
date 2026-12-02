"""Verify indivisibility modulo signs of each listed high-degree small unit."""

from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import prod

from flint import arb, ctx, fmpz, fmpz_mod_poly_ctx

from all_ratio_small_cores import require, table_rows


EXPONENTS = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
STEP = 2*prod(EXPONENTS)


@lru_cache(maxsize=1)
def witness_primes():
    p = 1
    result = []
    while len(result) < 160:
        p += STEP
        if fmpz(p).is_prime():
            result.append(p)
    return result


def certify(item):
    line, coefficients = item
    pending = set(EXPONENTS)
    for position, p in enumerate(witness_primes(), 1):
        polynomial = fmpz_mod_poly_ctx(p)(list(coefficients))
        for root, multiplicity in polynomial.roots():
            if multiplicity != 1:
                continue
            a = int(root)
            require(a != 0 and not polynomial(a) and polynomial.derivative()(a),
                    f"invalid local embedding on line {line}")
            pending = {ell for ell in pending if pow(a, (p-1)//ell, p) == 1}
            if not pending:
                return position, p, line
    raise ArithmeticError(f"unresolved exponents {sorted(pending)} on line {line}")


def main():
    parser = ArgumentParser()
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    ctx.prec = 100
    log_degree = arb(200).log()
    require(4*(arb(13)/10).log()*(log_degree/log_degree.log())**3 < 34, "Voutier cap")
    inputs = [(line, tuple(map(int, f.coeffs()))) for line, f in table_rows() if f.degree() > 45]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        certificates = list(pool.map(certify, inputs, chunksize=24))
    require(len(certificates) == 9292, "wrong catalogue range")
    last, prime, _ = max(certificates)
    print("verified source fields and prime exponents:", len(certificates), EXPONENTS)
    print("largest prime position, prime and rows:", last, prime,
          [line for j, _, line in certificates if j == last])


if __name__ == "__main__":
    main()
