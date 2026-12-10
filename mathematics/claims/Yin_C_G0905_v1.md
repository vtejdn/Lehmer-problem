---
author: Yin
---
# Counting close Frobenius pairs at the inverse-degree scale

Let \(P\) be the monic minimal polynomial of a nontorsion algebraic unit, \(d=\deg P\), \(m=\log M(P)\), and let \(p\) be a fixed prime.
Write \(z_i\) for all its conjugates, retaining every index after powering.
For \(z,w\in\mathbb C\) set
\[
 \delta(z,w)=\frac{|z-w|}{\max(1,|z|)\max(1,|w|)},\quad
 A_p(t)=\#\{(i,j):\delta(z_i^p,z_j)<t\},\quad
 H(t)=\frac2\pi\arcsin(t/2)\quad(0\le t\le2).
\]
Here \(H\) is the distribution function of the distance between two independent uniform points on the unit circle.
All integrals below use natural logarithms.

<a id="certificate"></a>
## A one-sided estimate from pairs at distances at least \(s\)

For \(0<s<2\) define
\[
 J_p(P;s)=\frac1d\int_s^2 [d^2 H(t)-A_p(t)]\,\frac{dt}{t},
 \qquad B_d(s)=d\int_0^s H(t)\,\frac{dt}{t}.
\]
Then
\[
 (p+1)m \ \ge\ \log p-J_p(P;s)-B_d(s). \tag{1}
\]
More precisely, if \(D_p=\prod_iP(z_i^p)\), then
\[
 \frac{\log|D_p|}{d}=(p+1)m+J_p(P;s)+B_d(s)
 -\frac1d\sum_{i,j}\log^+\frac{s}{\delta(z_i^p,z_j)}. \tag{2}
\]
Indeed the signed sum of the logarithms of the distances is \(\log|D_p|-(p+1)dm\).
The identity \(\log u=\log 2-\int_u^2 dt/t\) applies to each distance, which is positive by noncoincidence and at most two by the triangle inequality.
For independent uniform circle points the expected log distance is zero by the log-sine integral, so \(\int_0^2 H(t)\,dt/t=\log 2\).
Subtracting the two layer integrals gives (2), including the last term from \(t<s\).
The divisibility \(p^d\mid D_p\) and the sign of this last term give (1).

In particular \(B_d(\rho/d)=\rho/\pi+O_\rho(d^{-2})\) for fixed \(\rho>0\), by expanding \(\arcsin\) at zero.
For \(p=2,\rho=1\), an upper bound \(\limsup J_2(P;1/d)\le b<\log2-1/\pi\) on any family with \(d\to\infty\) yields \(\liminf m\ge(\log2-1/\pi-b)/3\).
For example \(A_2(t)\ge d^2H(t)-\kappa d t\) throughout \(1/d\le t\le2\) implies \(J_2(P;1/d)\le(2-1/d)\kappa\).
Each sequence with \(m\to0\) and \(d\to\infty\) would have to satisfy
\[
 \liminf J_2(P;1/d)\ \ge\ \log2-1/\pi.
\]
The integral estimates root counts down to the displayed cutoff and needs no separation bound below it.

<a id="large-scale"></a>
## Cancellation of both quadratic terms at small height

