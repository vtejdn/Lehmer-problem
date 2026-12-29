"""Compute the trace test at one by powers of a symmetric Laurent polynomial."""

MODULUS = 512
MAX_WEIGHT = 8
BOUND = 1920


def multiply(left, right):
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                product[i + j] += a * b
    return [v % MODULUS for v in product]


def constant_log(b_polynomial):
    # Recover the nonnegative coefficients of C = (1 - R) / 2.
    half = [0] * (len(b_polynomial) - 1)
    carry = 0
    for j in range(len(half), 0, -1):
        carry = (-b_polynomial[j] // 2 - carry) % MODULUS
        half[j - 1] = carry
    if not half:
        return 0
    c = half[1:][::-1] + half
    powers = [[1], c]
    for _ in range(2, MAX_WEIGHT // 2 + 1):
        powers.append(multiply(powers[-1], c))
    result = 0
    for n in range(1, MAX_WEIGHT + 1):
        left = powers[n // 2]
        right = powers[(n + 1) // 2]
        offset = (len(right) - len(left)) // 2
        constant = sum(v * right[i + offset] for i, v in enumerate(left))
        even = n & -n
        coefficient = (2**n // even) * pow(n // even, -1, MODULUS)
        result -= coefficient * constant
    return result % MODULUS


def annihilator():
    p = [1]
    for i in range(1, MAX_WEIGHT + 1):
        p = [x - y for x, y in zip(p + [0] * i, [0] * i + p)]
    for _ in range((MAX_WEIGHT + 1) // 2):
        p = [x + y for x, y in zip(p + [0], [0] + p)]
    return p


def calculate():
    coefficients = annihilator()
    order = len(coefficients) - 1
    values = []
    poly = [1]
    for b in range(order):
        if b:
            poly.extend([0] * b)
            for i in range(len(poly) - 1, b - 1, -1):
                poly[i] = (poly[i] - 2 * poly[i - b]) % (2 * MODULUS)
        values.append(constant_log(poly))
    print("order", order, "initial", values)
    for _ in range(BOUND):
        values.append(-sum(a * v for a, v in zip(coefficients[1:], reversed(values))) % MODULUS)
    for h in range(4, 10):
        reduced = [x % (2**h) for x in values]
        for p in range(1, BOUND + 1):
            if reduced[p:p + order] == reduced[:order]:
                break
        else:
            raise ArithmeticError("no return within the tested interval")
        zeros = [i for i in range(p) if reduced[i] == 0]
        print("h", h, "period", p, "count", len(zeros), "residues", zeros)


if __name__ == "__main__":
    calculate()
