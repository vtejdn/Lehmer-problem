"""Exact second order coefficient check for ten powers in the area inequality."""

from fractions import Fraction as Q
from math import comb


def series(a=0, b=0, c=0):
    return Q(a), Q(b), Q(c)


def add(*xs):
    return tuple(sum(col) for col in zip(*xs)) if xs else series()


def scale(a, x):
    return tuple(a * u for u in x)


def mul(*xs):
    result = series(1)
    for x in xs:
        result = tuple(sum(result[i] * x[j - i] for i in range(j + 1))
                       for j in range(3))
    return result


# A term indexed by (j,p) has exponent j+p*t, for t positive and small.
# Only these ten powers occur as inputs. The last two columns give v+w*t.
DATA = (
    (0,  2,  8,  0),
    (0,  4, -1,  0),
    (1, -1,  2, 27),
    (1,  1,  2,  0),
    (2, -4,  0, -4),
    (2, -2,  2, -2),
    (2,  0, -5,  0),
    (2,  2,  2,  0),
    (3, -1,  1, 13),
    (3,  1,  1,  0),
)


def check():
    # log coefficients -binom(i+j,i)^2 / (i+j+(j-i)*t)
    log_terms = {}
    for total in range(1, 7):
        for i in range(total + 1):
            b = total - 2 * i
            u = Q(b, total)
            log_terms[total, b] = scale(
                -Q(comb(total, i) ** 2, total), series(1, -u, u * u)
            )

    diagonal = series()
    parts = {}
    for j, p, v, w in DATA:
        H, y = series(j, p), series(v, w)
        diagonal = add(diagonal, mul(H, y, y))
        # Expand exp(H*log_terms) by multiplying successive powers / r!.
        power = {(0, 0): series(1)}
        for r in range(7):
            for (l, f), val in power.items():
                key = (j - l, p - f)
                parts[key] = add(parts.get(key, series()), mul(y, val))
            if r == 6:
                break
            nxt = {}
            for (l, f), val in power.items():
                for (i, b), coeff in log_terms.items():
                    if l + i <= 6:
                        key = (l + i, f + b)
                        term = scale(Q(1, r + 1), mul(H, val, coeff))
                        nxt[key] = add(nxt.get(key, series()), term)
            power = nxt

    blocks = [series() for _ in range(4)]
    for (j, p), val in sorted(parts.items()):
        if (j, p) > (0, 0):
            term = mul(series(j, p), val, parts.get((-j, -p), series()))
            blocks[j] = add(blocks[j], term)
    result = add(diagonal, *blocks)
    if result != series(0, 0, Q(-2, 5)):
        raise ArithmeticError(result)
    return (diagonal, *blocks, result)


if __name__ == "__main__":
    labels = ("diagonal", "block 0", "block 1", "block 2", "block 3", "total")
    for label, coeffs in zip(labels, check()):
        print(label, *(str(v) for v in coeffs))
