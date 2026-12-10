---
author: Yin
---

# A coefficient obstruction from the boundary values and reflected roots of two polynomials

<a id="coefficient"></a>
## The first coefficient where the polynomials differ

Let \(F,G\) be different complex polynomials of the same degree and constant coefficient one.
Write \(r\ge1\) for the first index at which their Taylor coefficients differ, and \(c=[z^r](G-F)\).
Let \(\mu_T=\int\log|T(e^{it})|\,d\nu(t)\) for probability circle measure \(\nu\), \(M=\mu_F+\mu_G\), and \(H=\int\log\max(|F|,|G|)\,d\nu\).
For each \(T\), write \(T(z)=\prod_i(1-\gamma_{T,i}z)\), and move each \(\gamma\) of modulus greater than one to \(1/\bar\gamma\), keeping all other points.
Write \(D\) for the minimum total Euclidean distance in a matching of the resulting two lists in the closed unit disk.
Then
\[
   |c|\le e^M(1+4H-2M),\qquad |c|\le e^M(1+D).                       \tag{1}
\]
There is no degree, root separation, or bound on the number of exterior roots in (1).

For \(|\gamma|>1\) put \(w=1/\bar\gamma\).
Use the rational factor \(B_\gamma(z)=(1-\gamma z)/(1-wz)\).
It is analytic on the closed disk, equals one at zero and has constant boundary modulus \(|\gamma|\).
For the remaining \(\gamma\) put \(w=\gamma\).
Then \(T=B_T O_T\), where \(B_T\) is the product of these rational factors and \(O_T=\prod_i(1-w_i z)\).
Jensen's formula gives \(\log |B_T|=\mu_T\) on the circle.
Choose the analytic logarithm \(g=\log O_G-\log O_F\) on the open disk with \(g(0)=0\).
All logarithmic derivatives below may be taken near zero.
With \(U=B_F B_G\),
\[
 U z(\log(G/F))'= B_F z B_G'-B_G z B_F' +U z g'.                   \tag{2}
\]
Since \(U(0)=1\) and \(G/F=1+c z^r+O(z^{r+1})\), the coefficient at degree \(r\) on the left of (2) is \(rc\).
If the Taylor coefficients of \(B_F,B_G\) are \(b_j,d_j\), the corresponding coefficient of the first two terms on the right, divided by \(r\), is
\[
                 \sum_{j=0}^r(1-2j/r)b_j d_{r-j}.
\]
Its absolute value is at most \(\|B_F\|_2\|B_G\|_2=e^M\) by Cauchy–Schwarz and Parseval.

Write \(u_j=[z^j]U\).
The analytic polynomial \(K_r(z)=\sum_{0\le j<r}(1-j/r)u_j z^j\) is the Fejér mean of \(U\) of order \(r-1\).
Its supremum on the circle is at most \(e^M\), by convolution with the nonnegative Fejér kernel of integral one.
For \(k>0\) the coefficient \(g_k\) equals twice the \(k\)-th Fourier coefficient of \(\log|G|-\log|F|\).
Indeed the real part of \(g\) on the circle differs from this difference by a constant.
The coefficient identity applies also at circle roots, by the \(L^2\) Fourier series of \(\log|1-we^{it}|\) for \(|w|\le1\).
It follows that
\[
 \frac1r[z^r]Uzg'
  =2\int e^{-irt}K_r(e^{it})(\log|G(e^{it})|-\log|F(e^{it})|)\,d\nu(t).
\]
Use \(\int|\log|G|-\log|F||=2H-M\) to obtain the first inequality of (1).

