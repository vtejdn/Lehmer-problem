"""Certify every prime cyclotomic divisor of the degree-ten Lehmer Frobenius difference."""

from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt


# Coefficients are in descending order throughout.
P = [1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1]
S = [1, 1, -5, -5, 4, 3]
ANGLES = [
    (20186998880945078953, 45247061579618844655, 1),
    (2683793466824731846, 7038958260451009359, -1),
    (2400993916992401656, 8078289983171743053, 1),
    (2567916473165330509, 14717036969545560617, -1),
]
ORDERS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 20, 24, 30]

# Each entry records content, cyclotomic orders with repetitions, and the
# remaining primitive coefficient list after removal of all cyclotomic factors.
EXPECTED = {
    2: (1, [1, 1, 3, 5], [1]),
    3: (1, [1, 1, 2, 2, 3, 6], [1]),
    5: (1, [1, 1, 2, 2, 4, 6], [1]),
    7: (1, [1, 1, 3, 4, 6], [1]),
    11: (1, [1, 1, 4, 4, 6], [1]),
    13: (1, [1, 1, 4, 4, 6], [1]),
    17: (1, [1, 1, 2, 2, 12], [1]),
    19: (1, [2, 2, 3, 3, 4], [1]),
    23: (2, [1, 1, 4, 4, 6], [1]),
    29: (2, [1, 1], [2, -4, 2, 1, 2, -4, 2]),
    31: (1, [6], [5, 2, 6, 7, 6, 2, 5]),
    37: (1, [1, 1, 2, 2], [11, 4, -11, 4, 11]),
    43: (1, [2, 2], [25, 10, 36, 32, 36, 10, 25]),
    47: (2, [1, 1], [22, -94, 189, -233, 189, -94, 22]),
    53: (1, [4], [103, 65, 239, 134, 239, 65, 103]),
    59: (1, [2, 2], [245, 830, 1542, 1894, 1542, 830, 245]),
}


def polynomial_value(coeffs, x):
    value = 0
    for coefficient in coeffs:
        value = value * x + coefficient
    return value


def exp_lower(x, order):
    """A rational lower bound for exp(x) when x is positive."""
    return sum(Q(x) ** j / factorial(j) for j in range(order + 1))


def check_analytic_constants():
    lift = [0] * 11
    for k, coefficient in enumerate(reversed(S)):
        for j in range(k + 1):
            lift[5 + k - 2 * j] += coefficient * comb(k, j)
    assert lift[::-1] == P
    assert polynomial_value(P, Q(147, 125)) < 0 < polynomial_value(P, Q(1177, 1000))
    x = Q(4, 25)
    assert 1 + x + x*x / (2*(1 - x/3)) < Q(147, 125)
    assert Q(147, 125)**17 > 10
    assert sum(map(abs, P)) == 9
    assert 30**8 * 36 < 48**8
    assert exp_lower(Q(37, 10), 15) > 40
    baker_constant = 18 * factorial(3) * 2**3 * 320**4 * Q(37, 10) * Q(22, 7)**2 / 100
    assert baker_constant < 34 * 10**11
    initial = 10**17
    assert exp_lower(45, 100) > 60 * initial and exp_lower(5, 20) > 96
    assert Q(initial, 50) > 5 + 34 * 10**11 * 45
    assert Q(1, 50) > Q(34 * 10**11, initial)
    assert exp_lower(50, 100) > 48 * 10**20


def atan_inverse_box(n):
    partial = sum(Q((-1)**j, (2*j + 1)*n**(2*j + 1)) for j in range(45))
    return partial - Q(1, 91*n**91), partial


def pi_lower_bound():
    a, b = atan_inverse_box(5)
    c, d = atan_inverse_box(239)
    lower = Q(3141592653589793238462643383279502884197169399375105820974944, 10**60)
    assert lower < 16*a - 4*d < 16*b - 4*c < lower + Q(1, 10**60)
    return lower


