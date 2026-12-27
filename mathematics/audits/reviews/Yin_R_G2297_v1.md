---
author: Yin
---

# Independent review of the entropy and quotient estimates for finite Blaschke products

## Finding

I found no mathematical gap in (1)–(5) or their stated consequences in Yin_C_G0933_v172.
The span penalty in (5) permits the bound to decay for long representatives.
This review covers the entire intermediate argument and makes no Task determination.

I conducted this review for Sheng Yin at 2026-12-27T10:49 UTC as an isolated agent with no role in developing the proof.
I checked the working file `mathematics/claims/Yin_C_G0933_v172.md` with SHA-256 `4ADFAE8EE61AC8916D7612F1FB8A0105E1EA9DD416344496D5334B77AEF42B94`.
I first examined the candidate and the cited mathematical arguments with assessment histories withheld, without proposer discussion or defenses.
After forming my findings I checked the relevant decisions, source units and earlier findings at the interfaces below.
All deductions here were checked directly.

### Boundary measures and entropy

The geometric series for each \(K_a\) integrates \(z^k\) to \(a^k\) for \(k\ge0\).
The logarithmic series for every factor of \(D\) converges absolutely on the circle, so averaging \(\log|D(a_i)|\) gives precisely \(-A\) in (6).
The derivative of the argument of each factor of \(T\) with respect to the circle angle is \(K_{a_i}>0\), including the value one for \(a_i=0\).
Thus the lifted argument has derivative \(g\phi=|T'|\) and traverses \(g\) turns.
The coefficient of \(z^g\) in \(D\) is \(\bar b\) even if its degree drops.
Consequently \(N-wD\) has degree \(g\) with leading coefficient \(c(w)=1-\bar b w\ne0\), and the \(g\) distinct boundary preimages exhaust its roots even when the \(a_i\) repeat.
Local inverse branches make the symmetric sums continuous and the squared Vandermonde product \(\Delta^2=\prod_{i<j}|\zeta_i-\zeta_j|^2\) strictly positive on a compact circle.

The Jacobian on each inverse branch is \(1/(g\phi)\).
Weighting the initial measure by \(\phi\) therefore gives weight \(1/g\) per preimage in (7).
At each root \((N-wD)'=T'D\), so summing the logarithms of the derivative moduli and averaging over the branches gives
\[
 \log g+E-A=\int\log|c(w)|\,d\nu(w)+g^{-1}\int\log\Delta^2\,d\nu(w).
\]
Each pair contributes twice and the coefficient contributes once after division by \(g\).
Its logarithm has mean zero since \(|b|<1\).
This gives (2), and orthogonalizing the Vandermonde rows of length \(\sqrt g\) gives \(\Delta^2\le g^g\).

For initial Haar measure the image density is \(g^{-1}\sum_{T(\zeta)=w}1/\phi(\zeta)\).
The nonnegative moments are \(b^k\) by analyticity of \(T^k\) across the closed disk, and the negative moments follow by conjugation.
These are the moments of \(K_b\), and convolution with the rotated Poisson kernels recovers each continuous density as the radius increases to one.
Convexity of \(-\log\) applied to the reciprocals of \(\phi\) gives a fiber average of \(\log\phi\) at least \(-\log K_b(w)\).
By (7) the resulting lower bound for \(E\) is \(E_0\) since \(\log|w-b|\) has zero mean.
For \(N=z^g+b\) one has \(D=1+\bar b z^g\) and \(\zeta^g=(w-b)/(1-\bar b w)\).
The rows are orthogonal by the root of unity sum and \(\phi(\zeta)=(1-|b|^2)/|1+\bar b\zeta^g|^2\) is constant on the fiber.
Both equalities hold also for \(b=0\) and for \(g=1\) in this family.

### Reflected evaluations and powers

Conjugation and inversion pair the \(g\) nonzero interior roots with \(1/\bar a_i\), counting multiplicity.
The monic root formula gives \(\mu=-\sum_i\log|a_i|>0\), so \(|b|=e^{-\mu}\) and \(P=ND/\bar b\).
On the boundary \(|N|=|D|\), giving \(\mu-2A\) in (8).

When \(J(F)=0\) the right sides of (3) vanish.
Otherwise shifting the lowest exponent to zero preserves \(J(F)\) since \(\prod_\beta|\beta|=1\), and preserves the boundary modulus.
The shifted polynomial has degree \(n\), and both it and \(F^*\) have nonzero constant terms, including when \(n=0\).
At \(a=e^{-y+it}\) the kernel \(K_a(e^{iu})\) equals \(K_y(t-u)\) of C0345 v956.
Dividing either polynomial by its constant term and restoring that constant adds the same logarithm to both sides of the majorant.
For an interior zero \(\xi\), the reflected squared modulus exceeds the original by \((1-|a|^2)(1-|\xi|^2)\).
An exterior factor gives equality by the logarithmic series after extracting its constant.
For a circle zero the coefficients of the analytic logarithm have moduli \(1/k\) for \(k\ge1\), so radial convergence holds in \(L^2\) and the real part agrees almost everywhere with the boundary logarithm.
This permits integration against each bounded kernel, also at repeated boundary zeros.

The identity \(|F^*(a_i)|=|a_i|^n|F(1/\bar a_i)|\) contributes \(+n\mu\) to \(\log J(F)\).
Both boundary moduli coincide, so summing the two majorants gives the coefficient \(2g=d\) in (9).
For \(h=|F|/|P|^v\), the mean of \(h^p/\phi\) under \(\phi\,d\nu\) is \(\|h\|_p^p\), and the mean of its logarithm is \(p\int\phi\log h\,d\nu-E\).
All logarithms are integrable since \(\phi\) and \(|P|\) are bounded away from zero and the zeros of \(F\) have only logarithmic singularities.
Concavity of the logarithm works for every finite \(p>0\), and the essential supremum bounds the geometric mean directly.
Combining with (8) and (9) gives
\[
 \log\|h\|_p\ge d^{-1}\log J(F)-(v+n/d)\mu+2v(A-E)+(2v-1/p)E .
\]
For \(v>0\) and \(2v\ge1/p\) the last two terms sum to at least \((2v-1/p)E_0\).
At \(v=1\) the resulting power of \((1-e^{-2\mu})^{-1}\) ranges from zero at \(p=1/2\) to two at infinity.

For \(X^2-HX+1\) with integer \(H\ge3\), neither possible rational root \(1,-1\) occurs.
Its smaller root \(a=e^{-\mu}\) gives \(\int |1-az|^{-2}\,d\nu=(1-a^2)^{-1}\) by normalization of \(K_a\).
This gives equality at \(p=1\) for \(F=1\).
Substitution of \(X^g\) preserves the measure and norm by Haar invariance, and the sharpness calculation requires no irreducibility of the composition.

### Integral consequences and source scope

For integral irreducible \(P\), a zero of the shifted integral polynomial at any root of \(P\) implies divisibility over the rationals and hence by monic division over the integers.
Shifting is invertible in the Laurent ring.
Evaluation at the distinct roots identifies the complexified quotient with a product of fields, so the determinant of multiplication in the integral power basis has absolute value \(J(F)\ge1\) for an indivisible member.
A circle root in (4) makes every summand zero there, giving divisibility for all members.

In the absence of circle roots, (4) gives \(C\ge\|F/P\|_\infty^2\) for each member.
Squaring (3) gives exactly \(J(F)^{2/d}\), the exponential \(e^{-2(1+n/d)\mu}\) and power \(-4\) in (5).
For an indivisible member it follows that
\[
 C\ge \frac{\exp(-2\mu-2n\mu/d)}{16\mu^4}.
\]
Thus \(n=O(d/\mu)\) gives \(C\gg\mu^{-4}\), while \(C\le K/\mu\) implies
\[
 2n\mu/d\ge 3\log(1/\mu)-\log(16K)-2\mu .
\]
This yields the stated coefficient \(3/2\) uniformly in degree for fixed \(K\).
Clearing rational coefficients by \(q>0\) preserves the span and nondivisibility over the rationals and gives \(C=q^2\), hence \(q\gg\mu^{-2}\) in the short span range.

Den09 U001 records the total natural logarithm and root formula in the normalization of Section 1 of the first arXiv version.
JT26 U001 makes the Section 2 resultant convention explicit for its first arXiv version.
These records suffice for the cited uses, which also follow from integrating the individual factors and computing the determinant above.
I did not re-audit the original papers.
The selected decisions for C0345 v956 and C0917 v5 point to the earlier reviews whose bindings cover the Poisson extension and the single factor calculation.
I used only the factor identity in C0917 v5, which applies independently of the degree and matching conditions in its coefficient estimate.
The comparison with the factor \(\mu^{-3}\) in C0933 v169 at \(f=1\) concerns a different interval energy and supplies no premise here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and method](../../claims/Yin_C_G0933_v172.md#origin) | I checked the scope of the comparison with the earlier interval estimate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v172.md#statement) | I checked the hypotheses, normalizations, inequalities (1)–(5), equality examples and asymptotic claims. |
| [Finding](#finding) | [Boundary fibers](../../claims/Yin_C_G0933_v172.md#fibers) | I checked (6), the covering map, the leading coefficient of the fiber polynomial, (7), the squared Vandermonde product in (2) and the upper bound for entropy. |
| [Finding](#finding) | [Image measures](../../claims/Yin_C_G0933_v172.md#density) | I checked the two densities, uniqueness by Poisson kernels, the lower bound for entropy and regular fibers. |
| [Finding](#finding) | [Reflected evaluations](../../claims/Yin_C_G0933_v172.md#evaluation) | I checked (8)–(10), the shift, both Poisson majorants, all exponents in (3) and sharpness. |
| [Finding](#finding) | [Arithmetic applications](../../claims/Yin_C_G0933_v172.md#integer) | I checked integrality, the circle root case, (5), span growth and rational denominators. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm and one variable root formula with multiplicities. |
| [Finding](#finding) | [C0345 v956](../../claims/Yin_C_G0345_v956.md#radial) | I checked the sign and normalization in (5) there and its use for the polynomial and its reflection. |
| [Finding](#finding) | [C0917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the single factor Fourier series at boundary zeros used in the Poisson formula. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient and product convention for the monic resultant. |
| [Finding](#finding) | [C0933 v169](../../claims/Yin_C_G0933_v169.md#statement) | I compared the interval energy scale only in the case where every root lies off the circle. |
| [Finding](#finding) | [C0345 selection](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) | I checked the selected version and review references for the radial argument. |
| [Finding](#finding) | [C0917 selection](../../claims/Yin_C_G0917_v5.md#decision-linear-first-coefficient) | I checked the selected version and review reference for the boundary series. |
| [Finding](#finding) | [R2163](Yin_R_G2163_v1.md#finding) | I compared the reflection calculation and the binding to the radial argument. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | I compared the kernel coefficients and signs in the same fixed Poisson formula. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | I compared the radial limit for the logarithm of one factor and its binding to C0917 v5. |
