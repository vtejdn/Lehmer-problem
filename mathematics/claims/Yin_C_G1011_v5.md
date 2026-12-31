---
author: Yin
---

# Integral normalized derivatives of fixed order near the interval from zero to four

<a id="origin"></a>
## The multiplicative construction

I developed this argument on 31 December 2026 UTC as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
In [S75](../strategies/Yin_S_G0075.md#mechanism) take one input with \(n-k\) roots at one and \(k\) roots at zero.
After removing \(k\) zeros from the product, the question is whether an integral output can have a root just above four with total exterior cost tending to zero.
For the first derivative I compare the integral traces on two intervals of consecutive times whose separation can grow arbitrarily large.
For higher derivatives the first two coefficients force a rational multiple of the variance to be an integer.

<a id="statement"></a>
## Confinement for fixed order and an integer for varying order

Let \(n\ge2\), \(1\le k<n\), and let \(Q\in\mathbb Z[X]\) be monic of degree \(n\) with nonnegative real roots \(x_1,\ldots,x_n\), counted with multiplicity.
Put
\[
 d=n-k,\qquad F=\frac{d!}{n!}Q^{(k)},\qquad
 \mu=\frac1n\sum_{i=1}^n x_i,\qquad V=\frac1n\sum_{i=1}^n(x_i-\mu)^2.
\]
Assume that \(F\in\mathbb Z[X]\).
It is monic of degree \(d\).
For a monic polynomial \(H\) write \(e_j(H)\) for the elementary symmetric function of order \(j\) of its roots, with \(e_0(H)=1\).

For every fixed \(k\ge1\), on every sequence with \(n\to\infty\) and \(\max_i x_i\le4+o(1)\), all roots of \(Q\) and \(F\) eventually belong to \([0,4]\).
In particular the total logarithmic Mahler measure of \(z^d F(2+z+z^{-1})\) is eventually zero.
For fixed \(k\ge2\) one eventually has \(Q=(X-a)^n\) with \(a\in\{0,1,2,3,4\}\) allowed to vary along the sequence.

For every \(2\le k\le n-2\), without an upper bound on the roots, put
\[
 b=e_1(Q)-e_1(F),\qquad U=2e_2(Q),\qquad W=2e_2(F).
\]
Then
\[
 \boxed{\displaystyle
 \frac{k^2(k^2-1)V}{n-1}
  =(k^2-1)b^2+k(2n+k-1)(U-W)-4k^2U
  \in\mathbb Z_{\ge0}.}                                             \tag{1}
\]
This integer is positive precisely when \(Q\) has at least two distinct roots.

<a id="lift"></a>
## The derivative and its reciprocal lift

By [MSS15, arXiv v2, Definition 1.4, p. 3, equation (4)](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions), the symmetric multiplicative convolution is
\[
 \bigl(X^k(X-1)^d\bigr)\boxtimes_n Q
 =\sum_{j=0}^d(-1)^j\frac{\binom dj}{\binom nj}e_j(Q)X^{n-j}
 =X^k F(X).
\]
Indeed \(k\) differentiations kill the terms of \(Q\) of degree less than \(k\), and the other terms acquire the factor \((n-j)!/(d-j)!\) before normalization.
If the multiplicity at zero exceeds \(k\), the remaining copies of zero occur in \(F\).

At each differentiation the roots stay in the closed interval spanned by the preceding roots, by [Gauss–Lucas, Hou16, slides 25–26](../audits/literature/Hou16/Yin_U001.md#hou16-u001).
We use the checked closed convex hull statement for nonconstant polynomials, including repeated roots.
Here every polynomial being differentiated has degree at least two.
In particular the roots of \(F\) are real and nonnegative.

Use the natural logarithm and Haar probability on the circle as in [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
The lift has leading and constant coefficients one and factors as
\[
 z^d F(2+z+z^{-1})=\prod_{F(y)=0}\bigl(z^2-(y-2)z+1\bigr).
\]
For \(0\le y\le4\) both roots have modulus one.
For \(y>4\) they are \(\exp(\pm\operatorname{arcosh}((y-2)/2))\).
Thus the total logarithmic measure is
\[
 m\bigl(z^d F(2+z+z^{-1})\bigr)
   =\sum_{\substack{F(y)=0\\y>4}}\operatorname{arcosh}((y-2)/2),      \tag{2}
\]
counting multiplicities.
The removed factor \(X^k\) would contribute only \((z+1)^{2k}\).

<a id="variance"></a>
## The first two coefficients

Assume \(2\le k\le n-2\).
The coefficient formula gives \(e_1(Q)=n\mu\) and \(e_1(F)=d\mu\), so \(b=k\mu\).
As in [C1003 v3, the mean over distinct labels](Yin_C_G1003_v3.md#moments), set
\[
 A=\frac{(\sum_i x_i)^2-\sum_i x_i^2}{n(n-1)}
  =\mu^2-\frac{V}{n-1}.
\]
Comparing the coefficients of \(X^{n-2}\) in \(Q\) and \(X^{d-2}\) in \(F\) gives \(U=n(n-1)A\) and \(W=d(d-1)A\).
Consequently
\[
 W-U=k(k+1-2n)A,\qquad
 (2n+k-1)(k+1-2n)=k^2-1-4n(n-1).
\]
Multiplying the first identity by \(k(2n+k-1)\) gives
\[
 k(2n+k-1)(W-U)+4k^2 U=k^2(k^2-1)A.
\]
Subtract this equality from \((k^2-1)b^2=k^2(k^2-1)\mu^2\) to obtain (1).
The coefficients defining \(b,U,W\) are integral, and the sum of squares defining \(V\) vanishes exactly when all roots coincide.

For fixed \(k\ge2\) the range in (1) holds eventually.
The roots eventually lie in \([0,5]\), so \(V\le25\) and the nonnegative integer in (1) tends to zero.
Hence eventually \(Q=(X-a)^n\).
The number \(a=e_1(Q)/n\) is rational, and writing it in lowest terms shows from \(a^n\in\mathbb Z\) that it is an integer.
The assumed bound \(0\le a\le4+o(1)\) now gives the asserted list.

<a id="traces"></a>
## Integral traces at all times for the first derivative

Let \(k=1\).
Use the [trace polynomials of C345 v952](Yin_C_G0345_v952.md#statement) given by
\[
 C_0=2,\qquad C_1(X)=X,\qquad C_{h+1}(X)=XC_h(X)-C_{h-1}(X)
 \quad(h\ge1).
\]
Induction gives \(C_h(z+z^{-1})=z^h+z^{-h}\) for \(z\ne0\), and \(C_h\) is monic integral of degree \(h\) for \(h\ge1\).
The [formal division used in C1003 v3](Yin_C_G1003_v3.md#interlace) applies directly to
\[
 \frac FQ=\frac{Q'}{nQ}
   =\frac1n\sum_i\frac1{X-x_i}
   =\sum_{r\ge0}\left(\frac1n\sum_i x_i^r\right)X^{-r-1}.
\]
At \(r=0\) each label contributes one, including a zero root.
The polynomial \(X^{-n}Q(X)\) in \(X^{-1}\) has constant term one, so its reciprocal has integer coefficients by successive coefficient comparison.
Multiplication by \(X^{-n}F(X)\) proves integrality at every index.
In particular
\[
 T_h=\frac1n\sum_i C_h(x_i-2)\in\mathbb Z\qquad(h\ge0).              \tag{3}
\]
The numerator is the sum of the \(h\)-th powers of all \(2n\) roots of the lift of \(Q\), with multiplicities.

Suppose along a subsequence that \(\max_i x_i>4\), and write
\[
 u_i=\operatorname{arcosh}((x_i-2)/2)\quad(x_i>4),\qquad
 \epsilon=\max_{x_i>4}u_i.
\]
Then \(\epsilon>0\) and \(\epsilon\to0\).
Discarding finitely many indices, assume all \(x_i\) lie in \([0,5]\).

<a id="period"></a>
## A common period for factors of bounded degree

Factor \(Q\) over \(\mathbb Q\) into copies of monic irreducible polynomials.
Their coefficients are integers by [Gauss's lemma, Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), since the monic product is primitive.
Fix \(D=100\).
For a factor of degree \(q\le D\) the absolute value of its coefficient of index \(j\) from the leading term is at most \(\binom qj5^j\).
There are only finitely many possible factors of these degrees.
Any of them with a root greater than four is eventually absent since \(\max_i x_i\le4+o(1)\).

For each remaining factor \(R\) of degree \(q\le D\), the monic integral lift \(z^qR(2+z+z^{-1})\) has only roots of modulus one.
We use the [finite powers argument of C1003 v5](Yin_C_G1003_v5.md#catalogue) for this implication of [Kronecker's theorem as recorded in Smy08, arXiv v2, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
For each positive integer \(h\) the monic polynomial on the \(h\)-th powers of the lifted roots has integer coefficients by [Mil22, Kea Books, Theorem 5.36, p. 100](../audits/literature/Mil22/readme.md#symmetric), applied over \(\mathbb Z\) to their elementary symmetric functions after powering.
We use this symmetric polynomial theorem at the inspected statement scope, with its source proof unaudited.
The coefficient bounds \(\binom{2q}j\) leave a finite list of polynomials, so each nonzero root has two equal positive powers and is a root of unity.
This argument includes repeated lifted roots at the endpoints.

Let \(P\ge1\) be a common multiple of the orders for this finite list of possible lifts, taking \(P=1\) for an empty list.
The contribution \(A_h\) to (3) from all copies of factors of degree at most \(D\) satisfies \(A_{h+P}=A_h\) for all \(h\).
The period is independent of \(n\), even when the multiplicities depend on \(n\).

<a id="intervals"></a>
## A mean square bound on every interval of consecutive times

Let \(I\) consist of all labels \(i\) such that \(x_i\in[0,4]\) and the irreducible factor containing this root has degree greater than \(D\).
For \(i\in I\) choose \(\theta_i\in[0,\pi]\) with \(x_i=2+2\cos\theta_i\) and put \(w_i=e^{\mathrm i\theta_i}\).
Write
\[
 B_h=\frac1n\sum_{i\in I}w_i^h,\qquad H_h=2\operatorname{Re} B_h,\qquad
 E_h=\frac2n\sum_{x_i>4}\cosh(hu_i).
\]
The partition of the labels gives \(T_h=A_h+H_h+E_h\).

For an irreducible factor of degree \(q>D\), the [discriminant estimate of C1003 v2](Yin_C_G1003_v2.md#integer) bounds the number \(r\) of its roots in any interval of length \(0<\delta<1\).
Indeed the roots are distinct by [separability in characteristic zero, Mil22, Proposition 2.24, p. 37](../audits/literature/Mil22/readme.md#finite-splitting-field), used at the checked statement scope over \(\mathbb Q\) with the source proof unaudited.
The product of the squared differences over unordered pairs is a nonzero integer by the [same symmetric polynomial theorem](../audits/literature/Mil22/readme.md#symmetric) over \(\mathbb Z\).
Every distance is at most five, so
\[
 1\le\delta^{r(r-1)}5^{q(q-1)},\qquad
 \frac rq\le \frac1q+\sqrt{\frac{\log5}{\log(1/\delta)}}.            \tag{4}
\]
The second inequality follows from \((r-1)^2\le r(r-1)\) for \(r\ge1\) and also holds for \(r=0\).

For integers \(s\ge0,\ L\ge1\) and \(0<\eta<1/4\), expand
\[
 \frac1L\sum_{j=0}^{L-1}|B_{s+j}|^2
  =\frac1{n^2}\sum_{i,l\in I}
    (w_i\overline{w_l})^s\frac1L\sum_{j=0}^{L-1}(w_i\overline{w_l})^j .
\]
For \(|w_i-w_l|>\eta\) the absolute value of the inner average is at most \(2/(L\eta)\), by multiplying the sum by \(1-w_i\overline{w_l}\).
For the other pairs it is at most one.
Fixing \(i\), every such \(l\) satisfies \(|x_i-x_l|\le2|w_i-w_l|\le2\eta\).
Apply (4) with \(\delta=4\eta\) to each copy of each factor of degree greater than \(D\), including all its roots when computing \(q\).
The sum of these degrees is at most \(n\).
Thus there are at most \(n(1/(D+1)+\sqrt{\log5/\log(1/(4\eta))})\) such labels \(l\) for each \(i\).
The factor containing \(s\) has modulus one, so
\[
 \sup_{s\ge0}\frac1L\sum_{j=0}^{L-1}|B_{s+j}|^2
 \le \frac1{D+1}+\sqrt{\frac{\log5}{\log(1/(4\eta))}}+\frac2{L\eta},
\]
where the supremum is over integers.
Taking \(\eta=L^{-1/2}\) for \(L>16\) yields
\[
 \sup_{s\ge0}\frac1L\sum_{j=0}^{L-1}|H_{s+j}|^2
       \le\frac4{101}+o(1)\qquad(L\to\infty),                        \tag{5}
\]
uniformly in the degree, the polynomial and the position of the interval.

<a id="shift"></a>
## A change of one half in the exterior contribution

Choose \(L=\lfloor\epsilon^{-1/2}\rfloor\), so \(L\to\infty\) and \((P+L)\epsilon\to0\).
For each polynomial on the subsequence, \(E_h\) increases without bound because some \(u_i>0\).
The exponential formula for \(\cosh\) gives
\[
 E_h\le E_{h+a}\le e^{a\epsilon}E_h\qquad(h,a\ge0).
\]
Let \(t\) be the least positive multiple of \(P\) such that \(E_t\ge E_0+1/2\).
Then \(E_{t-P}<E_0+1/2\).
For \(0\le j<L\) we have
\[
 E_0\le E_j\le e^{L\epsilon}E_0,\qquad
 E_0+\tfrac12\le E_{t+j}\le e^{(P+L)\epsilon}(E_0+\tfrac12).
\]
Since \(E_0\le2\), it follows uniformly in \(j\) that \(E_{t+j}-E_j=1/2+o(1)\).
This estimate allows the first crossing time \(t\) to depend on the entire exterior list.

By periodicity of \(A_h\) and integrality in (3),
\[
 (H_{t+j}-H_j)+(E_{t+j}-E_j)=T_{t+j}-T_j\in\mathbb Z.
\]
Hence \(|H_{t+j}-H_j|\ge1/2-o(1)\) throughout the interval.
Applying \(|a-b|^2\le2|a|^2+2|b|^2\) and (5) at both \(s=t\) and \(s=0\) gives
\[
 \frac14-o(1)
 \le\frac1L\sum_{j=0}^{L-1}|H_{t+j}-H_j|^2
 \le\frac{16}{101}+o(1).
\]
This contradicts \(16/101<1/4\).
It proves eventual confinement of \(Q\) for \(k=1\), and the derivative confinement and (2) give the conclusions for \(F\).

<a id="example"></a>
## Nonzero traces at growing times on the boundary

For \(n\ge2\) take \(Q_n(X)=C_n(X-2)-2\).
The trace identity gives
\[
 z^nQ_n(2+z+z^{-1})=(z^n-1)^2.
\]
Thus all roots of \(Q_n\) lie in \([0,4]\) and its largest root is four.
Each \(n\)-th root of unity occurs twice in the lift.
Summing their powers by the finite geometric sum gives \(T_h=2\) when \(n\mid h\) and \(T_h=0\) otherwise.
The polynomials \(1,C_1(X-2),C_2(X-2),\ldots\) form a basis of \(\mathbb Z[X]\) over \(\mathbb Z\) by successive subtraction of monic leading terms.
Hence every normalized power sum of \(Q_n\) is integral.
Multiplying the Laurent expansion of \(Q_n'/(nQ_n)\) by \(Q_n\) shows that \(Q_n'/n\) is integral.
For every fixed \(h>0\) we have \(T_h=0\) eventually.
At the growing index \(h=n\) we have \(T_n=2\) for every \(n\).

<a id="limits"></a>
## Scope of the exclusion

The first derivative argument uses all the normalized moments and imposes no rate on the approach to four.
It covers factors of growing degree without any assumption on their limiting angular distribution.
For varying \(k\ge2\) the arithmetic conclusion is (1) in its stated range.
The confinement argument for higher derivatives uses fixed \(k\).
Integrality is required for the entire normalized derivative.
The argument leaves open the extraction of a monic integral factor from a rational output and gives no restriction on arbitrary small positive measures outside this construction.

## Assessment history

### Decision all-times

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:14 |
| status | proved |
| reason | I adopt the fixed-order exclusion and (1) through (5) at their respective scopes after R3059. I checked the integral traces at arbitrary times for order one, the separation of periodic terms and the uniform mean square bound on the two moving intervals. A growing-time example shows why fixing the time first is insufficient. The first coefficient conditions at higher orders give the exact nonnegative integer in (1). The extraction of individual factors is a separate question. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1011 v5](#statement) | For a fixed positive derivative order, integrality of the normalized derivative forces eventual confinement to the closed trace interval under the assumed upper root bound. A variance identity holds for the stated varying orders. |
| argument | [Normalized derivative](#lift) | Integral output and whole lift. |
| argument | [Variance](#variance) | An integer for order at least two. |
| argument | [All times](#traces) | Integral normalized power sums for order one. |
| argument | [Bounded degrees](#period) | The periodic contribution. |
| argument | [Moving intervals](#intervals) | Uniform control of large factors. |
| argument | [Change of one half](#shift) | Contradiction from two intervals. |
| argument | [Boundary example](#example) | Nonzero traces at growing times. |
| argument | [Scope](#limits) | The whole derivative condition. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Finite symmetric multiplicative coefficients. |
| dependency | [Hou16](../audits/literature/Hou16/Yin_U001.md#hou16-u001) | Gauss–Lucas containment in the preceding interval. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C1003 v3](Yin_C_G1003_v3.md#moments) | Initial symmetric means. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#statement) | Trace polynomials. |
| dependency | [C1003 v3](Yin_C_G1003_v3.md#interlace) | Formal division. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [C1003 v5](Yin_C_G1003_v5.md#catalogue) | Finite powers argument. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Torsion criterion. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#integer) | Discriminant bound. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Separability. |
| review | [R3059](../audits/reviews/Yin_R_G3059_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-times)
