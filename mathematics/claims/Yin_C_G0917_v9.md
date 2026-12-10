---
author: Yin
---

# A real trace pencil and the first discrepancy across successive prime powers

<a id="pencil"></a>
## The cost of the trace roots outside the common real branches

Let \(P\) be a monic irreducible reciprocal integer unit polynomial of degree \(d=2g\) and positive logarithmic Mahler measure \(\mu\), and let \(b=\log\max_{P(\alpha)=0}|\alpha|\).
Fix a prime \(p\) and \(n\ge1\) for which the \(n\)-th and \(pn\)-th powers of a root both retain the full degree.
Write \(F_m(z)=\prod_i(1-\alpha_i^m z)\).
Reciprocity gives monic real trace polynomials \(S_0,S_1\) of degree \(g\) by \(F_n=z^gS_0(z+z^{-1})\) and \(F_{pn}=z^gS_1(z+z^{-1})\).
They are irreducible by centering a putative factorization, and distinct since their measures on lifting are \(n\mu,pn\mu\).
In particular both have simple roots and they are coprime.

Let \(r\) be the first differing coefficient index of \(F_n,F_{pn}\) at zero, \(c=[z^r](F_{pn}-F_n)\), \(h=g-r\), and let \(\nu_i\) be the number of nonreal roots of \(S_i\).
By reciprocity \(1\le r\le g\), and \(S_1-S_0\) has degree \(h\) with leading coefficient \(c\).
Write \(E_r\) for the sum of the largest \(r\) entries of the combined lists \(n\log^+|\alpha_i|\) and \(pn\log^+|\alpha_i|\).
Then
\[
 \frac{|c|e^{-E_r}-1}{4}-\log4
 \ \le\ (p+1)n\mu+
     (2h+\nu_0+\nu_1)\left(pnb+\frac{\log(8d)}r\right).                 \tag{1}
\]
The exact arithmetic lower bound is \(|c|\ge p^{1+v_p(n)}\) by the [power congruence](Yin_C_G0911_v1.md#digits).

Put \(S_t=(1-t)S_0+tS_1\) for \(0\le t\le1\), and \(P_t=z^g S_t(z+z^{-1})\).
Give the parameter interval the arcsine probability measure \(\omega\), the distribution of \(t=(2+w+w^{-1})/4\) for Haar \(w\) on the circle.
At each boundary point \(z\), write \(A=F_n(z), B=F_{pn}(z)\).
The polynomial \(w((1-t)A+tB)\) in \(w\) has degree at most two and at \(w=\pm1\) has values of moduli \(|B|,|A|\).
The linear-factor estimate \(\|Q\|_\infty\le 2^{\deg Q}e^{m(Q)}\) therefore gives
\[
 \log\max(|A|,|B|)-\log4
       \le\int_0^1\log|(1-t)A+tB|\,d\omega(t)
       \le \log\max(|A|,|B|).
\]
The two boundary values never vanish together.
The positive part of the logarithm is bounded on the product of the circle and the interval, and the displayed lower bound has finite integral, so the negative part is integrable as well.
Integration in \(z\) and the [contracted first-coefficient bound](Yin_C_G0917_v8.md#radial) give
\[
           \frac{|c|e^{-E_r}-1}{4}-\log4
                   \le\int_0^1 m(P_t)\,d\omega(t).                       \tag{2}
\]

Consider the real rational function \(S_0/(S_0-S_1)\).
Its finite real poles number at most \(h\), and the numerator of its derivative has degree at most \(g+h-1\) and is nonzero.
Removing the real poles and the real critical points leaves at most \(g+2h\) intervals of strict monotonicity.
The simple real roots of \(S_0\) give level zero in \(g-\nu_0\) distinct intervals, and those of \(S_1\) give level one in \(g-\nu_1\) distinct intervals.
None of these roots is a pole or a critical point by coprimality and simplicity.
At least \(g-2h-\nu_0-\nu_1\) intervals therefore contain both levels.
Each such interval supplies a distinct real root of \(S_t\) between the two corresponding endpoint roots, for every \(0<t<1\).
For real \(x\), the logarithmic measure of the lifted factor \(z^2-xz+1\) is zero on \([-2,2]\) and is \(\operatorname{arcosh}(|x|/2)\) outside.
Its value between two real endpoints is bounded by the sum of its endpoint values.
The contributions of all common intervals to \(m(P_t)\) are thus at most \(m(F_n)+m(F_{pn})=(p+1)n\mu\), since each endpoint root is used at most once.

For each remaining trace root, even if nonreal, the measure of its lifted quadratic is the logarithm of the larger root modulus, as the two roots have product one.
Every root of \(P_t\) has modulus at most \(\exp(pnb+\delta)\), with \(\delta=\log(8d)/r\).
Indeed, on this circle and farther out the logarithm of \(F_{pn}/F_n\) normalized to zero at infinity has absolute value at most
\[
        \sum_{j\ge r}\frac{2d e^{-j\delta}}{j}
        \le\frac{2d e^{-r\delta}}{r(1-e^{-\delta})}<1 .
\]
The expansions at infinity have equal power sums before \(r\) by Newton's identities, and all endpoint roots have modulus at most \(e^{pnb}\).
The strict bound uses \(r(1-e^{-\delta})\ge1-e^{-r\delta}\) and \(e^{-r\delta}=1/(8d)\).
The ratio consequently cannot be negative real there, as would be required for an interior parameter to give a zero.
There are at most \(2h+\nu_0+\nu_1\) remaining trace roots counted with multiplicity, even when the bound on the common intervals is vacuous.
Their total contribution proves (1) using (2).

<a id="gap"></a>
## A uniform gap for bounded middle width and bounded nonreal trace degree

For every fixed integer \(H\ge0\) there is an effectively determinable \(\eta_H>0\) with the following property.
Take \(p=2,\ n=4\) under the preceding hypotheses.
If \(2(g-r)+\nu_0+\nu_1\le H\), then \(\mu\ge\eta_H\).
Indeed \(E_r\le12\mu,\ |c|\ge8\) and \(b\le\mu\).
Since \(7/4>\log4\), one can first choose a computable \(u>0\) small enough that
\[
       (8e^{-12u}-1)/4-\log4-(12+8H)u>0.
\]
For all \(d\) sufficiently large in terms of \(H,u\), one has \(r\ge(d-H)/2\) and \(H\log(8d)/r\) is smaller than this positive margin.
Equation (1) then excludes \(\mu\le u\).
The finitely many remaining degrees admit only finitely many monic integer polynomials with \(\mu\le u\), by the coefficient length bound \(2^d e^u\).
Enumerating this finite list and separating its positive measures from zero gives an effective positive bound also there.

More generally, at dyadic \(n\to\infty\) with \(n\mu\le C\) and \(r\ge d/4\), (1) gives
\[
      (2(g-r)+\nu_0+\nu_1)(2nb+4\log(8d)/d)\gg_C n .
\]
In particular, if also \(b\le C'/d\), then \(2(g-r)+\nu_0+\nu_1\gg_{C,C'}nd/(n+\log(8d))\).
The estimate counts both the width of the middle discrepancy and the nonreal trace roots.
It does not bound either count individually when the other is unrestricted.
For a Salem seed one already gets the separate elementary upper bound \(r\le1+O(\log(2d)/(n\mu))\) at \(p=2\).
Indeed for each \(j<r\) the equality of the true traces requires \(2\cosh(2nj\mu)-2\cosh(nj\mu)\le2(d-2)\) by bounding the compact contributions.
The pencil argument also treats inputs with nonreal exterior roots.

<a id="stair"></a>
## The exact first discrepancy along a prime-power progression

Here \(P\) may be any monic integer unit polynomial of positive measure, without reciprocity, irreducibility or preservation of degree under powering.
Use the full root lists \(F_n\) and the [integral Euler expansion](Yin_C_G0904_v176.md#integrality), in the [constant-one reversal convention](Yin_C_G0923_v1.md#completion),
\[
             F_1(z)=\prod_{k\ge1}(1-z^k)^{a_k},\qquad a_k\in\mathbb Z.
\]
For \(n\) a power of \(p\), including \(1\), let \(r_n\) be the first differing index of \(F_n,F_{pn}\) and \(c_n=[z^{r_n}](F_{pn}-F_n)\).
Then
\[
      r_n=\min\{m\ge1:a_{pnm}\ne0\},\qquad c_n=-pn\,a_{pnr_n}.         \tag{3}
\]
Write \(v=v_p(r_n)\).
For every \(0\le j\le v\),
\[
                r_{p^jn}=r_n/p^j,\qquad c_{p^j n}=p^j c_n .             \tag{4}
\]
At the next power the first absolute Euler index \(pN r_N\), with \(N=p^{v+1}n\), strictly exceeds \(pn r_n\).

To prove (3), write \(t_j=\sum_i\alpha_i^j\) and \(a_k^{(n)}\) for the Euler exponents of \(F_n\).
Möbius inversion gives \(k a_k^{(n)}=\sum_{d\mid k}\mu_{\rm M}(k/d)t_{nd}\).
If \(p\mid k\), each divisor \(u\) of \(nk\) with \(\mu_{\rm M}(nk/u)\ne0\) is divisible by \(n\), since \(n\) is a power of \(p\) and \(v_p(nk/u)\le1\).
Substituting \(u=nd\) in the formula for \(nk a_{nk}\) gives \(a_k^{(n)}=n a_{nk}\).
Logarithmic differentiation of the expansion of \(F_n\) now gives
\[
    t_{pnm}-t_{nm}
       =\sum_{\substack{d\mid m\\v_p(d)=v_p(m)}} p d\,a_{pd}^{(n)}
       =pn\sum_{\substack{d\mid m\\v_p(d)=v_p(m)}}d\,a_{pnd}.
\]
At the first nonzero \(a_{pnm}\) only the term \(d=m\) survives.
There must be such an index, as otherwise all power sums agree despite the unequal measures of \(F_n\) and \(F_{pn}\).
Newton's identities prove (3), including its sign.
The first nonzero Euler index in the multiples of \(pn\) remains first in every smaller set of multiples of \(p^{j+1}n\) that still contains it.
It drops out exactly at \(j=v+1\), proving (4) and the strict increase.

The [individual boundary test](Yin_C_G0917_v8.md#orbit) propagates along this entire range.
For instance if \(nr_n b\le C\), with \(b=\max_i\log|\alpha_i|\), then for every \(N=p^j n,\ 0\le j\le v_p(r_n)\), one has
\[
                       \log\|F_N\|_2\gg_{p,C} N .
\]
Indeed \(N r_N=nr_n\), so the sum of the largest \(r_N\) pooled logarithmic radii at \(N,pN\) is at most \(pN r_N b\le pC\), and \(|c_N|\ge pN\).
Equation (2) of the individual boundary test bounds the positive-log integral from below, while \(2\int\log^+|F_N|\le\log(1+\|F_N\|_2^2)\).
The two unit endpoints absorb bounded values of \(N\).
The hypothesis involves the first detected index at the initial power; the conclusion puts no separate upper bound on \(N\mu\).

## Assessment history

### Decision trace-pencil-euler-staircase

| Field | Value |
| --- | --- |
| date | 2026-12-10T16:22 |
| status | proved |
| reason | The real-pencil estimate yields a uniform gap under the bounded-width and nonreal-root condition. The Euler calculation propagates the first discrepancy on prime-power levels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Real pencil](#pencil) | Real pencil. |
| argument | [Bounded middle width](#gap) | Bounded middle width. |
| argument | [Prime-power progression](#stair) | Prime-power progression. |
| dependency | [Power congruence](Yin_C_G0911_v1.md#digits) | Power congruence. |
| dependency | [Radial contraction](Yin_C_G0917_v8.md#radial) | Radial contraction. |
| dependency | [Individual boundary estimate](Yin_C_G0917_v8.md#orbit) | Individual boundary estimate. |
| dependency | [Integer Euler expansion](Yin_C_G0904_v176.md#integrality) | Integer Euler expansion. |
| dependency | [Constant-one convention](Yin_C_G0923_v1.md#completion) | Constant-one convention. |
| review | [Independent review of the pencil and Euler staircase](../audits/reviews/Yin_R_G1225_v1.md#finding) | Independent review of the pencil and Euler staircase. |

## Current assessment

[Selected decision](#decision-trace-pencil-euler-staircase)
