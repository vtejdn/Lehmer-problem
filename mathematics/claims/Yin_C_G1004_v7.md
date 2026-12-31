---
author: Yin
---

# A uniform Mahler gap for reciprocal solutions through order three

<a id="origin"></a>
## Using both ends of a reciprocal equation

I developed this argument on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The [order two argument](Yin_C_G1004_v1.md#statement) recovers two summands from an equation.
At order three the two comparison solutions need not span all solutions.
I use reversal to make the coefficient test apply, then remove the two comparison solutions by a differential operator.
The logarithmic derivative of what remains has bounded degree.

<a id="statement"></a>
## Equations and sums of three rational functions

Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with natural logarithms and multiplicities,
\[
           m(F)=\log|c|+\sum_i\log\max(1,|x_i|),
                 \qquad F=c\prod_i(z-x_i)\ne0.
\]
Write \(\theta=z\,d/dz\).
For each integer \(h\ge0\) there is a constant \(\delta_h>0\) with the following property.
Let \(P\in\mathbb Z[z]\) be nonzero of degree \(N\) and satisfy
\[
 P(z)=\epsilon z^N P(1/z),\qquad \epsilon\in\{1,-1\},\qquad
                   \sum_{i=0}^3 A_i(z)\theta^iP=0,                    \tag{1}
\]
where the complex polynomial coefficients have degrees at most \(h\) and are not all zero.
Then
\[
                \boxed{\quad m(P)=0\quad\text{or}\quad
                                             m(P)\ge\delta_h.\quad}  \tag{2}
\]
No restriction on coefficient sizes, root multiplicities or the number of roots off the circle is needed.

In particular, suppose the same nonzero reciprocal or antireciprocal integer polynomial is a sum of at most three nonzero complex rational functions, with at most \(s\) distinct finite nonzero zeros and poles in the union of their supports as divisors.
Then (2) holds with \(h=6s\).
The individual summands may have arbitrary orders at zero, infinity and the specified points.
The bound is for the polynomial obtained after the sum and cancellation.

<a id="reduction"></a>
## Reducing multiplicities and comparing equations

Suppose toward contradiction that (1) holds at fixed \(h\) along a sequence with \(m(P)\to0^+\).
We may take \(P(0)=1\) and leading coefficient \(\epsilon\), since a leading coefficient of modulus at least two costs \(\log2\), and multiplying by a sign changes neither (1) nor the measure.
The degrees go to infinity by finiteness at bounded degree and bounded measure, using the elementary symmetric functions.
A nonzero order zero equation is impossible.
Equations of order one can be differentiated once by \(\theta\) to produce an order two equation with the same bound on coefficient degrees.
Thus, by [C1004 v1 (2)](Yin_C_G1004_v1.md#statement) applied after restoring monicity, eventually the order is three.

A root \(x\) of multiplicity \(t\ge3\) must be a zero of \(A_3\).
Indeed \(x\ne0\), and the term of order \(t-3\) in the equation comes only from \(A_3\theta^3P\) with nonzero coefficient if \(A_3(x)\ne0\).
Take the entire factors of \(P\) at all roots of multiplicity at least three, with the original multiplicities, and normalize their product \(D\) to constant term one.
These roots are a union of full conjugacy classes stable under inversion, so \(D\) is integral by [primitive factorization](../audits/literature/Hun74/readme.md#primitive-products), with leading coefficient a sign.
Each of these irreducible factors has degree at most \(h\) and measure at most \(m(P)\).
By the same finiteness, all have measure zero eventually.
The remaining polynomial \(P/D\) has the same positive measure, is reciprocal up to sign and has degree tending to infinity.
It satisfies a third order equation with coefficient degrees bounded in terms of \(h\).
In fact conjugating the operator by \(D\) replaces \(\theta\) by \(\theta+\theta D/D\), where \(\theta D/D\) is a sum of terms \(t z/(z-x)\) over at most \(h\) distinct points.
If \(Q\) is the product of their distinct linear factors, this rational function has denominator \(Q\) and numerator degree at most \(h\) after clearing.
The coefficients of \((\theta+\theta D/D)^i\) after multiplication by \(Q^i\) have degrees at most \(ih\), by the product rule and induction.
Multiplying the conjugated equation by \(Q^3\) suffices and gives coefficient degrees at most \(4h\).

Relabel the reduced polynomial as \(P\), its degree as \(N\), the sign as \(\epsilon\) and the fixed degree bound as \(h\).
In particular all root multiplicities are now at most two.
Use the coefficient norm \(\|B\|=\sum_j|[z^j]B|\).
Put \(a_i=N^i A_i/\max_j\|N^j A_j\|\) using the new coefficients and write
\[
  \mathcal L=\sum_{i=0}^3 a_i(z)(\theta/N)^i,\qquad
  a(z,X)=\sum_{i=0}^3 a_i(z)X^i,\qquad
  b(z,X)=z^h a(1/z,1-X)=\sum_{i=0}^3 b_i(z)X^i .
\]
The reversal \(F\mapsto z^N F(1/z)\) exchanges \(\theta/N\) with \(1-\theta/N\) and multiplication by \(f(z)\) with multiplication by \(f(1/z)\).
Therefore the operator with coefficients \(b_i\) also annihilates \(P\).
Both leading coefficients are nonzero.
Unless the two coefficient lists are proportional over \(\mathbb C(z)\), elimination by the leading coefficients gives an equation of order at most two and coefficient degrees at most \(2h\).
The order two result again excludes such a subsequence.
Consequently we may assume
\[
                a(z,X)b(z,Y)=a(z,Y)b(z,X)                             \tag{3}
\]
identically.

<a id="simple"></a>
## The coefficient at one end cannot disappear

Take a subsequence along which \(a\) converges coefficient by coefficient to \(a_*\), which is nonzero by the normalization and the fixed coefficient degrees.
Then \(b\) converges to \(b_*(z,X)=z^h a_*(1/z,1-X)\), also nonzero.
We have
\[
                               a_*(z,0)=0 .                           \tag{4}
\]
Indeed \(T=\theta P/P\) has all its coefficients through \(h\) bounded by \(O_h(\sqrt{N\log N})\) by [C1004 v5 (6)](Yin_C_G1004_v5.md#moments), using the multiplicity bound.
For the quotient \(F_i=((\theta/N)^iP)/P\), the identity \(F_{i+1}=(\theta F_i+T F_i)/N\) starting at \(F_0=1\) gives coefficients tending to zero through that fixed degree for \(i=1,2,3\).
Thus the coefficients of \(a_0\) vanish in the limit by \(\sum_i a_i F_i=0\).

By the limit in (3), \(a_*\) and \(b_*\) are proportional over \(\mathbb C(z)\).
Their orders at \(X=0\) are the same, and the order for \(b_*\) at zero is the order for \(a_*\) at \(X=1\).
By (4) both are at least one.
They are exactly one since their sum is at most three.
Consequently \(\|a_1\|\) is bounded away from zero along this subsequence.

Use [C1004 v5 (1)–(5)](Yin_C_G1004_v5.md#statement) with \(l=2\), \(r=3\) and its stated example of an admissible length.
The coefficient threshold holds eventually.
There are a fixed \(L\) and, for each sufficiently large member, integers \(u_b\) such that
\[
  U=\prod_{b\mid L}(1-z^b)^{u_b},\qquad \mathcal L U=0,\qquad
  \sum_{b\mid L} b |u_b|\ll_h\sqrt{N\log N},\qquad
  \log\|P\|_\infty\ll_h\sqrt N\log N,                                  \tag{5}
\]
where the last norm is the maximum on the unit circle.
Let \(w=\sum b u_b\), \(M=N-w\).
By (3), \(\mathcal L\) and its reversed equation have the same rational solutions, so \(z^N U(1/z)\) is also a solution of \(\mathcal L\).
It equals \(z^M U(z)\) times a sign.
Here \(M>0\) eventually.

<a id="residual"></a>
## The remaining first order equation

Put \(H=P/U\).
Conjugate \(\mathcal L\) by \(U\) to form \(Y\mapsto U^{-1}\mathcal L(UY)\).
It kills \(1,z^M,H\).
Writing \(E=1-z^L\), multiply the resulting equation by \(E^3\), obtaining an operator
\[
                          \sum_{i=0}^3 c_i(z)\theta^i
\]
with polynomial coefficients of degrees at most \(h+3L\) and \(c_3\ne0\).
Indeed the logarithmic derivative \(\theta U/U\) has denominator dividing \(E\) with numerator of degree at most \(L\) after clearing, and the product rule applies as in the reduction above.
It follows from the first two solutions that \(c_0=0\) and \(M c_1+M^2 c_2+M^3 c_3=0\).
Therefore the operator is exactly
\[
             \big(c_3(z)\theta+c_2(z)+M c_3(z)\big)\theta(\theta-M).
\]
Here the coefficients act on the left and differentiation in the right factor involves only constants.

Let \(G=\theta(\theta-M)H\).
By [C1004 v6 (2)](Yin_C_G1004_v6.md#statement) with (5), \(G\) is nonzero and has a number of distinct finite nonzero zeros tending to infinity.
On the other hand
\[
                     \frac{\theta G}{G}=-\frac{c_2+M c_3}{c_3}.
\]
Each finite nonzero zero \(x\) of order \(k\) gives a pole on the left with residue \(kx\ne0\).
There are at most \(h+3L\) possible points on the right, a contradiction.
This proves (2).

<a id="sums"></a>
## From three rational summands to the equation

Let \(P\) be the sum of \(t\le3\) nonzero rational functions \(Y_i\) as in the statement.
Write \(Q\) for the product of the linear factors at the distinct finite nonzero zeros and poles in their union, each taken once.
For \(0\le j\le t\) write
\[
                     B_{ij}= Q^j\frac{\theta^j Y_i}{Y_i}.
\]
These are polynomials of degree at most \(js\).
The case \(j=1\) follows since the logarithmic derivative is the order at zero plus a sum of signed integer multiples of \(z/(z-x)\).
Starting at \(B_{i0}=1\), the recursion
\[
            B_{i,j+1}=Q\theta B_{ij}-j(\theta Q) B_{ij}+B_{i1}B_{ij}
\]
proves the degree bound.

Consider the matrix with these \(t\) rows and \(t+1\) columns over \(\mathbb C(z)\).
Let its rank be \(b\), and choose \(b\) rows and \(b\) columns giving a nonzero minor.
Add any other column and use the signed maximal minors on those rows and \(b+1\) columns as a column dependence.
Expansion with a duplicated row gives zero on the chosen rows, hence on every row by the rank.
Extend the dependence by zeros to all columns, calling the resulting polynomial coefficients \(D_j\).
They are not all zero since the original minor occurs.
For each nonzero \(D_j\) its degree is bounded by \(s\) times the sum of the chosen \(b+1\) column indices other than \(j\), now including the added column in the list.
Thus \(A_j=D_j Q^j\) have degrees at most \(s\sum_{j=0}^t j\le6s\).
Multiplying the dependence for row \(i\) by \(Y_i\) shows that each summand satisfies the linear equation with these coefficients, and so does their sum.
This gives (1) with unused coefficients zero.

The proof bounds the degrees of the coefficients using the distinct points.
It permits unbounded powers and cancellations among the summands.
It gives no positive lower bound independent of \(h\) or \(s\) and no representation with bounded \(h\) for arbitrary reciprocal integer polynomials.

## Assessment history

### Decision order-three-gap

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:12 |
| status | proved |
| reason | I adopt (1)–(5) and the rational sum corollary after R2977. The chain review checked the applicable arguments of v1, v2, v4, v5 and v6, including the row sum correction in v2, with the recorded external inspection limits. I checked the compatibility of the reversed equations under a possible leading coefficient drop, the degree after clearing repeated roots, the action of the conjugated operator on both monomials and the minors for three rational functions. The result requires a fixed bound on the degrees of the coefficients or on the number of distinct finite nonzero zeros and poles in the stated representation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1004 v7](#statement) | A uniform positive Mahler gap for reciprocal or antireciprocal integral solutions through order three at fixed coefficient degree, and the corresponding result for up to three rational summands. |
| argument | [Lower orders and multiplicities](#reduction) | Removing high multiplicities and comparing the reversed equation. |
| argument | [Limiting equation](#simple) | Two simple roots in the limiting polynomial in the Euler variable and two rational solutions. |
| argument | [First order](#residual) | Zero count after removing the two rational solutions. |
| argument | [Rational functions](#sums) | Clearing denominators and obtaining coefficient degrees at most six times the number of points. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [C1004 v1](Yin_C_G1004_v1.md#statement) | Gap for equations of order two. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#moments) | Initial logarithmic coefficients. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#statement) | Rational solution and circle norm. |
| dependency | [C1004 v6](Yin_C_G1004_v6.md#statement) | Divergence in the number of distinct zeros. |
| review | [R2977](../audits/reviews/Yin_R_G2977_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-order-three-gap)
