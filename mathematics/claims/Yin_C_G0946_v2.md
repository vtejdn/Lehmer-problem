---
author: Yin
---

# A uniform gap for the permuted products from the leading coefficient in the carry variable

<a id="origin"></a>
## The coefficient selected by the largest carry

I developed this argument on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S36](../strategies/Yin_S_G0036.md#mixed).
The [permuted products](Yin_C_G0946_v1.md#statement) have strictly positive measure.
The earlier restrictions on small measure concern the offsets in the product and leave open highly correlated choices.
Here the integer part in the permutation gives another variable.
The leading coefficient in that variable is a truncated binomial product, whose two end gaps differ for the whole family.

<a id="statement"></a>
## An estimate for arbitrary subset sums

Use natural logarithms and the [one- and two-variable logarithmic Mahler measures](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m,m_2\), with Haar probability, including the scalar.
Let \(h\) be a positive odd integer, \(1\le b_1<\cdots<b_h\) integers and
\[
 b_I=\sum_{i\in I}b_i,\qquad
 D=\sum_{i=1}^h b_i,\qquad
 \mathcal S=\{b_I:I\subseteq\{1,\ldots,h\}\}.
\]
Take coprime integers \(1\le q<N\) with \(2D<N\).
Write
\[
 X_0(z)=(1-z^{N-D})\prod_{i=1}^h(1-z^{b_i})=\sum_{j=0}^N x_jz^j,\qquad
 P_q(z)=1+z^N+\sum_{j=1}^{N-1}x_j z^{[qj]_N},
\]
using least nonnegative residues.
Define
\[
 g=\left\lfloor\frac{qD}{N}\right\rfloor,\quad
 B=D-\frac{Ng}{q},\quad
 U_B(X)=\sum_{b_I\le B}(-1)^{|I|}X^{b_I}.
\]
If \(2g+1<q\), then with an absolute constant \(C\)
\[
 \boxed{
 m(P_q)\ \ge\ m(U_B)-C\frac{(2g+1)|\mathcal S|\log(2q)}{q}.}           \tag{1}
\]
In particular suppose \(b_h<2b_1\) and for some \(1\le r<h\)
\[
             \sum_{i=h-r+1}^h b_i\le B<
                                   \sum_{i=1}^{r+1} b_i .             \tag{2}
\]
Then \(m(U_B)\ge\log\theta\), where \(\theta>1\) solves \(\theta^3-\theta-1=0\).

For the choices in [C946 v1, (1)](Yin_C_G0946_v1.md#statement),
\[
 \boxed{\qquad
       m(P_q)\ \ge\ \log\theta-O(k/h^3)
       \qquad(k\to\infty)
       \qquad}                                                          \tag{3}
\]
uniformly over the primes and all the offset sets in that construction.
In particular no choice from that family has positive measures tending to zero.
This conclusion does not require the proposed divergence of the integral in [C946 v1, (16)](Yin_C_G0946_v1.md#limits).

<a id="carry"></a>
## Preserving the integer part of each exponent

For \(s\in\mathcal S\) put \(p_s=\lfloor qs/N\rfloor\) and define
\[
 F(X,Y)=\sum_{I\subseteq\{1,\ldots,h\}}(-1)^{|I|}
       \left(X^{b_I}Y^{-p_{b_I}}+X^{-b_I}Y^{1+p_{b_I}}\right).
\]
Then
\[
                     P_q(z)=F(z^q,z^N).
\]
Indeed the two exponents supplied by \(I\) in \(X_0\) are \(b_I,N-b_I\), both with sign \((-1)^{|I|}\).
For the second exponent use the term from \(-z^{N-D}\) and the complement of \(I\), since \(h\) is odd.
This is the [pairing in C946 v1](Yin_C_G0946_v1.md#groups).
For \(I\ne\varnothing\) the first exponent is in \((0,N)\), and \(q b_I\) is not divisible by \(N\).
The new exponents are then \([q b_I]_N\) and \(N-[q b_I]_N\).
The empty subset gives the two endpoints.
The formula respects all collisions by addition of coefficients.

The \(Y\)-width is \(2g+1\).
Indeed the full subset supplies both extremes with its unique subset sum \(D\).
The coefficient of \(Y^{1+g}\) is
\[
 \sum_{p_{b_I}=g}(-1)^{|I|}X^{-b_I}
        =(-1)^h X^{-D} U_B(X).
\]
Here \(p_{b_I}=g\) holds exactly when the complementary subset sum is at most \(B\).
Thus the [one-variable Jensen formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) in \(Y\) and integration in \(X\) give
\[
                              m_2(F)\ge m(U_B).
\]
For this step multiply by \(Y^g\) to clear the negative exponents.
Exceptional \(X\) where the leading coefficient vanishes form a finite set since \(U_B(0)=1\).

Apply the lower comparison in [C345 v161, (1)](Yin_C_G0345_v161.md#statement) with its \(H=q\), \(N\) unchanged, phase zero and width \(2g+1<q\).
The two exponents are coprime by hypothesis.
After collecting terms \(F\) has at most \(2|\mathcal S|\) terms, since \(p_s\) depends only on the sum \(s\).
The [sublevel estimate](Yin_C_G0345_v161.md#layers) in that comparison is uniform in the coefficients and in the exponents in \(X\).
It gives \(m_2(F)-m(P_q)\le C(2g+1)|\mathcal S|\log(2q)/q\), proving (1).

<a id="ends"></a>
## When the two end gaps differ

Under (2) exactly the subsets of cardinality at most \(r\) occur in \(U_B\).
The lowest exponent is zero and the next is \(b_1\).
The highest exponent \(W\) is the sum of the \(r\) largest \(b_i\), attained only by that subset.
Replace the smallest member \(b_{h-r+1}\) of the subset by \(b_{h-r}\).
This gives an occupied exponent \(W-b_{h-r+1}+b_{h-r}\), since all terms of cardinality \(r\) have the same sign and every smaller subset has sum at most \(W-b_{h-r+1}\).
But
\[
               0<b_{h-r+1}-b_{h-r}\le b_h-b_1<b_1.
\]
Thus the reflected exponent is absent.
The polynomial is neither reciprocal nor antireciprocal.

The highest coefficient is a sign and the constant is one.
After multiplying by a sign all irreducible factors can be taken monic integral.
At least one is neither reciprocal nor antireciprocal since products of polynomials reciprocal up to sign are again reciprocal up to sign.
Such a factor has no root zero or one, and [Smyth's theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives its logarithmic measure at least \(\log\theta\).
The other factors have nonnegative measure.
This proves the assertion under (2).

<a id="offsets"></a>
## All offsets in the proposed family

Take
\[
  h=2^k-1,\qquad M=h^4,\qquad A=2k+1,\qquad \beta=\frac A{h+1},
   \quad b_i=M+t_i,\qquad q=\left\lfloor\frac{N\beta}{M}\right\rfloor
\]
with \(h^{12}<N<h^{24}\) prime and \(1\le t_1<\cdots<t_h\le h^2\).
Then \(2D<N\), \(b_h<2b_1\) and \(1\le q<N\) for large \(k\).
For \(1\le j=|I|\le h\) the [error in C946 v1](Yin_C_G0946_v1.md#groups) is
\[
       \left|\frac{qb_I}{N}-j\beta\right|
       \le \frac DN+\frac{\beta}{M}\sum_{i=1}^h t_i
       \ll \frac{k}{h^2}=o\big((h+1)^{-1}\big).
\]
Since \(A\) is odd, the distance of \(j\beta\) from the nearest integer is at least \(1/(h+1)\).
Thus \(p_{b_I}=\lfloor j\beta\rfloor\) and \(g=A-1\).
Writing \(m=h-j\), this last carry occurs exactly when
\[
                     (m+1)A\le h+1 .
\]
Equivalently the complementary subset has size at most \(r=\lfloor(h+1)/A\rfloor-1\).
This also excludes the empty original subset, which has carry zero.
For large \(k\) we have \(1\le r<h\), and the equivalence with \(b_{I^c}\le B\) proves (2).

The sum of offsets of a subset is between zero and \(h^3\).
Hence \(|\mathcal S|\le(h+1)(h^3+1)\).
Furthermore \(q\gg k h^7\), \(2g+1\ll k\) and \(\log(2q)=O(k)\).
The error in (1) is \(O(k/h^3)\), proving (3).

<a id="limits"></a>
## The restriction on the carry

If \(qD<N\), then \(g=0\) and \(U_B\) is the entire binomial product.
The same pairing shows
\[
                    P_q(z)=(1-z^{N-qD})\prod_i(1-z^{qb_i})
\]
with zero measure, so there is no unconditional positive lower bound over the general choices in (1).
For a shrinking sequence with the error in (1) tending to zero, \(m(U_B)\to0\) is necessary.
This does not suffice to bound \(m(P_q)\) above.

The lower bound (3) concerns the whole polynomial.
It neither bounds the individual measures of all its nontorsion factors nor decides (16) of C946 v1.
Neither conclusion is needed to exclude the proposed family of whole polynomials from the construction of arbitrarily small positive measures.

## Assessment history

### Decision uniform-offset-gap

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:23 |
| status | proved |
| reason | I accept (1) through (3) after R2378. The extreme coefficient of the carry records the exact complementary subset cutoff, and its two end gaps differ for every permitted set of offsets. The number of distinct subset sums controls the error in the specialization theorem. I checked the zero-carry case as a boundary on any stronger assertion. This excludes the family of whole polynomials from the negative route and leaves (16) of v1 open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C946 v2](#statement) | The measure of the truncated product controls the measure after permutation, yielding a uniform gap for the full family in v1. |
| argument | [Integer part](#carry) | An exact Laurent polynomial and its leading coefficient. |
| argument | [Two gaps](#ends) | Nonreciprocity in the range of full cardinality layers. |
| argument | [Uniform estimate](#offsets) | All prescribed choices of offsets and prime moduli. |
| argument | [Scope](#limits) | The case of no carry and the remaining questions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The one- and two-variable integral conventions. |
| dependency | [C946 v1](Yin_C_G0946_v1.md#statement) | Parameters of the tested construction. |
| dependency | [C946 v1](Yin_C_G0946_v1.md#groups) | Pairing of subset sums and the rounding error. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula with the leading coefficient. |
| dependency | [C345 v161](Yin_C_G0345_v161.md#statement) | The one-sided estimate with growing width and term count. |
| dependency | [C345 v161](Yin_C_G0345_v161.md#layers) | The coefficient-independent sublevel bound. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The lower bound for a nonreciprocal irreducible factor. |
| support | [C946 v1](Yin_C_G0946_v1.md#limits) | The earlier necessary integral condition. |
| support | [R562 v161](../audits/reviews/Yin_R_G0562_v161.md#residue-progression-measure) | Review of the specialization theorem. |
| support | [R2369](../audits/reviews/Yin_R_G2369_v1.md#finding) | Review of the original construction. |
| review | [R2378](../audits/reviews/Yin_R_G2378_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-offset-gap)
