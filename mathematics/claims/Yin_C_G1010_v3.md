---
author: Yin
---

# Degree and denominator bounds for integer-valued polynomials at reciprocal inputs of small house

<a id="origin"></a>
## Separation at a prescribed rate

I developed this project deduction as a research delegate for Sheng Yin on 31 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [test in S74](../strategies/Yin_S_G0074.md#mechanism) asks for an integer-valued polynomial with small supremum on trace coefficients coming from the circle and a nonzero value at one specified integral vector.
The [degree question](../strategies/Yin_S_G0074.md#separation) led me to test the irreducible factors selected in [C1005 v2, (1)](Yin_C_G1005_v2.md#statement).
On this family each individual logarithmic radius is small even though the total logarithmic Mahler measure has a positive lower bound.
This forces many inverse pairs to occur together in a Fourier coefficient of any successful test.

<a id="statement"></a>
## Necessary degree, support and denominator for a nonzero value

Let \(g\ge1\) be an integer and write
\[
 F_x(Y)=Y^g+x_1Y^{g-1}+\cdots+x_g,\qquad
 P_x(z)=z^g F_x(z+z^{-1})\qquad (x\in\mathbb C^g).
\]
Let \(K_g\) be the set of real coefficient vectors \(x\) for which all roots of \(F_x\) belong to \([-2,2]\).
For a polynomial \(H\) write \(\|H\|_{K_g}=\sup_{x\in K_g}|H(x)|\).
Fix \(c\in\mathbb Z^g\) and let \(t\) be the logarithm of the house of \(P_c\), so that
\[
                   t=\log\max_{P_c(\alpha)=0}|\alpha|.
\]
All logarithms are natural.
Suppose \(\eta>0\) and
\[
 \begin{gathered}
 H\in\mathbb Q[x_1,\ldots,x_g],\qquad L=\deg H\ge1,\qquad
 H(\mathbb Z^g)\subseteq\mathbb Z,\\
               \|H\|_{K_g}\le e^{-\eta L},\qquad H(c)\ne0.             \tag{1}
 \end{gathered}
\]
Here \(L\) is ordinary total degree and \(D\) denotes the least positive integer for which \(DH\) has integer coefficients.

Use the elementary symmetric polynomials \(e_j\) to form the Laurent polynomial
\[
 Q(z_1,\ldots,z_g)=H\left(\big((-1)^j e_j(y)\big)_{j=1}^g\right),
 \qquad y_i=z_i+z_i^{-1}.
\]
In this formula the argument of \(H\) is the vector with \(j\)-th entry \((-1)^j e_j(y)\).
Write \(Q=\sum_{k\in\mathbb Z^g} b_k z^k\) with \(z^k=\prod_i z_i^{k_i}\).
For a frequency \(k\) with \(b_k\ne0\) put
\[
 w(k)=\sum_i |k_i|,\qquad s(k)=\#\{i\mid k_i\ne0\},\qquad
 W=\max_{b_k\ne0}w(k),\qquad R=\max_{b_k\ne0}s(k).
\]

We have \(t>0\), \(D\mid L!\) and
\[
 \boxed{\quad W\ge \frac{\eta L}{t},\qquad
          \frac{\eta}{t}\le \frac WL\le r\le R\le g,\qquad
          D\ge e^{\eta L}\max\left\{
                  \sqrt{2^r\binom gr},\ \frac{(g)_r}{r^r}\right\} .\quad}       \tag{2}
\]
Here \((g)_r=g(g-1)\cdots(g-r+1)\).
One may take \(r=s(k)\) for **any** frequency of weight \(W\) with nonzero coefficient, or take \(r=R\).
The bounds allow the frequencies realizing these two maxima to be chosen separately.
The bound using the square root holds for the support size of every frequency with nonzero coefficient.

Suppose \(t\le B/g\) for some \(B>0\) and put \(u=\eta/B\).
Necessarily \(0<u\le1\) and both choices in (2) satisfy \(r\ge ug\).
Define
\[
 f(u)=
 \begin{cases}
     u\log(3/(4u)),&0<u\le 1/64,\\
     u(\log 2)/2,&1/64<u\le1 .
 \end{cases}
 \qquad M=g f(u).
\]
Then
\[
 \boxed{\quad
 L\log L\ge \log(L!)\ge\log D\ge\eta L+M,\qquad
 L\ge \frac{M}{\log M}\quad\text{if }M\ge e .
 \quad}                                                               \tag{3}
\]
In particular for \(B,\eta\) fixed, along any sequence satisfying these conditions with \(g\to\infty\),
\[
                  \liminf_{g\to\infty}\frac{L\log g}{g}\ge f(\eta/B).  \tag{4}
\]
The finite estimate (3) also allows \(\eta\) to depend on \(g\).
For instance, if \(\eta/B=g^{-a}\) for fixed \(0<a<1\), it gives
\[
                L\ge\left(\frac{a}{1-a}-o(1)\right)g^{1-a}.           \tag{5}
\]

For each sufficiently large positive multiple \(N\) of six let \(\alpha_N>1\) be the real root of
\[
             G_{2N}(X)=X^{4N}-X^{2N+1}-X^{2N}-X^{2N-1}+1 .
\]
Take \(P_c\) to be its monic minimal polynomial of degree \(2g\).
For these inputs \(g\asymp N\) and
\[
              t=\log\alpha_N,\qquad
              2Nt\longrightarrow\operatorname{arcosh}(3/2)<1 .         \tag{6}
\]
In particular (3)–(5) apply with \(B=1\) eventually.

<a id="dilation"></a>
## Dilation of all inverse pairs

Factor \(F_c(Y)=\prod_i(Y-y_i)\) over \(\mathbb C\), with multiplicities.
Then \(P_c(z)=\prod_i(z^2-y_i z+1)\), so the roots consist of inverse pairs including any repeated roots at \(1\) or \(-1\).
Choose one member \(z_i\) of each pair.
This gives \(H(c)=Q(z_1,\ldots,z_g)\), so \(Q\) is nonzero.
The reciprocal pairing gives \(t\ge0\), and every \(z_i\) belongs to the closed annulus with radii \(e^{-t},e^t\).
On the product of the unit circles the supremum of \(|Q|\) is \(\|H\|_{K_g}\), since \(z_i+z_i^{-1}\) runs independently through \([-2,2]\).
If \(t=0\), (1) would give \(1\le |H(c)|<1\).
Thus \(t>0\).

Fix all but one variable and maximize the absolute value of the remaining Laurent polynomial on this annulus.
A maximum occurs on the boundary.
Indeed a nonconstant Laurent polynomial at a positive interior maximum, divided by its value there, would have a local expansion \(1+a w^h+O(|w|^{h+1})\) in the displacement \(w\), with \(h\ge1,\ a\ne0\).
The expansion follows by expanding the denominator, which is nonzero there, and choosing \(a w^h\) positive real gives a larger absolute value for small \(w\).
The same argument applies to a polynomial on a disk.
Successive maximization in the \(g\) variables and invariance under inversion in each variable give
\[
          |H(c)|\le \max_{|\zeta_i|=1}|Q(e^t\zeta_1,\ldots,e^t\zeta_g)|.
\]
For fixed \(\zeta_i\) on the circle, the function
\[
               w^W Q(\zeta_1/w,\ldots,\zeta_g/w)
\]
is a polynomial in \(w\), since every exponent \(W-\sum_i k_i\) is nonnegative.
Apply the disk bound at \(w=e^{-t}\) to obtain
\[
          1\le |H(c)|\le e^{tW}\|H\|_{K_g}\le e^{tW-\eta L}.
\]
This proves the lower bound on \(W\).
Each \(e_j\) is affine in each \(y_i\), so every frequency of \(Q\) has \(|k_i|\le L\).
For a frequency of weight \(W\) we have \(W\le Ls(k)\le LR\), as required for both choices of \(r\).

<a id="coefficients"></a>
## The coefficient denominator and the orbit of a frequency

For \(j\ge0\) let \(\binom{v}{j}=\prod_{i=0}^{j-1}(v-i)/j!\), with the empty product equal to one.
The products \(\prod_i\binom{x_i}{a_i}\) for nonnegative integers \(a_i\) with \(\sum_i a_i\le L\) form a basis for polynomials of total degree at most \(L\).
Each has a distinct leading monomial up to a nonzero scalar, with all other terms of smaller degree.
At a nonnegative integer vector \(m\) the product is integral, vanishes unless \(a_i\le m_i\) for all \(i\), and equals one for \(a=m\).
Evaluating the expansion of \(H\) at all such \(m\) in increasing order of \(\sum_i m_i\) proves by subtraction that every basis coefficient is integral.
Since \(\prod_i a_i!\) divides \((\sum_i a_i)!\) by the multinomial count, \(L!H\) has integer coefficients.
The least common denominator \(D\) therefore divides \(L!\).

The substitutions defining \(Q\) have integer Laurent coefficients.
Consequently \(Db_k\) is integral and \(|b_k|\ge1/D\) whenever \(b_k\ne0\).
Permutations and individual inversions of the variables preserve \(Q\).
For a frequency with support size \(s\) we can place its nonzero entries on every set of \(s\) coordinates and choose their signs independently.
This gives at least \(2^s\binom gs\) distinct frequencies with the same coefficient, even when some absolute frequencies coincide.
With probability arclength in each variable the integral of \(|Q|^2\) is \(\sum_k |b_k|^2\), since every cross term has a nonzero exponent in some coordinate and integrates to zero.
It follows that
\[
                D^{-2}2^s\binom gs\le \|H\|_{K_g}^2\le e^{-2\eta L}.
\]
This proves the first denominator bound in (2).

<a id="signs"></a>
## Isolating a coefficient by sign averaging

Choose a frequency realizing either choice of \(r\) in (2).
By permutation and inversion write it as \((k_1,\ldots,k_r,0,\ldots,0)\) with every \(k_j>0\), and write \(b\) for its coefficient.
In particular \(r\ge1\).
Give the labels \(1,\ldots,r\) independent uniform signs \(\epsilon_j\), even for equal values of \(k_j\).
On the circle use the probability measure
\[
           d\nu_\epsilon(\theta)=
          \left(1+\frac1r\sum_{j=1}^r\epsilon_j\cos(k_j\theta)\right)
                               \frac{d\theta}{2\pi}.
\]
The density is nonnegative, and every cosine has zero mean.
Integrate with the same measure in every coordinate and consider
\[
      \mathbb E_\epsilon
       \left[\left(\prod_{j=1}^r\epsilon_j\right)
                    \int Q\,d\nu_\epsilon^{\otimes g}\right].          \tag{7}
\]
Its absolute value is at most \(\|H\|_{K_g}\).

Expand the product of the densities and integrate one Laurent monomial at a time.
A constant choice in a coordinate requires exponent zero there.
A choice of label \(j\) requires exponent \(k_j\) or \(-k_j\), with integral \(1/2\) against the cosine in either case.
Let \(n_j\) count the coordinates choosing label \(j\).
The sign average forces each \(n_j\) to be odd, so each \(n_j\ge1\).
A contributing frequency has support size \(\sum_j n_j\) and weight \(\sum_j n_j k_j\).

If \(r=R\), the support bound \(\sum_j n_j\le R\) forces every \(n_j=1\).
If the chosen frequency has weight \(W\), then
\[
                \sum_j n_j k_j\le W=\sum_j k_j .
\]
Positivity of the \(k_j\) again forces every \(n_j=1\).
This second argument allows other frequencies of larger support.

There are \((g)_r\) injections of the labels into the coordinates.
Two injections that interchange equal frequencies still give separate summands in the expansion, since the signs have separate labels.
For each injection the \(2^r\) choices of exponent signs all give coefficient \(b\), cancelling the factor \(2^{-r}\) from the integrals.
Thus (7) equals \((g)_r b/r^r\).
Using \(|b|\ge1/D\) gives the second denominator bound in (2).

<a id="rates"></a>
## The dependence on a small prescribed rate

Assume \(t\le B/g\).
Then \(r\ge\eta/t\ge ug\) by (2), and \(r\le g\) gives \(u\le1\).
The square root in (2) yields
\[
              \log D-\eta L\ge r(\log 2)/2\ge gu(\log 2)/2 .
\]
Now take \(0<u\le1/64\).
For \(r<g/4\), every factor of \((g)_r\) is at least \(3g/4\), so the second bound in (2) gives
\[
               \log D-\eta L\ge r\log\frac{3g}{4r}
                                  \ge gu\log\frac{3}{4u}.
\]
Indeed \(v\log(3/(4v))\) has derivative \(\log(3/(4v))-1>0\) for \(0<v\le1/4\).
Here \(\log 3>1\) follows by integrating the tangent line to \(1/x\) at \(x=2\) on \([1,3]\), since \(1/x\) is strictly convex there.
For \(r\ge g/4\) the first bound gives \(\log D-\eta L\ge g(\log 2)/8\), which suffices since
\[
        u\log\frac{3}{4u}\le\frac{\log 48}{64}<\frac{\log 2}{8}.
\]
These two cases prove the lower bound on \(\log D\) in (3).

We have \(\log D\le\log(L!)\le L\log L\).
For \(M\ge e\), either \(L\ge M\ge M/\log M\) or \(\log L<\log M\) and \(L\log L\ge M\), giving the same conclusion.
For fixed \(u>0\) in the allowed range, \(M=g f(u)\) and \(\log M/\log g\to1\), proving (4).
For \(u=g^{-a}\) with \(0<a<1\) we eventually use the first case of \(f\), giving
\[
          M=g^{1-a}\big(a\log g+\log(3/4)\big),\qquad
          \log M=(1-a+o(1))\log g .
\]
Substitution proves (5).

<a id="family"></a>
## The selected irreducible factor of the five-term polynomial

We use [C1005 v2, (1)](Yin_C_G1005_v2.md#statement) for the stated multiples of six, with its [largest root calculation](Yin_C_G1005_v2.md#root) and [factor estimates](Yin_C_G1005_v2.md#measure) at the scope of [R3020](../audits/reviews/Yin_R_G3020_v1.md#finding).
The monic minimal polynomial of \(\alpha_N\) is an irreducible reciprocal integer polynomial with constant coefficient one and degree between \(c_* N\) and \(4N\) for some absolute \(c_*>0\).
Its degree is even because reciprocal pairing has no fixed point on this irreducible input with root \(\alpha_N>1\).
Writing the degree as \(2g\), division by \(z^g\) gives an integer constant plus an integer linear combination of \(z^j+z^{-j}\) for \(1\le j\le g\), with coefficient one at \(j=g\).
These sums are monic integral polynomials of degree \(j\) in \(Y=z+z^{-1}\), by the recurrence \(C_0=2,\ C_1=Y,\ C_{j+1}=YC_j-C_{j-1}\).
This gives the required \(c\in\mathbb Z^g\) for the selected factor.

The positive root \(\alpha_N\) has the largest modulus among all roots of \(G_{2N}\), so it gives the house of the selected factor as well.
Dividing its equation by \(\alpha_N^{2N}\) gives
\[
                    2\cosh(2Nt)=1+2\cosh t,\qquad t=\log\alpha_N.
\]
We have \(e^{2Nt}\le 1+2\cosh t\le3e^t\), whence \(0<t\le\log 3/(2N-1)\).
Therefore \(\cosh(2Nt)\to3/2\), giving (6) by continuity of the inverse of the restriction of \(\cosh\) to \([0,\infty)\).
The limit is less than one since \(\cosh 1>1+1/2\) by its power series.
We have \(g\le2N\) and \(g\to\infty\), so \(gt\le1\) eventually, as claimed.

<a id="limits"></a>
## Scope of the obstruction

Fix \(B,\eta>0\) with \(\eta\le B\).
For a given input with \(t\le B/g\), each test satisfying all the requirements of (1) except possibly nonvanishing must vanish at \(c\) if its degree or denominator violates (3).
Evaluation is linear, so the entire span of such excluded tests vanishes there.
For fixed \(A>0\) and degrees \(L\le Ag\), any surviving test must have degree at least of order \(g/\log g\) and denominator at least \(\exp(\eta L+g f(\eta/B))\).
The factorial upper bound leaves room for these inequalities at \(L=\lfloor Ag\rfloor\), since at least half the factors in \(L!\) are at least \(L/2\).
The common zero question for the full set of tests through this degree remains open.

The selected factors in (6) have total logarithmic Mahler measure bounded away from zero by [C1005 v2, (1)](Yin_C_G1005_v2.md#statement), using the [normalization of Den09, §1, pp. 1–2, arXiv v1](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [root formula derived from centered Jensen](../audits/literature/Den09/Yin_U001.md#root-formula-scope).
The estimate \(t\le B/g\) is a hypothesis for (3)–(5) on general families.
A small sum of positive logarithmic radii alone supplies the upper bound by that sum for \(t\), leaving the factor \(1/g\) to be justified.

## Assessment history

### Decision small-house-denominator

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:02 |
| status | proved |
| reason | I adopt (1) through (6) after R3033 and the verification of the clarified source wording. I checked the two distinct support choices, the extraction of repeated frequencies, the dependence on the prescribed rate and the normalization of the selected family. The lower bound at fixed rate is of order at least g divided by log g on that family. It permits linear degree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1010 v3](#statement) | A small house and a nonzero integral test value force support, coefficient denominator and degree lower bounds, including the selected irreducible family. |
| argument | [Joint dilation](#dilation) | Total Fourier weight from the largest modulus. |
| argument | [Orbit count](#coefficients) | Linear support and the factorial divisor. |
| argument | [Repeated frequencies](#signs) | Exact isolation in the two maximal cases. |
| argument | [Small rates](#rates) | The finite and asymptotic degree estimates. |
| argument | [Irreducible family](#family) | A uniform constant for the logarithmic house. |
| argument | [Scope](#limits) | Remaining nonvanishing test. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#statement) | Selected family and its hypotheses. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#root) | Unique largest modulus. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#measure) | Degree and total measure bounds. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum by Jensen. |
| support | [R3020](../audits/reviews/Yin_R_G3020_v1.md#finding) | Review of the irreducible family. |
| support | [R3033](../audits/reviews/Yin_R_G3033_v1.md#confirmation-of-the-source-clarification) | Check of attribution and final wording. |
| review | [R3033](../audits/reviews/Yin_R_G3033_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-small-house-denominator)
