---
author: Yin
---

# A lower bound for Mahler measure from one parameter disk

<a id="origin"></a>
## The choice of a local coordinate

On 31 December 2026 UTC the main researcher for Sheng Yin proposed this test in [S77](../strategies/Yin_S_G0077.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
I develop the proposal here as a project deduction.
The [monomial calculation in C1013 v2, (5)](Yin_C_G1013_v2.md#chart) bounds the phase average of the sum of absolute logarithms of root moduli by twice the logarithmic Mahler measure.
Making one function a pure power on a disk lets us compute the repetitions locally and average the inverse images of those phases by Jensen's formula.

<a id="statement"></a>
## The bound in terms of the first nonzero coefficient

Let \(0<R<1\) and let \(U,V\) be holomorphic on \(|t|<R\) with \(U(0)=V(0)=0\).
For \(A,B\in\mathbb Z\) with \(A>0\) and \(|\xi|=|\eta|=1\), put
\[
  f(t)=\xi t^A\exp U(t),\qquad g(t)=\eta t^B\exp V(t),\qquad
  d=\gcd(A,B)>0 .
\]
Suppose that a nonzero \(P\in\mathbb Z[X^{\pm1},Y^{\pm1}]\) satisfies \(P(f,g)=0\) as a meromorphic germ at zero.
Multiplication by a sufficiently high power of \(t\) gives a holomorphic function on the disk with zero Taylor series at zero, so the identity holds on the punctured disk.
Assume
\[
  J(t)=A V(t)-B U(t)=c_jt^j+O(t^{j+1}),\qquad j\ge1,\quad c_j\ne0 .
\]
Write
\[
  M=\sup_{|t|<R}|\Re U(t)|<\infty,\qquad R'=R\exp(-M/A).
\]
When \(U\) extends continuously to the closed disk, \(M=\sup_{|t|\le R}|\Re U(t)|\).

Let \(t(s)\) be the inverse germ of \(s=t\exp(U(t)/A)\) at zero and put \(H(s)=J(t(s))\).
Define the order of the local stabilizer by
\[
  h=\#\{\omega\in\mathbb C:\ \omega^A=\omega^B=1,\quad H(\omega s)=H(s)
                              \text{ as germs at zero}\}.
\]
Write \(\lambda\) for Haar probability on \(\mathbb T=\{z:|z|=1\}\), so \(d\lambda(e^{i\theta})=d\theta/(2\pi)\).
Use the total logarithmic Mahler measure \(m(P)=\int_{\mathbb T^2}\log|P|\,d\lambda\,d\lambda\) with natural logarithms and the full coefficient contribution.
Then \(h\mid\gcd(A,B,j)\) and
\[
          m(P)\ \ge\ \frac{|c_j|}{8h}(R')^j
                 \ \ge\ \frac{|c_j|}{8d}(R')^j .                   \tag{1}
\]
In the [monomial coordinates below](#roots), the disk contributes only roots with second coordinate of modulus less than one when the first coordinate has modulus one.
This gives the stronger bound
\[
                  \boxed{\displaystyle m(P)\ge
                     \frac{|c_j|}{4h}(R')^j .}                     \tag{2}
\]
Consequently any family satisfying these hypotheses with \(c_j\in d\mathbb Z\setminus\{0\}\) and \(j(\log(1/R)+M/A)\le C\) for a fixed \(C\) has \(m(P)\ge e^{-C}/4\).

<a id="inverse"></a>
## A disk for the inverse

Put \(\phi(t)=t\exp(U(t)/A)\).
For \(|s|<R'\) choose \(b<R\) with \(|s|<b\exp(-M/A)\).
On \(|t|=b\) we have \(|\phi(t)|\ge b\exp(-M/A)>|s|\).
Apply [Rouché's theorem in Sha23, 14 May 2023, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk) to \(\phi\) and the perturbation \(-s\) on this closed disk.
Since \(\phi\) has just one simple zero at zero, \(\phi(t)=s\) has exactly one solution there counted with multiplicity.
The same comparison holds for every larger \(b<R\), so the solution \(t(s)\) is unique in \(|t|<R\) and simple.

For \(s'\) near \(s\) the same \(b\) works, so every limit point of \(t(s')\) as \(s'\to s\) lies in the closed disk of radius \(b\) and solves \(\phi(t)=s\).
Compactness and uniqueness give continuity.
Taking difference quotients gives \(t'(s)=1/\phi'(t(s))\) since the solution is simple.
Thus the inverse is holomorphic throughout \(|s|<R'\), with \(t(0)=0\) and \(t'(0)=1\).
In particular
\[
   H(s)=c_js^j+O(s^{j+1}),\qquad
   f(t(s))=\xi s^A,\qquad g(t(s))=\eta s^B\exp(H(s)/A).             \tag{3}
\]

<a id="fibers"></a>
## Repetitions on the punctured disk

Two nonzero parameters in (3) with the same first coordinate differ by a factor \(\omega\) with \(\omega^A=1\).
For this rotation, equality of the second coordinates means
\[
        \omega^B\exp\big((H(\omega s)-H(s))/A\big)=1 .
\]
If this holds identically, evaluation at zero gives \(\omega^B=1\).
The difference of the two values of \(H\) then lies in \(2\pi i A\mathbb Z\) and vanishes at zero, so it vanishes throughout the disk by continuity.
Conversely the germ identities defining \(h\) hold on the whole disk by the power series at zero and give equality of both coordinates.
The rotations form a subgroup of the \(d\)-th roots of unity and the first coefficient in (3) forces \(\omega^j=1\).
The order of this subgroup therefore divides \(\gcd(A,B,j)\).

For each remaining \(A\)-th root the equality holds only at isolated points, since the holomorphic difference from one is nonzero as a function.
Indeed a nonisolated zero would force every Taylor coefficient there to vanish, and the set of points where all derivatives including the value vanish is both open and closed in the disk.
Each smaller closed disk thus contains only finitely many zeros and a countable exhaustion suffices.
Outside the images of these countably many parameters the repetitions consist exactly of the \(h\) rotations, distinct at each nonzero parameter and all of the same modulus.

<a id="roots"></a>
## The roots inside the unit circle

Choose integers \(r,u\) with \(Ar+Bu=d\) and use
\[
  Z=X^{-B/d}Y^{A/d},\qquad W=X^rY^u,\qquad
  X=Z^{-u}W^{A/d},\qquad Y=Z^rW^{B/d}.
\]
The determinant is \(-1\), so the change is bijective on pairs of nonzero complex numbers.
At the values in (3) we get
\[
   Z(s)=Z_0\exp(H(s)/d),\qquad W(s)=\xi^r\eta^u s^d\exp(u H(s)/A),
   \qquad Z_0=\xi^{-B/d}\eta^{A/d}.
\]
In particular \(Z\) extends holomorphically to zero with \(|Z_0|=1\) and is nonconstant.
For \(s\ne0\) with \(|Z(s)|=1\), we have \(\Re H(s)=0\), whence
\[
        \log|W(s)|=d\log|s|<0 .                                   \tag{4}
\]

Substitute the inverse monomials in \(P\) and multiply by a monomial to obtain
\[
               Q(Z,W)=\sum_{k=0}^n a_k(Z)W^k\in\mathbb Z[Z,W],
                 \qquad a_0a_n\ne0 .
\]
This polynomial vanishes at \((Z(s),W(s))\) for \(0<|s|<R'\), so \(n>0\) by nonconstancy of \(Z\).
The bijection on torus angles preserves Haar probability and the clearing monomial has modulus one, giving \(m(Q)=m(P)\).

Use [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the integral convention and logarithmic integrability of nonzero Laurent polynomials.
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) with leading coefficient follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
For product integrals we use [Tao11, preliminary edition, Theorem 1.7.15, pp. 200–201](../audits/literature/Tao11/Yin_U001.md#fubini) on nonnegative Borel functions on two probability circles, taking the two parts separately for integrable real functions.
I use these inputs and the disk comparison above at the scope of the linked source inspections without a new review of their proofs.

For \(\zeta\in\mathbb T\) outside the finite zero set of \(a_0a_n\), sum over all roots \(w\) of \(Q(\zeta,W)\) with multiplicity.
Divide [C1013 v2, (5)](Yin_C_G1013_v2.md#chart) by \(2\pi\) to get
\[
       \int_{\mathbb T}\sum_w\big|\log|w|\big|\,d\lambda(\zeta)
                       \le 2m(P).                                 \tag{5}
\]
Only the polynomial calculation in that section is used here.
In fact, writing \(\log^+ x=\log\max(1,x)\) for \(x\ge0\), the reversal \(W^nQ(\zeta,W^{-1})\) has leading coefficient \(a_0(\zeta)\) and roots \(1/w\).
Its circle mean of the log modulus equals that for \(Q(\zeta,W)\) by inversion on the circle.
The root formula and integration in \(\zeta\) thus give
\[
       \int_{\mathbb T}\sum_w\log^+(1/|w|)\,d\lambda(\zeta)
                          =m(P)-m(a_0)\le m(P).                   \tag{6}
\]
Here \(m(a_0)\ge0\) by the same root formula for a nonzero integer polynomial.
These sums can be set to zero at the excluded phases, and their measurability and integrability follow from the circle means and the logarithms of the extreme coefficients.

<a id="average"></a>
## Jensen's formula in the parameter

Fix \(0<\rho<R'\).
For \(\zeta\in\mathbb T\setminus\{Z_0\}\) put
\[
 N_\rho(\zeta)=\sum_{\substack{|s|<\rho\\ Z(s)=\zeta}}
                  \log\frac{\rho}{|s|},
\]
counting zeros of \(Z-\zeta\) with multiplicity.
Set \(N_\rho(Z_0)=0\).
Exclude also the exceptional phases in (5), the \(Z\)-coordinates of the exceptional images in the [repetition count](#fibers) and the values of \(Z\) at zeros of \(Z'\).
These exclusions are countable since \(Z'\) is holomorphic and not identically zero.
At every remaining phase each zero counted is simple and each distinct \(w=W(s)\) occurs at most \(h\) times by invertibility of the monomial change.
Since \(\rho<1\), (4) gives
\[
       d\log\frac{\rho}{|s|}\le -d\log|s|=\log^+(1/|w|),
       \qquad
       d N_\rho(\zeta)\le h\sum_w\log^+(1/|w|).                    \tag{7}
\]
Each root on the right has multiplicity at least one, even for an equation with repeated factors.

For every \(\zeta\ne Z_0\), the function \(Z(s)-\zeta\) is holomorphic on a neighborhood of \(|s|\le\rho\) and nonzero at the center.
The centered formula of Hay59 cited above gives
\[
       N_\rho(\zeta)=
        \int_{\mathbb T}\log|Z(\rho z)-\zeta|\,d\lambda(z)
                         -\log|Z_0-\zeta| .
\]
A zero on \(|s|=\rho\) has an integrable logarithmic singularity and contributes zero to the sum.
To integrate the identity, first fix \(z\).
The root formula for the linear polynomial in \(\zeta\) gives the mean \(\log^+|Z(\rho z)|\ge0\).
The positive part of the logarithm is bounded on the product, so the integral of the negative part in \(\zeta\) is bounded by the same constant for every \(z\).
The nonnegative integral theorem on both parts gives absolute integrability, measurability of the section integrals and both orders of integration.
The center term is integrable with mean \(\log^+|Z_0|=0\).
It follows that
\[
   \int_{\mathbb T} N_\rho\,d\lambda
     =\int_{\mathbb T}\log^+|Z(\rho z)|\,d\lambda(z)
     =\frac{1}{2d}\int_{\mathbb T}|\Re H(\rho z)|\,d\lambda(z).     \tag{8}
\]
Indeed \(\log|Z|=\Re H/d\) and the power series of \(H\) has zero constant term, so its real part has mean zero.

<a id="coefficient"></a>
## Recovering the first coefficient

Termwise integration of the uniformly convergent power series on \(|s|=\rho\) gives
\[
  \int_{\mathbb T}\Re H(\rho z)\,\overline z^{\,j}\,d\lambda(z)
      =\frac{c_j\rho^j}{2}.
\]
Only the term of degree \(j\) in \(H/2\) contributes since every term of \(\overline H/2\) has negative frequency.
Taking absolute values and using (8) yields
\[
             \frac{|c_j|\rho^j}{4}
                     \le d\int_{\mathbb T}N_\rho\,d\lambda .
\]
By (7) and (5) the right side is at most \(2h\,m(P)\).
By (7) and (6) it is at most \(h(m(P)-m(a_0))\).
Letting \(\rho\) increase to \(R'\) in the numerical bounds proves (1) and (2) without any regularity assumption at \(|s|=R'\).
For the family assertion, \(|c_j|\ge d\ge h\) and \((R')^j=\exp(-j(\log(1/R)+M/A))\ge e^{-C}\).

<a id="examples"></a>
## Two parametrizations with the same orders and first coefficient

For an integer \(N\ge2\) take \(f=t^N\), \(R=e^{-1/N}\) and first take \(g=1+t^N\).
Here \(U=0\) and \(V=\log(1+t^N)\) is given by the series at zero.
We have \(s=t\), \(B=0\), \(d=j=c_j=N\) and \(h=N\).
The fixed equation \(Y-1-X=0\) has measure at most \(\log 3\) by its supremum on the torus.
Since \((R')^j=e^{-1}\), dropping the divisor \(h\) in (1) would give an unbounded lower bound for this fixed measure.

Now take \(g=1+t^N+t^{N+1}\) and keep \(f,R\) unchanged.
The series for \(V=\log(1+t^N+t^{N+1})\) converges since \(|t^N+t^{N+1}|\le 2/e<1\) on the closed disk.
The orders and first coefficient are unchanged.
The series of \(H\) also has coefficient \(N\) in degree \(N+1<2N\).
Hence \(h=1\) since \(\omega^N=\omega^{N+1}=1\) forces \(\omega=1\).
Taking \(P=(Y-1-X)^N-X^{N+1}\) gives \(P(f,g)=0\) since \((g-1-f)^N=t^{N(N+1)}=f^{N+1}\).
We obtain
\[
             \frac{N}{4e}\le m(P)\le\log(3^N+1)
\]
by (2) and the supremum on the torus.
Thus the ratio \(\gcd(A,B,j)/h\) can be arbitrarily large.

<a id="limits"></a>
## Scope of the test

If \(J\) vanishes identically, the monomial \(Z\) is constant.
For instance \(f=g=t\) satisfies \(Y-X=0\) with measure zero by the linear root formula.
For nonzero \(J\) the estimate applies to every integral equation as stated, without any condition on its irreducibility or on the number of preimages outside the inverse disk.
The uniform criterion requires control of the coefficient and the disk for the same parametrization.
It supplies no such parametrization for an arbitrary integer polynomial in the common problem.

## Assessment history

### Decision single-disk

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:11 |
| status | proved |
| reason | I adopt both bounds, the uniform consequence and the two examples after R3082 and R3083. I checked the domain of the inverse, the rotations fixing both values, the countable exceptional set and the factor of four from the two averages and the Fourier coefficient. Counting only roots inside the circle gives the stronger bound without an assumption about the global map. The radius and the leading coefficient have to be controlled on the same disk. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1013 v5](#statement) | The first coefficient of the logarithmic combination perpendicular to the order vector gives a lower bound for every nonzero integral Laurent equation of the two functions. Only the local stabilizer enters the repetition count. |
| argument | [Change of parameter](#inverse) | Radius of a holomorphic inverse. |
| argument | [Repetitions](#fibers) | Exact count outside countably many images and divisibility of the stabilizer order. |
| argument | [One side of the circle](#roots) | Unimodular coordinates and the contribution from interior roots. |
| argument | [Two integrations](#average) | Jensen on the disk and averaging over the first coordinate. |
| argument | [First coefficient](#coefficient) | Recovery by Fourier integration and passage to the radius. |
| argument | [Examples](#examples) | Dependence on the analytic radius. |
| argument | [Scope](#limits) | Requirements for uniformity. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#chart) | Root sum for an integral equation in a unimodular chart. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Rouché on the parameter circle. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total integral and logarithmic integrability. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Extreme coefficients and the root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, including boundary zeros. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Product integration for the two parts of the logarithm. |
| review | [R3082](../audits/reviews/Yin_R_G3082_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3083](../audits/reviews/Yin_R_G3083_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-single-disk)
