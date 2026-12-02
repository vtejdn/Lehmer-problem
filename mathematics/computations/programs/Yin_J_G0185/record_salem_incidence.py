"""Certify all rational signed sections through the two stated Salem records."""

from fractions import Fraction
from math import gcd

from flint import arb, ctx, fmpz_poly


X = fmpz_poly([0, 1])
SHORT_LIMIT = 1150
LONG_LIMIT = 2700
INITIAL_LIMIT = 10**65


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def convergent(angle, threshold):
    """Choose a fraction from a dyadic truncation. Test its error on the actual ball later."""
    scale = 2**1700
    truncated = (angle * scale).floor().unique_fmpz()
    check(truncated is not None, "unable to isolate the dyadic truncation")
    top, bottom = int(truncated), scale
    previous_p, p = 0, 1
    previous_q, q = 1, 0
    while bottom:
        digit, remainder = divmod(top, bottom)
        top, bottom = bottom, remainder
        previous_p, p = p, digit * p + previous_p
        previous_q, q = q, digit * q + previous_q
        if q > threshold:
            return p, q
    raise ArithmeticError("no sufficiently large convergent")


def exact_floor(ball):
    result = ball.floor().unique_fmpz()
    check(result is not None, "ambiguous integer part")
    return int(result)


def certify_angles(minimum):
    roots = minimum.complex_roots()
    check(sum(mult for _, mult in roots) == minimum.degree(), "incomplete root isolation")
    exteriors = [r for r, mult in roots if mult == 1 and r.imag.is_zero() and r.real > 1]
    neutrals = [r for r, mult in roots if mult == 1 and r.imag > 0 and 0 < r.real < arb(1)/2]
    check(len(exteriors) == len(neutrals) == 1, "root selection")
    x, mu = exteriors[0].real, neutrals[0]
    check(6*x > 7 and x < 2, "exterior interval")
    inverse_conjugate = 1/mu.conjugate()
    check([r for r, _ in roots if r.overlaps(inverse_conjugate)] == [mu],
          "unit-circle conjugate not isolated from its reciprocal conjugate")
    pi = arb.pi()
    gamma = mu.arg()/pi
    p0, q0 = convergent(gamma, 10**68)
    p1, q1 = convergent(gamma, 10**155)
    check(gcd(p0, q0) == 1 and q0 > INITIAL_LIMIT, "first denominator")
    check(abs(q0*gamma - p0)*10**67 < 1, "homogeneous error")
    check(abs(q1*gamma - p1)*10**150 < 1, "inhomogeneous error")
    check(110*q0*6**SHORT_LIMIT < 7**SHORT_LIMIT, "short cutoff")
    check(14_300_000*q1*6**LONG_LIMIT < 7**LONG_LIMIT, "long cutoff")

    least = None
    for u in range(1, SHORT_LIMIT + 1):
        z = mu**u
        denominator = x**u-z.real
        check(denominator > 0, "arctangent branch")
        shift = (z.imag/denominator).atan()*2/pi
        t = q1*shift
        a = exact_floor(t)
        distance = (t-a).min(a+1-t)
        check(distance*10_000 > 1, f"nearest integer at u={u}")
        candidate = exact_floor(distance*10**6), u
        if least is None or candidate < least:
            least = candidate
    print(f"denominator digits {len(str(q0))}, {len(str(q1))}; "
          f"least distance in millionths {least[0]} at U={least[1]}")


def enumerate_sections(minimum, modulus, first, second):
    for residue in (first, second):
        check(minimum(residue) % modulus == 0, "modular root")
    check(gcd(first-second, modulus) == 1, "indistinguishable test roots")
    stop = SHORT_LIMIT + LONG_LIMIT
    one = [pow(first, i, modulus) for i in range(stop+1)]
    two = [pow(second, i, modulus) for i in range(stop+1)]
    powers = [fmpz_poly([1])]
    for _ in range(stop):
        powers.append((X*powers[-1]) % minimum)
    survivors, hits = [], []
    for u in range(1, SHORT_LIMIT+1):
        a, b = one[u], two[u]
        for v in range(u+1, LONG_LIMIT+1):
            c, d = one[v], two[v]
            e, f = one[u+v], two[u+v]
            for sign in (-1, 1):
                minor = (e-sign)*(d-sign*b) - (f-sign)*(c-sign*a)
                if minor % modulus:
                    continue
                survivors.append((u, v, sign))
                numerator = powers[u+v]-sign
                denominator = powers[v]-sign*powers[u]
                pivot = next(i for i in range(minimum.degree()) if denominator[i])
                if numerator*denominator[pivot] == denominator*numerator[pivot]:
                    ratio = Fraction(int(numerator[pivot]), int(denominator[pivot]))
                    hits.append((u, v, sign, ratio))
    print("modular survivors", survivors)
    print("rational incidences", hits)
    return hits


def main():
    ctx.prec = 2048
    lehmer = X**10 + X**9 - X**7 - X**6 - X**5 - X**4 - X**3 + X + 1
    eight = X**8-X**5-X**4-X**3+1
    cases = (
        (lehmer, 1_000_039, 163021, 661264, []),
        (eight, 1_000_003, 107507, 455249, [(3, 14, -1, Fraction(2))]),
    )
    for minimum, modulus, first, second, expected in cases:
        print(f"degree {minimum.degree()}")
        certify_angles(minimum)
        result = enumerate_sections(minimum, modulus, first, second)
        check(result == expected, "unexpected final classification")


if __name__ == "__main__":
    main()
