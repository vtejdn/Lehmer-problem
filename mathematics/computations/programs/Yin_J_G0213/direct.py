"""
---
author: Yin
---
Check the two witnesses of C933 v34 by scanning all eligible integers.
Evaluate the power by multiplying the selected Frobenius powers directly.
"""


def coefficients(p):
    if p <= 2 or any(p % divisor == 0 for divisor in range(2, p)):
        raise ValueError("Expected an odd prime")
    modulus = p**2
    if (2 ** (p - 1) - 1) % modulus:
        raise ValueError("Doubling changes the label")

    base = bytearray(p)
    total = 0
    for n in range(1, (modulus - 1) // 8 + 1):
        if n % p == 0:
            continue
        residue = pow(n, p - 1, modulus)
        if residue % p != 1:
            raise ArithmeticError("Nonintegral quotient")
        base[((1 - residue) // p) % p] ^= 1
        total += 1
    if total != (modulus - 1) // 8 - (p - 1) // 8:
        raise ArithmeticError("Incomplete interval")

    result = bytearray(p)
    result[0] = 1
    support = [i for i in range(p) if base[i]]
    for bit in range(p.bit_length()):
        scale = 2**bit
        if not (p & scale):
            continue
        # The factor for this bit is C(X**scale).
        shifts = [(scale * i) % p for i in support]
        updated = bytearray(p)
        for j, value in enumerate(result):
            if value:
                for shift in shifts:
                    updated[(j + shift) % p] ^= 1
        result = updated
    return bytes(base), bytes(result)


if __name__ == "__main__":
    for prime in (1093, 3511):
        a, b = coefficients(prime)
        if b[0] != 0 or b[prime - 1] != 1:
            raise ArithmeticError("Missing coefficient witness")
        print(prime, prime * prime, a.count(1), b.count(1), b[0], b[prime - 1])
