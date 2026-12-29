"""Exhaust scalar and two-block restrictions for the four golden ratio values."""

from math import gcd

from flint import arb, arb_series, ctx

from branch import coefficients, require


BLOCK = 25
START = 65
CUTOFF = 8600
RELAX = arb(3)  # Divide by 100 after setting the working precision.


def floor_upper(x):
    require(x.is_finite(), "finite endpoint")
    return int(x.upper().floor().unique_fmpz())


def candidates(g, q, prefix):
    """Next integer in U for the Schur test on U*g(x^q U^2)."""
    k = len(prefix)
    u = arb_series(prefix, k+1)
    xq = arb_series([0]*q+[1], k+1)
    y = u*g[0] if k < q else u*g(xq*u*u)
    require(y.prec >= k+1, "composition")
    slope = g[0]
    for j in range(k, 0, -1):
        a = y[0]
        if abs(a) > 1:
            return []
        den = 1-a*a
        require(den > 0, "earlier Schur constant")
        slope /= den
        y = arb_series([y[i] for i in range(1, j+1)], j)/(1-a*y)
        require(y.prec >= j, "recursion")
    require(slope > 0, "positive Schur slope")
    return range(-floor_upper((1+y[0])/slope), 1+floor_upper((1-y[0])/slope))


def scalar(g, count, v=1, q=1, p=None):
    rows = [[v]]
    for k in range(1, count):
        permitted = p is None or any((k-b*p) % q == 0 for b in range(k//p+1))
        rows = [r+[a] for r in rows for a in candidates(g, q, r)
                if (permitted or a == 0) and (k != p or abs(a) == 1)]
        if not rows:
            return k, []
    return count-1, rows


def pivot(p, b, sign, k):
    """Last Schur complement of P + sign * B * reversal, with h_k set to 0."""
    rows = []
    for i in range(k+1):
        row = []
        for j in range(i+1):
            t = p[i][j]
            if i+j >= k:
                t += sign*b[i+j-k]
            other = row if j == i else rows[j]
            t -= sum(row[d]*other[d]*rows[d][d] for d in range(j))
            if i > j:
                row.append(t/rows[j][j])
            elif i == k:
                return t
            elif t < 0:
                return None
            else:
                require(t > 0, "earlier pivot")
                row.append(t)
        rows.append(row)


def block(diag, scale, fixed, slack=0, positive=True):
    """Test B=Toeplitz(fixed + scale * H) for an unknown integer series H."""
    n = len(diag)
    p = []
    for i in range(n):
        p.append([arb(1+slack if i == j else 0)
                  - sum(diag[i-l]*diag[j-l] for l in range(j+1))
                  for j in range(i+1)])
    require(scale[0] > 0, "positive block slope")
    rows = [[]]
    for k in range(n):
        keep = []
        for h in rows:
            b = [fixed[j]+sum(scale[j-l]*h[l] for l in range(min(j+1, k)))
                 for j in range(k+1)]
            a, c = [pivot(p, b, s, k) for s in (1, -1)]
            if a is None or c is None:
                continue
            lo, hi = -floor_upper(a/scale[0]), floor_upper(c/scale[0])
            if positive and k == 0:
                lo = max(lo, 1)
            keep.extend(h+[m] for m in range(lo, hi+1))
        rows = keep
        if not rows:
            return k, []
    return n-1, rows


def derivative_block(g, coeffs, slack=0):
    n = len(coeffs)
    u = arb_series(coeffs, n)
    w = arb_series([0, 1], n)*u*u
    j = g(w)
    diag = j*u
    scale = j+2*w*g.derivative()(w)
    require(min(diag.prec, scale.prec) >= n, "derivative series")
    return block([diag[k] for k in range(n)], [scale[k] for k in range(n)],
                 [arb(0)]*n, slack)


def elimination(result):
    k, rows = result
    require(not rows, "a prefix survives")
    return k


def check_model(model, g):
    k, rows = scalar(g, 78)
    matching = [next((i for i, t in enumerate(r) if t != (-1)**i), len(r))
                for r in rows]
    print("Ordinary prefixes:", k+1, len(rows), min(matching))
    require(min(matching) >= START, "early departure")
    slack = RELAX/100
    # The univalent map has area at most pi. Debit its first 600 odd terms.
    bound = sum((2*i+1)*v*v for i, v in enumerate(model[:600]))
    require(bound > arb(2)/5, "partial area")
    require(BLOCK*(1-arb(2)/5) < slack**2*(2*(CUTOFF-BLOCK+1)+1),
            "area tail")
    squares = [v*v for v in model]
    for k in range(START, CUTOFF):
        sq = sum((BLOCK-abs(i))*squares[k+i] for i in range(1-BLOCK, BLOCK))
        require(sq < slack**2, "model block")
    print("Model block bound below 3/100 from", START, "with tail from", CUTOFF)
    u = [(-1)**i for i in range(BLOCK)]
    print("Later departure eliminated at", elimination(derivative_block(g, u, slack)))


def check_fractions(g):
    k, rows = scalar(g, 14)
    require(k == 13 and rows, "missing scalar prefixes")
    levels = [elimination(derivative_block(g, u)) for u in rows]
    print("Large numerator:", len(rows), "prefixes, last index", max(levels))

    # Integer coefficients on multiples of p up to, but excluding, qp.
    const = arb_series([g[0]])
    rows = [[1, 1]]
    for k in range(2, 6):
        rows = [r+[a] for r in rows for a in candidates(const, 1, r)]
    print("Initial six integers:", rows)
    require(rows == [[1, 1, 0, 0, 0, 0]], "six integers")
    first = [g[0], g[0], arb(0), arb(0)]
    slope = [g[0], arb(0), arb(0), arb(0)]
    fixed = [g[1]*i for i in (1, 3, 3, 1)]
    print("Large denominator eliminated at",
          elimination(block(first, slope, fixed, positive=False)))

    for q in (3, 5):
        cases = [(p, elimination(scalar(g, 40, q=q, p=p)))
                 for p in range(1, 14) if gcd(p, q) == 1]
        print("Denominator", q, "numerator and last index:", cases)


def main():
    ctx.prec = 512
    model, g = coefficients(CUTOFF+BLOCK, 80)
    require(1/g[0] < arb(2043)/1000, "covering radius")
    print("Covering radius below 2043/1000")
    print("Derivative two eliminated at", elimination(scalar(g, 6, 2)))
    check_fractions(g)
    check_model(model, g)


if __name__ == "__main__":
    main()
