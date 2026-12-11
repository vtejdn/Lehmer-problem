---
author: Yin
---

# Review of the uniform cyclotomic multiple from a return of bounded noncyclotomic degree

<a id="finding"></a>
## The bounded exceptional factor and its cancellation

At 2026-12-11T06:46 an agent for Yin independently checked the whole statement and proof of G0147 v147, including the final wording of both trace quantifiers.
The reviewer took no part in developing the proof and received the candidates and review assignment without development discussion, author explanations or any earlier finding about v147.
The previously reviewed v142 was inspected as a dependency, with its existing finding available.
The claimed uniform coefficient length, positive-measure gap and degree restrictions follow under the stated hypotheses.

The Pisot minimum and its reversal have no common zero, and the sign of the denominator leaves the winding number \(N-2\) unchanged.
If all roots are on the circle, the plus parent is excluded by its opposite signs at one and positive infinity.
For the remaining sign, v142 permits repeated circle roots.
Its signed count leaves a total deficit of two, exhausted at one by a negative simple crossing or a positive triple crossing.
The latter contributes a double pole to \(1-G/C\) in the notation of v142.
The reciprocal identity fixes the simple coefficient there as \(-a/2\) in the coordinate \(1-z\), giving mass \(a\) at one after differencing.
The other positive masses and the endpoint moment give Fourier norm \(2w\).
The integer coset expansion then gives \(C\mid(1-z)B\) with multiplicities, yielding v142's uniform cyclotomic multiple.
Here \(w=1\) when \(h\ge2\), and otherwise \(|f(0)|\le\theta\) bounds \(w\) by \(1+\Theta\).

In the other case, inversion and reality give an exterior root and its inverse, while the winding number already requires \(N-2\) distinct circle points.
Degree forces simplicity everywhere, reality of the unique exterior root and positive orientation at each circle point.
Each monic irreducible factor has unit constant term, so the factor containing the exterior root contains the interior root as well.
Inversion preserves this factor, and Kronecker's theorem gives the squarefree torsion complement.
For \(|z|=r>\theta\), the squared denominator and numerator of the ratio for an interior conjugate differ by \((r^2-1)(1-|\alpha|^2)>0\).
For the exterior conjugate the squared ratio is \(1+(\theta^2-1)(r^2-1)/|z-\theta|^2\), maximized at \(z=r\).
The resulting upper bound on \(r^h\) contradicts \(r^h\ge r\) when \(r\ge2\Theta+2\).
The uniform degree and root bounds leave finitely many monic integer factors \(P\).

In the disk the indicated Blaschke factor cancels the only pole of \(f/f^*\).
On \(|z|\le1/(8(1+\Theta))\), one has \(|z-\theta^{-1}|\ge7/(8\theta)\) and \(|1-z/\theta|\le9/8\), enough for the stated Cauchy bound.
The unit denominator at zero makes the Taylor coefficients of \(Y\) integral.
At a root of \(C\) the derivative gives residue \(-2\zeta |P(\zeta)|^2/\omega_\zeta\).
The kernel for its conjugate point gives the required antisymmetry under inversion after summation.
Every other finite nonzero pole cancels, and the order at zero and infinity is at most \(d\).
Thus \(U-K\) has zero constant term, and its negative coefficients and the total positive mass come from the first \(d+1\) Taylor coefficients of \(Y\) multiplied by the fixed Laurent polynomial \(D\).
Antisymmetry bounds the remaining coefficients.

The high coefficients of \(U\) give all the moments by periodicity.
On the cyclic group of a common period the normalized Fourier coefficients have total absolute value \(2\sum\eta_\zeta\), because the atoms are distinct and positive.
Sanders's theorem therefore gives a bounded signed coset expansion, with the empty expansion available when \(C=1\).
Each term of \(BV\) is a monomial times a signed product with one denominator factor omitted, including when several classes have the same modulus.
The equality \(K=V-v_0/2\) gives a uniform coefficient length bound for \(B(U-D)\).
Substitution of \(Y-1=-2z^h f/F\) yields the claimed Laurent identity.
At each zero of \(C\) the other factors \(z^hfP(1/z)\) are nonzero, so the squarefree monic \(C\) divides \(B\) integrally.

