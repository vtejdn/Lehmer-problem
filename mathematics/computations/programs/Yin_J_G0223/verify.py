"""Exact norm of one normalized eighth-root difference and ten root squarings."""

from collections import defaultdict


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def multiples():
    # Coefficients in increasing powers of X.
    record = (1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1)
    first, second = [0] * 31, [0] * 31
    for j, a in enumerate(record):
        for shift, scale in ((0, 1), (10, -2), (20, 1)):
            first[j + shift] += a * scale
            second[j + shift] += a * abs(scale)
    return first, second


def add_term(poly, i, j, a):
    """Add a X^i Y^j in Z[X,Y]/(Y^4+1)."""
    quotient, residue = divmod(j, 4)
    poly[i, residue] += -a if quotient % 2 else a


def rotated(first, second, exponent):
    # For Y replaced by any primitive eighth root, 1/(1-Y) =
    # (1+Y+Y^2+Y^3)/2. Split off first-second before dividing.
    out = defaultdict(int)
    for j, (f, g) in enumerate(zip(first, second)):
        require((f - g) % 2 == 0, "odd difference")
        for r in range(4):
            add_term(out, j, exponent * r, (f - g) // 2)
        for r in range(j + 1):
            add_term(out, j, exponent * r, g)
    return {key: a for key, a in out.items() if a}


def norm():
    first, second = multiples()
    result = {(0, 0): 1}
    for exponent in (1, 3, 5, 7):
        factor = rotated(first, second, exponent)
        product = defaultdict(int)
        for (i, j), a in result.items():
            for (k, r), c in factor.items():
                add_term(product, i + k, j + r, a * c)
        result = {key: a for key, a in product.items() if a}
    require(all(j == 0 and 0 <= i <= 120 for i, j in result), "unexpected norm")
    return [result.get((i, 0), 0) for i in range(121)]


def square_roots(poly):
    # If K(X)=E(X^2)+X O(X^2), return E(X)^2-X O(X)^2.
    result = [0] * len(poly)
    for parity, sign in ((0, 1), (1, -1)):
        piece = poly[parity::2]
        for j, a in enumerate(piece):
            for i, b in enumerate(piece):
                result[parity + j + i] += sign * a * b
    return result


def main():
    current = norm()
    initial_max = max(map(abs, current))
    widths = []
    for r in range(11):
        require(len(current) == 121 and current[0] == current[-1] == 1, "endpoints")
        widths.append(max(map(abs, current)).bit_length())
        if r < 10:
            current = square_roots(current)
    require(initial_max == 3932, "initial maximum")
    require(widths == [12, 20, 28, 58, 105, 205, 412, 794, 1561, 3116, 6220],
            "coefficient widths")
    print("B0", initial_max)
    print("bit lengths", *widths)


if __name__ == "__main__":
    main()
