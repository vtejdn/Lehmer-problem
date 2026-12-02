"""Classify signed rational four-term incidences on the listed degree 46--200 cores."""

from bisect import bisect_left
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from argparse import ArgumentParser
from itertools import combinations
from math import gcd

from flint import arb, ctx, fmpz, fmpz_mod_poly_ctx, fmpz_poly

from all_ratio_small_cores import (
    choose_points, exact_ratio, nonreal_limits, real_limits, require, table_rows,
)
from small_core_root_fields import field_certificate, primes_through


def ceiling(ball):
    value = ball.upper().ceil().unique_fmpz()
    require(value is not None, "unable to round an upper endpoint")
    return int(value)


def radius_box(poly):
    """Return rigorous independent ceilings on U and V-U from two exterior moduli."""
    roots = poly.complex_roots()
    require(len(roots) == poly.degree() and all(m == 1 for _, m in roots), "root count")
    measure = arb(1)
    for z, _ in roots:
        measure *= arb(1).max(abs(z))
    require(1 < measure < arb(13)/10, "measure interval")
    radii = [abs(z) for z, _ in roots if z.imag >= 0 and abs(z) > 1]
    largest = max(radii, key=float)
    bounds = []
    for smaller in radii:
        if not (smaller > 1 and largest > smaller):
            continue
        gap = (largest/smaller).log()
        if not gap > 0:
            continue
        short = 2*((smaller+1)/(smaller-1)).log()/gap
        difference = -(gap/4).tanh().log()/smaller.log()
        bounds.append((ceiling(short), ceiling(difference)))
    if not bounds:
        return None
    return min(u for u, _ in bounds), min(n for _, n in bounds)


def large_primes():
    p = 1_000_001
    while True:
        if fmpz(p).is_prime():
            yield p
        p += 2


def separation_data(f, stop, primes):
    for p in primes:
        ring = fmpz_mod_poly_ctx(p)
        roots = [int(x) for x, m in ring(f.coeffs()).roots() if m == 1]
        if len(roots) < 3:
            continue
        factors = fmpz(p-1).factor()
        for x, y in combinations(roots, 2):
            product = x*y % p
            order = p-1
            for prime, _ in factors:
                ell = int(prime)
                while order % ell == 0 and pow(product, order//ell, p) == 1:
                    order //= ell
            if order > stop:
                return p, x, y
    raise ArithmeticError("no suitable modular roots")


def keys(p, x, y, stop):
    """Return (x**j-y**j)/((x*y)**j-1) using one inversion for the entire row."""
    numerators, denominators, prefixes = [0], [1], [1]
    xx = yy = 1
    for _ in range(stop):
        xx, yy = xx*x % p, yy*y % p
        numerators.append((xx-yy) % p)
        denominator = (xx*yy-1) % p
        require(denominator != 0, "projective denominator")
        denominators.append(denominator)
        prefixes.append(prefixes[-1]*denominator % p)
    inverse = pow(prefixes[-1], -1, p)
    for j in range(stop, 0, -1):
        numerators[j] = numerators[j]*prefixes[j-1]*inverse % p
        inverse = inverse*denominators[j] % p
    return numerators


def search(f, limits):
    limits = {u: vmax for u, vmax in limits if vmax >= max(u+1, f.degree()-u)}
    if not limits:
        return 0, 0, 0, [], 0
    stop = max(limits.values())
    primes = large_primes()
    p, x, y = separation_data(f, stop, primes)
    values = keys(p, x, y, stop)
    short_by_key = defaultdict(list)
    for u in sorted(limits):
        short_by_key[values[u]].append(u)
    first = []
    for v in range(2, stop+1):
        for sign in (-1, 1):
            matches = short_by_key.get(sign*values[v] % p, ())
            for u in matches[bisect_left(matches, max(1, f.degree()-v)):]:
                if u >= v:
                    break
                if v <= limits[u]:
                    first.append((u, v, sign))
    count = 2*sum(vmax-max(u+1, f.degree()-u)+1 for u, vmax in limits.items())
    second = first
    if first:
        p, x, y = separation_data(f, stop, primes)
        values = keys(p, x, y, stop)
        second = [(u, v, sign) for u, v, sign in first if (values[u]-sign*values[v]) % p == 0]
    hits = []
    for u, v, sign in second:
        ratio = exact_ratio(f, u, v, sign)
        if ratio is not None:
            hits.append((u, v, sign, str(ratio)))
    return count, len(first), len(second), hits, p


def one_row(line, source):
    coefficients = tuple(map(int, source.coeffs()))
    require(coefficients == coefficients[::-1], "reciprocity")
    support = 0
    for j, c in enumerate(coefficients):
        if c:
            support = gcd(support, j)
    require(support == 1 and source.factor()[1] == [(source, 1)], "primitive irreducible input")
    fields = field_certificate(coefficients, primes_through(227))
    ctx.prec = 60
    box = radius_box(source)
    if box and sum(box) <= 100_000:
        umax, nmax = box
        f, kind = source, "two radii"
        limits = [(u, u+nmax) for u in range(1, umax+1)]
    else:
        require(source.degree() <= 56, "additional logarithmic-form bound needed")
        ctx.prec = 896
        f, z, mu, real = choose_points(source)
        if real:
            ctx.prec = 1536
            f, z, mu, real = choose_points(source)
            limits = list(real_limits(z.real, mu, z.real.log()))
            kind = "real with neutral"
        else:
            limits = list(nonreal_limits(z, mu, abs(z).log()))
            kind = "nonreal with neutral"
    count, first, second, hits, p = search(f, limits)
    return kind, count, first, second, hits, p, fields[-1][0], len(fields)


def process_item(item):
    line, coefficients = item
    try:
        return (line, *one_row(line, fmpz_poly(list(coefficients))))
    except Exception as error:
        raise RuntimeError(f"source line {line}") from error


def main():
    parser = ArgumentParser()
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--lines", nargs=2, type=int)
    args = parser.parse_args()
    lower, upper = args.lines or (0, 10**9)
    kinds, sizes, hits, exceptional = Counter(), Counter(), [], []
    count = first = second = max_prime = max_field_prime = 0
    representatives = set()
    inputs = []
    for line, source in table_rows():
        if source.degree() <= 45 or not lower <= line <= upper:
            continue
        coeff = tuple(map(int, source.coeffs()))
        canonical = min(coeff, tuple(c*(-1)**j for j, c in enumerate(coeff)))
        require(canonical not in representatives, "repeated reflected row")
        representatives.add(canonical)
        inputs.append((line, coeff))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(process_item, inputs, chunksize=16))
    for line, kind, c, f, s, rows, p, field_p, length in results:
        kinds[kind] += 1
        sizes[length] += 1
        count, first, second = count+c, first+f, second+s
        max_prime, max_field_prime = max(max_prime, p), max(max_field_prime, field_p)
        if kind != "two radii":
            exceptional.append((line, kind))
        if rows:
            hits.append((line, rows))
    print("rows, bounds, exceptions:", len(representatives), dict(kinds), exceptional)
    print("signed tests, first and second survivors, largest sieve prime:", count, first, second, max_prime)
    print("field certificate sizes and largest prime:", sorted(sizes.items()), max_field_prime)
    print("rational incidences:", hits)
    if not args.lines:
        require(len(representatives) == 9292, "wrong catalogue range")


if __name__ == "__main__":
    main()
