---
author: Yin
---

# The number of terms needed to represent a powered minimum by sparse factors

<a id="sparse-quotients"></a>
## Quotients on a power orbit

Let \(\alpha\) be a reciprocal nontorsion algebraic unit of degree \(d\ge4\) whose positive powers all have degree \(d\), and let \(P_a\) be the monic minimal polynomial of \(\alpha^a\).
Write \(m\) for total logarithmic Mahler measure.
For a nonzero complex Laurent polynomial \(F\) let \(s(F)\) be its number of nonzero terms.
In any representation by a finite product of powers of such polynomials, write
\[
 P_a=cX^\ell\prod_i F_i^{e_i},\qquad
 K=\sum_i |e_i|\bigl(s(F_i)-1\bigr),
 \qquad c\in\mathbb C^\times,\quad \ell,e_i\in\mathbb Z.                 \tag{1}
\]
The equality is an identity of rational functions and permits common factors, arbitrary exponent spans and arbitrary nonzero complex coefficients.
For every prime \(p\) and integer \(a\ge1\),
\[
 K\log 2\ \ge\
 \frac{(v_p(a)+1)\log p}{(1+\sqrt p)^2}
           -\tfrac12\log5-m(P_a).                                      \tag{2}
\]
In particular, every representation \(P_a=U/V\) with respectively \(r\) and \(s\) terms has \(r+s\ge 2+\max\{0,\lceil R/\log2\rceil\}\), where \(R\) is the right side of (2).
Thus the same bound holds for the least possible \(r+s\) over all choices of \(U,V\).

Fix \(0<u<v\) and suppose \(I\) consists of \(N\) consecutive positive exponents with \(u<a\,m(\alpha)<v\).
For each integer \(J\ge0\) with \(p^J\le N\), at least \(\lfloor N/p^J\rfloor\) of them satisfy (2) for all representations with \(v_p(a)+1\) replaced by \(J+1\) and \(m(P_a)\) by \(v\).
In particular one exponent satisfies, simultaneously for all its representations,
\[
 K \ \ge\ \frac{\log N}{(1+\sqrt p)^2\log 2}
                -\frac{v+\tfrac12\log5}{\log2}.                        \tag{3}
\]
Both (2) and (3) concern the complete powered minimum, with any cancellation performed in (1).

<a id="centered-logs"></a>
## The centered logarithm of a sparse factor

Use normalized circle measure \(d\mu=dt/(2\pi)\), and put \(g_F(t)=\log|F(e^{it})|-m(F)\).
Zeros on the circle introduce only integrable logarithmic singularities.
For the ordered nonzero coefficients \(b_0,\ldots,b_{r-1}\) of \(F\), the indexed sparse coefficient inequality of Akhtari and Vaaler gives \(|b_j|\le\binom{r-1}{j}e^{m(F)}\). [Akhtari and Vaaler, Theorem 1.1](../audits/literature/AV19/Yin_U001.md#av19-u001)

For completeness, translate the smallest exponent to zero and write \(n\) for the largest resulting exponent.
The two end coefficients are at most \(e^{m(F)}\) in modulus by the root product, including the monomial case.
For an interior coefficient at exponent \(n_j\), differentiate \(F\) and its reversal \(X^n F(1/X)\).
Each derivative has one fewer term and multiplicative measure at most \(n e^{m(F)}\) by Mahler's derivative inequality.
Induction in the increasing exponent order of the derivative, and in the reverse order for the reversed derivative, bounds \(n_j|b_j|\) and \((n-n_j)|b_j|\) respectively by \(n e^{m(F)}\binom{r-2}{j-1}\) and \(n e^{m(F)}\binom{r-2}{j}\).
Adding and using Pascal's identity proves the stated estimate. [Local coefficient proof](Yin_C_G0901_v86.md#slices) and [Mahler's derivative inequality](../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent)

