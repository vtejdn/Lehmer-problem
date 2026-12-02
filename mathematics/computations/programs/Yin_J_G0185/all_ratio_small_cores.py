"""Classify rational signed sections on all Mos26 primitive cores through degree 44."""

from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path

from flint import arb, ctx, fmpz_poly


TABLE = Path(__file__).resolve().parents[3] / "literature/pdf/Mos26/AllSmallMeasures_200.txt"
X = fmpz_poly([0, 1])
MODULUS = 1_000_000_007
INITIAL = 10**85


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def table_rows():
    for line, text in enumerate(TABLE.read_text(encoding="utf-8").splitlines(), 1):
        pieces = text.split()
        if len(pieces) < 4 or not pieces[0].isdigit() or "." not in pieces[1]:
            continue
        degree = int(pieces[0])
        half = list(map(int, pieces[3:]))
        require(len(half) == degree//2+1 and half[0] == 1, "invalid reciprocal input")
        yield line, fmpz_poly(half+half[-2::-1])


def convergent(angle, threshold, bits):
    scale = 2**bits
    dyadic = (angle*scale).floor().unique_fmpz()
    require(dyadic is not None, "ambiguous continued-fraction input")
    top, bottom = int(dyadic), scale
    prev_p, p = 0, 1
    prev_q, q = 1, 0
    while bottom:
        a, rem = divmod(top, bottom)
        top, bottom = bottom, rem
        prev_p, p = p, a*p+prev_p
        prev_q, q = q, a*q+prev_q
        if q > threshold:
            require(gcd(p, q) == 1, "convergent not reduced")
            return p, q
    raise ArithmeticError("continued fraction terminated early")


def log_upper(value, log_radius):
    """Round an upper bound upwards, allowing one extra integer."""
    bound = (value.log()/log_radius).upper().ceil().unique_fmpz()
    require(bound is not None, "upper logarithmic cutoff")
    return max(0, int(bound))


def homogeneous(angle, previous, constant, log_radius, bits):
    p, q = convergent(angle, 4*previous, bits)
    require(2*previous*abs(q*angle-p) < 1, "error in homogeneous approximant")
    return log_upper(arb(2*q*constant), log_radius)


def distance(t):
    a = t.floor().unique_fmpz()
    require(a is not None, "uncertain nearest-integer interval")
    return (t-a).min(a+1-t)


def choose_points(polynomial):
    roots = polynomial.complex_roots()
    require(len(roots) == polynomial.degree() and all(m == 1 for _, m in roots),
            "incomplete root isolation")
    neutral = [z for z, _ in roots if z.imag > 0 and abs(z).contains(1)]
    require(neutral, "no neutral conjugate")
    mu = max(neutral, key=lambda z: float(z.imag))
    require([z for z, _ in roots if z.overlaps(1/mu.conjugate())] == [mu],
            "reciprocal conjugate is not isolated in the same ball")
    exterior = [z for z, _ in roots if z.imag > 0 and 100*abs(z) > 101]
    if exterior:
        return polynomial, max(exterior, key=lambda z: float(abs(z))), mu, False
    real = [z for z, _ in roots if z.imag.is_zero() and 100*abs(z) > 101]
    require(real, "no certified exterior above 1.01")
    anchor = max(real, key=lambda z: float(abs(z)))
    if anchor.real < 0:
        return polynomial(-X), -anchor, -mu.conjugate(), True
    return polynomial, anchor, mu, True


def nonreal_limits(z, mu, log_radius):
    gamma, eta = mu.arg()/arb.pi(), z.arg()/arb.pi()
    p, q = convergent(eta, 4*INITIAL, 720)
    require(2*INITIAL*abs(q*eta-p) < 1, "rational argument is not excluded")
    # This first U does not yet use an upper bound for U itself.
    u0 = homogeneous(gamma, INITIAL, 200, log_radius, 720)
    n0 = homogeneous(eta, u0, 2, log_radius, 320)
    umax = homogeneous(gamma, n0, 200, log_radius, 320)
    for u in range(1, umax+1):
        delta = distance(u*eta)
        require(delta > 0, "zero exterior phase")
        nmax = min(n0, log_upper(1+1/delta, log_radius))
        yield u, u+nmax


def real_limits(x, mu, log_radius):
    pi = arb.pi()
    gamma = mu.arg()/pi
    u0 = homogeneous(gamma, INITIAL, 12000, log_radius, 1200)
    p, q = convergent(gamma, 10**138, 1200)
    require(INITIAL*abs(q*gamma-p) < arb(1)/10**12, "inhomogeneous approximant")
    shifts = []
    for u in range(1, u0+1):
        z = mu**u
        den = x**u-z.real
        require(den > 0, "phase branch")
        shift = 2*(z.imag/den).atan()/pi
        require(distance(q*shift) > arb(1)/10**9, "first inhomogeneous separation")
        shifts.append(shift)
    v0 = log_upper(arb(6*10**15*q), log_radius)
    umax = min(u0, homogeneous(gamma, v0, 12000, log_radius, 320))
    p2, q2 = convergent(gamma, 10**16*v0, 400)
    qerror = v0*abs(q2*gamma-p2)
    for u in range(1, umax+1):
        lower = distance(q2*shifts[u-1])-qerror
        vmax = v0
        if lower > 0:
            vmax = min(vmax, log_upper(arb(3*10**6*q2)/lower, log_radius))
        yield u, vmax


def projections(f, stop, base):
    """Apply one F_p-linear form on the power-basis coordinates of successive powers."""
    d = f.degree()
    coefficients = list(map(int, f.coeffs()[:-1]))
    values = [pow(base, j, MODULUS) for j in range(d)]
    for i in range(stop+1-d):
        values.append(-sum(c*v for c, v in zip(coefficients, values[i:i+d])) % MODULUS)
    return values


def exact_ratio(f, u, v, sign):
    a = (X**u) % f
    b = (X**v) % f
    numerator = ((a*b) % f)-sign
    denominator = b-sign*a
    pivot = next(i for i in range(f.degree()) if denominator[i])
    if denominator[pivot]*numerator == numerator[pivot]*denominator:
        return Fraction(int(numerator[pivot]), int(denominator[pivot]))
    return None


def enumerate_row(f, limits):
    relevant = [(u, vmax) for u, vmax in limits if vmax >= max(u+1, f.degree()-u)]
    if not relevant:
        return 0, 0, []
    stop = max(u+v for u, v in relevant)
    aa, bb = (projections(f, stop, base) for base in (37, 53))
    count = survivors = 0
    hits = []
    for u, vmax in relevant:
        au, bu = aa[u], bb[u]
        for v in range(max(u+1, f.degree()-u), vmax+1):
            av, bv = aa[v], bb[v]
            aw, bw = aa[u+v], bb[u+v]
            count += 2
            for sign in (-1, 1):
                if ((aw-sign)*(bv-sign*bu)-(bw-sign)*(av-sign*au)) % MODULUS:
                    continue
                survivors += 1
                ratio = exact_ratio(f, u, v, sign)
                if ratio is not None:
                    hits.append((u, v, sign, ratio))
    return count, survivors, hits


def certify_signature(f):
    roots = f.complex_roots()
    require(len(roots) == f.degree() and all(m == 1 for _, m in roots), "root count")
    outside = []
    measure = arb(1)
    for z, _ in roots:
        modulus = abs(z)
        if modulus > 1:
            measure *= modulus
            outside.append(z)
        elif not modulus < 1:
            overlaps = [w for w, _ in roots if w.overlaps(1/z.conjugate())]
            require(overlaps == [z], "neutral root not certified")
    real = sum(z.imag.is_zero() for z in outside)
    pairs = sum(z.imag > 0 for z in outside)
    require(real+2*pairs == len(outside), "conjugate pairs")
    return real, pairs, measure


def positive_witnesses():
    ctx.prec = 896
    small = X**8-X**5+X**4-X**3+1
    middle = X**8-X**7+X**6+X**4+X**2-X+1
    third = X**8-X**7+X**6-X**4+X**2-X+1
    first_parent = X**17+2*X**13+2*X**4+1
    second_parent = X**41+3*X**34+3*X**7+1
    require(first_parent == (X+1)*small*middle, "degree-17 factorization")
    complement, remainder = divmod(second_parent, (X+1)*third)
    require(not remainder and complement.degree() == 32, "degree-41 factorization")
    for f, u, v, ratio, lower, local_roots in (
        (small, 4, 13, -2, 1367222, ((31, 10), (47, 35))),
        (middle, 4, 13, -2, 1487487, ((17, 11), (47, 20))),
        (third, 7, 34, -3, 1370086, ((23, 13), (29, 18))),
    ):
        require(f.factor()[1] == [(f, 1)], "degree-eight witness not irreducible")
        real, pairs, measure = certify_signature(f)
        require((real, pairs) == (0, 1) and lower < 10**6*measure < lower+1,
                "degree-eight signature or Mahler interval")
        oriented, z, mu, real_anchor = choose_points(f)
        require(oriented == f and not real_anchor, "witness orientation")
        tested, survivors, hits = enumerate_row(f, nonreal_limits(z, mu, abs(z).log()))
        require(hits == [(u, v, -1, Fraction(ratio))], "witness incidence list")
        for prime, residue in local_roots:
            require(f(residue) % prime == 0 and f.derivative()(residue) % prime != 0,
                    "simple degree-one residue")
        require(gcd(local_roots[0][0]-1, local_roots[1][0]-1) == 2, "torsion gcd")
        print("degree-eight witness", lower, tested, survivors, hits)
    require(complement.factor()[1] == [(complement, 1)], "degree-32 irreducibility")
    real, pairs, _ = certify_signature(complement)
    require((real, pairs) == (1, 2), "degree-32 exterior roots")
    print("degree-32 complement: one real exterior and two nonreal exterior pairs")


def main():
    classes = Counter()
    count = survivors = 0
    hits = []
    higher = {}
    witness_lines = {1115: 46, 1223: 48, 1304: 50, 1381: 52, 1448: 54}
    for line, source in table_rows():
        if source.degree() > 44:
            if line in witness_lines:
                ctx.prec = 128
                require(source.degree() == witness_lines[line], "higher minimum degree")
                measure = arb(1)
                for root, multiplicity in source.complex_roots():
                    measure *= arb(1).max(abs(root))**multiplicity
                lower = arb(123074)/100000
                higher[line] = measure
                if line == 1115:
                    require(lower < measure < arb(123075)/100000, "degree-46 minimum")
                else:
                    require(measure > arb(1231)/1000, "other higher minimum")
            continue
        try:
            require(source.factor()[1] == [(source, 1)], "source is not irreducible")
            ctx.prec = 896
            f, z, mu, real = choose_points(source)
            if real:
                ctx.prec = 1536
                f, z, mu, real = choose_points(source)
                limits = real_limits(z.real, mu, z.real.log())
            else:
                radius = abs(z)
                limits = nonreal_limits(z, mu, radius.log())
            c, s, rows = enumerate_row(f, limits)
        except Exception as error:
            raise RuntimeError(f"Mos26 line {line}") from error
        count += c
        survivors += s
        classes["real" if real else "nonreal"] += 1
        for row in rows:
            hits.append((line, *row))
        if sum(classes.values()) % 200 == 0:
            print("processed", sum(classes.values()), flush=True)
    print("anchor counts", dict(classes), "signed tests", count, "modular survivors", survivors)
    print("actual incidences on the oriented inputs", hits)
    require(classes == {"real": 53, "nonreal": 891}, "catalogue coverage")
    require(hits == [(152, 3, 14, -1, Fraction(2))], "unexpected rational incidences")
    require(higher.keys() == witness_lines.keys(), "missing higher minimum")
    seed = X**8-X**5-X**4-X**3+1
    for g in range(1, 6):
        for sign in (-1, 1):
            lifted = seed(sign*X**g)
            require(lifted.factor()[1] == [(lifted, 1)], "reducible restored polynomial")
    print("verified five higher degree minima and ten signed substitutions")
    positive_witnesses()


if __name__ == "__main__":
    main()