To check cancellation of \(P\), choose a hypothetical sequence whose integer quotient lengths tend to infinity.
A common length bound on the multiples leaves only finitely many ordered nonzero coefficient lists.
After passing to the fixed-gap blocks, division by the exterior root raised to the starting exponent of the highest block makes the contributions of every lower block tend to zero.
The fixed highest block vanishes at that root, making it an integral multiple of its monic minimum \(P\).
Successively removing such blocks expresses every quotient as a sum of translates of finitely many fixed quotients, contradicting divergence.
The signed quotient \(B/C\) can be made monic and has only torsion roots, as required.

For each positive delay and either sign the parent has degree \(n+\deg f\).
Multiplication by \(D_0\) keeps its measure and bounds the number of its nonzero terms by twice the coefficient length bound.
The fixed-support theorem isolates zero uniformly, so a sequence with positive measures tending to zero escapes every fixed upper bound on the least return degree.
For a fixed trace order \(j\ge1\), Newton's identities bound the trace of the monic multiple from its first \(j\) coefficients below the leading term, padding with zeros if necessary.
The whole torsion divisor is \(D_0\), since the Pisot minimum has no torsion root.
By v126 it is a signed product of boundedly many rotated binomials, and each contributes a trace of absolute value at most \(j\), including zero if its group size does not divide \(j\).
Subtraction bounds the absolute seed trace uniformly for each fixed least-degree bound.
Consequently unbounded absolute traces force unbounded least degree, and absolute traces tending to infinity force the least degree to tend to infinity on the same subsequence.
The retained sources for Sanders, Dobrowolski and Smyth, and Kronecker were checked at statement and application depth.
Their original proofs were outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform multiple and necessary degrees](../../claims/Yin_C_G0147_v147.md#bounded-return) | Entire statement, both signs and all positive delays, zero isolation and both quantifiers for absolute traces. |
| [Finding](#finding) | [Exceptional factor and weighted residues](../../claims/Yin_C_G0147_v147.md#weights) | Root allocation, finite factor list, Cauchy estimate, direction of crossings, cancellations, antisymmetry and positive mass. |
| [Finding](#finding) | [Integral moments and sparse multiple](../../claims/Yin_C_G0147_v147.md#sparse) | Integrality, exact Fourier norm, signed classes, divisibility including the empty torsion set, and fixed-block division by \(P\). |
| [Finding](#finding) | [All-circle return](../../claims/Yin_C_G0147_v142.md#return) | Nonreciprocity, the minus sign, multiplicities and dependence on \(w\) for the bounded all-circle branch. |
| [Finding](#finding) | [Exceptional circle crossing](../../claims/Yin_C_G0147_v142.md#sign) | Allocation of the degree deficit at one. |
| [Finding](#finding) | [Positive masses for an all-circle return](../../claims/Yin_C_G0147_v142.md#moments) | Symmetry of the polar part, endpoint mass, integrality and norm \(2w\). |
| [Finding](#finding) | [Cyclotomic denominator clearing](../../claims/Yin_C_G0147_v142.md#multiple) | Signed cosets, polynomial identity, divisibility with multiplicities and length bound. |
| [Finding](#finding) | [Pisot circle count](../../claims/Yin_C_G0147_v140.md#roots) | Coprimality, winding number for either multiplied sign, and upper bound of two off-circle roots. |
| [Finding](#finding) | [Full torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Bounded number of rotated binomials including multiplicities for the torsion part of the sparse multiple. |
| [Finding](#finding) | [Integer-valued Fourier algebra theorem](../literature/San20/Yin_U001.md#san20-u001) | Theorem 1.1 and the normalized transform on a finite cyclic group. |
| [Finding](#finding) | [Bounded-support Mahler gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for nonzero univariate integer polynomials with at most a prescribed number of terms. |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-u001) | Monic unit irreducible factors with all roots on the unit circle. |
