"""Directed bounds for the stationary order-four disk, by a research delegate for Yin.

Only integer and rational operations are used. See readme.md and C345v913.
"""

from fractions import Fraction as Q
from math import isqrt


SCALE = 10**14
DEGREE = 26
MESH = 2048


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def decimal(n):
    whole, part = divmod(abs(n), SCALE)
    return ("-" if n < 0 else "") + f"{whole}.{part:014d}"


class Interval:
    """Closed interval with endpoints in units of 1/SCALE."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        require(isinstance(lo, int) and isinstance(hi, int) and lo <= hi, (lo, hi))
        self.lo, self.hi = lo, hi

    def __repr__(self):
        return f"[{decimal(self.lo)}, {decimal(self.hi)}]"

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, other):
        y = enclose(other)
        return Interval(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        y = enclose(other)
        endpoints = (self.lo * y.lo, self.lo * y.hi, self.hi * y.lo, self.hi * y.hi)
        return Interval(min(endpoints) // SCALE, -((-max(endpoints)) // SCALE))

    __rmul__ = __mul__

    def reciprocal(self):
        require(self.lo > 0, ("nonpositive divisor", self))
        return Interval(SCALE**2 // self.hi, -((-SCALE**2) // self.lo))

    def __truediv__(self, other):
        return self * enclose(other).reciprocal()

    def __rtruediv__(self, other):
        return self.reciprocal() * other

    def __abs__(self):
        return Interval(max(0, self.lo, -self.hi), max(-self.lo, self.hi))

    def sqrt(self):
        require(self.lo >= 0, ("negative radicand", self))
        return Interval(isqrt(self.lo * SCALE), isqrt(self.hi * SCALE) + 1)

    def below(self, upper):
        require(self.hi < SCALE * Q(upper), (self, "upper", upper))

    def between(self, lower, upper):
        require(SCALE * Q(lower) < self.lo, (self, "lower", lower))
        self.below(upper)


def enclose(x):
    if isinstance(x, Interval):
        return x
    require(isinstance(x, (int, Q)), type(x))
    value = Q(x) * SCALE
    a, b = value.numerator, value.denominator
    return Interval(a // b, -((-a) // b))


def hull(x, y):
    return Interval(min(x.lo, y.lo), max(x.hi, y.hi))


def square(x):
    return abs(x) * abs(x)


def reduced_log(x):
    """Odd logarithm series through 29. One last-place unit covers the tail."""
    require(x.lo >= SCALE and x.hi <= 2 * SCALE, ("log domain", x))
    t = (x - 1) / (x + 1)
    acc = enclose(0)
    for j in range(14, -1, -1):
        acc = acc * square(t) + Q(1, 2 * j + 1)
    require(2 * Q(1, 3)**31 / (31 * (1 - Q(1, 9))) < Q(1, SCALE), "log error")
    return 2 * t * acc + Interval(-1, 1)


LOG_TWO = reduced_log(enclose(2))


def negative_log(p):
    require(p.lo > 0, p)
    n = 0
    while p.lo < SCALE:
        p = 2 * p
        n += 1
    return n * LOG_TWO - reduced_log(p)


def series_data():
    u, e = [Q(1)], [Q(0)]
    harmonic = Q(0)
    for j in range(1, DEGREE + 1):
        u.append(u[-1] * (4*j - 3) * (4*j - 1) / (16*j*j))
        harmonic += Q(4, 4*j - 3) + Q(4, 4*j - 1) - Q(2, j)
        e.append(harmonic * u[-1])
    du = [j * u[j] for j in range(1, len(u))]
    series = (u, du, e)
    tails = [Q(c, 2**DEGREE) for c in (1, 2*DEGREE + 4, 5)]
    at_half = [sum(a / 2**j for j, a in enumerate(row)) for row in series]
    value, slope, error = [hull(enclose(a), enclose(a + b))
                           for a, b in zip(at_half, tails)]
    g = 2 / (value * slope) - LOG_TWO + error / value
    g.between("4.1588737", "4.1588833")
    return g, [([enclose(x) for x in row], Interval(0, enclose(t).hi))
               for row, t in zip(series, tails)]


G, SERIES = series_data()


def edge(p):
    """Enclose ell and U'/U at one point in [1/1024, 1/2]."""
    require(SCALE <= 1024 * p.lo and 2 * p.hi <= SCALE, p)
    values = []
    for row, tail in SERIES:
        value = enclose(0)
        for coeff in reversed(row):
            value = value * p + coeff
        values.append(value + tail)
    u, du, e = values
    return u * ((G + negative_log(p)) * u - e) / 4, du / u