Along any sequence with \(d\to\infty\) and \(m/d\to0\),
\[
 \frac1{d^2}\sum_{i,j}\log^+\delta(z_i^p,z_j)\ \longrightarrow\ c_*,
 \qquad
 \frac1{d^2}\sum_{i,j}\log^-\delta(z_i^p,z_j)\ \longrightarrow\ c_*,
 \quad
 c_*=\int_0^1\log^+(2|\sin\pi t|)\,dt>0. \tag{3}
\]
Use \(\log^-v=\max(0,-\log v)\).
By Bilu's one-dimensional equidistribution theorem, the conjugate measures converge weakly to uniform circle measure.
The degree and height hypotheses give strictness on the one-dimensional torus and \(h(z_i)=m/d\).
Their product measures converge to the product of the limits, including for the function evaluated at \((z^p,w)\).
This uses all ordered pairs, without any independence hypothesis on the two coordinates of a single Galois conjugate.
In homogeneous coordinates \(\delta\) is the absolute determinant divided by the product of the sup norms, so it is continuous on the product of the two complex projective lines.
Powering is continuous there as well.
The positive part of the logarithm extends continuously through distance zero, proving the first limit.
For the signed sum, replacing \(\log\delta\) by \(\max(\log\delta,-T)\) and then letting \(T\to\infty\) bounds the limit superior by the Haar mean zero.
Its limit inferior is at least zero by \(\big(\log|D_p|-(p+1)dm\big)/d^2\ge (\log p-(p+1)m)/d\).
Subtracting gives the second limit.
The two limits hold uniformly over any fixed finite set of primes, including convex averages with weights depending on the input.
Thus deleting the negative terms costs order \(d^2\) even along hypothetical counterexamples, while the arithmetic lower bound on \(\log|D_p|\) is \(d\log p\).

<a id="lifts"></a>
## The microscopic correction on complete power lifts

Fix a monic polynomial \(Q\) of degree \(k\ge1\) with all roots \(a_i\) nonzero, counted with multiplicity, and assume \(a_i^p\ne a_j\) for all \(i,j\).
For \(P_n=Q(X^n)\), \(d=nk\), the signed resultant satisfies \(D_p(P_n)=D_p(Q)^n\), since \(P_n(z^p)=Q(a_i^p)\) throughout the fiber \(z^n=a_i\).
At each fixed \(\rho>0\) the nonnegative quantity subtracted in (2), evaluated with \(s=\rho/d\), has limit
\[
 \frac1k\sum_{i,j=1}^k\sum_{l\in\mathbb Z}
 \log^+\frac{\rho/k}{|\log(a_i^p/a_j)+2\pi i l|}. \tag{4}
\]
All branches of the logarithm give the same finite sum.
Choose logarithms \(L_i\) of \(a_i\), write \(pL_i-L_j=u+iv\), and let
\(\gamma=\Re L_j-p\max(0,\Re L_i)-\max(0,\Re L_j)\).
The lift indices \(a,b\bmod n\) give each residue \(h=pa-b\bmod n\) exactly \(n\) times, including when \(p\mid n\).
For \(t=v+2\pi h\) in a half-open interval centered at zero of length \(2\pi n\), the scaled distance is
\[
 n\delta=e^{\gamma/n}n|e^{(u+it)/n}-1|
 \ \ge\ \frac{2}{\pi}e^{(\gamma+u/2)/n}|t|.
\]
This follows by expanding the squared modulus and using the sine bound on \([-\pi/2,\pi/2]\).
Only bounded \(t\) can contribute, and for each such \(t\), \(n\delta\to|u+it|\).
Dividing the multiplicity \(n\) by \(d\) proves (4).
For \(\rho/k\) strictly below the smallest modulus in (4), the correction vanishes for all sufficiently large \(n\).
For these \(n\), the difference between \((p+1)m\) and the lower bound in (1) is exactly \(k^{-1}\log|D_p(Q)|-\log p\) whenever \(Q\) and \(P_n\) satisfy the arithmetic hypotheses of (1).

For a concrete irreducible reciprocal family let \(Q=X^2-4X+1\), \(n=2^r\), and \(p=2\).
The shift \(Q((X+1)^n)\) is Eisenstein at two by its reduction \(X^{2n}\) and its constant term \(-2\).
Here \(m=\log(2+\sqrt3)\) for all \(n\) and the smallest modulus in (4) is \(\log(2+\sqrt3)\).
At \(\rho=1\) the microscopic correction therefore vanishes eventually, even while both parts in (3) grow quadratically.
These two conclusions measure different parts of the same signed sum.

<a id="lehmer-seed"></a>
## Exact recovery on irreducible lifts of Lehmer's polynomial