Alternatively, set \(T_r(w)=r^{-1}\sum_{0\le j<r}u_j w^{r-j}\).
At \(|w|=1\) one has \(T_r'(w)=w^{r-1}K_r(1/w)\), so \(|T_r'|\le e^M\) throughout the disk by the maximum-modulus principle.
Integrating on each straight segment gives the same Lipschitz constant on the closed disk.
Since \(g_k=-\sum_i(w_{G,i}^k-w_{F,i}^k)/k\), the remaining term \(r^{-1}[z^r]Uzg'\) equals \(-\sum_i(T_r(w_{G,i})-T_r(w_{F,i}))\).
Apply the Lipschitz bound along any matching and minimize to prove the second inequality of (1).

<a id="powers"></a>
## A degree-free linear bound on the power orbit

Let \(P\) be any monic integer polynomial with constant coefficient of absolute value one and \(\varepsilon=m(P)>0\).
Fix a prime \(p\).
For \(a\ge1\) let \(F_a,G_a\) denote the full power polynomials \(P_{[a]},P_{[pa]}\) written in reversed form \(z^dP_{[a]}(1/z),z^dP_{[pa]}(1/z)\).
Their constant coefficients are one, their \(\gamma\) lists are the original powered roots, and reversal preserves boundary modulus up to reflection of the angle.
The lists have the same length, even when powering merges some conjugates.
Write \(J=1+v_p(a)\), \(L=p^J\), \(M=(p+1)a\varepsilon\), and \(H_a=\int\log\max(|F_a|,|G_a|)\,d\nu\).
Let \(W_a\) be the minimum sum of circular distances in turns matching the angles of the \(a\)-th powers to their \(p\)-th powers.
Then
\[
  4H_a\ \ge\ e^{-M}L-1+2M,\qquad
  2\pi W_a\ \ge\ e^{-M}L-1-2M.                                     \tag{3}
\]
Indeed the unequal Mahler measures give \(F_a\ne G_a\), and their [integral coefficient congruence](Yin_C_G0911_v1.md#digits) makes the first unequal coefficient differ by at least \(L\).
In each separate \(\gamma\)-list the product of moduli is one, so \(\sum_i|\log|\gamma_i||=2\mu_T\).
Moving a reflected point to its direction on the unit circle costs \(1-e^{-|\log|\gamma_i||}\le|\log|\gamma_i||\).
Matching the directions costs at most \(2\pi W_a\) in chordal distance.
Joining the segments gives \(D\le2\pi W_a+2M\), proving (3) by (1).

Thus on any fixed bounded positive measure interval, each of \(H_a,W_a\) grows at least proportionally to \(p^{1+v_p(a)}\) at sufficiently large \(v_p(a)\), with constants depending only on \(p\) and the upper endpoint.
This includes arbitrarily diffuse logarithmic radii.
The [single-frequency trace detection](Yin_C_G0917_v4.md#variable) additionally identifies a large individual Fourier coefficient in the range where its radius hypothesis holds.
Equation (3) controls the integral and the matching directly.

<a id="window"></a>
## A truncated mean equivalent to a universal positive gap

Fix \(0<u<v\) and a prime \(p\).
Write \(I=\{a\ge1:u<a\varepsilon<v\}\), \(N=|I|\), and \(Z_a=\min(H_a,W_a)\).
If \(r<N\) arbitrary indices are deleted, with remaining set \(I'\), then for \(N/(r+1)\) sufficiently large,
\[
 \frac1N\sum_{a\in I'}\min\{Z_a,N\}
       \ \gg_{p,v}\ \log\!\left(\frac{N}{r+1}\right).                 \tag{4}
\]
Indeed (3) gives \(Z_a\ge c_{p,v}p^j\) when \(j=v_p(a)\) exceeds a fixed threshold.
Take \(c_{p,v}\le1\).
For \(p^j\le N/(8(r+1))\), at least \((1-1/p)N/p^j-2-r\ge N/(4p^j)\) indices of exact valuation \(j\) survive.
Each summand there remains at least \(c_{p,v}p^j\) after truncation.
Summing over these disjoint levels proves (4).

For one prescribed interval and prime, the unrestricted Lehmer gap is equivalent to uniform boundedness, over reciprocal nontorsion algebraic units whose every positive power has full degree and with \(N\ge1\), of the left side of (4) without deletions.
Indeed a positive gap bounds \(N\le(v-u)/\varepsilon+1\) uniformly and truncation caps every summand at \(N\).
Conversely, failure of the gap supplies degree-preserving reciprocal units with \(\varepsilon\to0\) by the [unit reduction, degree descent and nonreciprocal gap](Yin_C_G0911_v1.md#digits).
Their windows have \(N\to\infty\), contradicting boundedness by (4).
The same equivalence holds with \(Z_a\) replaced throughout by either \(H_a\) or \(W_a\), or allowing deletion of at most a prescribed \(o(N)\) indices selected for each window with the original denominator.
Establishing one of these upper bounds on all eligible small-seed windows remains open.

## Assessment history

### Decision linear-first-coefficient

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:15 |
| status | proved |
| reason | Disk reflection and Fejér averaging give linear coefficient bounds for the boundary maximum and the total matching cost, yielding the unrestricted window equivalence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [First unequal coefficient of two polynomials](#coefficient) | First unequal coefficient of two polynomials. |
| argument | [Divisibility and linear transport bounds](#powers) | Divisibility and linear transport bounds. |
| argument | [Window means and the unrestricted gap](#window) | Window means and the unrestricted gap. |
| dependency | [Power congruence and the reciprocal-unit reduction](Yin_C_G0911_v1.md#digits) | Power congruence and the reciprocal-unit reduction. |
| review | [Independent review](../audits/reviews/Yin_R_G1162_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-linear-first-coefficient)