def model(p, left, right):
    # The two scalar functions are monotone in opposite directions.
    ell, log_slope = [hull(a, b) for a, b in zip(left, right)]
    r = 1 - 2 * p
    s = 2 * (p * (1 - p)).sqrt()
    a = 1 / ell - r - 8 * p * (1 - p) * log_slope
    return ell, r, s, a


def at_point(p):
    v = edge(p)
    return model(p, v, v)


def angle_points():
    """p for t = j*pi/8, j = 1,...,8, by positive half angles."""
    c = enclose(2).sqrt() / 2
    b = ((1 + c) / 2).sqrt()
    d = ((1 - c) / 2).sqrt()
    for cosine in [b, c, d, enclose(0), -d, -c, -b]:
        yield (1 - ((1 + cosine) / 2).sqrt()) / 2
    yield enclose(Q(1, 2))


def check_integrals():
    points = list(angle_points())
    ell_bounds = [Q(j, 100) for j in [222, 189, 171, 159, 152, 147, 144]]
    chord_bounds = [Q(j, 1000) for j in [391, 766, 1112, 1415, 1663, 1848, 1962, 2000]]
    for j, p in enumerate(points):
        ell, _, s, _ = at_point(p)
        if j < 7:
            ell.below(ell_bounds[j])
            (2 * s).below(chord_bounds[j])
    points[0].below("0.01")
    points[1].below("0.039")
    points[3].below("0.147")
    # At the right endpoint t = pi the chord equals 2 exactly.
    (G + 8 * LOG_TWO).below("9.72")
    c = Q("9.72")
    first = Q(100, 99)**4 * (c*c + 4*c + 8) / 128
    total = first + sum(a*a for a in ell_bounds) / 8
    weighted = first * chord_bounds[0]**2 + sum(
        (a*b)**2 for a, b in zip(ell_bounds, chord_bounds[1:])) / 8
    require(total < Q("3.712") and weighted < Q("5.759"), (total, weighted))
    # For p <= 1/1024, 2 L <= 2 sqrt(p) (4.16 - log p)/(1-p)^2.
    (2 * (enclose(Q("4.16")) + 10 * LOG_TWO) / 32 * Q(1024, 1023)**2).below("0.8")


def theta_coefficients(r, a):
    """Through q^7 in S0/(1-a*S0), omitting the zero constant."""
    f = [enclose(1), enclose(0), enclose(Q(1, 3)), 2*r/3,
         8*r*r/15, 8*r/45, enclose(Q(1, 5)) - 4*r*r/21]
    s = []
    for j, coeff in enumerate(f):
        s.append(coeff + a * sum(s[k] * f[j-1-k] for k in range(j)))
    return s


def schur(coefficients, ell, steps):
    """Return each (radius, parameter), followed by the remaining radius."""
    f = [c / ell for c in coefficients]
    b = ell
    data = []
    for _ in range(steps):
        data.append((b, f[0]))
        divisor = 1 - square(f[0])
        require(divisor.lo > 0, ("ambiguous Schur denominator", divisor))
        g = []
        for j in range(1, len(f)):
            g.append((f[j] + f[0] * sum(f[k] * g[j-1-k] for k in range(1, j))) / divisor)
        f = g
        b = b * divisor
    return data, b, f


def special_values():
    # t = pi/3, hence 2s = 1 exactly.
    ell, r, s, a = at_point((2 - enclose(3).sqrt()) / 4)
    ell.between("1.74951", "1.74953")
    (ell - 3 / ell).between(0, "0.035")
    (3 * (r - a) / (2 * s)).between("3.7808", "3.7810")
    # t = 2*pi/3 and the exceptional cubic, with zero free fourth coefficient.
    ell, r, _, a = at_point(enclose(Q(1, 4)))
    ell.between("1.4931026", "1.4931054")
    a.between("-0.195034", "-0.195031")
    alternate = [enclose(1), a, square(a) - Q(2, 3), a*square(a) - 4*a/3 - 4*r/3]
    _, radius, tail = schur(alternate, ell, 3)
    require(len(tail) == 1, tail)
    radius.between("0.31749", "0.31751")
    (-radius * tail[0]).between("0.32835", "0.32840")


