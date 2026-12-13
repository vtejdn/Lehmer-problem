"""Exact late coefficient witness for C345v914, by a research delegate for Yin."""

from fractions import Fraction as Q
from math import comb, floor, prod


DEG = 21
UNIT = {(0, 0): 1}
R0 = Q("2.18845")
UPPER_R = Q("2.1885")
MATRIX_SCALE = 10**6
VECTOR_SCALE = 10**4


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def log_bounds(x):
    t = (x - 1) / (x + 1)
    lo = sum(2 * t**j / j for j in range(1, 28, 2))
    return lo, lo + 2*t**29 / (29 * (1 - t*t))


def radius_test():
    lo, hi = log_bounds(Q(2))
    for j in range(3, 18, 2):
        multiplier = Q(2 * (2**j - 2), j * 4**j)
        zeta = sum(Q(1, n**j) for n in range(1, 101))
        lo += multiplier * zeta
        hi += multiplier * (zeta + Q(1, (j-1)*100**(j-1)))
    hi += Q(4, 3 * 2**19)
    require(log_bounds(Q("2.1884"))[1] < lo < hi < log_bounds(UPPER_R)[0], "radius")


def multiply(left, right):
    """Truncated product in Q[X,T] / (X^22,T^22)."""
    out = {}
    for (a, b), c in left.items():
        for (i, j), d in right.items():
            if a + i <= DEG and b + j <= DEG:
                k = (a+i, b+j)
                out[k] = out.get(k, 0) + c*d
    return {k: v for k, v in out.items() if v}


def theta_rows():
    a, b = {}, {}
    for j in range(-DEG, DEG+1):
        m = 2*j*j - j
        if m > DEG:
            continue
        sign = -1 if j % 2 else 1
        if j*j <= DEG:
            a[j*j, m] = sign
        if j*(j-1) <= DEG:
            b[j*(j-1), m] = sign
    return a, b


def theta_quotient():
    result = UNIT.copy()
    for j in range(DEG//4 + 1):
        for a, b in ((2*j, 4*j+1), (2*j+2, 4*j+3)):
            # Excluding an out-of-range factor is equivalent to truncation.
            result = multiply(result, {(0, 0): 1, (a, b): -1})
        for a, b in ((2*j+1, 4*j+1), (2*j+1, 4*j+3)):
            result = multiply(result, {(a*m, b*m): 1 for m in range(DEG//b + 1)})
    a, b = theta_rows()
    require(multiply(a, result) == b and a[0, 0] == 1, "theta product versus bilateral rows")
    return result


def hypergeometric(sign):
    coeffs = [Q(1)]
    for j in range(DEG):
        ratio = Q((2*j+1)*(4*j+2+sign), 2*(j+1)*(4*j+4+sign))
        coeffs.append(coeffs[-1] * ratio)
    for j, value in enumerate(coeffs):
        alternative = Q(comb(2*j, j), 4**j) * prod(
            Q(4*l+2+sign, 4*l+4+sign) for l in range(j))
        require(value == alternative, ("beta series", j, sign))
    return coeffs


def lift_with_radius_removed():
    """Compute J = H0 H_+(X H0^4) / H_-(X H0^4) exactly."""
    plus, minus = hypergeometric(1), hypergeometric(-1)
    ratio = []
    for j in range(DEG+1):
        ratio.append(plus[j] - sum(ratio[i] * minus[j-i] for i in range(j)))

    h = theta_quotient()
    h2 = multiply(h, h)
    t = multiply({(1, 0): 1}, multiply(h2, h2))
    power = UNIT.copy()
    quotient, p, m = {}, {}, {}
    for j in range(DEG+1):
        for key, value in power.items():
            for row, coeff in ((quotient, ratio[j]), (p, plus[j]), (m, minus[j])):
                row[key] = row.get(key, 0) + value * coeff
        power = multiply(power, t)
    result = multiply(h, quotient)
    require(not power and multiply(result, m) == multiply(h, p), "composed lift")
    return result


def reverse(poly):
    return {(DEG-i, DEG-j): c for (i, j), c in poly.items()}


def norm2(poly):
    return sum(c*c for c in poly.values())


def witness(lift):
    rounded = {k: floor(MATRIX_SCALE * v / R0 + Q(1, 2)) for k, v in lift.items()}
    vector = {(0, 0): VECTOR_SCALE}
    for _ in range(80):
        image = multiply(rounded, vector)
        transpose_image = reverse(multiply(rounded, reverse(image)))
        vector = {k: (2*v + MATRIX_SCALE**2) // (2*MATRIX_SCALE**2)
                  for k, v in transpose_image.items()}
        vector[0, 0] = VECTOR_SCALE

    # These are reproduction checks. The final inequality uses the unrounded lift.
    size = norm2(vector)
    check_image = norm2(multiply(rounded, vector))
    require((size, check_image) == (273284461, 251049408032082551198),
            ("witness reproduction", size, check_image))
    true_image = multiply(lift, vector)
    upper_defect = (size - norm2(true_image)/UPPER_R**2) / VECTOR_SCALE**2
    require(0 < upper_defect < Q("0.223"), "unrounded defect")
    require(2 * upper_defect < Q("0.446") < Q("0.456") < 1 / UPPER_R, "late corner")
    return size, check_image, floor(10**9 * upper_defect)


if __name__ == "__main__":
    radius_test()
    size, check_image, defect_floor = witness(lift_with_radius_removed())
    print("Order four: radius, theta rows, 22 by 22 bidegrees, 80 iterations verified.")
    print("Integer squared norms:", size, check_image)
    print("Floor of 10^9 times the upper bound for the unrounded defect:", defect_floor)
    print("Certified: twice the defect < 0.446 < 0.456 < 1/R.")
