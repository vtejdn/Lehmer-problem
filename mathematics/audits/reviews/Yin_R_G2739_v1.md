---
author: Yin
---

# Small lifts on the line and on finite intervals in C986 v21

<a id="finding"></a>
## Independent review of the bounds and the four limits

At 2026-12-29T19:52 UTC I found the full argument of [C986 v21](../../claims/Yin_C_G0986_v21.md#statement) valid at the stated scope.
I reviewed the working text with SHA-256 F0F050B06C0E88CA738AB6443D643BC07BD3A154550063F57CF99A8C974440C0 as a separate agent for Yin outside proof development.
I reported my initial findings from the candidate alone before consulting the inputs, their assessments and earlier reviews.
I received no development discussion or prior verdict.
I reread the text after two sentences clarified that the proof gives no rate uniform in \(P\) for the finite limits.
This review covers an intermediate result and makes no decision about Lehmer's problem.

### The multiple and the error on the line

Irreducibility and positive measure exclude every root of unity, so the monic resultant gives \(0\le V_n\le\log\|P\|_1\).
In every setting a single unit entry at index zero gives a nonzero error there by \(P(0)=1\), with repetitions spaced more than \(D\) apart in the periodic case.
Strictly below \(1/2\) no coordinate has a second centered lift.

Separability gives the full rank of the divided derivative matrix by divisibility, and the Galois action on its algebraic integer entries permutes the root blocks.
Thus the nonzero squared determinant of the initial block is a rational integer.
The trailing coordinates of the shifted monic powers form a unit triangular matrix, so the real graph has the stated volume with no index factor.
For its matrix \(T\), taking the two Schur complements with identity diagonal blocks and off-diagonal blocks \(T,-T^*\) gives the determinant identity.
Orthogonalization of the rows bounds the logarithm of the volume by \((da^2/2)\log L+aL\mu\).
Dividing by \(D^2\) gives the displayed exponents even at \(a=1\).
The mean number of lattice points in translates of each cube is its volume divided by the covolume, by tiling in the real span.
A mean greater than one yields a nonzero difference, and \(2\sqrt{Lr}L^{1/(2d)}e^{\mu/d}\ll D^3\) for \(d\ge2\).
Removing a monomial preserves the length.
The nonzero product of the values of \(H\) on a primitive orbit has modulus at least one whenever \(\Phi_n\nmid H\), proving (4) even for a constant.
Otherwise \(\varphi(n)<D^2\), and the prime power factors in \(\varphi(n)^2/n\) give the lower bound \(1/2\), including the empty product.

Below the strict threshold, integrality forces \(H(S)y=0\).
For \(\deg H>0\) the two nonzero end coefficients make the continuation of a repeated block unique in both directions, and there are only finitely many blocks since \(y\) is bounded and integral.
A constant \(H\) forces zero error.
For any period \(h\) of the error applying \(S^h-I\) to the average gives \((S^{Mh}x-x)/M\), of norm at most \(2\|x\|_\infty/M\).
The countable diagonal limit preserves the norm bound and each finite equation, giving the decomposition.
A minimizing sequence eventually below the threshold therefore yields periodic competitors with the same nonzero errors and no greater norms.

For nonzero error the coefficients \(h^{-1}\sum_{j=0}^{h-1}y_j\xi^{-j}\) have Galois invariant support, and character independence places that support among the zeros of \(H\).
The partial fractions give \(W(1/\xi)=-c_\xi Q'(1/\xi)/\xi\), while the integral power series gives integral coefficients.
For the largest order \(n\), any smaller order failing to divide \(n\) contributes absolute resultant one by Lou97.
All missing proper divisors contribute at least one, so completion to \(z^n-1\) bounds the derivative product by \(n^{\varphi(n)}\), also for \(n=1,2\).
The nonzero numerator resultant now bounds the geometric mean of \(|c_\xi|\) from below by \(1/n\).
Division by \(|P(\xi)|^a\) gives the absolute Fourier coefficients of the periodic lift, each bounded by \(\|x\|_\infty\), proving (5).
The bound \(n<2D^4\) applies regardless of \(h\).
Above or at the threshold the same lower estimate in (1) follows from \(E\ge\mu\).

### The two periodic constructions

Bounding all other factors of \(P(1)\) by \(2\max(1,|\alpha_i|)\) gives the required separation for each reciprocal choice.
Two bad primes for a single root would give \((1-2T^{-1}e^{-5d})2^{1-d}e^{-\mu}\le4T^{-1}e^{-5d}\) by the stated Bézout identity and telescoping within the closed disk, impossible for \(d\ge2\), \(\mu\le1\) and \(T\ge D^3\).
Ked07 at modulus one with \(A=2\) gives asymptotically \(T/\log T\) primes in the interval, exceeding \(d\le T^{1/3}\) beyond an absolute threshold.
The root product loses at most \(d(5d+2\log T)\) in the sum, proving (6).
The mean \((V_1+(p-1)V_p)/p\) then proves \(E\ge\mu\) with \(P\) fixed.
At \(T=\lceil C_1D^3\rceil\) the loss after multiplying the mean by \(a\) is bounded absolutely.
Fourier diagonalization gives a nonsingular real operator, so the cube in the inverse lattice gives a nonzero error and the required bound when \(e^{a(E-\mu)}\le CD^3\).

In the other case (4) bounds all but finitely many means strictly below the supremum by a common margin.
For a maximizing order each conjugate pair maps to the sum and the difference divided by \(\sqrt2\) and \(i\sqrt2\) respectively, preserving volume, and real coordinates need no change.
The Vandermonde columns before division have norm \(\sqrt q\), giving the stated volume bound after multiplication by the reciprocal root product.
The cube costs a factor \(2\sqrt q\) in Euclidean norm and summation costs another \(\sqrt q\), giving \(2q^{3/2}e^{-aE}\).
The integer traces are defined also for negative indices because roots of unity are units.
Distinct characters prevent the error from vanishing identically.
The prime period is \(O(D^3)\) and the maximizing order is below \(2D^4\).

### Passing to arbitrarily long intervals

The minimum defining \(b_j\) exists by positive integral lengths.
The \(j\) evaluations are a unimodular transform of the error vector, and the largest index used is \(D+j-1\) starting from zero.
Restriction at a nonzero error gives the other inequality, hence \(b_j^{-1}\le\eta_j\le\eta_\infty\le\eta_{\rm per}\).
The accepted formula (1) of C901 v29 applies first to the empty forbidden set and then to the finite set fixed by the first product.
Its maximum is at most \(E\) both times, so positive slack permits actual products, including empty ones.
The powers retain rational gcd one and leave bounded remainders for fixed \(P,\epsilon\).
The accepted estimates (2) and (1) of C986 v17 allow arbitrary nonzero integral input \(P^a\), repeated factors and \(k=0\).
Both cofactors have degree below \(r\), so the interpolation bound gives the parameter \(H\le\sqrt{1+k}X\) there.
At \(j_0=r+2k\) conversion to length costs at most \(\sqrt{D+j_0}\).
The additional monic shifts have length after multiplication at most \(X\) and give a unit triangular extension.
Thus the logarithmic overhead is \(O_{P,\epsilon}(\log(2a))\) independently of how large \(j\ge j_0\) becomes.
For \(j/a\to\infty\) this gives \(\limsup(\log b_j)/a\le E+\epsilon\), while (1) and the interval inequalities give a lower limit of at least \(E\) for all four quantities.
Taking \(\epsilon\downarrow0\) proves (2), and (1) alone gives both limits on the line.

### Sources and limits

I found the recorded sources adequate for these uses.
I checked the cited statements and edition references in the local source records without a new inspection of the original proofs.
For integral coefficients the monic resultant is also the determinant of multiplication modulo \(\Phi_n\) in the integral monomial basis.
The determinant bounds are Hadamard's inequality for positive definite Gram matrices, identified in R1613.
I checked the adapted graph and cube arguments directly, without invoking any record assumption or carry estimate.
For the two finite theorems I checked the statements, their arguments and the adopted findings at the invoked interfaces, without repeating the reviews of their deeper dependencies.
No pending premise is required for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0986_v21.md#statement) | All input hypotheses, three infima, absolute bounds, period, strict threshold, decomposition, equality and four limits. |
| [Finding](#finding) | [Multiple](../../claims/Yin_C_G0986_v21.md#multiple) | Full graph computation, coefficient length, monomial removal, (3), (4) and order bound. |
| [Finding](#finding) | [Periodic errors](../../claims/Yin_C_G0986_v21.md#periodic) | Two-sided recurrence, diagonal limit, infimum, full primitive orbits, derivative and numerator products and lower bound (5). |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0986_v21.md#upper) | Uniform prime choice, (6), both lattices, real volumes, periods and nonzero integer errors. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_G0986_v21.md#finite) | Both interval inequalities, avoidance, basis and extension, all length regimes asserted in (2). |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and root formula including unit circle roots. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree, factorization, integrality, irreducibility and conjugates for every order. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic root product and coefficient length in Section 2. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_G0147_v300.md#multiples) | Divided derivatives, unimodular projection and Gram estimate only. |
| [Finding](#finding) | [Cell argument](../../claims/Yin_C_G0917_v156.md#fiber) | Translation mean and subtraction for cubes in the real span. |
| [Finding](#finding) | [Blichfeldt and Minkowski](../literature/Fuk19/readme.md#edition) | Attribution in §1.3, Theorems 1.3.1–1.3.2, for strict volume inequalities. |
| [Finding](#finding) | [Cyclotomic resultants](../literature/Lou97/Yin_U001.md#lou97-u001) | Theorem on p. 75 for smaller orders not dividing the largest. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for the prime count at modulus one with no numerical onset. |
| [Finding](#finding) | [Finite avoidance](../../claims/Yin_C_G0901_v29.md#statement) | Formula (1) for the two fixed forbidden sets and the coefficient one-norm. |
| [Finding](#finding) | [Basis estimates](../../claims/Yin_C_G0986_v17.md#statement) | Equations (1) and (2) with the powered polynomial and rationally coprime cofactors. |
| [Finding](#finding) | [Quotient volume](../../claims/Yin_C_G0986_v17.md#volume) | Applicability of the evaluation bound at repeated factors. |
| [Finding](#finding) | [Minimizing space](../../claims/Yin_C_G0986_v17.md#cut) | Fullness at the endpoint length. |
| [Finding](#finding) | [Basis recovery](../../claims/Yin_C_G0986_v17.md#basis) | Integral basis and Euclidean constant in (1). |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Hadamard attribution to Lin and Sinnamon, §1, (1), p. 1. |
| [Finding](#finding) | [R2539](Yin_R_G2539_v1.md#finding) | Earlier graph and determinant checks for C147 v300. |
| [Finding](#finding) | [R1755](Yin_R_G1755_v1.md#finding) | Earlier cell argument and attribution for C917 v156. |
| [Finding](#finding) | [R562 v1086](Yin_R_G0562_v1086.md#finding) | Adopted coverage of the exact fixed finite avoidance rate. |
| [Finding](#finding) | [R2735](Yin_R_G2735_v1.md#finding) | Adopted coverage of the basis estimate and converse. |
