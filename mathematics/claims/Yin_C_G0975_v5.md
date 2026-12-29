---
author: Yin
---

# Uniform approximation by fibers at unrelated algebraic targets

<a id="statement"></a>
## The mean cost recovers the joint height

On 29 December 2026 UTC I investigated [complete inverse images](../strategies/Yin_S_G0057.md#fibers) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [approximation by a full orbit of units over the rationals](Yin_C_G0345_v995.md#statement) bounds the error when the map and the orbit both vary.
The [estimate over arbitrary number fields](Yin_C_G0904_v290.md#statement) allows several variables and a fixed bound on the total measure of a reciprocal source, with a dependence on the width for the two-sided estimate.
We allow arbitrary distinct targets of small average height and obtain a two-sided estimate and short presentations without a restriction on the map or field degrees.

Let \(K\) be any number field.
Let \(U,V\) be nonzero Laurent polynomials in \(r\ge1\) variables over \(K\) with nonconstant ratio \(R=U/V\).
Allow arbitrary common factors.
Use [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) \(h\) and fix distinct nonzero algebraic numbers \(y_1,\ldots,y_n\), \(n\ge2\).
They need not be conjugate.
Write
\[
  \overline h=\frac1n\sum_i h(y_i),\quad
  \tau=\overline h+\frac{\log(2n)}n,\quad
  \lambda=\sqrt{\frac{\tau}{\log(2/\tau)}},\quad
  \epsilon=\sqrt{\tau\log(2/\tau)} .
\]
We take \(\tau\) sufficiently small throughout, with absolute thresholds.

Use the [joint torus height](Yin_C_G0904_v284.md#statement) \(T=T(U,V)\), and let \(\mathfrak m(P)=T(P)\) be [absolute logarithmic Mahler height](Yin_C_G0904_v285.md#statement).
Thus we average the logarithm of the maximum modulus at each complex embedding over the torus with probability Haar measure, average over the embeddings and add the weighted sum of the logarithms of the finite coefficient maxima.
Write \(\sum_f\) for the latter summation convention with \(|p|_v=1/p\) and local degrees divided by the absolute field degree.
For these heights we may extend \(K\) to include the \(y_i\) by [invariance under extension](Yin_C_G0904_v290.md#statement).
Define
\[
               P_i=U-y_i V,\qquad M=\frac1n\sum_i\mathfrak m(P_i).
\]
In one variable \(\mathfrak m(P_i)\) is precisely the [sum of the absolute heights of all roots](Yin_C_G0975_v2.md#height) after clearing any negative powers.
Adding roots at zero has no cost.
All heights are nonnegative and \(\mathfrak m\) is additive on products.

**Theorem.**
With absolute constants one has
\[
                           M\le T+O(\epsilon).                       \tag{1}
\]
Put \(m_0=\min(M,T)\).
There are absolute \(a,C>0\) such that, if \(m_0\le a\log\log(1/\tau)\), then for \(L=\exp(\exp(C(1+m_0)))\)
\[
 \boxed{\quad |T-M|\le L\epsilon,\qquad
           R=A/B,\qquad
           |\operatorname{supp} A|+|\operatorname{supp} B|
                        +h_{\rm coeff}(A,B)\le L .\quad}              \tag{2}
\]
Here \(A,B\) in (2) are Laurent polynomials over the original \(K\), possibly with common factors, and \(h_{\rm coeff}\) is logarithmic projective height on the joint coefficient list.
The constants can be chosen with \(aC<1/2\), giving \(L\epsilon\le \tau^{1/2-o(1)}\) as \(\tau\to0\) in the stated range.

In fact the estimate in (2) also bounds a sum of absolute local errors.
For coordinate pairs use
\[
  d(p,q)=|\det(p,q)|/(\|p\|\|q\|)
\]
with maximum norm.
At finite places use the Gauss absolute value in the Laurent rational function field, and at infinity use the embedded values at a torus point.
Put
\[
       D=-\frac1n\sum_i\log d\big((U,V),(y_i,1)\big),\qquad
       \mathcal E=\mathbb E_\infty |D|+\sum_f D
\]
where \(\mathbb E_\infty\) averages over the torus and embeddings.
The logarithms are integrable by the [torus estimate](Yin_C_G0904_v276.md#sublevel), and \(D\ge0\) at finite places.
Then \(\mathcal E\le L\epsilon\) under the hypothesis of (2).
More generally, any presentation \(R=A/B\) with at most \(s\) terms in all gives
\[
        \mathcal E\ll s\epsilon+\lambda h_{\rm coeff}(A,B),          \tag{3}
\]
even without the hypothesis on \(m_0\).
The terms of \(D\) are averaged before taking its absolute value.

<a id="boundary"></a>
## Local errors with a given presentation

By the definitions and the Gauss norm identity
\[
           T+\overline h-M=\mathbb E_\infty D+\sum_f D .             \tag{4}
\]
As in [the computation of C975 v4](Yin_C_G0975_v4.md#places), take \(k=\lceil n\lambda\rceil\).
The bounds there for the full upper product and the product after deleting the nearest \(k\) points apply to the pairs at hand.
Indeed the [upper](Yin_C_G0975_v1.md#upper) and [deletion](Yin_C_G0975_v1.md#statement) bounds allow every complex projective point independently, and at finite places any valued extension containing the targets.
The ordered pair calculation for arbitrary lists uses the product formula for \(\prod_{i<j}(y_i-y_j)^2\) as in C975 v4.
The estimates apply even if some \(P_i\) has zero constant term.
Thus the mean of the negative part of \(D\) is \(O(\epsilon)\), proving (1) by (4).
Also the sum over all places of the mean positive parts of the remaining sums after deletion, still divided by \(n\), is \(O(\epsilon)\).

To bound the contributions from the deleted indices, replace \(U,V\) by \(A,B\).
The distances are unchanged by this common rational multiplier, ignoring null sets.
Use a nonzero coefficient minor \(\Delta=a_j b_l-a_l b_j\) with exponent vectors \(j,l\).
Write \(C_v,C_\sigma\) for the finite and complex coefficient maxima of the whole pair \(A,B\).
As in [C975 v4, (5)](Yin_C_G0975_v4.md#places), every finite loss is at most \(2\log C_v-\log|\Delta|_v\).
At an embedding write
\[
                    J_\sigma=\log(2 C_\sigma^2/|\sigma\Delta|)\ge0 .
\]
By the product formula
\[
           \sum_f(2\log C_v-\log|\Delta|_v)+\mathbb E_\sigma J_\sigma
                       =2h_{\rm coeff}(A,B)+\log 2 .                 \tag{5}
\]
At an embedding use
\[
             Q_i=(A^\sigma-\sigma(y_i)B^\sigma)/\max(1,|\sigma y_i|).
\]
Replacing either row in the minor shows that some coefficient of \(Q_i\) has modulus at least \(|\sigma\Delta|/(2C_\sigma)=C_\sigma e^{-J_\sigma}\).
Pick an integer vector \(p\) separating the exponent vectors of both rows by dot product.
On each circle \((\omega_1 z^{p_1},\ldots,\omega_r z^{p_r})\) for any torus point \(\omega\), this coefficient modulus persists, so the supremum there is at least as large by coefficient extraction.
As in [the boundary estimate of C345 v995](Yin_C_G0345_v995.md#boundary), the [Turán–Nazarov inequality in BS13, Theorem 2.1, p. 556](../audits/literature/BS13/Yin_U001.md#bs13-u001) gives, for \(u>0\),
\[
                \Pr\{|Q_i|<C_\sigma e^{-J_\sigma-u}\}
                                      \ll e^{-u/s}.                  \tag{6}
\]
The exponents in the angular coordinate are purely imaginary, and with one term the event is empty.
Averaging over \(\omega\) proves (6) on the torus by Haar invariance.

The positive loss for index \(i\) is at most \(\log s+J_\sigma\) plus the positive part of \(\log(C_\sigma/|Q_i|)-J_\sigma\).
At each torus point the deleted indices have proportion \(\beta=k/n\).
Integrating the tail over the product of angles and indices, the last positive part on the deleted set contributes
\[
                 \ll\int_0^\infty\min(\beta,e^{-u/s})\,du
                          \ll s\beta\log(2/\beta).
\]
Using (5) for both the \(J_\sigma\) and finite contributions, each multiplied by \(\beta\), proves (3) since \(\lambda\le\beta\le2\lambda\) and \(\lambda\log(2/\lambda)\ll\epsilon\).

<a id="threshold"></a>
## From the first agreement to the whole map

It remains to show that \(T\le M+O(1)\) when \(M\) is in a suitable range.
First suppose there is one variable.
Normalize by simultaneous monomial and scalar multiplication to have ordinary polynomials with \(U(0)=1\), interchanging the rows and inverting all \(y_i\) if necessary.
Inversion preserves heights, and each transformed fiber differs from the original by a nonzero scalar and a common power of the variable.
Thus \(M,T,\tau\) are unchanged.
If there is a target at which \(P_i(0)=0\), temporarily discard it.
This removes at most one by distinctness.
For the remaining list use primes on \(M,\tau,\lambda,\epsilon\).
By nonnegativity \(M'\le n M/(n-1)\) and \(\tau'\le n\tau/(n-1)\), giving \(\lambda'\ll\lambda,\ \epsilon'\ll\epsilon\).

Use the [notation of C975 v4](Yin_C_G0975_v4.md#statement) for \(b,\ H(t)\) with \(H(0)=T\).
For an absolute \(a_0>0\) to be chosen, assume \(M\le a_0\log\log(1/\tau)\).
Then \(M'\le M+o(1)\), and by (2) there,
\[
                          H(1/b)\le M+o(1).
\]
Suppose \(T>M+2\).
By continuity choose \(0<t<1/b\) with \(H(t)=M+2\).
Set \(d=\lfloor1/t\rfloor+1\).
The [sparse initial presentation](Yin_C_G0975_v3.md#statement) to order \(d\) at depth \(t\), using \((d-1)t\le1\), gives polynomials \(A,B\) of degrees less than \(d\) with
\[
  A(0)=1,\qquad AV-BU\equiv0\bmod z^d,\qquad
  |\operatorname{supp} A|+|\operatorname{supp} B|+
       h_{\rm coeff}(A,B)\le L_0=\exp(\exp(C_0(1+M)))
\]
for an absolute \(C_0\), increasing it so \(L_0\ge2\).

Use [the largest gap as in C345 v995](Yin_C_G0345_v995.md#threshold).
Append \(d\) to the ordered union of the supports starting at zero.
Some consecutive \(u<v\) satisfy \(v-u\ge d/L_0\).
Drop all terms of degree at least \(v\) in both rows, retaining the notation.
The coefficient height cannot increase and \(AV-BU\) vanishes through degree \(v-1\).
If it is nonzero of order \(J\), then \(J\ge v\ge d/L_0\) and each retained exponent is at most \(u\le (1-1/L_0)J\).
Take \(x=\min(t,1/J)\).
We have \(Jx\ge1/L_0\) since \(dt\ge1\).
Choose \(a_0\) small enough that \(C_0 a_0<1/2\), so \(\log L_0\ll\sqrt{\log(1/\tau)}\) and \(L_0\lambda'\to0\).
The [contact estimate (1) of C975 v4](Yin_C_G0975_v4.md#statement) for the shortened pair and remaining targets gives
\[
  M+2=H(t)\le H(x)
     \le M'+O\left(\lambda' L_0
                    \left(1+M'+\log(2L_0^2/\lambda')\right)\right)
     =M+o(1)
\]
where the final estimate is an upper bound.
Here \(u'\log(2/u')\) increases for sufficiently small \(u'>0\), so even a much smaller \(\lambda'\) causes no loss.
This is impossible for sufficiently small \(\tau\).
Hence \(AV=BU\) identically and \(B\ne0\).
Using this presentation in (3) for the full list and then (4) gives \(T\le M+o(1)\), again impossible.
This proves \(T\le M+2\) in one variable below the stated threshold.

<a id="torus"></a>
## Returning to the original coefficient field and variables

For each fixed input take \(p=(1,m,\ldots,m^{r-1})\) and substitute \(X_j=z^{p_j}\) as \(m\to\infty\) through positive integers.
For large \(m\) this separates the union of the supports.
Hence all finite maxima are unchanged and linear independence persists.
As in [the lifting step of C904 v284](Yin_C_G0904_v284.md#lifting), the image probabilities tend weakly to torus probability, since each nonconstant character eventually has integral zero.
The integral of each continuous truncation of the logarithms below at a finite level therefore converges.

Here convergence of the untruncated heights follows from the same argument as (6).
At a fixed embedding, for each of the finitely many nonzero polynomials \(P_i,U,V\) take the threshold to be its largest coefficient modulus times \(e^{-u}\).
The corresponding sublevel probability is \(O(e^{-u/S})\), where \(S\) bounds the number of terms in this fixed list, on each of the separating circles and on the torus.
This follows directly from the supremum lower bound by a coefficient and the cited Turán–Nazarov inequality.
One member already bounds the lower tail for the joint logarithm.
Integrating the tails permits removal of the truncation.
Thus both \(M_m\to M\) and \(T_m\to T\) for the specialized inputs.
If \(M\le(a_0/2)\log\log(1/\tau)\), eventually \(M_m\le a_0\log\log(1/\tau)\), whence \(T\le M+2\) by the one-variable result.

Take \(a\le a_0/2\).
Under the hypothesis of (2) we have \(T\le m_0+2\), trivially if \(m_0=T\).
Apply the [sparse presentation theorem of C904 v284, (2)–(3)](Yin_C_G0904_v284.md#statement) to the original pair over \(K\).
Both the term count and the projective coefficient height are bounded by \(\exp(\exp(C_4(1+m_0)))\) with an absolute constant.
Using (3) and (4) and enlarging the constant in this last bound gives (2) and the asserted estimate on \(\mathcal E\).
Reducing \(a\) to ensure \(aC<1/2\) now gives the claimed asymptotic error, since \(\log L=o(\log(1/\tau))\).

The theorem compares complete fibers.
It gives no upper estimate for the remaining factors of a fiber when only one small factor is given.

## Assessment history

### Decision targets

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:26 |
| status | proved |
| reason | I accept (1)–(3) and the local error estimate. Contact at the edge of a gap forces a bounded presentation for the reduced map, and uniform integrability for each fixed input returns the result to all variables. The specialization limits agree with Boyd–Lawton and Issa–Lalín as recorded in IL13. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C975 v5 statement](#statement) | All quantifiers, normalizations, common factors, (1)–(3), local absolute error and the asymptotic range. |
| argument | [C975 v5 boundary](#boundary) | Both signs, deletion, invariance, the two minor bounds, (4)–(6) and integration on the product space. |
| argument | [C975 v5 threshold](#threshold) | Normalization, discarded target, depth choice, support gap, contact parameters, exact agreement and both contradictions. |
| argument | [C975 v5 torus](#torus) | Weak convergence, uniform tails at fixed input, both height limits, original field, final constants and scope. |
| dependency | [C975 v1 statement](Yin_C_G0975_v1.md#statement) | Projective distances, arbitrary local points, valued extensions, deletion and the position of the positive part. |
| dependency | [C975 v1 ordered pairs](Yin_C_G0975_v1.md#discriminant) | Arbitrary distinct lists, finite inequality (3) and the Vandermonde bound. |
| dependency | [C975 v1 energy](Yin_C_G0975_v1.md#energy) | The local positive part in (7) and uniformity in the complex projective point. |
| dependency | [C975 v1 full product](Yin_C_G0975_v1.md#upper) | Sign, radius, parameter and normalization in (8). |
| dependency | [C975 v2 heights](Yin_C_G0975_v2.md#height) | Formula (2), constants, actual degree and multiplicities over a splitting field. |
| dependency | [C975 v3 initial presentation](Yin_C_G0975_v3.md#statement) | Radius, agreement order, constant term, degree, support and coefficient height in (1). |
| dependency | [C975 v4 contact](Yin_C_G0975_v4.md#statement) | Monotonicity and continuity of the radial mean, (1)–(2) with the reduced list and all depth restrictions. |
| dependency | [C975 v4 places](Yin_C_G0975_v4.md#places) | Ordered energy for arbitrary targets, (3)–(5), fixed deletion count and both row replacements. |
| dependency | [C345 v995 statement](Yin_C_G0345_v995.md#statement) | Comparison with the rational map and the full orbit of an algebraic unit. |
| dependency | [C345 v995 boundary](Yin_C_G0345_v995.md#boundary) | Comparison of coefficient extraction, sublevel sets and the integrated bound. |
| dependency | [C345 v995 threshold](Yin_C_G0345_v995.md#threshold) | Truncation at the largest gap, relative separation and the lower bound on contact order times depth. |
| dependency | [C904 v276 logarithms](Yin_C_G0904_v276.md#sublevel) | Scaling (5) for complex coefficients, integrability and common null sets. |
| dependency | [C904 v284 statement](Yin_C_G0904_v284.md#statement) | Joint height and simultaneous original-field term and coefficient bounds in (1)–(3). |
| dependency | [C904 v284 lifting](Yin_C_G0904_v284.md#lifting) | Character test, separation of finite supports and lower truncation. |
| dependency | [C904 v285 statement](Yin_C_G0904_v285.md#statement) | Absolute Mahler height (1), additivity, nonnegativity and invariance under scalar and monomial multiplication. |
| dependency | [C904 v290 statement](Yin_C_G0904_v290.md#statement) | Extension of the field and the comparison with the width bound for reciprocal sources. |
| dependency | [BGH21 U001](../audits/literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, p. 4, absolute logarithmic height and normalized local weights. |
| dependency | [BS13 U001](../audits/literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, measurable subsets of an interval, imaginary frequencies and the absolute constant. |
| support | [IL13 specialization](../audits/literature/IL13/readme.md#specialization) | Theorems 1.1 and 1.2(i), pp. 759–760, attribution of the single and maximum integral limits. |
| review | [R2648](../audits/reviews/Yin_R_G2648_v1.md#finding) | Isolated independent review of the full statement, approximation argument, local errors, source uses and return to the original coefficient field. |

## Current assessment

[Selected decision](#decision-targets)