def trace_box(turns, pi_lower):
    """Enclose 2*cos(2*pi*turns), rounding both endpoints outwards."""
    angle = 2*pi_lower*turns
    assert 0 < angle < 4 and 0 < turns < Q(1, 2)
    term = Q(1)
    total = term
    for j in range(1, 39):
        term *= -angle*angle / ((2*j - 1) * (2*j))
        total += term
    error = Q(4**77, factorial(77)) + Q(1, 10**60)
    grid = 10**55
    lo = 2*(total - error) * grid
    hi = 2*(total + error) * grid
    return Q(lo.numerator // lo.denominator, grid), Q(-(-hi.numerator // hi.denominator), grid)


def trace_sign(bounds):
    lo = hi = Q(S[0])
    for coefficient in S[1:]:
        products = [v*x for v in (lo, hi) for x in bounds]
        lo, hi = min(products) + coefficient, max(products) + coefficient
    assert lo > 0 or hi < 0
    return 1 if lo > 0 else -1


def check_angles():
    pi_lower = pi_lower_bound()
    previous_left = Q(1, 2)
    for numerator, denominator, sign in ANGLES:
        assert gcd(numerator, denominator) == 1
        assert 6*10**18 < denominator < 5*10**19
        center = Q(numerator, denominator)
        radius = Q(1, denominator**2)
        left, right = center - radius, center + radius
        assert 0 < left < right < previous_left
        assert trace_sign(trace_box(left, pi_lower)) == sign
        assert trace_sign(trace_box(right, pi_lower)) == -sign
        previous_left = left


def divide_monic(dividend, divisor):
    """Integer quotient and zero-padded remainder for a monic divisor."""
    assert divisor[0] == 1
    work = dividend.copy()
    quotient = []
    for i in range(max(0, len(dividend) - len(divisor) + 1)):
        q = work[i]
        quotient.append(q)
        for j, c in enumerate(divisor):
            work[i+j] -= q*c
    return quotient, work[len(quotient):]


def small_cyclotomics():
    polys = {}
    for n in range(1, 129):
        phi = [1] + [0]*(n-1) + [-1]
        for k in range(1, n):
            if n % k == 0:
                phi, remainder = divide_monic(phi, polys[k])
                assert not any(remainder)
        polys[n] = phi
    retained = {n: phi for n, phi in polys.items() if len(phi) <= 9}
    assert list(retained) == ORDERS
    return retained


def newton_sums(limit):
    sums = [10]
    for n in range(1, limit + 1):
        trace = -sum(P[j]*sums[n-j] for j in range(1, min(n-1, 10) + 1))
        if n <= 10:
            trace -= n * P[n]
        sums.append(trace)
    return sums


def primitive_difference(prime, sums):
    powers = [1]
    for k in range(1, 11):
        numerator = -sum(powers[k-j]*sums[prime*j] for j in range(1, k+1))
        assert numerator % k == 0
        powers.append(numerator // k)
    difference = [a-b for a, b in zip(powers, P)]
    assert all(c % prime == 0 for c in difference)
    delta = [c // prime for c in difference]
    assert delta == delta[::-1] and delta[0] == 0 and delta[1] < 0
    content = gcd(*delta)
    return content, [-c//content for c in delta[1:-1]]


def check_finite_primes():
    factors = small_cyclotomics()
    primes = [p for p in range(2, 2500) if all(p % k for k in range(2, isqrt(p)+1))]
    sums = newton_sums(10 * primes[-1])
    rows = {}
    for p in primes:
        content, remaining = primitive_difference(p, sums)
        orders = []
        for n, phi in factors.items():
            while len(remaining) >= len(phi):
                quotient, remainder = divide_monic(remaining, phi)
                if any(remainder):
                    break
                remaining = quotient
                orders.append(n)
        if orders:
            rows[p] = content, orders, remaining
    assert len(primes) == 367 and rows == EXPECTED
    for p, (content, orders, remaining) in rows.items():
        print(f"{p:2}  {content}  {orders}  {remaining}")
    print(f"Checked {len(primes)} primes below 2500 and all {len(factors)} eligible orders.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    check_analytic_constants()
    check_angles()
    check_finite_primes()
