---
author: Yin
---

# The first unequal integral power trace and a reciprocal family with a long identical prefix

<a id="first-trace"></a>
## A factor of the first differing index

Let \(P\in\mathbb Z[X]\) be monic and reciprocal of even degree \(d\), with constant coefficient one and positive logarithmic Mahler measure.
This includes every monic irreducible reciprocal unit minimum of positive measure, since an odd-degree polynomial with \(X^dP(1/X)=P(X)\) is divisible by \(X+1\).
For a prime \(p\) and positive integer \(a\) write \(F=P_{[a]},\ G=P_{[pa]},\ J=1+v_p(a),\ L=p^J\), always using the full root lists.
Let \(t_n\) be the sum of the \(n\)-th powers of the roots of \(F\), and let \(r\) be the first positive index for which \(t_{pr}\ne t_r\).
Write \(H=\int\log\max(|F|,|G|)\,d\nu\), \(m=\lfloor d/2\rfloor\), and \(A(x)=2(\cosh x-1)\).
Let \(b_i\) be the positive logarithmic radii of the exterior roots of \(F\) with multiplicity, \(b=\max_i b_i\), and \(\mu=\sum_i b_i=m(F)\).
Then \(1\le r\le m\), and
\[
 \frac{t_{pr}-t_r}{r}\in L\mathbb Z\setminus\{0\},\qquad
 L\le4H+\frac1r\sum_i\{A(pr b_i)+A(r b_i)\}
 \le4H+(p+p^{-1})\mu\,\frac{A(prb)}{prb}.                    \tag{1}
\]
In particular, for each positive integer \(N\) satisfying
\[
 4H+\frac1N\sum_i\{A(pN b_i)+A(N b_i)\}< L                   \tag{2}
\]
the two traces agree at every index from one through \(N\).

