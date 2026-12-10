---
author: Yin
---
# Independent review of the inverse-degree Frobenius pair count

<a id="finding"></a>
## Cutoff, cancellation and complete power lifts

At 2026-12-10T07:27 UTC, an agent outside the development of the proof completed an independent inspection of all four sections of the [fixed claim](../../claims/Yin_C_G0905_v1.md#certificate) for Yin.
The reviewer received the fixed statement, proof and assignment, with access to its mathematical dependencies.
No development dialogue, author explanation or previous finding on this claim was supplied or consulted.

Write \(\delta_{ij}=\delta(z_i^p,z_j)\) and \(C_s=d^{-1}\sum_{i,j}\log^+(s/\delta_{ij})\).
Integration of each pair indicator gives \(d^{-1}\int_0^s A_p(t)\,dt/t=C_s\).
For Haar measure, the difference of two uniform angles is uniform and \(\int_0^1\log(2|\sin\pi t|)\,dt=0\), which gives \(\int_0^2 H(t)\,dt/t=\log 2\).
Summing the logarithms of the two denominator factors contributes \(dpm+dm\).
Consequently \(\log|D_p|/d=(p+1)m+J_p+B_d-C_s\).
The integral companion matrix \(A\) has \(P(A^p)\equiv P(A)^p=0\bmod p\), and a Galois conjugacy \(z_i^p=z_j\) would force \(z_i\) to be torsion after iterating an automorphism of the normal closure.
This proves the direction of (1) with all powered multiplicities.
The expansion \(H(t)=t/\pi+t^3/(24\pi)+O(t^5)\) gives the claimed cutoff error, and direct integration of the pointwise deficit gives \((2-1/d)\kappa\).
Both one-sided limit deductions follow with the stated constants.

The nonzero nontorsion conjugates meet Bilu's one-dimensional strictness condition, and their absolute height is \(m/d\).
The empirical product measure counts every ordered pair, so the positive part and the lower truncations of the signed logarithm have the asserted limits by continuity on the product of projective lines.
The fixed power map preserves circle Haar probability.
The truncated Haar means decrease to zero by integrability of the log-sine singularity.
The arithmetic lower bound for the mean signed logarithm tends to zero as well, and subtracting the signed mean from the positive mean gives (3).
The constant \(c_*\) is positive on account of the open arc of distances greater than one.
Taking the maximum error over finitely many fixed primes also controls their convex averages.

For a complete lift of a degree-\(k\) polynomial with nonzero roots, each pair of seed indices contributes \(n\) copies of each residue \(pa-b\bmod n\), because \(a\) is arbitrary and determines \(b\).
The identity \(|e^{(u+it)/n}-1|^2=4e^{u/n}(\sinh^2(u/(2n))+\sin^2(t/(2n)))\) gives the claimed lower bound on the centered interval.
Thus only a fixed finite set of logarithm branches can contribute for large \(n\).
Each scaled distance on that set tends to \(|u+it|>0\), and \(n/d=1/k\) gives precisely the right side of (4) as the limit of \(C_{\rho/d}\).
The signed summand in (2) has the opposite limit.
Strictly below the stated minimum, every summand vanishes eventually, and the resultant identity leaves the claimed slack \(k^{-1}\log|D_p(Q)|-\log p\).
In the quadratic example the possible real logarithms are \(\pm\log(2+\sqrt3)\) and \(\pm3\log(2+\sqrt3)\), the Mahler measure is preserved, and the shifted polynomial is congruent to \(X^{2n}\bmod 2\) with constant term \(-2\).
These facts verify both the example at \(\rho=1\) and its irreducibility for \(n=2^r\).

For Lehmer's polynomial, exact integer polynomial divisions gave the remainders \(2U\) and \(1\) stated in the proof, and direct evaluation of the resultant gave \(1024\).
The [identified degree-ten polynomial](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) is an irreducible nontorsion unit polynomial.
If \(b^n=a\) in \(\mathbb Q(a)\), the bounded degree and bounded conjugates of the algebraic integer \(b\) bound every coefficient of its minimal polynomial.
There are finitely many such \(b\), and repeated occurrence for distinct exponents would force torsion.
The product of the roots of a degree-\(j\) factor of \(X^n-a\) belongs to \(\mathbb Q(a)\) and has \(n\)-th power \(a^j\).
Bézout for \(j\) and a prime \(n>j\) then contradicts the choice of \(n\).
The tower degree is \(10n\), the fibers preserve the Mahler measure, and the strict cutoff and \(|D_2(F)|=2^{10}\) yield eventual equality.

The earlier explicit threshold for prime \(n>40\) uses the same binomial argument and the accepted degree-ten lower bound \(m(b)\ge\log(2)/40\) against \(m(b)=m(F)/n<\log(2)/40\).
The statement of Bilu's theorem and the degree-dependent house bound used for this earlier threshold were accepted at their recorded source scopes.
The independent check establishes (1)–(4) and exact recovery on the stated strict interval of cutoffs.
Testing whether a prescribed \(\rho\), such as \(1\), belongs to that interval for the Lehmer seed requires a separate separation estimate.
The unrestricted upper bound for \(J_p\) remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Cutoff certificate](../../claims/Yin_C_G0905_v1.md#certificate) | Identities (1) and (2), both one-sided consequences, count deficit and normalization. |
| [Finding](#finding) | [Quadratic cancellation](../../claims/Yin_C_G0905_v1.md#large-scale) | Equation (3), truncations, positivity and finite-prime uniformity. |
| [Finding](#finding) | [Complete lifts](../../claims/Yin_C_G0905_v1.md#lifts) | Positive loss in (4), multiplicities, cutoff, exact slack and Eisenstein family. |
| [Finding](#finding) | [Lehmer lifts](../../claims/Yin_C_G0905_v1.md#lehmer-seed) | Modular inverse, norm, prime irreducibility, degree, preserved measure and sharpness. |
| [Finding](#finding) | [Frobenius divisibility](../../claims/Yin_C_G0217_v2.md#statement) | Nonvanishing and \(p^d\) divisibility on the original conjugate multiset. |
| [Finding](#finding) | [Bilu's equidistribution theorem](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | One-dimensional strict sequences of small absolute height and bounded continuous tests. |
| [Finding](#finding) | [Doubling decomposition](../../claims/Yin_C_G0001_v1.md#doubling-exact-radial-angular-split) | Comparison with the earlier radial and angular decomposition at \(p=2\). |
| [Finding](#finding) | [Identification of the seed](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Exact coefficients and irreducible Salem classification. |
| [Finding](#finding) | [Earlier irreducibility threshold](../../claims/Yin_C_G0376_v2.md#irreducible-lehmer-radical-control) | The existing bound \(n>40\) for the prime lifts of this degree-ten seed. |
