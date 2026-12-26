---
author: Yin
---

# Cyclotomic calibration of the biased binary Jacobi determinant

On 2026-12-26 UTC, agent-S working for Yin investigated whether a directed walk can give the [group determinant route](../strategies/Yin_S_G0003.md#route) a scalar lower bound for [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract).
This proof pairs an irreducible reciprocal integer polynomial of total logarithmic Mahler measure between one and two with a cyclotomic polynomial of the same degree.
As the degree grows, the difference between their logarithmic determinants tends to zero uniformly over all real height biases, even if the bias is chosen after seeing the pair.

<a id="statement"></a>
## The walk and its potentials

Let \(\alpha\ne1\) be an algebraic unit of degree \(d\), allowing roots of unity.
Use the [binary group model](../claims/Yin_C_G0289_v1.md#statement) with
\[
 O=\mathbb Z[\alpha],\qquad \Gamma_\alpha=O\rtimes\mathbb Z,\qquad
 (x,j)(y,k)=(x+\alpha^j y,j+k),\qquad a=(1,0),\quad t=(0,1).
\]
Here \(\alpha^{-1}\in O\) by the unit condition.
In the left regular representation put
\[
 B=t(I+a)/4,\qquad K_s=e^s B+e^{-s}B^*,\qquad
 f_\alpha(s)=\ell(I-K_s),\qquad s\in\mathbb R,
\]
where \(\ell(T)=\tau\log|T|\) uses the group trace at the identity, natural logarithms and the full spectral integral with \(\log0=-\infty\).
For example \(8(I-K_{\log 2})=8I-4t(I+a)-(I+a^{-1})t^{-1}\) is integral, and clearing this denominator adds the same \(\log8\) on both sides of a comparison.

A real potential on the sites whose increment along each labelled edge is constant across its translates gives exactly these exponential weight changes from \(K_0\).
Indeed \(t,ta\) and their inverses generate the group, so summing increments along words gives a homomorphism to \(\mathbb R\) after subtraction of the potential at the identity.
For the minimum polynomial \(P\) of \(\alpha\), the additive relation \(P(\alpha)=0\) among conjugates of \(a\) by powers of \(t\) forces \(P(1)\) times the value at \(a\) to vanish.
Since \(P(1)\ne0\), only the increment \(s\) at \(t\) remains.
All biases cancel on every closed walk, yet that cancellation alone does not determine the full logarithm.

We obtain a constant \(q_\infty\) independent of the unit such that
\[
 \sup_{\substack{\alpha\ne1\ \text{algebraic unit}\\ \deg\alpha=d}}
 \ \sup_{s\in\mathbb R}
 \left|f_\alpha(s)-\max\{q_\infty,|s|-\log4\}\right|
 \longrightarrow0\qquad(d\to\infty).                                      \tag{1}
\]

<a id="critical"></a>
## Factorization at the critical norm

Write sites as \(t^j(x,0)\) and Fourier transform the additive coordinate \(x\) on the compact dual of \(O\) with Haar probability.
Left multiplication by \(a\) adds \(\alpha^{-j}\) at height \(j\), so \(B\) shifts \(j\) to \(j+1\) with weight
\[
 b_j=(1+v_j)/4,\qquad v_j=\chi(\alpha^{-j})
\]
for a Haar character \(\chi\).
The trace integrates the diagonal at height zero since the identity vector transforms to the constant function there.
Any \(d\) consecutive powers in this formula give an integral basis of \(O\) by reversing and multiplying the power basis by a unit.
Thus every block of at most \(d\) consecutive \(v_j\) is independent Haar, and the full process is stationary by the dual action of multiplication by \(\alpha^{-1}\).

Iterate \(L_0=I\) and \(L_{r+1}=I-B^*L_r^{-1}B\) in the group von Neumann algebra.
These operators are diagonal in the height representation with
\[
 L_{r+1}(j)=1-|b_j|^2/L_r(j+1),\qquad
 I\ge L_r\ge c_r I,\qquad c_r=\frac{r+2}{2r+2}.
\]
Indeed \(|b_j|\le1/2\) and \(c_{r+1}=1-1/(4c_r)\).
For \(p\ge0\), the inverse difference formula bounds \(\|L_{r+p+1}-L_{r+1}\|\) by \((2c_r)^{-1}\|L_{r+p}-L_r\|\).
Multiplying these factors from \(0\) through \(r-1\) gives \(1/(r+1)\), so the norm limit \(L\) satisfies \(\|L-L_r\|\le1/(2r+2)\) and \(I/2\le L\le I\).

Put \(C=L^{-1}B\).
Then \(\|C\|\le1\), and equality holds because at the trivial character all \(b_j=1/2\) and \(L_r(j)=c_r\).
The limiting entries are continuous by uniform convergence and every neighborhood of this character has positive Haar measure.
Also \(\|K_0\|\le 2\|B\|\le1\), and its Rayleigh quotient on a constant vector on \(N\) successive heights approaches \((N-1)/N\) when the character is restricted to shrinking neighborhoods of the trivial character.
Thus \(\sup\sigma(K_0)=1\), so \(\operatorname{Re}(I-K_s)=I-\cosh(s)K_0\) fails the positivity needed for the [real part comparison](#scope) whenever \(s\ne0\).

The fixed point equation gives
\[
 I-K_s=(I-e^{-s}C^*)L(I-e^sC),                                           \tag{2}
\]
since \(C^*LC=B^*L^{-1}B=I-L\).

<a id="logarithms"></a>
## The full logarithm of each factor

Use [FK52, Theorem 1 and Lemmas 2–3, pp. 522–524, and Lemma 5 with the extension on pp. 528–529](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) in the original published edition.
I rely on the local inspection of the bounded product proof and its finite tracial adaptation, including zero determinants.
The group von Neumann algebra has a faithful normal tracial state and all factors here are bounded for each finite \(s\).
Thus the [ordinary determinant](../audits/literature/MS24/Yin_U001.md#determinant-convention) \(\exp\ell\) is multiplicative even without invertibility.
Cyclicity gives the same moments and hence the same spectral distribution for \(T^*T\) and \(TT^*\), so \(\ell(T^*)=\ell(T)\).

For \(z>0\) put \(X=zC\).
Multiplication by \(e^{ij\theta}\) at height \(j\) implements a trace-preserving rotation \(X\mapsto e^{i\theta}X\), since \(L\) is diagonal and the identity vector is fixed.
For the operator polynomials \(T(w)=I-wX\) and \(T(w)=wI-X\), the regularized functions
\[
 u_\varepsilon(w)=\tfrac12\tau\log S,\qquad S=\varepsilon I+T(w)T(w)^*,\qquad \varepsilon>0
\]
are subharmonic on a neighborhood of the closed unit disk.
Indeed differentiation of the trace logarithm gives
\[
 2\partial_{\bar w}\partial_w u_\varepsilon
 =\tau\!\left(S^{-1}T'(I-T^*S^{-1}T)(T')^*\right)\ge0 .
\]
The logarithm's resolvent integral permits differentiation since the resolvents at parameter \(x\ge0\) have norm at most \((\varepsilon+x)^{-1}\) and the derivatives of \(S\) are locally bounded.
Cyclicity gives \(d\tau\log S=\tau(S^{-1}dS)\), and \(I-T^*S^{-1}T=\varepsilon(\varepsilon I+T^*T)^{-1}\) gives the sign.
For each polynomial the boundary values of \(u_\varepsilon\) are constant by rotation, since \(wI-X=w(I-\bar w X)\) when \(|w|=1\).
The circle means increase with radius because their radial derivative at \(\rho>0\) is the integral of the nonnegative Laplacian over the disk of radius \(\rho\) divided by \(2\pi\rho\).
Thus \(u_\varepsilon(0)\le u_\varepsilon(1)\), and decreasing \(\varepsilon\) to zero in the spectral integrals for the two polynomials gives \(\ell(I-X)\ge\max(0,\ell(X))\).

Factoring \(I-X^n\) over the roots of unity and using the same rotations gives \(n\ell(I-X)=\ell(I-X^n)\).
For bounded \(A\), the inequality \((I-A)^*(I-A)\le2(I+A^*A)\) gives \(\ell(I-A)\le\log2+\tau\log^+|A|\), with \(\log^+0=0\).
Indeed the regularized trace logarithm is increasing by the derivative above along a positive increment, and \(\tfrac12\log(2(1+x^2))\le\log2+\log^+x\) for \(x\ge0\).
Since \(C\) has forward weight \(b_j/L(j+1)\), the diagonal of \(|C^n|\) at zero is the product of those moduli for \(0\le j<n\).
Writing \(Y_j=\log|b_j|-\log L(j+1)\) and \(x_+=\max(x,0)\), we get
\[
 (\log z+\ell(C))_+
 \le\ell(I-zC)\le
 \frac{\log2}{n}+\mathbb E\left(\log z+\frac1n\sum_{j=0}^{n-1}Y_j\right)_+. \tag{3}
\]
In particular \(\ell(I-C)=0\) by \(\|C\|\le1\) and \(n\to\infty\).

<a id="uniform"></a>
## Uniformity over unbounded biases

Put \(q_\alpha=\tau\log L\).
For a Haar circle variable \(v\), \(\log|1+v|\) is square integrable by the local logarithmic singularity and has mean zero by subtracting \(\log|1-v|\) from \(\log|1-v^2|\).
Consequently \(\ell(C)=\mathbb E Y_j=-\log4-q_\alpha\le-\log2\).

Let \(q_r\) be the expectation of \(\log L_r(0)\) computed with \(r\) independent Haar coordinates.
For \(d\ge r\) this equals \(\tau\log L_r\).
Since \(\|\log L-\log L_r\|\le1/(r+1)\) by the diagonal bounds, comparing two indices through a primitive root of unity of sufficiently large prime order makes \((q_r)\) Cauchy.
Its limit \(q_\infty\) is also the uniform limit of \(q_\alpha\) as \(d\to\infty\).

Replace \(L\) in \(Y_j\) by \(L_r\) with \(n+r\le d\).
The resulting variables use consecutive coordinates \(j,\ldots,j+r\) from a single independent block, have uniformly bounded second moments and are independent at separations greater than \(r\).
Counting at most \(n(2r+1)\) possibly nonzero covariances and restoring both the variables and their means gives, for an absolute \(M\),
\[
 \mathbb E\left|\frac1n\sum_{j=0}^{n-1}Y_j-\ell(C)\right|
 \le\frac{2}{r+1}+M\sqrt{\frac{2r+1}{n}} .
\]
Take \(n=\lfloor d/2\rfloor\) and \(r=\lfloor\sqrt n\rfloor\).
The positive part is 1-Lipschitz, so the two bounds in (3) differ by \(o(1)\) uniformly over all \(z>0\).
Apply (3) at \(e^{s}\) and \(e^{-s}\) in (2) to get
\[
 f_\alpha(s)=q_\alpha+(s+\ell(C))_++(-s+\ell(C))_++o(1)
            =\max\{q_\alpha,|s|-\log4\}+o(1),
\]
where the last equality uses \(\ell(C)=-\log4-q_\alpha<0\), so at most one positive part contributes.
The uniform convergence of \(q_\alpha\) gives (1).

<a id="calibration"></a>
## Equal-degree calibration

For odd primes \(p\ge5\) put \(d=p-1\) and pair \(\Phi_p\) with
\[
 Q_d(X)=X^d-3X^{d-1}-3X+1 .
\]
On the circle \(e^{-id\theta/2}Q_d(e^{i\theta})=2\cos(d\theta/2)-6\cos((d/2-1)\theta)\) alternates sign at \(\theta=2\pi k/(d-2)\) for \(0\le k\le d-2\).
This gives \(d-2\) distinct circle roots.
Since \(Q_d(3)=-8\) and \(Q_d(4)=4^{d-1}-11>0\), reciprocity gives the remaining pair \(\beta\in(3,4)\) and \(\beta^{-1}\).

If \(Q_d\) were reducible, a monic integral factor of positive degree omitting \(\beta\) would have all roots on the circle by its unit constant term.
For any root \(\xi\) of that factor, all conjugates of the algebraic integer \(\xi^{d-1}+\xi\) have modulus at most \(2/3\) by the equation for \(Q_d\).
Its integer norm forces it to vanish, whence \(\xi^{d-2}=\xi^d=-1\).
This gives \(\xi^2=1\), impossible for even \(d\).
Thus \(Q_d\) is irreducible and \(1<m(Q_d)=\log\beta<2\).
If two distinct conjugates had equal positive powers of the same exponent, a Galois automorphism sending one to \(\beta\) would produce a second exterior root.
Hence every positive power preserves degree.

For a primitive \(p\)-th root \(\zeta_p\), all dyadic powers are primitive and have degree \(d\) by Eisenstein applied to \(\Phi_p(X+1)\).
Therefore (1) yields
\[
 \sup_{j\in\mathbb Z_{\ge0},\ s\in\mathbb R}
 |f_{\beta^{2^j}}(s)-f_{\zeta_p^{2^j}}(s)|\longrightarrow0
 \qquad(p\to\infty).
\]
Even a choice of one level and one common bias after seeing the pair cannot give an absolute separation.
The example lies in the measure window at \(j=0\) and supplies no shrinking strict records.

<a id="scope"></a>
## Source of the test and remaining gap

Yin's [exit count](https://github.com/vtejdn/yin-math-research/blob/97caa03d6c425d56795f6a49e727ff8dcb6afaf3/mathematics/claims/Yin_C_A1886_v1.md#statement), [directed return estimates](https://github.com/vtejdn/yin-math-research/blob/97caa03d6c425d56795f6a49e727ff8dcb6afaf3/mathematics/claims/Yin_C_A1890_v1.md#statement) and [spectral mass comparison](https://github.com/vtejdn/yin-math-research/blob/97caa03d6c425d56795f6a49e727ff8dcb6afaf3/mathematics/claims/Yin_C_A1889_v1.md#statement) suggested testing the full logarithm.
The [two triangular factors](https://github.com/vtejdn/yin-math-research/blob/97caa03d6c425d56795f6a49e727ff8dcb6afaf3/mathematics/claims/Yin_C_A1888_v1.md#two-triangular-factors) motivate (2), with independence here limited to blocks of length \(d\).
Those four source claims have reviewed decisions at the linked revision.
The [potential comparison](https://github.com/vtejdn/yin-math-research/blob/97caa03d6c425d56795f6a49e727ff8dcb6afaf3/mathematics/claims/Yin_C_A1891_v1.md#statement) was open there.
I used these arguments for orientation only and checked the local FK52 record without reopening the primary scan.

For the balanced walk, spectral symmetry under height rotation by \(\pi\) and \(\|K_0\|\le1\) give
\[
 -f_\alpha(0)=-\tfrac12\tau\log(I-K_0^2)
 =\sum_{k\ge1}\frac{\tau(K_0^{2k})}{2k}
\]
by monotone convergence, with finiteness from (2)–(3).
This controls an average over height paths.
For independent fair bits \(U_i,U_i'\), the path with \(n\) forward steps followed by \(n\) backward steps contributes to \(\tau(K_0^{2n})\) the term
\[
 \tau((B^*)^n B^n)=4^{-n}\Pr\left(\sum_{i=0}^{n-1}(U_i-U_i')\alpha^i=0\right).
\]
Indeed each prescribed height step has mass \(1/2\), and multiplying the letters \(ta^{U_i}\) in increasing index order gives \((\alpha\sum_{i=0}^{n-1}U_i\alpha^i,n)\), which must agree with the corresponding primed product.
This argument gives neither the required [mean bound for a finite core of the original walk](../drafts/Yin_D_G0009.md#one-finite-core-mean-target) nor a further restriction on [colored returns](../strategies/Yin_S_G0023.md#next-step).

The failure concerns a fixed positive difference in the calibrated logarithms of this walk.
It leaves open comparisons that use strict minimality or recover arithmetic information from a vanishing difference with all costs paid.
No inequality here controls the [masses of translates of the original order](../strategies/Yin_S_G0016.md#threshold) or produces [one integral multiple at the required cost](../claims/Yin_C_G0147_v229.md#records).

## Assessment history

### Decision uniform-calibration-of-the-walk

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:37 |
| status | proved |
| reason | The diagonal recurrence converges in norm at the critical value. Consecutive independent coordinates control the full determinant uniformly in the bias. Equal-degree torsion and nontorsion inputs therefore need not have separated logarithms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C935 v1](#statement) | The full logarithm on the binary semidirect product, uniform limit and equal-degree control over every real bias and dyadic level. |
| argument | [Triangular factors](#critical) | Convergence, norms and the two factors. |
| argument | [Full determinant](#logarithms) | Regularization, rotations, product and two bounds. |
| argument | [Unbounded bias](#uniform) | One finite block and the uniform comparison. |
| argument | [Calibration](#calibration) | Irreducibility and preservation of the degree. |
| argument | [Return interpretation](#scope) | Scope of closed walks and one binary path contribution. |
| dependency | [C289 v1](Yin_C_G0289_v1.md#statement) | Semidirect product convention. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity including zero determinants. |
| dependency | [MS24](../audits/literature/MS24/Yin_U001.md#determinant-convention) | Full logarithm and ordinary determinant. |
| review | [R2110](../audits/reviews/Yin_R_G2110_v1.md#walk) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-calibration-of-the-walk)
