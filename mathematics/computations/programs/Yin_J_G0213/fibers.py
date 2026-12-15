"""
---
author: Yin
---
Compute the prime-square obstruction in C933 v34 by residue fibers.
The two inputs are fixed. All arithmetic is exact and no files are required.
"""

from math import isqrt


def multiply(left, right, p):
    """Multiply two packed binary polynomials modulo X**p - 1."""
    product = 0
    while right:
        lowest = right & -right
        product ^= left << (lowest.bit_length() - 1)
        right ^= lowest
    # Degree at most 2*p - 2 before reduction, so one fold suffices.
    return (product & ((1 << p) - 1)) ^ (product >> p)


def coefficients(p):
    if p < 3 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        raise ValueError("An odd prime is required")
    f = p * p
    if pow(2, p - 1, f) != 1:
        raise ValueError("The character must be trivial on doubling")

    limit = f // 8
    count = 0
    base = 0
    for r in range(1, p):
        quotient, remainder = divmod(pow(r, p - 1, f) - 1, p)
        if remainder:
            raise ArithmeticError("Invalid Fermat quotient")
        inverse = pow(r, -1, p)
        # a = r + t*p has exponent -q_p(r) + t/r mod p.
        for t in range((limit - r) // p + 1):
            base ^= 1 << ((t * inverse - quotient) % p)
            count += 1
    if count != limit - limit // p:
        raise ArithmeticError("Wrong number of units")

    exponent = p
    power = base
    result = 1
    while exponent:
        if exponent & 1:
            result = multiply(result, power, p)
        power = multiply(power, power, p)
        exponent >>= 1
    if (base | result) >> p:
        raise ArithmeticError("Unreduced coefficient")
    return tuple(bytes((bits >> i) & 1 for i in range(p)) for bits in (base, result))


if __name__ == "__main__":
    for prime in (1093, 3511):
        a, b = coefficients(prime)
        if (b[0], b[-1]) != (0, 1):
            raise ArithmeticError("Expected reflection discrepancy at index zero")
        print(prime, prime**2, sum(a), sum(b), b[0], b[-1])
