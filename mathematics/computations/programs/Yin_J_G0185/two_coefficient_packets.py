"""Verify two original degree-77 factorizations and the limiting short-square constant."""

from math import gcd, prod

from flint import acb, arb, ctx, fmpz_poly


X = fmpz_poly([0, 1])


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def factors(n):
    factorization = []
    candidate = 2
    while candidate*candidate <= n:
        exponent = 0
        while n % candidate == 0:
            exponent += 1
            n //= candidate
        if exponent:
            factorization.append((candidate, exponent))
        candidate += 1
    if n > 1:
        factorization.append((n, 1))
    return factorization


def covered(period, coefficient, derivative):
    return prod(p**a for p, a in factors(period)
                if coefficient % p == 0 and coefficient % (p*p) != 0
                and derivative % p == 0 and derivative % (p*p) != 0)


def original_row(q, p, u, v, epsilon, expected, millionths):
    n, w = v-u, v+u
    delta = -epsilon
    check(gcd(u, v) == gcd(q, p) == 1 and n % 2, "primitive input")
    derivative = q*w-p*n*delta**u
    a = covered(w, p, derivative)
    b = covered(n, q, derivative)
    check((a, b) == (w, n), "incomplete prime-power coverage")
    parent = q*(X**w+epsilon)-p*(X**v+epsilon*X**u)
    remainder, unused = divmod(parent, X-delta)
    check(not unused and remainder.degree() == 76, "endpoint removal")
    check(remainder.factor() == (1, [(remainder, 1)]), "rational irreducibility")
    roots = remainder.complex_roots()
    check(len(roots) == 76 and all(m == 1 for _, m in roots), "root isolation")
    real = pairs = inside = neutral = 0
    measure = arb(q)
    for z, _ in roots:
        modulus = abs(z)
        if modulus > 1:
            measure *= modulus
            real += z.imag.is_zero()
            pairs += z.imag > 0
        elif modulus < 1:
            inside += 1
        else:
            reciprocal_conjugate = 1/z.conjugate()
            check([w for w, _ in roots if w.overlaps(reciprocal_conjugate)] == [z],
                  "neutral root not identified")
            neutral += 1
    check((real, pairs, inside, neutral) == expected, "root counts")
    check(millionths < 10**6*measure < millionths+1, "full Mahler enclosure")
    print(f"q={q} p={p} u={u} v={v} A={a} B={b} counts={expected} "
          f"full measure in millionths=({millionths},{millionths+1})")


def limiting_root():
    scale = 10**20
    c = acb(arb(216276804596468400946)/scale, arb(45323287145292226215)/scale)
    radius = arb(1)/10**17
    imaginary = acb(0, 1)
    value = imaginary*(2-c)*c.exp()-(2+c)
    derivative = imaginary*(1-c)*c.exp()-1
    check(abs(value) < arb(1)/10**18 and abs(derivative) > 10, "center estimates")
    check((abs(c)+radius)*(c.real+radius).exp() < 30, "second derivative bound")
    check(abs(value)+15*radius**2 < abs(derivative)*radius, "Rouche comparison")
    check(arb(43255360919)/10**10 < 2*(c.real-radius)
          and 2*(c.real+radius) < arb(43255360920)/10**10, "limiting coefficient")
    print("short-square limit: 4.3255360919 < C_2 < 4.3255360920")


if __name__ == "__main__":
    ctx.prec = 192
    original_row(73, -77, 2, 75, 1, (0, 1, 2, 72), 77335023)
    original_row(15, 77, 31, 46, 1, (1, 15, 31, 14), 77273232)
    limiting_root()
