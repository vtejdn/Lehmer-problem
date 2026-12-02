"""Verify the finite rational-graph classification for X^6-X^5-X^3-X+1."""

from dataclasses import dataclass
from fractions import Fraction
from math import gcd, isqrt


SCALE = 2**768
P0 = 1971041932728042958461591172120237666073008392229298715663560
Q0 = 4377332899678420719517570323394193662470930595241752994100247
P1 = 73454530385207328671336123512097329411844596469513664720738270269670781119858449
Q1 = 163129422640223683792021649253654756897273066315673626928744466085180747119834882


def ceiling_div(n, d):
    return -((-n) // d)


@dataclass(frozen=True)
class Interval:
    """Closed interval [lo, hi]/SCALE. Every operation rounds outwards."""

    lo: int
    hi: int

    @classmethod
    def integer(cls, value):
        return cls(value * SCALE, value * SCALE)

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return Interval(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other):
        products = [x * y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Interval(min(products) // SCALE, ceiling_div(max(products), SCALE))

    def __truediv__(self, other):
        if other.lo <= 0:
            raise ValueError("the divisor must be strictly positive")
        ends = [(x * SCALE, y) for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Interval(min(a // b for a, b in ends), max(ceiling_div(a, b) for a, b in ends))

    def sqrt(self):
        return Interval(isqrt(self.lo * SCALE), isqrt(self.hi * SCALE) + 1)

    def max_abs(self):
        return max(abs(self.lo), abs(self.hi))


def trace_root(left, right, direction):
    """Isolate a root of T^3-T^2-3T+1 on one of its sign-changing intervals."""
    lo, hi = left * SCALE, right * SCALE
    while hi - lo > 1:
        mid = (lo + hi) // 2
        sign_value = mid**3 - SCALE * mid**2 - 3 * SCALE**2 * mid + SCALE**3
        if direction * sign_value > 0:
            hi = mid
        else:
            lo = mid
    return Interval(lo, hi)


def atan(z):
    if 4 * z.max_abs() > 3 * SCALE:
        raise ValueError("argument exceeds the certified series range")
    square = z * z
    power = total = z
    for j in range(1, 1401):
        power = power * square
        term = power / Interval.integer(2 * j + 1)
        total = total - term if j % 2 else total + term
        if power.max_abs() < 2**62:
            # The next Taylor term is smaller than the current power everywhere.
            return Interval(total.lo - 2**62, total.hi + 2**62)
    raise ArithmeticError("arctangent tail bound was not reached")


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def check_angles():
    integer = Interval.integer
    one, two = integer(1), integer(2)
    pi = integer(16) * atan(one / integer(5)) - integer(4) * atan(one / integer(239))
    exterior_trace = trace_root(2, 3, 1)
    x = (exterior_trace + (exterior_trace * exterior_trace - integer(4)).sqrt()) / two
    cosine = trace_root(0, 1, -1) / two
    sine = (one - cosine * cosine).sqrt()
    angle = one / two - atan(cosine / sine) / pi
    for p, q, digits in ((P0, Q0, 61), (P1, Q1, 80)):
        residual = integer(q) * angle - integer(p)
        require(residual.max_abs() * 10**digits < SCALE, "homogeneous certificate failed")
    require(Q0 > 10**60 and gcd(P0, Q0) == 1, "invalid first approximant")
    require(22 * Q0 * 2**360 < 3**360, "short-exponent cutoff failed")
    require(110000 * Q1 * 2**500 < 3**500, "long-exponent cutoff failed")

    real, imag, x_power = one, integer(0), one
    least, witness = SCALE, 0
    for u in range(1, 361):
        real, imag = real * cosine - imag * sine, real * sine + imag * cosine
        x_power = x_power * x
        shift = two * atan(imag / (x_power - real)) / pi
        scaled = integer(Q1) * shift
        k = scaled.lo // SCALE
        distance = min(scaled.lo - k * SCALE, (k + 1) * SCALE - scaled.hi)
        require(distance * 1000 > SCALE, f"inhomogeneous certificate failed at u={u}")
        if distance < least:
            least, witness = distance, u
    return witness, 10**6 * least // SCALE


def find_incidences():
    # Ascending coordinates in 1,x,...,x^5; x^6=x^5+x^3+x-1.
    powers = [(1, 0, 0, 0, 0, 0)]
    for _ in range(860):
        a, b, c, d, e, f = powers[-1]
        powers.append((-f, a + f, b, c + f, d, e + f))
    hits = []
    for u in range(1, 361):
        for v in range(u + 1, 501):
            for sign in (-1, 1):
                numerator = list(powers[v + u])
                numerator[0] -= sign
                denominator = [a - sign * b for a, b in zip(powers[v], powers[u])]
                pivot = next(i for i, entry in enumerate(denominator) if entry)
                if all(a * denominator[pivot] == b * numerator[pivot]
                       for a, b in zip(numerator, denominator)):
                    ratio = Fraction(numerator[pivot], denominator[pivot])
                    hits.append((u, v, sign, ratio))
    return hits


if __name__ == "__main__":
    short, millionths = check_angles()
    print(f"minimum certified distance lower bound: u={short}, millionths={millionths}")
    for u, v, sign, ratio in find_incidences():
        print(f"u={u} v={v} sign={sign} B/A={ratio}")