Let \(F=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1\), the [irreducible degree-ten Salem polynomial](Yin_C_G0226_v1.md#lehmer-joint-prime-control).
The arithmetic floor is sharp at \(p=2\).
Indeed modulo \(F\), \(F(X^2)\equiv 2U\) for \(U=X^9+X^8+X^7-X^3-X+1\).
Multiplication by \(-X^9-X^8+2X^4+2X^3+1\) gives \(1\) modulo \(F\), as direct division verifies.
The norm of \(U\) in \(\mathbb Z[X]/(F)\) therefore has absolute value one, giving \(|D_2(F)|=2^{10}\).

For any fixed \(0<\rho<10\min_{i,j,l}|\log(a_i^2/a_j)+2\pi i l|\), where \(a_i\) are the roots of \(F\), (1) at \(s=\rho/d\) recovers the exact \(m(F)\) on \(F(X^n)\) for all sufficiently large prime \(n\).
The upper endpoint of this interval is positive by noncoincidence.
Here the lifts are irreducible for all sufficiently large primes.
To see this for any nontorsion algebraic unit \(a\), fix \(K=\mathbb Q(a)\).
Only finitely many primes \(n\) admit \(b\in K\) with \(b^n=a\), since all such \(b\) are algebraic integers of bounded degree and uniformly bounded conjugates, and the same \(b\) cannot occur twice.
For any remaining prime \(n\), a proper monic factor of \(X^n-a\) over \(K\) of degree \(j\) would give a product \(b\in K\) of \(j\) roots with \(b^n=a^j\).
Since \(1\le j<n\), Bézout would make \(a\) an \(n\)-th power in \(K\).
Thus a root of \(F(X^n)\) has degree \(10n\) by the tower law, and \(M(F(X^n))=M(F)\) by the complete fibers.
This equality test leaves the unrestricted upper bound for the count integral open.
The [earlier radical control for this seed](Yin_C_G0376_v2.md#irreducible-lehmer-radical-control) gives irreducibility already for prime \(n>40\).

## Inputs

[Frobenius divisibility and the root-pair upper bound](Yin_C_G0217_v2.md#statement) supplies the integral lower bound and the multiplicity convention.
[The existing doubling decomposition](Yin_C_G0001_v1.md#doubling-exact-radial-angular-split) separates the radial terms and exhibits the limits of weak angular tests at linear order.
[Bilu's theorem and its applicability](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) supplies weak convergence in (3) at its audited statement scope.

The coordinated derivation for Yin on 2026-12-10 uses the complete-fiber calculation and the Eisenstein family supplied by the collaborating agent.
The cutoff identity and its universal one-sided loss, the small-height application and the microscopic calculation address the original polynomial with its full powered multiplicities.
An upper bound for \(J_p(P;\rho/d)\) on unrestricted small-measure inputs remains open.

## Assessment history

### Decision signed-cutoff

| Field | Value |
| --- | --- |
| date | 2026-12-10T07:35 |
| status | proved |
| reason | Independent review establishes the cutoff inequality, both small-height limits, and the complete-fiber test with the exact arithmetic floor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Inverse-degree estimate](#certificate) | The one-sided bound and the necessary count deficit. |
| argument | [Count integration](#certificate) | Haar subtraction and the cost below the cutoff. |
| argument | [Small height](#large-scale) | Positive and negative quadratic limits. |
| argument | [Complete lifts](#lifts) | Scaled lattice of lifted distances. |
| argument | [Lehmer seed](#lehmer-seed) | Norm equality and irreducible lifts in the stated cutoff range. |
| dependency | [Full resultant](Yin_C_G0217_v2.md#statement) | Nonvanishing and prime-power divisibility. |
| dependency | [Equidistribution](../audits/literature/Bil97/Yin_U001.md#bil97-u001) | One-dimensional weak convergence. |
| dependency | [Seed identification](Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Irreducible Salem seed of degree ten. |
| review | [Independent examination](../audits/reviews/Yin_R_G1116_v1.md#finding) | Statements and arguments at the linked scopes. |

## Current assessment

[Selected decision](#decision-signed-cutoff)
