"""Recompute the initial terms in weights, then divide by the individual factors."""

from fractions import Fraction


INITIAL = [
    0, 0, 112, 400, 176, 48, 0, 192, 224, 256,
    112, 112, 368, 432, 160, 384, 288, 288, 240, 176,
    208, 48, 288, 96, 352, 160, 16, 368, 272, 336,
    160, 160, 192, 160, 144, 208, 336, 80, 64, 224,
]
LAST_ZEROS = [
    0, 1, 6, 185, 190, 191, 193, 198, 287, 297,
    374, 383, 385, 390, 439, 464, 566, 575, 631, 656,
    727, 752, 758, 823, 848, 857, 862, 879, 904, 950,
    969, 1015, 1040, 1057, 1062, 1071, 1096, 1161, 1167, 1192,
    1263, 1288, 1344, 1353, 1455, 1480, 1529, 1534, 1536, 1545,
    1622, 1632, 1721, 1726, 1728, 1729, 1734, 1913, 1918, 1919,
]
PERIODS_AND_COUNTS = [(1, 1), (8, 4), (48, 12), (96, 12), (960, 60), (1920, 60)]


def initial_terms():
    elementary = [{0: 1}] + [{} for _ in range(8)]
    for b in range(40):
        if b:
            for j in range(8, 0, -1):
                for i, count in elementary[j - 1].items():
                    elementary[j][i + b] = elementary[j].get(i + b, 0) + count
        series = [{0: 1}]
        for j in range(1, 9):
            terms = {}
            for s, count in elementary[j].items():
                for a in range(1 - s, s):
                    signed = count if (j + s - 1 - a) % 2 == 0 else -count
                    terms[a] = terms.get(a, 0) + signed
            series.append(terms)
        derivative = [{}]
        total = Fraction()
        for m in range(1, 9):
            part = {a: m * v for a, v in series[m].items()}
            for j in range(1, m):
                for a, x in derivative[j].items():
                    if x:
                        for c, y in series[m - j].items():
                            part[a + c] = part.get(a + c, 0) - x * y
            derivative.append(part)
            total += Fraction(2**m * part.get(0, 0), m)
        yield total.numerator * pow(total.denominator, -1, 512) % 512


def check():
    data = list(initial_terms())
    if data != INITIAL:
        raise ArithmeticError(("initial terms disagree", data))
    factors = [(1, 1)] * 4 + [(j, -1) for j in range(8, 0, -1)]
    for j, sign in factors:
        for i in range(39, j - 1, -1):
            data[i] += sign * data[i - j]
    data.extend([0] * 1920)
    for j, sign in factors:
        for i in range(j, len(data)):
            data[i] -= sign * data[i - j]
    if [v % 512 for v in data[-40:]] != INITIAL:
        raise ArithmeticError("period bound failed")
    for h, (period, count) in enumerate(PERIODS_AND_COUNTS, 4):
        cycle = [v % (2**h) for v in data[:1920]]
        for j in range(1, 1921):
            if cycle[j:] + cycle[:j] == cycle:
                break
        zeros = [i for i in range(j) if not cycle[i]]
        if (j, len(zeros)) != (period, count):
            raise ArithmeticError(("cycle disagreement", h, j, len(zeros)))
        if h == 9 and zeros != LAST_ZEROS:
            raise ArithmeticError(("last residues disagree", zeros))
        print("checked", h, j, len(zeros), zeros)


if __name__ == "__main__":
    check()
