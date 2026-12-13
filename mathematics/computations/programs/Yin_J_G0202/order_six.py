"""Rational bounds for the inverse covering of the sphere punctured at six points."""

from fractions import Fraction as Q


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def logarithm(x):
    """Two-sided bound for log x at the positive arguments used below."""
    check(1 < x <= 2, "log argument")
    t = (x - 1) / (x + 1)
    lo = 2 * sum(t**j / j for j in range(1, 24, 2))
    return lo, lo + 2 * t**25 / (25 * (1 - t * t))


def radius():
    """Enclose R by comparing logarithms, using the odd zeta expansion."""
    q = Q(1, 6)
    lo, hi = [4 * q * bound for bound in logarithm(Q(2))]
    for j in range(3, 14, 2):
        partial = sum(Q(1, k**j) for k in range(1, 257))
        tail = Q(1, (j - 1) * 256**(j - 1))
        weight = 2 * (2**j - 2) * q**j / j
        lo += weight * partial
        hi += weight * (partial + tail)
    hi += (2 * q)**15 / (1 - 4 * q**2)
    left, right = Q(162596, 100000), Q(162597, 100000)
    check(logarithm(left)[1] < lo <= hi < logarithm(right)[0], "radius")
    return left, right


def hypergeometric(q, n):
    h = [Q(1)]
    for j in range(1, n + 1):
        half = j - Q(1, 2)
        h.append(h[-1] * half * (half + q) / (j * (j + q)))
    return h


def product(x, y):
    """Truncate a product at the common list length."""
    check(len(x) == len(y), "truncation")
    return [sum(x[j] * y[i - j] for j in range(i + 1)) for i in range(len(x))]


def inverse_factor(n):
    """Taylor coefficients of H_plus / H_minus through degree n."""
    hp = hypergeometric(Q(1, 6), n)
    hm = hypergeometric(Q(-1, 6), n)
    result = []
    for i in range(n + 1):
        result.append(hp[i] - sum(hm[i - j] * result[j] for j in range(i)))
    check(product(hm, result) == hp, "inverse series")
    return result


def stationary(h, right):
    poly = [Q(1)] + [Q(0)] * 14
    lower = Q(0)
    for m in range(1, 15):
        poly = product(poly, h)
        lower += sum(x**2 for x in poly) / (m * right**(2 * m))
    check(lower - logarithm(right)[1] > Q(1, 5000), "angular mean")


def inside(lo, hi, left, right, message):
    """An enclosure with endpoints given in thousandths."""
    check(Q(left, 1000) < lo <= hi < Q(right, 1000), message)


def coefficients(h, left, right):
    a0, a1 = 1 / right, 1 / left
    tau0, tau1 = [a / (1 - a * a) for a in (a0, a1)]
    g0, g1 = [a * a / (1 - a * a) for a in (a0, a1)]
    inside(tau0, tau1, 989, 990, "tau")
    inside(g0, g1, 608, 609, "g")
    inside(tau0 * h[1] * (7 + 2 * g0), tau1 * h[1] * (7 + 2 * g1),
           696, 697, "linear coefficient")
    check(all(value > 0 for value in h[1:4]), "positive initial coefficients")

    def model(tau, g):
        b = [Q(0)]
        for j in range(1, 4):
            b.append(tau * h[j] + g * sum(h[j - i] * b[i] for i in range(1, j)))
        return b

    b0, b1 = model(tau0, g0), model(tau1, g1)
    for i, (l, r) in enumerate([(84, 85), (42, 43), (27, 28)], start=1):
        inside(b0[i], b1[i], l, r, "model coefficient " + str(i))

    # H = 1 - x at resonance.  Write H * psi(x*H**6) = a * (1 + t).
    t1 = -1 + h[1]
    t2 = h[2] - 7 * h[1]
    t3 = h[3] - 13 * h[2] + 21 * h[1]
    check(t1 < 0 and t2 < 0 and t3 > 0, "resonance signs")
    z2lo, z2hi = t2 + g0 * t1**2, t2 + g1 * t1**2
    z3lo = t3 + 2 * g0 * t1 * t2 + g1**2 * t1**3
    z3hi = t3 + 2 * g1 * t1 * t2 + g0**2 * t1**3
    check(z2hi < 0 < z3lo, "transformed signs")
    inside(tau1 * z2lo, tau0 * z2hi, -53, -52, "second resonance")
    inside(tau0 * z3lo, tau1 * z3hi, 1645, 1646, "third resonance")


def main():
    left, right = radius()
    h = inverse_factor(14)
    stationary(h, right)
    coefficients(h, left, right)
    print("1.62596 < R < 1.62597")
    print("stationary logarithmic mean < -1/5000")
    print("tau, g, linear term, three model and two resonance bounds verified")


if __name__ == "__main__":
    main()
