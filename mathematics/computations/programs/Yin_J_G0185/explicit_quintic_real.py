"""Certify a real graph approximation for a degree-51 trace polynomial."""
from sympy import integer_nthroot

from explicit_quintic_pencil import build_pencil


EXPONENT = 7501
SCALE = 1 << 2200


def power_bounds(numerator, power):
    """Integer bounds for SCALE times (numerator / SCALE)**power."""
    lower = upper = SCALE
    base_lower = base_upper = numerator
    while power:
        if power & 1:
            lower = lower * base_lower // SCALE
            upper = -(-upper * base_upper // SCALE)
        power //= 2
        if power:
            base_lower = base_lower * base_lower // SCALE
            base_upper = -(-base_upper * base_upper // SCALE)
    return lower, upper


def graph_parts(point):
    """Return the exact numerator and denominator of the graph value."""
    fifth = point**5
    scale_fifth = SCALE**5
    return 3 * fifth - 2 * scale_fifth, 3 * scale_fifth - 2 * fifth


def section_sign(point):
    numerator, denominator = graph_parts(point)
    if denominator <= 0:
        raise ArithmeticError("Point beyond the pole")
    lower, upper = power_bounds(point, EXPONENT)
    if denominator * lower > numerator * SCALE:
        return 1
    if denominator * upper < numerator * SCALE:
        return -1
    raise ArithmeticError("Increase fixed-point precision")


def homogeneous_value(polynomial, top, bottom):
    """Evaluate bottom**degree * polynomial(top / bottom) exactly."""
    coefficients = polynomial.all_coeffs()
    value = int(coefficients[0])
    power = 1
    for coefficient in coefficients[1:]:
        power *= bottom
        value = value * top + int(coefficient) * power
    return value


def trace_values(point, base, direction):
    top, bottom = point**2 + SCALE**2, point * SCALE
    first = homogeneous_value(base, top, bottom)
    second = homogeneous_value(direction, top, bottom)
    return first, second * bottom ** (base.degree() - direction.degree())


def choose_parameter(base, direction):
    left = 27 * SCALE // 25
    right = int(integer_nthroot(3 * SCALE**5 // 2, 5)[0])
    if not (section_sign(left) == 1 and section_sign(right) == -1):
        raise ArithmeticError("The reference interval does not bracket the graph root")
    while (right - left) * 10**510 > SCALE:
        middle = (left + right) // 2
        if section_sign(middle) == 1:
            left = middle
        else:
            right = middle
    point = (left + right) // 2
    numerator, denominator = trace_values(point, base, direction)
    if denominator < 0:
        numerator, denominator = -numerator, -denominator
    if numerator <= 0 or denominator == 0:
        raise ArithmeticError("Expected a positive parameter")
    parameter = (2 * numerator + denominator) // (2 * denominator)
    radius = SCALE // 10**390
    return parameter, point - radius, point + radius


def ramified_precision(polynomial):
    """Lift the simple trace root and evaluate the odd graph at that root."""
    prime = 5
    root = -2
    modulus = prime
    slope = polynomial.diff()
    if polynomial.eval(root) % prime or slope.eval(root) % prime != 1:
        raise ArithmeticError("The required simple residue root is absent")
    for _ in range(1, 16):
        modulus *= prime
        root = (root - int(polynomial.eval(root)) * pow(int(slope.eval(root)), -1, modulus)) % modulus
    if polynomial.eval(root) % modulus or (root + 2) % (prime**4) or (root + 2) % (prime**5) == 0:
        raise ArithmeticError("Incorrect depth of the ramified trace root")
    earlier = (EXPONENT - 5) // 2
    later = earlier + 5
    values = [0, 1]
    for _ in range(2, later + 1):
        values.append((root * values[-1] - values[-2]) % modulus)
    graph = (2 * values[later] - 3 * values[earlier]) % modulus
    if graph == 0:
        raise ArithmeticError("Increase the local precision to determine the exact valuation")
    valuation = 0
    while graph % prime == 0:
        graph //= prime
        valuation += 1
    return valuation + 1


def certify(base, direction):
    parameter, left, right = choose_parameter(base, direction)
    signs = []
    for point in (left, right):
        first, second = trace_values(point, base, direction)
        value = first - parameter * second
        signs.append((value > 0) - (value < 0))
    if signs[0] * signs[1] != -1:
        raise ArithmeticError("The selected polynomial has no certified sign crossing")
    lower, _ = power_bounds(left, EXPONENT)
    _, upper = power_bounds(right, EXPONENT)
    left_num, left_den = graph_parts(left)
    right_num, right_den = graph_parts(right)
    precision = 10**120
    if not (SCALE < left < right and left_num > 0 and right_den > 0):
        raise ArithmeticError("The certificate did not stay below the positive pole")
    if precision * left_num * SCALE <= (precision - 1) * left_den * upper:
        raise ArithmeticError("Relative lower bound failed")
    if precision * right_num * SCALE >= (precision + 1) * right_den * lower:
        raise ArithmeticError("Relative upper bound failed")
    polynomial = base - parameter * direction
    if parameter < 10 or polynomial.eval(parameter + 2) >= 0:
        raise ArithmeticError("No second real trace beyond N+2 was certified")
    print("v =", EXPONENT)
    print("N =", parameter)
    print("Trace signs at the two interval endpoints:", signs)
    print("Certified |Y / beta^v - 1| < 10^-120.")
    print("Ramified valuation of beta^v - Y:", ramified_precision(polynomial))
    print("Full Mahler measure exceeds N.")
    return parameter


if __name__ == "__main__":
    base, direction = build_pencil()
    certify(base, direction)