def check_mesh():
    maxima = [0] * 7
    small = middle = count = 0
    p0 = enclose(Q(1, 1024))
    left = edge(p0)
    for j in range(3, MESH // 2 + 1):
        p1 = enclose(Q(j, MESH))
        right = edge(p1)
        ell, r, s, a = model(hull(p0, p1), left, right)
        data, last, tail = schur(theta_coefficients(r, a), ell, 7)
        require(not tail and len(data) == 7, "incomplete Schur steps")
        bounds = [2*s*b*(1 + abs(v)) for b, v in data[1:]] + [4*s*last]
        maxima = [max(u, v.hi) for u, v in zip(maxima, bounds)]
        if p0.lo * 1000 <= 39 * SCALE:
            small = max(small, bounds[1].hi)
        if p0.lo * 1000 <= 147 * SCALE:
            middle = max(middle, bounds[1].hi)
        p0, left = p1, right
        count += 1
    require(count == 1022 and p0.lo * 2 == SCALE, "mesh coverage")
    for value, hundredths in zip(maxima, (179, 213, 118, 137, 120, 161, 182)):
        require(value * 100 < hundredths * SCALE, value)
    require(small * 100 < 145 * SCALE and middle * 100 < 192 * SCALE, (small, middle))
    require((Q("1.45")**2 + Q("1.92")**2 + 2 * Q("2.13")**2) / 4 < 4, "cubic norm")
    return maxima, small, middle


def check_formal_identities():
    """Polynomial interpolation in r for the normalized Schwarzian calculation."""
    order = 7

    def product(f, g):
        return [sum(f[k]*g[j-k] for k in range(j+1)) for j in range(order+1)]

    def quotient(f, g):
        out = []
        for j in range(order+1):
            out.append((f[j] - sum(g[k]*out[j-k] for k in range(1, j+1))) / g[0])
        return out

    def compose(f, g):
        out = [Q(0)] * (order+1)
        for coeff in reversed(f):
            out = product(out, g)
            out[0] += coeff
        return out

    for r in map(Q, range(8)):
        # y'' + potential*y = 0 for numerator and denominator of the inverse.
        numerator = [Q(2), -4*r, 2, 0, 0, 0, 0, 0]
        denominator = [Q(1), 0, -6, 8*r, 1-4*r*r, 0, 0, 0]
        potential = quotient(product(numerator, numerator), product(denominator, denominator))
        y1, y2 = [Q(0), Q(1)], [Q(1), Q(0)]
        for j in range(order-1):
            for y in (y1, y2):
                y.append(-sum(potential[k]*y[j-k] for k in range(j+1)) / ((j+1)*(j+2)))
        z0 = quotient(y1, y2)
        theta = quotient([Q(0), 1, 0, -1, 0, 0, -2*r, 0],
                         [Q(1), 0, 0, -2*r, 0, 0, -1, 0])
        require(theta == [0, 1, 0, -1, 2*r, 0, -4*r, 1+4*r*r], ("theta", r))
        expected = [0, 1, 0, Q(1, 3), 2*r/3, 8*r*r/15, 8*r/45, Q(1, 5)-4*r*r/21]
        require(compose(z0, theta) == expected, ("centered model", r))
        alternate = compose(z0, [Q(0), 1, 0, -2, 0, 0, 0, 0])
        require(alternate[:5] == [0, 1, 0, Q(-2, 3), -4*r/3], ("alternate cubic", r))


if __name__ == "__main__":
    check_formal_identities()
    check_integrals()
    special_values()
    maxima, small, middle = check_mesh()
    print("Order four: series to 7, integrals, sixth and third roots, 1022 cells verified.")
    print("Upper endpoints (2 through 7, then twice the remaining radius):")
    print(" ".join(map(decimal, maxima)))
    print("Cubic on the first quarter and half:", decimal(small), decimal(middle))
