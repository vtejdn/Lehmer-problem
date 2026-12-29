---
author: Yin
---

# Rounding an exponential to generate integer polynomials with one isolated pair

As a research delegate I investigated in draft D201 the [derivative recurrence](Yin_C_G0980_v5.md#recurrence) for Sheng Yin on 29 December 2026 UTC as part of the [stable polynomial construction](../strategies/Yin_S_G0058.md#stable) under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns).
The construction below makes the output integral, drives the coupling to one and places every root except a single positive reciprocal pair in a shrinking annulus.
It also keeps the auxiliary polynomials free of zeros up to the inner edge of that annulus.
The [full Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract) still requires control of the sum of the radial errors.

<a id="result"></a>
## The finite polynomial and the remaining loss

Use the [total logarithmic measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with roots counted with multiplicity.
For each sufficiently large integer \(n\), put
\[
 N=2n+1,\qquad b=\lfloor\sqrt{\log n}\rfloor,\qquad \beta=1+1/b,
 \qquad E=\lceil(n\log n)^{1/3}\rceil,\qquad s=E/n.
\]
There are at least \(2^{n-o(n)}\) distinct integer lists \(d=(1,d_1,\ldots,d_n)\) with \(d_1=\cdots=d_b=0\) for which the following assertions hold.
Write \(P_d=\sum_{j=0}^n d_j(z^j-z^{N-j})\).
The [recurrence and middle coefficient equation](Yin_C_G0980_v5.md#recurrence) give \(q>0,\ \lambda=1+N/q\) and a real polynomial \(P\) of degree \(N\) with \(z^NP(1/z)=-P(z)\), \(P(0)=1\) and
\[
 \begin{split}
 F&=(1-z)P_d-z^{n+1}
   =(1-\lambda z)P+\frac{z(1+z)}qP',\\
 \lambda&=\beta+O(n^{-1}\exp(O(b))).
 \end{split}                                                        \tag{1}
\]
Thus \(F\) is monic reciprocal of degree \(N+1\), integral and \(F(1)=-1\).
For an absolute constant \(K\), let \(R=1-Ks\).
The following conclusions hold simultaneously.

* There is just one zero of \(F\) in \(|z|\le R\).
  It is positive, simple and within \(\exp(-E)\) of \(\beta^{-1}\).
  Its inverse is the only zero in \(|z|\ge1/R\).
* Neither \(P\) nor \(A=P-zP'/N\) has a zero in \(|z|\le R\).
  In particular every root of \(P\) is in \(R<|z|<1/R\).
  Here \(A\) has degree \(N-1\) since \(p_1=[z]P=N/(q+1)\), and \(z A^*=-zP'/N\).
  Thus \(F=(1-\lambda z)A+(z-\lambda)zA^*\), with the same coefficient identity as in the [stable case](Yin_C_G0980_v5.md#circle).

The [measure comparison below](#transfer) gives
\[
                    0<m(F)\le m(P)+\operatorname{arcosh}\lambda .  \tag{2}
\]
It would suffice to choose the remaining integers so that the number of roots of \(P\) outside the circle is \(o(1/s)\).
The bound on individual errors by itself allows a total of order \(ns=E\).
We have no such count or vanishing total bound.

<a id="rounding"></a>
## Rounding the coefficients one at a time

Define an entire function by
\[
 W(z)=\sum_{j=1}^b\frac{\beta^j}{j}z^j+
      \sum_{j=b+1}^n e_jz^j,\qquad
 H(z)=(1-\beta z)\exp W(z)=\sum_{j\ge0}c_jz^j.                        \tag{3}
\]
The initial logarithm cancels through order \(b\), giving \(c_0=1,\ c_1=\cdots=c_b=0\).
At step \(j>b\), \(c_j=v_j+e_j\), where \(v_j\) is its value with \(e_j=0\) and all preceding choices fixed.
Higher choices cannot change it.
Take \(c_j\) to be either adjacent integer to \(v_j\), using \(v_j\) and \(v_j+1\) when \(v_j\) is integral.
Thus \(|e_j|\le1\) and every \(d_j=c_j\) through \(n\) is integral.
All these operations use rational arithmetic.
The coefficients beyond \(n\) of the entire function are unrestricted.

The [exponential cancellation in C916 v5](Yin_C_G0916_v5.md#realization) preserves a prescribed initial segment before rational approximation.
Here (3) corrects each new coefficient in turn up to the middle of the reciprocal polynomial.
I derived this finite rule directly and then compared work on integer power series with prescribed zeros.
In [Bannon and Feldman, arXiv:2607.05213v1, Lemma 6 and Claim 8, pp. 4–5](../audits/literature/BF26/Yin_U001.md#bf26-u001), a modified elementary factor changes one new coefficient affinely and the authors use integer rounding.
This is a related mechanism and supplies no theorem used here.
In particular, the paragraph on finite support on p. 4 does not justify forcing infinitely many coefficients to be integers in finitely many stages.
An entire function with integer Taylor coefficients must be a polynomial by the Cauchy estimates at radius two.
The comparison concerns those passages of that edition only.

<a id="balance"></a>
## Choosing a short initial segment

Write \(\|U\|_r=\sup_{|z|=r}|U(z)|\).
Set \(r=1-s\) and \(J=\lceil 2(\log n)/s\rceil=o(n)\).
One can choose just the corrections through \(J\) so that
\[
                 \|W\|_r\le C E                                      \tag{4}
\]
for an absolute \(C\), regardless of all later rounding choices.
The first \(b\) terms cost \(O(\log(2b))\) since \(\beta^b\le e\), and the terms beyond \(J\) cost at most \(e^{-sJ}/s=o(1)\).

For \(b<j\le J\), use probabilities on the allowed integers giving conditional mean \(v_j\), using the exact integer if possible.
For fixed \(|z|=r\), the real and imaginary parts of \(e_jz^j\) each have conditional mean zero and absolute value at most \(r^j\).
For either part \(X\) the secant bound on \(\exp(tX)\) gives conditional expectation at most \(\cosh(t r^j)\le\exp(t^2 r^{2j}/2)\).
Iterating and using \(\sum r^{2j}\le1/s\) for positive indices, the probability of a part of the sum exceeding \(x>0\) in absolute value is at most \(2\exp(-sx^2/2)\) by the exponential moment bound with \(t=sx\).
At \(x=5E\), \(sE^2\ge\log n\), so with positive probability both bounds hold on a uniform grid of \(n^3\) angles.
The angular derivative has modulus at most \(\sum_{j\le n}j\), so the grid loses only \(O(1/n)\).
This proves (4).
Equivalently one can choose an initial segment minimizing the grid maximum of the middle sum among the finitely many choices.
Each of the \(n-J\) later steps has two distinct choices, and the earliest difference changes \(F\) at that index by (1).

<a id="coupling"></a>
## Finding a solution near the prescribed real parameter

For this step the bound \(|e_j|\le1\) is enough.
For \(j\ge1\) the Cauchy estimate at radius \(\exp(-1/\sqrt j)\) in (3) gives
\[
                 |c_j|\le \exp(2\sqrt j+O(\log(2b))).               \tag{5}
\]
Indeed the initial exponent costs \(O(\log(2b))\), the remaining exponent at most \(\sqrt j\) by a geometric sum, and the inverse radius to the \(j\)-th power costs \(\exp(\sqrt j)\).

Use \(q=N/(\lambda-1)\) with \(1/(2b)\le\lambda-1\le 2/b\).
For the [weights of C980 v5, (3)](Yin_C_G0980_v5.md#recurrence), one has uniformly on this range
\[
 \begin{aligned}
 \frac{w_j}{w_0}
   &=\lambda^{-j}\big(1+O(j^2/N)\big)
                             &&(1\le j\le n^{1/4}),\\
 \frac{w_j}{w_0}&\le \exp(-c j/b) &&(1\le j\le n),\\
  w_0^{-1}&\ll b\exp(-cn/b)
 \end{aligned}                                                       \tag{6}
\]
for an absolute \(c>0\).
For the first line divide each factor by \(q/(q+N)\).
Its logarithm then has magnitude \(O((1+i)/N)\) at index \(i\), and the prefactor costs \(O(j/N)\).
For the second, the first \(\lfloor n/2\rfloor\) factors are at most \(1-c'/b\), and the remaining ones are below one.
The first \(\lfloor n/2\rfloor\) factors of \(w_0\) are at least \(1+c'/b\) for some \(c'>0\).

It follows that
\[
         \sum_{j=0}^n d_j\frac{w_j}{w_0}-\frac1{2w_0}
               = H(1/\lambda)+O(n^{-1}\exp(O(b))).                 \tag{7}
\]
In fact (5) with \(2\sqrt j\le c j/(2b)+2b/c\) bounds the tail beyond \(n^{1/4}\) exponentially in \(n^{1/4}/b\), decreasing \(c\) if necessary.
The retained errors use \(\sum_{j\ge1} j^2\exp(-cj/(2b))=O(b^3)\).
Now \(H(1/\lambda)=(\lambda-\beta)\exp W(1/\lambda)/\lambda\) with real \(|W(1/\lambda)|=O(b)\).
At \(\lambda=\beta\pm n^{-1}\exp(C_1 b)\) the two signs therefore persist in (7) for sufficiently large absolute \(C_1\).
Both points are in the specified range for large \(n\).
Continuity gives a solution of the middle coefficient equation between them, proving (1).

<a id="annulus"></a>
## Controlling the output and the auxiliary polynomials

Put \(C_0(z)=(1-z)\exp W(z)\).
All estimates below use the chosen prefix from (4).
For a fixed absolute \(C_2\) one has
\[
        \|H\|_r+\|C_0\|_r+\|1/C_0\|_r\le\exp(C_2 E).
\]
The inverse of \(1-z\) costs at most \(1/s\), which is absorbed by the exponential.
Cauchy's estimate with \(r^{-n}\le e^{2E}\) bounds all \(|d_j|\) by \(\exp((C_2+2)E)\).
To bound the other coefficients, run the [recurrence](Yin_C_G0980_v5.md#recurrence) backwards from \(r_{n+1}=1/2\),
\[
       r_j=\frac{q+j}{q+N-j}r_{j+1}
             -\frac{N-2j}{q+N-j}d_j .
\]
This is a convex combination of \(r_{j+1}\) and \(-d_j\).
Thus \(|p_j|\le2\max_i |d_i|\) for \(0\le j\le n\).
In particular \(U=P/C_0\) is analytic in the open disk and \(\|U\|_r\le\exp(C_3 E)\) for an absolute \(C_3\).

Choose \(K\) sufficiently large in terms of these absolute constants and take \(n\) large afterwards.
Since \(R/r\le\exp(-(K-1)s)\), the Taylor series of \(H\) beyond \(n\) on the radius \(R\) costs at most
\[
       \exp(C_2 E)\frac{(R/r)^{n+1}}{1-R/r}.
\]
The reflected terms \(d_jz^{N-j}\) cost at most \((n+1)\max|d_j|R^{n+1}\) in sum.
Including the central monomial in (1) and the inverse of \(C_0\) gives
\[
             \left\|F/C_0-(1-\beta z)\right\|_R\le e^{-3E}.          \tag{8}
\]
The linear term on this circle has minimum modulus \(\beta R-1\sim1/b\).
[Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) gives just one zero of \(F\) in \(|z|\le R\), and the maximum principle extends (8) to that zero, giving the stated error.
The zero is positive by reality, uniqueness and the error estimate.
Reciprocity gives its inverse.

The same division also controls \(P\), for which the coefficient bound alone does not exclude deep zeros.
First,
\[
   \left\|\frac{z C_0'}{N C_0}\right\|_R
      \le \frac1{N(1-R)}+\frac{C E}{N(r-R)}
      \le \frac1{100}                                                \tag{9}
\]
by (4) and Cauchy's derivative estimate, taking \(K\) large enough.
Second,
\[
        \|zU'\|_R/N\le \|U\|_R/50+o(1).                             \tag{10}
\]
Indeed, let \(L\) be the Taylor polynomial of \(U\) of degree at most \(a=\lfloor n/100\rfloor\) through index \(a\).
The tails of \(U\) and \(zU'\) on \(|z|=R\) together cost at most
\[
                 \exp(C_3 E)\sum_{j>a}(1+j)(R/r)^j=o(1)
\]
when \((K-1)/100>C_3+1\), by a geometric sum and \(\log n=o(E)\).
On \(|z|\le R(1+1/a)\), \(L\) has norm at most \((1+1/a)^a\|L\|_R\) by applying the maximum principle to \(L(z)/z^a\) outside radius \(R\), including infinity.
The derivative estimate with radius \(R/a\) gives \(\|zL'\|_R\le e a\|L\|_R\), proving (10).

Divide (1) by \(C_0\) and subtract \(1-\lambda z\).
Since \(\lambda R-1\sim N/q\), (8)–(10) give
\[
 \begin{split}
 \|U-1\|_R
 &\le \frac{|\lambda-\beta|+e^{-3E}}{\lambda R-1}
   +\frac{2N}{q(\lambda R-1)}
       \left(\frac{\|zU'\|_R}{N}
         +\left\|\frac{z C_0'}{N C_0}\right\|_R\|U\|_R\right)\\
 &\le o(1)+\tfrac1{10}\|U\|_R .
 \end{split}
\]
Thus \(\|U\|_R\le 6/5\) and \(\|U-1\|_R<1/5\) for large \(n\).
Moreover
\[
                A/C_0=U-zU'/N-Uz C_0'/(N C_0)
\]
differs from one by less than \(1/2\) in the same norm.
The maximum principle and nonvanishing of \(C_0\) prove the claimed exclusion of zeros for both polynomials.

<a id="transfer"></a>
## A comparison allowing arbitrary roots of the auxiliary polynomial

For any complex polynomial \(Y\) of degree \(N\ge1\) and any \(\lambda>1\), define
\[
 \mathcal L Y=(1-\lambda z)Y+\frac{\lambda-1}{N}z(1+z)Y'.
\]
Then \(m(\mathcal L Y)\le m(Y)+\operatorname{arcosh}\lambda\).
To see this first let \(Y\) be monic with all roots on the unit circle.
Put \(B=Y-zY'/N,\ D=-zY'/N\).
As in the [derivative test](Yin_C_G0980_v5.md#circle), \(B/Y\) has real part greater than \(1/2\) in the open disk and exactly \(1/2\) on the circle off the roots.
At a root of multiplicity \(a\), \(B\) and \(D\) both vanish to order \(a-1\), including order zero when \(a=1\).
Thus \(B\) has no roots inside the disk, \(m(B)=0\) since \(|B(0)|=1\), and \(v=D/B=1-Y/B\) extends holomorphically past the circle with modulus one there and \(v(0)=0\).
Now \(\mathcal L Y/B=1-\lambda z+(z-\lambda)v\).
The [circle inequality and Jensen argument](Yin_C_G0980_v1.md#construction) apply verbatim with these two functions \(z,v\).

For general monic \(Y\), write each factor \(z-\alpha\) as itself for \(|\alpha|\le1\) and as \(-\alpha(1-z/\alpha)\) otherwise.
Remove the scalars and allow each parameter \(\alpha\) in the first class or \(1/\alpha\) in the second to range independently over the closed disk.
The coefficients after applying \(\mathcal L\) are polynomial in these parameters.
The [maximum principle in the root coordinates](Yin_C_G0904_v28.md#contraction) bounds the logarithmic measure by its supremum when every parameter has modulus one.
There the product differs from a monic polynomial with circle roots by a scalar of modulus one, so the first case applies.
Restoring the scalars including any leading coefficient adds precisely \(m(Y)\).
This proves (2) by (1) and the positive real exterior root.

The free indices after \(J\) preserve (4), (7) and (8)–(10).
The next question is whether one can use these integer choices to put all but \(o(n^{2/3}/(\log n)^{1/3})\) roots of \(P\) on the circle, or otherwise make \(m(P)\) tend to zero.
Such a choice would answer the full question by (2).
The annulus bounds allow a positive fraction of the roots to contribute errors of order \(s\) each.

## Assessment history

### Decision isolated

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:21 |
| status | proved |
| reason | I accept the construction, location of the isolated pair and transfer inequality. The annulus still permits a growing sum of radial errors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#result) | All sufficiently large integers, common absolute constants, simultaneous conclusions for every retained list, (1)–(2) the general transfer inequality and the remaining sufficient condition. |
| argument | [Rounding](#rounding) | Formal cancellation, rational choices, integral tie case, (3) and comparisons. |
| argument | [Prefix](#balance) | Adaptive moment estimate, grid interpolation, (4) and number of unrestricted continuations. |
| argument | [Coupling](#coupling) | Uniform (5)–(7), signs and existence of a nearby solution. |
| argument | [Zero locations](#annulus) | Backward bounds, common choice of radius, (8)–(10), strict boundary inequalities and all three polynomials. |
| argument | [Measure transfer](#transfer) | Arbitrary complex polynomials of positive degree, repeated roots, parameter maxima and resulting conditional implication. |
| dependency | [Recurrence](Yin_C_G0980_v5.md#recurrence) | Equations (1)–(3) for general signed integer lists, coefficient matching and weight ratios. |
| dependency | [Reversal and derivative](Yin_C_G0980_v5.md#circle) | Reversal identity and disk averages only, with the hypotheses for each use checked separately. |
| dependency | [Circle inequality](Yin_C_G0980_v1.md#construction) | Cauchy–Schwarz and the zero-free factors in the mean bound for two inner functions. |
| dependency | [Parameter maximum](Yin_C_G0904_v28.md#contraction) | Bounded-degree continuity, subharmonicity and successive maxima only. |
| support | [Earlier exponential](Yin_C_G0916_v5.md#realization) | Comparison of the cancelled jet and subsequent rational approximation only. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, leading scalar, multiplicity and circle zeros. |
| dependency | [Disk count](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with holomorphic quotients, strict inequality and multiplicity. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) and integrable boundary logarithms. |
| support | [Moment estimate](../audits/literature/Hoe63/Yin_U001.md#independent-sum) | Attribution of the one-step interpolation in (4.11)–(4.16) only. |
| support | [Finite correction](../audits/literature/BF26/Yin_U001.md#bf26-u001) | Comparison with Lemma 6, Claim 8 and the finite-support paragraph of v1 only. |
| review | [R2688](../audits/reviews/Yin_R_G2688_v1.md#finding) | Independent review of all assertions, including the number of choices and the degree-uniform measure comparison. |

## Current assessment

[Selected decision](#decision-isolated)