Summation gives \(\|F\|_{\infty,\mathbb T}\le 2^{r-1}e^{m(F)}\).
The two parts of \(g_F\) have equal integrals since it has mean zero, so
\[
 \int (g_F)_+\,d\mu=\int (g_F)_-\,d\mu\le (r-1)\log2.                 \tag{4}
\]
In (1) the centered logarithms add almost everywhere with coefficients \(e_i\), and \(cX^\ell\) contributes zero after centering.
Using (4) for either sign gives \(\int(g_{P_a})_+\,d\mu\le K\log2\).
As \(m(P_a)>0\), this yields \(A(P_a):=\int\log^+|P_a|\,d\mu\le m(P_a)+K\log2\).
Comparing with the power-orbit lower estimate proves (2). [Positive boundary logarithm, (4)](Yin_C_G0911_v6.md#powers)

Degree preservation gives \(m(P_a)=a\,m(\alpha)<v\) on \(I\).
Every full block of \(p^J\) consecutive integers contains a multiple of \(p^J\), and \(J=\lfloor\log_p N\rfloor\) satisfies \((J+1)\log p>\log N\).
This proves both window assertions.
A uniform bound \(o(\log N)\) on the minimum cost at even one such multiple for every sufficiently long window of one prescribed interval would therefore imply an unrestricted positive Lehmer gap through the existence of long windows under failure of the gap. [Positive-interval reduction](Yin_C_G0911_v3.md#critical-gap)

<a id="cyclotomic-periods"></a>
## Allowing a cyclotomic multiplier of arbitrary degree

Let a signed cyclotomic product \(C\) be written, up to a constant of modulus one, as \(\prod_{n\ge1}(1-X^n)^{b_n}\), with finitely supported integers \(b_n\).
Such an expression follows for each cyclotomic polynomial by Möbius inversion of \(X^n-1=\prod_{d\mid n}\Phi_d(X)\), and common periods cancel by adding their signed exponents.
If \(P_a C\), in place of \(P_a\), has a representation (1) of cost \(K\), then the right side \(R\) of (2) satisfies
\[
 R\ \le\ K\log2+\frac{\pi}{4\sqrt3}
     \left(\sum_{m,n\ge1}b_m b_n\frac{\gcd(m,n)^2}{mn}\right)^{1/2}.    \tag{5}
\]
This controls multipliers with large degrees but few interacting periods.

Indeed \(G=\log|C|\) has mean zero, and \(\int G_-\,d\mu=\tfrac12\|G\|_1\le\tfrac12\|G\|_2\).
The function \(\log|1-e^{it}|\) has \(L^2(d\mu)\) Fourier series \(-\sum_{j\ge1}\cos(jt)/j\), obtained from \(\log|1-\rho e^{it}|\) as \(\rho\uparrow1\) by square summability and almost-everywhere convergence of the functions.
Only pairs of equal frequencies contribute to the inner product of its \(m\)- and \(n\)-fold dilates.
Summing over common multiples gives \((\pi^2/12)\gcd(m,n)^2/(mn)\).
Applying (4) to the factors for \(P_aC\) and subtracting \(G\) gives (5).

For example, let \(C\) have \(q\ge1\) distinct occupied periods with \(b_n=\pm1\).
Each row of the kernel in (5) has sum at most \((1+\log q)^2+1\) on these periods.
To see this, fix \(m\) and write every \(n/m=A/B\) in lowest terms.
Different \(n\) give different ordered pairs \((A,B)\), and the entry is \(1/(AB)\).
Pairs with \(AB\le q\) contribute at most \((\sum_{1\le k\le q}1/k)^2\), and the remaining entries together contribute at most one.
It follows that the multiplier term in (5) is \(O(\sqrt q\log(2q))\), uniformly in all period lengths and signs.
If the periods are pairwise coprime, the off-diagonal absolute sum is at most \((\sum_n 1/n)^2\) over the occupied periods, which by Cauchy–Schwarz is at most \(q\sum_{n\ge1}n^{-2}\).
The diagonal contributes \(q\), giving \(O(\sqrt q)\) for the multiplier term in this case.
Consequently, along windows with fixed \(p,v\), \(J\to\infty\), \(p^J\mid a\) and \(K=o(J)\), these multipliers require \(q\gg_p J^2/\log^2(2J)\), improving to \(q\gg_p J^2\) for pairwise coprime periods.
For the first inference one may assume \(q<J^2\), since all larger \(q\) already satisfy the conclusion.
For repeated or larger signed multiplicities the quadratic sum in (5) retains the actual coefficients.

<a id="other-factors"></a>
## The required variation in the other noncyclotomic factors of a sparse multiple

Let a nonzero rational Laurent polynomial \(H\) of at most \(r\) terms be divisible by \(P_a^e\) with \(e\ge1\).
Write \(H=P_a^e C_H Q\), where \(C_H\) is its complete monic cyclotomic part with multiplicities and \(Q\) retains all other factors and the scalar or monomial.
There is a finite constant \(K_r'\), depending only on \(r\), such that
\[
 \int (g_Q)_+\,d\mu \ \ge\ e R-(r-1)\log2-K'_r/2 .                     \tag{6}
\]
Indeed the [bound on the complete cyclotomic part](Yin_C_G0345_v330.md#statement) gives \(\|\log|C_H|\|_1\le K'_r\).
Its positive and negative parts have equal integrals.
Writing \(e g_{P_a}=g_H-g_{C_H}-g_Q\), the triangle inequality for positive parts, (4) and \(\int(g_Q)_-=\int(g_Q)_+\) give (6), since \(\int(g_{P_a})_+\ge A(P_a)-m(P_a)\ge R\).
With \(r\) fixed and \(v_p(a)\) growing on a bounded measure window, the right side tends to infinity.
In particular such exponents eventually admit no rational multiple with at most \(r\) terms whose only noncyclotomic irreducible factor, up to scalars and powers of \(X\), is \(P_a\).
This conclusion allows arbitrary coefficient heights, degrees and orders of cyclotomic factors.
When other noncyclotomic factors are present, (6) controls their product with its logarithm centered by its own mean.

The coordinating agent proposed centering sparse numerator and denominator logarithms and using the boundary estimate on powers, and supplied the bound on the remaining noncyclotomic factors.
The contributing agent identified the existing indexed coefficient proof and derived the signed product estimate and the quadratic bound for cyclotomic periods.

## Assessment history

### Decision sparse-quotient-cost

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:51 |
| status | proved |
| reason | All signed sparse representations, the exact cyclotomic covariance and the contribution required from the remaining factors have passed independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Term counts on powers in one interval](#sparse-quotients) | Term counts on powers in one interval. |
| argument | [Centered logarithms of sparse factors](#centered-logs) | Centered logarithms of sparse factors. |
| argument | [Cyclotomic covariance and period counts](#cyclotomic-periods) | Cyclotomic covariance and period counts. |
| argument | [Variation of the other noncyclotomic factors](#other-factors) | Variation of the other noncyclotomic factors. |
| dependency | [Positive boundary logarithm along powers](Yin_C_G0911_v6.md#powers) | Positive boundary logarithm along powers. |
| dependency | [Ordered sparse coefficient inequality](Yin_C_G0901_v86.md#slices) | Ordered sparse coefficient inequality. |
| dependency | [Mahler derivative inequality](../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | Mahler derivative inequality. |
| dependency | [Complete cyclotomic part of a sparse polynomial](Yin_C_G0345_v330.md#statement) | Complete cyclotomic part of a sparse polynomial. |
| dependency | [Arbitrarily long positive windows under failure of a gap](Yin_C_G0911_v3.md#critical-gap) | Arbitrarily long positive windows under failure of a gap. |
| review | [Independent review](../audits/reviews/Yin_R_G1140_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-sparse-quotient-cost)
