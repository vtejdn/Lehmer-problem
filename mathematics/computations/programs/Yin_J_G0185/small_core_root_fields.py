"""Certify the roots of unity in each of the 944 small-measure core fields."""

from collections import Counter
from math import gcd, isqrt

from pole_catalogue import table_rows


def primes_through(limit):
    return [p for p in range(3, limit + 1, 2)
            if all(p % n for n in range(3, isqrt(p) + 1, 2))]


def simple_root(coefficients, prime):
    for residue in range(1, prime):
        value = derivative = 0
        for coefficient in coefficients:
            derivative = (derivative * residue + value) % prime
            value = (value * residue + coefficient) % prime
        if value == 0 and derivative:
            return residue
    return None


def field_certificate(coefficients, primes):
    order_bound = 0
    witnesses = []
    for prime in primes:
        new_bound = gcd(order_bound, prime - 1)
        if new_bound == order_bound:
            continue
        residue = simple_root(coefficients, prime)
        if residue is None:
            continue
        witnesses.append((prime, residue))
        order_bound = new_bound
        if order_bound == 2:
            return witnesses
    raise ArithmeticError("the available simple roots did not bound the order by two")


def main():
    primes = primes_through(199)
    representatives = set()
    sizes = Counter()
    last_prime = 0
    last_lines = []
    for line, degree, _, _, coefficients in table_rows():
        if degree > 45:
            continue
        if coefficients != coefficients[::-1]:
            raise ArithmeticError(f"nonreciprocal input on line {line}")
        reflected = tuple(c * (-1)**j for j, c in enumerate(coefficients))
        representative = min(coefficients, reflected)
        if representative in representatives:
            raise ArithmeticError(f"duplicate up to reflection on line {line}")
        representatives.add(representative)
        support_gcd = 0
        for j, coefficient in enumerate(coefficients):
            if coefficient:
                support_gcd = gcd(support_gcd, j)
        if support_gcd != 1:
            raise ArithmeticError(f"nonprimitive support on line {line}")
        witnesses = field_certificate(coefficients, primes)
        sizes[len(witnesses)] += 1
        final_prime = witnesses[-1][0]
        if final_prime > last_prime:
            last_prime, last_lines = final_prime, [line]
        elif final_prime == last_prime:
            last_lines.append(line)
    if len(representatives) != 944:
        raise ArithmeticError("unexpected number of coefficient lists")
    print("distinct reciprocal inputs up to variable reflection:", len(representatives))
    print("lengths of prime certificates:", sorted(sizes.items()))
    print("largest final prime and its input lines:", last_prime, last_lines)


if __name__ == "__main__":
    main()
