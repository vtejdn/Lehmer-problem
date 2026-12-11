"""Certify the three complementary trace intervals using rational rectangles."""

from fractions import Fraction
from functools import lru_cache


SCALE = 10**16
INDEX_CUTOFF = 20
POWER_CUTOFF = 2 * INDEX_CUTOFF - 4
RATIO_CUTOFF = INDEX_CUTOFF - 2


def round_down(value):
    return Fraction((value * SCALE).__floor__(), SCALE)


def round_up(value):
    return Fraction((value * SCALE).__ceil__(), SCALE)


class Interval:
    """Closed rational interval, rounding products and reciprocals outwards."""

    def __init__(self, lower, upper=None):
        self.lower = Fraction(lower)
        self.upper = Fraction(lower if upper is None else upper)

    def __add__(self, other):
        other = real_interval(other)
        return Interval(self.lower + other.lower, self.upper + other.upper)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.upper, -self.lower)

    def __sub__(self, other):
        return self + (-real_interval(other))

    def __rsub__(self, other):
        return -self + real_interval(other)

    def __mul__(self, other):
        other = real_interval(other)
        products = [
            left * right
            for left in (self.lower, self.upper)
            for right in (other.lower, other.upper)
        ]
        return Interval(round_down(min(products)), round_up(max(products)))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = real_interval(other)
        # The endpoints must have the same strict sign before inversion.
        assert other.lower * other.upper > 0
        reciprocal = Interval(round_down(1 / other.upper), round_up(1 / other.lower))
        return self * reciprocal

    def __rtruediv__(self, other):
        return real_interval(other) / self


def real_interval(value):
    return value if isinstance(value, Interval) else Interval(value)


class Rectangle:
    """A complex number enclosed in two independent real intervals."""

    def __init__(self, real, imag=0):
        self.real = real_interval(real)
        self.imag = real_interval(imag)

    def __add__(self, other):
        other = rectangle(other)
        return Rectangle(self.real + other.real, self.imag + other.imag)

    __radd__ = __add__

    def __neg__(self):
        return Rectangle(-self.real, -self.imag)

    def __sub__(self, other):
        return self + (-rectangle(other))

    def __rsub__(self, other):
        return -self + rectangle(other)

    def __mul__(self, other):
        other = rectangle(other)
        real = self.real * other.real - self.imag * other.imag
        imag = self.real * other.imag + self.imag * other.real
        return Rectangle(real, imag)

    __rmul__ = __mul__

    def conjugate(self):
        return Rectangle(self.real, -self.imag)

    def __truediv__(self, other):
        other = rectangle(other)
        numerator = self * other.conjugate()
        squared_modulus = other.real * other.real + other.imag * other.imag
        return Rectangle(numerator.real / squared_modulus, numerator.imag / squared_modulus)

    def __rtruediv__(self, other):
        return rectangle(other) / self


def rectangle(value):
    return value if isinstance(value, Rectangle) else Rectangle(value)


XI = Rectangle(Fraction(3, 2), Fraction(3, 2))
Z = Rectangle(
    Interval("0.2474070621521642", "0.2474070621521643"),
    Interval("-0.3691959887233865", "-0.3691959887233864"),
)


@lru_cache(None)
def z_power(exponent):
    # One square bounds every large exponent because |z| < 9/20.
    if exponent >= POWER_CUTOFF:
        bound = round_up(Fraction(9, 20) ** POWER_CUTOFF)
        coordinate = Interval(-bound, bound)
        return Rectangle(coordinate, coordinate)
    if exponent == 0:
        return rectangle(1)
    return z_power(exponent - 1) * Z


@lru_cache(None)
def exact_path_ratio(index):
    if index == 0:
        return Fraction(3)
    return 3 - 1 / exact_path_ratio(index - 1)


@lru_cache(None)
def path_ratio(index):
    # t_l decreases to (3 + sqrt(5))/2.
    if index >= RATIO_CUTOFF:
        return Interval("2.6180339887498948", exact_path_ratio(RATIO_CUTOFF))
    return Interval(exact_path_ratio(index))


def path_determinant(u):
    return (
        z_power(2) * (Z - 2) * u * u
        + (z_power(2) + 1) * (z_power(2) - Z + 1) * u
        + Z * (1 - 2 * Z)
    )


@lru_cache(None)
def correction_coefficient(arm_length):
    u = z_power(2 * arm_length + 2)
    correction = (
        u * (2 * z_power(5) - 10 * z_power(4) + 14 * z_power(3) - 4 * z_power(2))
        - 2 * z_power(5) + 5 * z_power(4) - 8 * z_power(3)
        + 7 * z_power(2) - 6 * Z + 2
    )
    return (1 - z_power(2)) * correction / (2 * z_power(2) * path_determinant(u))


def normalized_test(arm_length, degree, distance):
    ratio = rectangle(path_ratio(degree))
    correction = (
        z_power(2 * distance) * correction_coefficient(arm_length)
        * (1 - ratio * Z + z_power(2 * degree + 3) * (ratio - Z))
    )
    return Z - ratio + correction / ((1 - z_power(2)) * (XI - 3))


def complementary_trace(arm_length, degree, distance):
    if degree == 1:
        u = z_power(2 * arm_length + 2)
        left = (Z - u / Z) / (1 - u)
        right = Z * (1 - u) / (1 - z_power(2) * u)
        value = (
            (2 * XI - 5) * (left + right - 2 * left * right) / (1 - left - right)
            + 2 * XI * (XI - 2) * u * (1 - z_power(2)) * (1 - z_power(2))
            / path_determinant(u)
        )
        slope = value.imag / XI.imag
        intercept = value.real - slope * XI.real
        return (intercept - 4 + 3 * slope) / slope

    current, previous, second_previous = [
        normalized_test(arm_length, degree - offset, distance + offset)
        for offset in range(3)
    ]
    numerator = (z_power(2) * current * second_previous.conjugate()).imag
    denominator = (Z * previous * second_previous.conjugate()).imag
    return path_ratio(degree) - 3 + numerator / denominator


def verify():
    expected = {
        "last": (Fraction("0.02325"), Fraction("0.19016")),
        "seam1": (Fraction("-0.03397"), Fraction("-0.02586")),
        "other": (Fraction("0.09016"), Fraction("0.14131")),
    }
    extrema = {}
    # A cutoff value represents all larger indices in that coordinate.
    for degree in range(1, INDEX_CUTOFF + 1):
        for distance in range(INDEX_CUTOFF + 1):
            arm_length = degree + distance
            if arm_length < 2:
                continue
            trace = complementary_trace(arm_length, degree, distance)
            if degree == 1:
                group = "last"
            elif distance == 1:
                group = "seam1"
            else:
                group = "other"
            lower, upper = extrema.get(group, (trace.lower, trace.upper))
            extrema[group] = min(lower, trace.lower), max(upper, trace.upper)

    for group, (lower, upper) in extrema.items():
        permitted_lower, permitted_upper = expected[group]
        assert permitted_lower < lower <= upper < permitted_upper
        print(group, (lower * 100000).__floor__(), (upper * 100000).__ceil__())


if __name__ == "__main__":
    verify()
