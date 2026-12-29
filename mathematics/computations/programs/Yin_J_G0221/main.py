"""Enclose the inverse triangle branch and exhaust real Schur tests in J221."""

from collections import Counter
from math import isqrt


# All endpoints are integers in units of 1/SCALE. No floating point is used.
BITS = 320
SCALE = 1 << BITS
TERMS = 1200
ORDER = 20


def ceil_ratio(x, y):
    return -((-x) // y)


class Box:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        if not isinstance(lo, int) or not isinstance(hi, int) or lo > hi:
            raise ValueError("invalid interval")
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        y = box(other)
        return Box(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        y = box(other)
        v = (self.lo*y.lo, self.lo*y.hi, self.hi*y.lo, self.hi*y.hi)
        return Box(min(v) // SCALE, ceil_ratio(max(v), SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = box(other)
        if y.lo <= 0:
            raise ArithmeticError("divisor is not strictly positive")
        return self * Box(SCALE*SCALE // y.hi, ceil_ratio(SCALE*SCALE, y.lo))

    def __rtruediv__(self, other):
        return box(other) / self

    def integers(self):
        return range(ceil_ratio(self.lo, SCALE), self.hi // SCALE + 1)


def box(x):
    return x if isinstance(x, Box) else Box(x*SCALE, x*SCALE)


ZERO = box(0)
UNIT = Box(-SCALE, SCALE)
TAIL = Box(0, 1)


def root(n):
    k = isqrt(n*SCALE*SCALE)
    return Box(k, k+1)


def atan_reciprocal(n):
    # After an even number of terms the next term bounds the positive error.
    count = 100
    u = sum(box((-1)**k) / ((2*k+1)*n**(2*k+1)) for k in range(count))
    if (2*count+1)*n**(2*count+1) < SCALE:
        raise ArithmeticError("arctangent tail")
    return u + TAIL


def landau():
    pi = 16*atan_reciprocal(5) - 4*atan_reciprocal(239)
    a, s = box(1), ZERO
    for k in range(BITS+4):
        s += 4*a / ((4*k+1) * 2**k)
        a = a * (4*k+3) / (4*k+4)
    # a_k <= 1, so 4 times the geometric tail is less than one unit.
    s += TAIL
    return s*s / (root(2)*pi)


L = landau()


def solutions_at_zero():
    # Even solution Y and odd solution Z of ((1-t^2)y')' = y/4.
    c = [box(1), box(1)]
    for k in range(TERMS-2):
        c.append(c[k] * (2*k+1)**2 / (4*(k+1)*(k+2)))
    return c


COEFF = solutions_at_zero()


def shifted_solutions(s):
    if s.lo <= 0 or s.hi >= SCALE:
        raise ArithmeticError("center outside (0,1)")
    y, z = [ZERO, ZERO], [ZERO, ZERO]
    power = box(1)
    for k, c in enumerate(COEFF):
        u = z if k % 2 else y
        if k:
            u[1] += k*c*power
            power *= s
        u[0] += c*power
    # The upper tails allow every omitted coefficient to be one.
    a = 1/(1-s)
    for u in (y, z):
        u[0] += Box(0, (power*s*a).hi)
        u[1] += Box(0, (power*a*(TERMS+s*a)).hi)
        for k in range(ORDER-1):
            value = 8*s*(k+1)**2*u[k+1] + (2*k+1)**2*u[k]
            u.append(value / (4*(1-s*s)*(k+1)*(k+2)))
    return y, z


def quotient(a, b):
    # First len(a) terms of a/b for b with positive constant coefficient.
    out = []
    for i, t in enumerate(a):
        lower = sum(b[k]*out[i-k] for k in range(1, min(i+1, len(b))))
        out.append((t-lower)/b[0])
    return out


def compose(a, b):
    # Horner evaluation for b with zero constant, through len(b)-1.
    n = len(b)
    result = [ZERO]*n
    for t in reversed(a[:n]):
        result = [t] + [
            sum(result[k]*b[i-k] for k in range(i)) for i in range(1, n)
        ]
    return result


def normalized_branch(h, c, harmonic=False):
    disc = h*h-4*c
    alpha = (h + root(disc))/2
    beta = (h - root(disc))/2 if c > 0 else (root(disc)-h)/2
    s = 1-2/(alpha*alpha) if harmonic else beta/alpha
    y, z = shifted_solutions(s)
    g = z[0]/(L*y[0])
    top = [g*L*x - w for x, w in zip(y, z)]
    bottom = [L*x - g*w for x, w in zip(y, z)]
    top[0] = ZERO  # Exact cancellation at the center.
    if harmonic:
        if (h, c) != (2, -1):
            raise ValueError("wrong harmonic pair")
        top = [-x for x in top]
        quad = -2*alpha*alpha + 2/(alpha*alpha)
        delta = quotient([ZERO, 4*(alpha+1/alpha), quad]+[ZERO]*(ORDER-2),
                         [alpha*alpha, 2*alpha, box(1)])
    else:
        delta = [ZERO, s*beta-alpha]
        for k in range(2, ORDER+1):
            delta.append(beta*delta[-1])
    return compose(quotient(top, bottom), delta)


def next_values(f, prefix):
    """Enclose the interval of possible next integers and impose oddness."""
    u = compose(f, prefix+[0])
    slope = f[1]
    while len(u) > 1:
        a = u[0]
        if a.lo > SCALE or a.hi < -SCALE:
            return []
        den = 1-a*a
        # A possible earlier equality requires separate treatment.
        if den.lo <= 0:
            raise ArithmeticError("undecided Schur step")
        slope /= den
        u = quotient(u[1:], [den]+[-a*x for x in u[1:]])
    integers = ((UNIT-u[0])/slope).integers()
    if len(prefix) % 2:
        return list(integers)
    return [0] if 0 in integers else []


def examine(h, c):
    f = normalized_branch(h, c)
    if f[1].lo <= 0:
        raise ArithmeticError("derivative sign")
    if f[1].lo > SCALE:
        return 1, [], False
    # Extra lift needed only if the three-puncture bound is not below 8/5.
    extra = 8*f[1].lo <= 5*SCALE
    prefixes = [[0, 1]]
    for n in range(2, ORDER+1):
        prefixes = [p+[i] for p in prefixes for i in next_values(f, p)]
        if not prefixes:
            return n, [], extra
    return ORDER, [p[1::2] for p in prefixes], extra


def pairs():
    for h in range(1, 16):
        for c in range(-63, 64):
            d = h*h-4*c
            if c == 0 or d <= 0 or d >= (16-h)**2:
                continue
            if h < 4 and d <= (4-h)**2:
                continue
            yield h, c


def radius_bound(pair, odd):
    f = normalized_branch(*pair, harmonic=pair == (2, -1))
    u = compose(f, [0]+[v for a in odd for v in (a, 0)])
    radius = 1/f[1]
    while u:
        a = u[0]
        den = 1-a*a
        if den.lo <= 0:
            raise ArithmeticError("undecided radius")
        radius *= den
        u = quotient(u[1:], [den]+[-a*x for x in u[1:]])
    return ceil_ratio(1000*radius.hi, SCALE)


def main():
    eliminated = Counter()
    retained, extra = {}, []
    for h, c in pairs():
        order, rows, more = examine(h, c)
        if rows:
            retained[h, c] = rows
        else:
            eliminated[order] += 1
        if more:
            extra.append((h, c))
    print("Pairs:", sum(eliminated.values()) + len(retained))
    print("Extra lift:", extra)
    print("Eliminated by last tested order:", sorted(eliminated.items()))
    print("Remaining odd coefficients through degree", ORDER)
    for pair, rows in retained.items():
        print(pair, rows, "radii in thousandths:",
              [radius_bound(pair, row) for row in rows])


if __name__ == "__main__":
    main()