Indeed \(m(G)=p\,m(F)>m(F)\) makes the two monic polynomials distinct.
The original root product is one since \(d\) is even and \(P(0)=1\).
The powered lists remain inverse-stable with product one, so the first \(m\) coefficients after the leading one determine both polynomials by reciprocity.
Newton's identities make the first \(r-1\) such coefficients equal when the corresponding power sums agree, and show at the first disagreement that
\[
 t_{pr}-t_r=-r\bigl([X^{d-r}]G-[X^{d-r}]F\bigr).
\]
The [integral coefficient congruence](Yin_C_G0911_v1.md#digits) makes this nonzero coefficient difference a multiple of \(L\).
The trace difference is therefore divisible by \(rL\), including the prime-to-\(p\) part of \(r\).
The [projected trace and radial correction](Yin_C_G0917_v3.md#trace) bound the left side in absolute value by \(4rH+\sum_i(A(pr b_i)+A(r b_i))\).
This proves the first inequality of (1).
The even series for \(A\) gives \(A(x/p)\le p^{-2}A(x)\), and convexity gives \(A(prb_i)\le(b_i/b)A(prb)\).
This yields the second inequality of (1).
For each \(b_i\), convexity and \(A(0)=0\) make \(A(nx)/n\) nondecreasing in \(n\) for \(x\ge0\).
Thus any first disagreement at or before \(N\) would contradict (2).
Equivalently, all coefficients of \(F,G\) at distances \(0,\ldots,N\) from either end agree whenever (2) holds.

<a id="cutoff"></a>
## What this cutoff says about a bounded window

For fixed \(p,v\) and \(0<\delta<1\), suppose \(4H\le(1-\delta)L\) and \(0<\mu\le v\).
For all sufficiently large \(L\), (1) forces
\[
                 prb\ \ge\ \log L+\log\log L-O_{p,v,\delta}(1). \tag{3}
\]
Indeed \(x=prb\) must tend to infinity because \(A(x)/x\) is bounded on every bounded positive interval and tends to zero at zero.
Using \(L-4H\ge\delta L\) and \(A(x)\le e^x\) gives \(x\ge\log L+\log x-O_{p,v,\delta}(1)\), first \(x\ge\log L-O_{p,v,\delta}(1)\), and then (3).
This is a necessary condition on the **first index** at which the exact traces differ.
For \(db\le C,\ \mu\le v\), the weaker bound obtained by substituting \(m\) for \(r\) in (1) gives \(H\ge L/4-O_{p,v,C}(1)\).
For a noncyclotomic irreducible seed of degree \(d>1\) with full power degree, however, the [Dimitrov house bound](../audits/literature/Smy08/Yin_U001.md#smy08-house) gives \(db=a d\log\operatorname{house}(P)\ge a\log2/4\).
At the [chosen exponents in a positive window](Yin_C_G0917_v3.md#interval) for seeds of vanishing measure, \(a\asymp L\).
There the conclusion about \(db\) alone gives no contradiction, and the [unconditional integral difference estimate](Yin_C_G0911_v7.md#difference) already gives \(H\ge\log L-\log2\).
The first-index divisibility and (2) retain information about exact integer coefficients before a mismatch.

<a id="long-prefix"></a>
## Irreducible units with a first difference arbitrarily close to half the degree

Fix \(p\) and any \(J\ge1\).
Put \(a=p^{J-1}\), \(M=pa\), and choose \(q=3\) if \(p\ne3\), \(q=7\) otherwise.
For \(n=q^k>M\), define
\[
 P_n(X)=(X^n-1)^2-qX^n(3+X^M+X^{-M}).
\]
This reciprocal unit polynomial has degree \(d=2n\), is irreducible, and each positive power of any of its roots retains degree \(d\).
For \(F=(P_n)_{[a]},G=(P_n)_{[pa]}\) the first differing power trace occurs at exactly
\[
                          r=n-M=\frac d2-p^J.                  \tag{4}
\]
Thus at any prescribed depth \(J\), no degree-independent prefix, or prefix of length at most \(cd\) for a fixed \(c<1/2\), distinguishes all these distinct irreducible power minima in unbounded degrees.

Reduction modulo \(q\) gives \(P_n(X)\equiv(X-1)^{2n}\), while \(P_n(1)=-5q\) has valuation one at \(q\).
Hence \(P_n(X+1)\) is Eisenstein.
To check full power degree, the root equation is
\[
            X^n+X^{-n}=2+3q+q(X^M+X^{-M}).
\]
There is a unique \(t_0>0\) satisfying \(2\cosh(nt_0)=2+3q+2q\cosh(Mt_0)\), since the ratio of the right side to \(2\cosh(nt)\) decreases from a value greater than one to zero.
For \(X=e^{t+i\phi}\), \(t>0\), normalize the real and imaginary coordinates by \(2\cosh(nt)\) and \(2\sinh(nt)\).
The left side has Euclidean norm one and the norm of \(X^M+X^{-M}\) in these coordinates is at most \(\cosh(Mt)/\cosh(nt)\), since \(\tanh(Mt)<\tanh(nt)\).
Thus \(t\le t_0\).
Equality requires \(\sin(M\phi)=0\) and alignment with the positive constant \(2+3q\), which gives \(e^{iM\phi}=1\).
The left side then also attains its positive real maximum, so \(e^{in\phi}=1\).
Because \(\gcd(n,M)=1\), equality occurs only at \(X=e^{t_0}\), which is indeed a root.
This uses the [ellipse comparison and singleton fiber argument](Yin_C_G0915_v2.md#full-powers) with frequencies \(M,n\).
The unique maximum-modulus root of this irreducible polynomial has a singleton fiber under every power and Galois transitivity gives the same fiber size for every conjugate.

Put \(h=n-M\), and let \(T_j\) denote the \(j\)-th power trace of the roots of \(P_n\).
For every divisor \(b_0\) of \(M\) one has
\[
       T_{b_0 i}=0\quad(1\le i<h),\qquad T_{b_0h}=h q^{b_0}.  \tag{5}
\]
In fact \(\sum_{j\ge1}T_j X^j/j=-\log P_n(X)\) as formal series, by reciprocity and constant term one.
In \(1-P_n\) the exponents \(n-M,n,n+M\) are assigned weight one and \(2n\) is assigned weight two.
Every monomial in the formal expansion \(-\log P_n=\sum_{k\ge1}(1-P_n)^k/k\) has exponent congruent to \(n\) times its total weight modulo \(M\), and exponent at least \(h\) times that weight.
For an exponent divisible by \(b_0\), coprimality gives a positive weight divisible by \(b_0\).
No such exponent lies below \(b_0h\), and equality forces exactly \(b_0\) copies of the \(qX^h\) term.
This proves (5), including the factor \(h\) from the logarithmic coefficient.
Taking \(b_0=a,pa\) proves (4), with trace difference \(h(q^{pa}-q^a)\) at the first mismatch.

<a id="example-range"></a>
## Size of the example and its limitation

The [indexed five-term coefficient bound](Yin_C_G0912_v2.md#centered-logs), applied to the middle coefficient, and the sum of absolute coefficients give
\[
       \log((2+3q)/6)\le m(P_n)\le\log(4+5q).
\]
The lower endpoint is strictly positive.
For the pair of powered minima,
\[
        a\log((2+3q)/6)\le H\le (a+pa)\log(4+5q).
\]
The lower bound is the mean for \(F\).
For the upper bound, the boundary positive parts after powering by \(a\) and \(pa\) have integrals bounded by those powers times the original positive-part integral, from the [full-list transfer](Yin_C_G0911_v7.md#difference).
The latter integral is at most \(\log(4+5q)\).
The angular matching cost \(W\) is likewise bounded independently of \(n\) at each fixed \(p,J\).
Indeed the [sector estimate for sparse polynomials](Yin_C_G0879_v1.md#angular-count) and its application to a complementary interval bound the discrepancy of the unpowered angle count by an absolute constant on every arc.
The preimage of an arc under the \(a\)-th or \(pa\)-th power has at most \(a\) or \(pa\) arcs, so the two powered lists have initial counts differing by \(O(a+pa)\).
Their total circular matching cost is at most the integral of this absolute count difference, by the [one-dimensional transport identity](Yin_C_G0917_v2.md#transport).
Thus at each prescribed \(J\) these bounded-cost pairs realize (4) with \(r/d\to1/2\).
Allowing \(J\) to grow gives arbitrarily deep examples, but their powered measures grow at least proportionally to \(a\).
They do not provide increasing depth in a fixed bounded positive measure window.

## Assessment history

### Decision first-unequal-power-trace

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:43 |
| status | proved |
| reason | Newton’s identity supplies the full first index as a divisor of the trace difference, and the reciprocal family shows how late the first mismatch may occur at fixed depth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Divisibility at the first disagreement](#first-trace) | Divisibility at the first disagreement. |
| argument | [Analytic cutoff and the house bound](#cutoff) | Analytic cutoff and the house bound. |
| argument | [Near-half-degree prefix in actual units](#long-prefix) | Near-half-degree prefix in actual units. |
| argument | [Measure and transport of the construction](#example-range) | Measure and transport of the construction. |
| dependency | [Coefficient congruence](Yin_C_G0911_v1.md#digits) | Coefficient congruence. |
| dependency | [Projected traces](Yin_C_G0917_v3.md#trace) | Projected traces. |
| dependency | [Unique maximum-modulus root](Yin_C_G0915_v2.md#full-powers) | Unique maximum-modulus root. |
| dependency | [Indexed coefficient estimate](Yin_C_G0912_v2.md#centered-logs) | Indexed coefficient estimate. |
| dependency | [Dimitrov house bound and scope](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | House bound at statement scope in the discussion of the Schinzel–Zassenhaus problem. |
| review | [Independent review](../audits/reviews/Yin_R_G1161_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-first-unequal-power-trace)
