"""Small contraction tests at order five. All interval endpoints are rational."""

from fractions import Fraction as Q
from itertools import permutations
from math import ceil, floor

from order_six import check, hypergeometric, logarithm, product


class Bounds:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = Q(hi if hi is not None else lo)
        check(self.lo <= self.hi, "backwards interval")

    def __neg__(self):
        return Bounds(-self.hi, -self.lo)

    def __add__(self, other):
        other = box(other)
        return Bounds(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        other = box(other)
        values = [x * y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Bounds(min(values), max(values))

    __rmul__ = __mul__

    def reciprocal(self):
        check(self.lo > 0, "positive divisor required")
        return Bounds(1 / self.hi, 1 / self.lo)


def box(x):
    return x if isinstance(x, Bounds) else Bounds(x)


def enclose(x, lo, hi):
    check(Q(lo) < x.lo and x.hi < Q(hi), "failed bounds " + lo + ", " + hi)


def constants():
    q = Q(1, 5)
    lower, upper = [4 * q * bound for bound in logarithm(Q(2))]
    for j in range(3, 22, 2):
        partial = sum(Q(1, k**j) for k in range(1, 513))
        tail = Q(1, (j - 1) * 512**(j - 1))
        weight = 2 * (2**j - 2) * q**j / j
        lower += weight * partial
        upper += weight * (partial + tail)
    upper += (2 * q)**23 / (1 - 4 * q**2)
    radius = Bounds("1.81756", "1.81757")
    check(logarithm(radius.lo)[1] < lower <= upper < logarithm(radius.hi)[0],
          "radius")
    a = radius.reciprocal()
    tau = a * (1 - a * a).reciprocal()
    g = a * tau
    enclose(tau, ".789", ".790")
    enclose(g, ".434", ".435")
    hp, hm = hypergeometric(q, 9), hypergeometric(-q, 9)
    f = []
    for i in range(len(hp)):
        f.append(hp[i] - sum(hm[i - j] * f[j] for j in range(i)))
    check(product(hm, f) == hp, "hypergeometric quotient")
    return tau, g, f


def transformed(tau, g, f, y, steps):
    """Coefficients of Phi(x,y(x)), through the designated order."""
    y = [Q(w) for w in y]
    check(len(y) == steps + 1 and y[0] == 1, "input polynomial")
    t, power = y.copy(), y.copy()
    t[0] -= 1
    for j in range(1, steps + 1):
        for _ in range(5):
            power = product(power, y)
        for k in range(j, steps + 1):
            t[k] += f[j] * power[k - j]
    coeff = [Bounds(0)]
    for k in range(1, steps + 1):
        coeff.append(tau * t[k] + g * sum(t[k-l] * coeff[l] for l in range(1, k)))
    return coeff


def model_and_derivative(tau, g, f):
    b = transformed(tau, g, f, [1] + [0] * 8, 8)
    # D = tau * sum((5j+1) f_j x^j) / (1-g*(f-1))^2.
    denominator = [Bounds(1)] + [-g * x for x in f[1:9]]
    squared = product(denominator, denominator)
    d = []
    for j in range(9):
        d.append(tau * (5*j + 1) * f[j] - sum(squared[j-l] * d[l] for l in range(j)))
    e = [d[0]] + [d[j] - d[j-1] for j in range(1, 9)]
    enclose(b[1], ".082", ".083")
    enclose(b[2], ".041", ".042")
    enclose(b[3], ".027", ".028")
    enclose(d[1], ".564", ".565")
    enclose(e[2], "-.067", "-.066")
    return b, d, e


def determinant(mat):
    size = len(mat)
    value = Bounds(0)
    for order in permutations(range(size)):
        term = Bounds(1)
        for i, j in enumerate(order):
            term *= mat[i][j]
            if sum(l > j for l in order[:i]) % 2:
                term = -term
        value += term
    return value


def possible_contraction(coeff):
    """Keep ambiguous determinant signs. Only a strictly negative upper bound rejects."""
    n = len(coeff)
    t = [[coeff[i-j] if i >= j else Bounds(0) for j in range(n)] for i in range(n)]
    gram = [[int(i == j) - sum(t[k][i] * t[k][j] for k in range(n))
             for j in range(n)] for i in range(n)]
    return determinant(gram).hi >= 0


def next_integers(tau, constant):
    """All d such that |constant + tau*d| may be at most one."""
    enlarged = (Bounds(-1, 1) - constant) * tau.reciprocal()
    return range(ceil(enlarged.lo), floor(enlarged.hi) + 1)


def resonance(tau, g, f):
    live = [(1,)]
    counts = []
    for j in range(1, 5):
        following = []
        for prefix in live:
            coeff = transformed(tau, g, f, prefix + (0,), j)[1:]
            for d in next_integers(tau, coeff[-1]):
                if j == 1 and d == 0:
                    continue
                if possible_contraction(coeff[:-1] + [coeff[-1] + tau*d]):
                    following.append(prefix + (d,))
        live = following
        counts.append(len(live))
    check(not live, "k=h")
    return counts


def early(tau, g, b, d):
    """k<h. Normalize signs by z^k -> c*z^k when testing multiples of k."""
    for second, third in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (0, 2), (0, -2)]:
        second_term = second * b[1]
        third_term = (1 if third >= 0 else -1) * b[abs(third)]
        for u in next_integers(tau, tau * g + second_term):
            middle = tau * (u + g) + second_term
            if not possible_contraction([tau, middle]):
                continue
            constant = tau * (2 * g * u + g * g) + second * d[1] + third_term
            for v in next_integers(tau, constant):
                check(not possible_contraction([tau, middle, constant + tau*v]),
                      "k<h, three terms")


def late(tau, g, b, e):
    """k>h. Evaluate the signed quadratic form minus the squared input norm."""
    for sign in (-1, 1):
        first = tau * (g + (0 if sign == 1 else -1))
        u = [73, -26, -33 * sign, 54 * sign]
        generic = [[first, 0, e[1], tau],
                   [0, 0, tau, 0],
                   [e[1], tau, b[2], b[1]],
                   [tau, 0, b[1], 0]]
        margin = sum(sign * u[i] * u[j] * generic[i][j]
                     for i in range(4) for j in range(4)) - sum(x*x for x in u)
        check(margin.lo > 220, "generic margin")
        check(47**2 * b[1].hi < 184, "half-integral correction")
        correction = 47**2 * (b[8] - e[3]) + 2 * 47 * 54 * b[4]
        check(correction.hi < 205, "integral tail correction")

        # For an integer m, absorb epsilon into the variable z^h.
        for m in (2, 3, 4):
            indices = [0, 1, m-1, m]
            for c in (-1, 1):
                weights = [u[0], u[1], c*u[2], c*u[3]]
                margin = Bounds(0)
                for i, x in zip(indices, weights):
                    for j, y in zip(indices, weights):
                        rank = 2*m - i - j
                        entry = b[rank]
                        if rank >= m:
                            entry += c * e[rank-m]
                        if rank == 2*m:
                            entry += first
                        margin += x * y * (sign * entry - int(i == j))
                check(margin.lo > 40, "small integral margin")


def main():
    tau, g, f = constants()
    b, d, e = model_and_derivative(tau, g, f)
    counts = resonance(tau, g, f)
    early(tau, g, b, d)
    late(tau, g, b, e)
    print("order 5: radius, coefficients and all three comparisons passed")
    print("surviving resonant prefixes at orders 1 through 4:", counts)


if __name__ == "__main__":
    main()
