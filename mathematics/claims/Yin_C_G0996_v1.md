---
author: Yin
---

# Odd dilations of exponential sums with integer coefficients

<a id="origin"></a>
## The supremum in the independent variable

On 30 December 2026 UTC I investigated the [question in C979 v12](Yin_C_G0979_v12.md#limits) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
A research delegate obtained a bound for one progression and asked what happens for arbitrary positive integer multiplicities.
The [inverse Littlewood theorem for integer functions](../audits/literature/Als26b/Yin_U001.md#inverse) supplies boundedly many signed progressions if the original Fourier norm grows only logarithmically.
A large part of that norm must come from large values, by the logarithmic integral used in the inverse argument.
I separate their dilations near reduced fractions for each step, paying for the other fractions with the norm of the corresponding geometric sum.
A separate delegate checking the inverse theorem also derived a proof using one selected step, and supplied the matching upper bound below.
This keeps the constants independent of the sizes and common divisors of the steps.

<a id="statement"></a>
## A lower bound using finitely many dilations

Use natural logarithms, probability Lebesgue measure on \(\mathbb T=\mathbb R/\mathbb Z\) and \(e(x)=\exp(2\pi i x)\).
For a nonzero finitely supported \(a:\mathbb Z\to\mathbb Z\), set
\[
      F(x)=\sum_{n\in\mathbb Z}a(n)e(nx),\qquad
      N=\sum_n |a(n)|^2,\qquad
      \mathcal B_R(F)=\int_{\mathbb T}
          \max_{\substack{1\le q\le R\\q\ {\rm odd}}}
                       \frac{|F(qx)|}{q}\,dx\qquad(R\ge1).
\]
Write \(\mathcal B_\infty\) for the corresponding integral with a supremum over all positive odd integers.
No upper bound on the diameter of the support is imposed.

For every fixed \(K>0\), uniformly for all sufficiently large \(N\) in terms of \(K\),
\[
 \boxed{\quad \|F\|_1\le K\log N\quad\Longrightarrow\quad
        \mathcal B_R(F)\gg_K (\log N)\log(2R)
                           \qquad(1\le R\le N^{1/8}).\quad}           \tag{1}
\]
Under the hypothesis of (1), the full integral is of order \((\log N)^2\) with constants depending on \(K\).
For arbitrary sequences of such integer lists with \(N\to\infty\) and any \(R\to\infty\),
\[
                   \mathcal B_R(F)/\log N\longrightarrow\infty .    \tag{2a}
\]
Here (2a) needs no hypothesis on \(\|F\|_1\).
For a Laurent polynomial \(S(X)=\sum_n a(n)X^n\) and \(\lambda=\sum_n |a(n)|\to\infty\), (2a) gives
\[
 \boxed{\quad
     \frac{\mathcal B_\infty(F)}{\log\lambda}\longrightarrow\infty,
       \qquad \mathcal B_\infty(F)+2m(S)-2\log\lambda
                                          \longrightarrow\infty .\quad} \tag{2b}
\]
Use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength and a monomial shift for Laurent polynomials.

For the positive integer weights of [C979 v12, (2)](Yin_C_G0979_v12.md#lift) we have \(\lambda=S(1)\), and \(\mathcal B_\infty(F)\) is precisely \(\mathcal B(S)\) there.
For the two-variable mean \(C_\xi=(U+\xi V)/2\) of that result with \(\beta=(m(F_0)+m(G_0))/2\) for the two nonzero low factors \(F_0,G_0\), we obtain
\[
            \inf_{\xi\in\mathbb T_{\rm circ}}
                   \frac{m_2(C_\xi)-\beta}{\log\lambda}
                                    \longrightarrow\infty,           \tag{3}
\]
where \(\mathbb T_{\rm circ}=\{\xi\in\mathbb C:|\xi|=1\}\).
The same holds for the one-variable means at \(Y=X^H\) if
\[
           H>W,\qquad Ws\log(2H)/H=O(\log\lambda)                    \tag{4}
\]
with \(W,s\) the [joint width and term count](Yin_C_G0979_v12.md#comparison) there and \(H\) a positive integer.
Thus for the [arithmetic mean \(C\) in the rotation construction](Yin_C_G0979_v12.md#test), every sequence of shrinking strict records and placements satisfying (4) has \(m(C)/\log\lambda\to\infty\).
Neither (4) nor any upper bound on its error follows here for general placements.


<a id="large"></a>
## Large values retain logarithmic mass

Suppose \(\|F\|_1\le K\log N\).
We use the [one-sided estimate in Als26, Proposition 2.8](../audits/literature/Als26/Yin_U001.md#outer) with zero coefficient error and an interval ending at or above the largest index of \(a\).
In the [notation of that source](../audits/literature/Als26/Yin_U001.md#conventions), it gives
\[
           H_F(s)=s\int\log(1+|F|^2/s^2)\ge1/64
                  \qquad(64\le s\le N).
\]
Indeed in the stopping argument a smaller value gives squared norm less than \(s/64\) for the product with the normalized outer factor of modulus \((1+|F|^2/s^2)^{-1/2}\).
Through the first index where the sum of the squared integer coefficients reaches \(s\), the nonconstant part of the factor contributes less than \(1/4\) pointwise to each coefficient by Cauchy–Schwarz.
The constant is larger than \(1/2\), so the squared norm already exceeds \(s/16\) on the nonzero integer entries through that index.

Take \(E=\{x:|F(x)|\ge\sqrt N\}\).
Integrate over \(N^{3/4}\le s\le N\) with measure \(ds/s\).
The contribution of \(\mathbb T\setminus E\) is at most \(N^{-3/4}\int_{\mathbb T\setminus E}|F|^2\le N^{-1/4}\|F\|_1\).
On \(E\) we may extend the integral over \(s\) to all positive values and use \(\int_0^\infty\log(1+y^2/s^2)\,ds=\pi |y|\).
Thus for an absolute \(c>0\) and sufficiently large \(N\) in terms of \(K\),
\[
                \int_E |F|\ge c\log N,\qquad
                |E|\le K N^{-1/2}\log N.                            \tag{5}
\]

<a id="progressions"></a>
## Controlling the loss from nonreduced fractions

Use [Als26b, Theorem 2.2](../audits/literature/Als26b/Yin_U001.md#inverse) with \(\eta=1/8\).
For \(a\) as here its Fourier transform in the paper has the same absolute value as \(F\).
Parseval and the integer progression conclusion give
\[
    \|F-G\|_2^2\le N^{1/8},\qquad
    G(x)=\sum_{i=1}^{k}\epsilon_i e(t_i x)D_{l_i}(b_i x),\qquad
    D_l(y)=\sum_{j=0}^{l-1}e(jy)
\]
where \(t_i\in\mathbb Z\), \(b_i,l_i\) are positive integers, \(l_i\le N\), \(\epsilon_i=\pm1\), and \(1\le k\le m=m(K)\).
The empty sum is ruled out by the squared norm of \(F\).
Writing \(\|y\|\) for distance to the nearest integer, the geometric sum satisfies
\[
           |D_l(y)|\le \min(l,1/(2\|y\|)),\qquad
           \|D_l\|_1\le1+\log l.
\]
Let \(\Delta=N^{-1/4}\).
For integers \(q\ge1\) set \(E_q=\{x:qx\in E\}\).
Let \(U_q\) be the union over \(i\) of the sets
\[
       \|qb_i x\|\le\Delta,\qquad
       \gcd(\operatorname{nint}(qb_i x),q)=1,                        \tag{6}
\]
where \(\operatorname{nint}\) is the nearest integer, determined modulo \(q\) on the indicated arcs.

We bound the mass of \(|F(qx)|\) on \(E_q\setminus U_q\).
Replacing \(F\) by \(G\) costs at most \(N^{1/16}|E|^{1/2}=o(1)\), uniformly in \(q\), since multiplication by \(q\) preserves the probability measure.
For term \(i\) the part with \(\|qb_i x\|>\Delta\) costs at most \(|E|/(2\Delta)=o(1)\).
The rest has noncoprime nearest integer in (6).
In the uniform coordinate \(y=b_i x\), split the circle into \(q\) equal cells centered at the fractions \(a'/q\).
Each cell gives the same integral \(\|D_{l_i}\|_1/q\) of \(|D_{l_i}(qy)|\).
Dropping the restriction to \(E_q\) in the discarded cells bounds this last cost by
\[
                      (1-\varphi(q)/q)(1+\log N)
\]
with \(\varphi\) Euler's totient and \(\varphi(1)=1\).
The step \(b_i\) need not be coprime to \(q\).
Choose \(0<\epsilon<1\) so small that \(m\epsilon<c/4\).
By (5), uniformly for all \(q\) with \(1-\varphi(q)/q\le\epsilon\) and sufficiently large \(N\),
\[
                        \int_{U_q}|F(qx)|\ge(c/2)\log N.             \tag{7}
\]
Only the discarded mass was estimated by a sum of absolute values of the individual progressions.
Thus (7) includes cancellation among arbitrary signed terms.

<a id="separation"></a>
## Overlap and harmonic weight

Fix \(i\) in (6).
Two distinct \(q,q'\le R\) would give approximations to \(b_i x\) by reduced fractions of those denominators, within \(\Delta/q,\Delta/q'\) respectively.
The centers have circle distance at least \(1/(qq')\).
For \(R\le N^{1/8}\) this is impossible since \(\Delta(q+q')\le2N^{-1/8}<1\) eventually.
Hence each point is in at most \(m\) of the sets \(U_q\), even when all the steps are different.

Let \(\Pi\) be the product of primes at most a fixed \(L\ge2\) with \(\sum_{n>L}n^{-2}\le\epsilon/2\).
Then \(H_\Pi(R)=\sum_{q\le R,\ (q,\Pi)=1}1/q\gg_L\log(2R)\), by the terms congruent to one modulo \(\Pi\).
All these coprime denominators are odd.
By \(1-\varphi(q)/q\le\sum_{p\mid q}1/p\) with primes \(p\),
\[
          \sum_{\substack{q\le R\\(q,\Pi)=1}}
                        \frac{1-\varphi(q)/q}{q}
             \le\sum_{p>L}\frac{H_\Pi(R/p)}{p^2}
             \le(\epsilon/2)H_\Pi(R).
\]
At least half the harmonic weight therefore satisfies (7).
On integrating the maximum over odd \(q\le R\), the overlap bound gives at least \(cH_\Pi(R)\log N/(4m)\).
This proves (1).

<a id="consequences"></a>
## Unbounded cutoffs and the mean of two products

A bounded subsequence of the quotient in (2a) would imply \(\|F\|_1\le K\log N\) there for a fixed \(K\), by the term \(q=1\).
Equation (1) at \(\min(R,N^{1/8})\) excludes that subsequence.
In fact under the hypothesis of (1) the full integral is of order \((\log N)^2\) with constants depending on \(K\).
For the upper bound sum the integrals through \(q=N\) and bound the tail maximum by \(\sum_n|a(n)|/N\le1\).
Since \(\lambda\le N\le\lambda^2\) and \(m(S)\ge0\) by integrality and the leading coefficient formula after shifting, (2b) follows.

For (3) the [lower estimate of C979 v12](Yin_C_G0979_v12.md#lift) gives
\[
        m_2(C_\xi)-\beta\ge
             \tfrac12\mathcal B_\infty(F)+m(S)-\log\lambda
                 -10\log(1+2/\sqrt5)
\]
uniformly in the phase.
The [specialization error](Yin_C_G0979_v12.md#comparison) is at most an absolute constant times \(Ws\log(2H)/H\) under \(H>W\).
Apply (2b) and (4).
For [the construction](Yin_C_G0979_v12.md#test) we have \(\beta=\mu\ge0\) and \(\lambda\to\infty\) by [C979 v10](Yin_C_G0979_v10.md#growth).
This proves the last assertion, with no need for separated or distinct offsets in the translated list.

## Assessment history

### Decision all-odd-dilations

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:23 |
| status | proved |
| reason | I adopt (1) through (4) and the upper bound after R2841. I checked the Fourier sign convention against the two papers, the loss from nonreduced numerators under each separate uniform coordinate, the harmonic mass and the truncation when the cutoff grows slowly. This answers the question on the supremum for all integer weights in the stated sense. The specialization to the actual mean still uses (4). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C996 v1](#statement) | Divergence relative to a logarithm for arbitrary integer sums and growing cutoffs, with uniform growth of the mean of two products under the stated specialization condition. |
| argument | [Large values](#large) | Logarithmic mass above the square root of the squared coefficient norm. |
| argument | [Progression sums](#progressions) | Approximation at large values and cost of nonreduced fractions. |
| argument | [Reduced fractions](#separation) | Multiplicity bound for the union of steps and a lower bound for the harmonic sum. |
| argument | [Growing cutoffs](#consequences) | Unconditional limit, matching upper order under the norm condition and transfer to the mean. |
| dependency | [Als26](../audits/literature/Als26/Yin_U001.md#conventions) | Fourier conventions, scale integral and progression sums. |
| dependency | [Als26](../audits/literature/Als26/Yin_U001.md#outer) | Lower bound at each scale through the squared norm. |
| dependency | [Als26b](../audits/literature/Als26b/Yin_U001.md#inverse) | Inverse theorem for integers with exponent one eighth. |
| dependency | [Als26b](../audits/literature/Als26b/Yin_U001.md#auxiliary) | Comparison of norms with the reflected series. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure and monomial shifts. |
| dependency | [C979 v12](Yin_C_G0979_v12.md#lift) | Lower bound in the independent variable. |
| dependency | [C979 v12](Yin_C_G0979_v12.md#comparison) | Specialization with the union of supports. |
| dependency | [C979 v12](Yin_C_G0979_v12.md#test) | Form of the two products and the low measures. |
| dependency | [C979 v10](Yin_C_G0979_v10.md#growth) | Unbounded total multiplicity on shrinking records. |
| support | [C979 v12](Yin_C_G0979_v12.md#limits) | Dilation question for arbitrary offsets. |
| support | [R2837](../audits/reviews/Yin_R_G2837_v1.md#finding) | Prior independent review of the transfer. |
| review | [R2841](../audits/reviews/Yin_R_G2841_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-odd-dilations)
