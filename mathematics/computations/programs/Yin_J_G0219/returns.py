"""Exact two-row tests on the Salem table and binomials of comparable degree."""

from collections import Counter
import csv
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
from tempfile import NamedTemporaryFile

from flint import fmpz_mat, nmod_mat, nmod_poly


GROUP = Path(__file__).resolve().parent
TABLE = GROUP.parents[2] / "literature" / "pdf" / "Mos26b" / "SalemList.txt"
OUTPUT = GROUP.parents[1] / "outputs" / GROUP.name / "returns.tsv"
PRIMES = (2, 3, 5, 7, 11, 13)
INPUTS = (3, 5, 7)


def salem_table():
    lines = TABLE.read_text(encoding="utf-8").splitlines()
    header = "Rank d Salem number Coefficients".split()
    start = next(i+1 for i, line in enumerate(lines) if line.split() == header)
    table = []
    for line in lines[start:]:
        if line.strip():
            rank, degree, _, *half = line.split()
            half = list(map(int, half))
            poly = tuple(half + half[-2::-1])
            if int(rank) != len(table)+1 or len(poly) != int(degree)+1 or poly[-1] != 1:
                raise ValueError(f"Bad coefficient list at rank {rank}")
            table.append(poly)
    if len(table) != 72 or table[0] != (1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1):
        raise ValueError("Expected the June 2026 list starting at Lehmer's number")
    return table


def residues(poly, bound):
    """Rows for 1, Z, ..., Z**bound modulo a monic polynomial, low coefficient first."""
    v = [1] + [0]*(len(poly)-2)
    result = [v]
    for _ in range(bound):
        v = [a-v[-1]*b for a, b in zip([0]+v[:-1], poly)]
        result.append(v)
    return result


def support(q, j, length):
    return [q*i+r for i in range(length+1) for r in (0, j)]


def first_failure(rows):
    """First dependent row, indexed from zero. The initial row is nonzero."""
    low, high = 1, len(rows)
    while high-low > 1:
        k = (high+low)//2
        if fmpz_mat(rows[:k]).rank() == k:
            low = k
        else:
            high = k
    if fmpz_mat(rows[:low]).rank() != low or fmpz_mat(rows[:high]).rank() != low:
        raise ArithmeticError("Prefix rank check failed")
    return low


def full_modulus(rows):
    """Largest product allowing primitive local kernels, or 0 for no finite bound."""
    n = len(rows)
    if n > len(rows[0]):
        return 0
    smith = fmpz_mat(rows).snf()
    return int(smith[n-1, n-1])


@lru_cache(maxsize=32)
def divisors(poly, p):
    f = nmod_poly(list(poly), p)
    data = [nmod_poly([1], p)]
    for factor, exponent in f.factor()[1]:
        data = [a * factor**i for a in data for i in range(exponent+1)]
    return sorted(data, key=lambda a: -a.degree())


def largest_gcd(poly, p, exps, modulus):
    """Test all monic divisors in descending degree, including repeated factors."""
    d = len(poly)-1
    if modulus % p == 0:
        return d
    for divisor in divisors(poly, p):
        e = divisor.degree()
        if e == d:
            continue
        if e < len(exps):
            return e
        z = nmod_poly([0, 1], p)
        vectors = [((z**k) % divisor).coeffs() for k in exps]
        matrix = nmod_mat([list(map(int, v)) + [0]*(e-len(v)) for v in vectors], p)
        if matrix.rank() < len(exps):
            return e
    raise ArithmeticError("No divisor passed")


def binomial_check(d, q, j, n, width, length, modulus):
    """Residue-class formulas independent of row operations."""
    assert gcd(d, q) == 1
    v = (-(pow(d, -1, q)*j)) % q
    a = (v*d+j)//q
    assert (n, width) == (min(a, d-a), min(v, q-v)*d)
    expected = 0 if n <= length else 2**((length*q+j)//d)
    assert modulus == expected


def test_poly(poly, q, rank):
    d = len(poly)-1
    length = min(isqrt(d), (d-1)//4)
    rv = residues(poly, q*(d-1))
    assert fmpz_mat(rv[::q]).rank() == d
    ends = {}
    for j in range(1, q):
        exps = support(q, j, d//2)
        ends[j] = exps[first_failure([rv[k] for k in exps])]
    widths = {j: min(ends[j], ends[q-j]) for j in ends}
    delta = sum(widths.values()) - d*(q*q//4)
    assert delta >= 0
    records = []
    for j, width in widths.items():
        n = ends[j]//q
        exps = support(q, j, length)
        rows = [rv[k] for k in exps]
        modulus = full_modulus(rows)
        assert (n <= length) == (modulus == 0)
        if rank == 0:
            binomial_check(d, q, j, n, width, length, modulus)
            assert delta == 0
        partial = []
        for p in PRIMES:
            reduced = nmod_mat([[x % p for x in v] for v in rows], p)
            assert (modulus % p == 0) == (reduced.rank() < len(rows))
            partial.append(largest_gcd(poly, p, exps, modulus))
        records.append([rank, d, q, j, n, width, delta, length, modulus, *partial])
    return records


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    table = salem_table()
    results = []
    for q in INPUTS:
        controls = sorted({d if d % q else d+2 for d in (len(f)-1 for f in table)})
        for d in controls:
            results.extend(test_poly((-2,) + (0,)*(d-1) + (1,), q, 0))
        for rank, poly in enumerate(table, 1):
            results.extend(test_poly(poly, q, rank))
        for is_salem in (True, False):
            selected = [r for r in results if r[2] == q and bool(r[0]) == is_salem]
            print(q, "Salem" if is_salem else "binomial", len(selected),
                  "Q (0 denotes unbounded)", sorted(Counter(r[8] for r in selected).items()),
                  "Delta=0 inputs", sum(r[3] == 1 and r[6] == 0 for r in selected))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", dir=OUTPUT.parent, newline="", encoding="utf-8",
                            delete=False) as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["rank", "d", "q", "j", "n", "qe", "Delta", "l", "Q",
                         *(f"gcd{p}" for p in PRIMES)])
        writer.writerows(results)
    Path(handle.name).replace(OUTPUT)


if __name__ == "__main__":
    main()
