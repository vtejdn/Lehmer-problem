---
author: Yin
---

# Independent review of the strict cone for the two correction series

<a id="finding"></a>
## Independent review of C345 v1029

At 2026-12-29T07:56 UTC an isolated agent for Yin independently checked the full statement and proof of [C345 v1029](../../claims/Yin_C_G0345_v1029.md#statement), including the specialization after (2).
The inspected file before assessment had SHA-256 `9ED9F83B9CA56011B46FFA6477AB82F133645D59E980160D80D4409FD38474D6`.
I took no part in development and reported initial findings from the claim and the necessary mathematical passages before consulting dependency decisions and source assessments.
The review excluded drafts, strategy discussion and author defenses.
I find the argument complete for every fixed norm, with a constant allowed to depend on the data.
This finding covers the intermediate claim only.

### Slow variables and omitted values

Saturation preserves weight zero, and restriction of characters preserves Haar probability by surjectivity.
Rank zero would force three signed units to satisfy the additive relation.
In each separating coordinate, removal of the lowest power leaves nonzero monomials at both ends.
Jensen applied to this polynomial and its reversal gives two nonnegative lower bounds, since the scalar coefficients are nonzero integers.
Zero measure forces unit extreme coefficients and excludes roots on either side of the circle almost everywhere in the other phases.
An off-circle root would persist on an open set by strict comparison on a small surrounding circle, so the conclusion holds for every phase.
This argument includes polynomials with just one term.

The relation forces the minimum order to occur at least twice, and specialization of the leading coefficients at the identity excludes a triple tie.
In the three cases of (3), \(1-BW\) equals \(TV/Q\), \(PU/Q\) and \(-TV/(PU)\), respectively.
Together with nonvanishing of \(BW\), this proves both omissions at every regular boundary point.
Inside the punctured disk the same calculation with \(U=V=1\) works for \(B\).
Inverting a series formally costs at least one unit of weight per nonconstant factor.
Below each bound there are finitely many ordered products, and the weighted sum of absolute nonconstant coefficients tends to zero at large depth by domination at any fixed positive depth.
Thus the formal reciprocal agrees there with the analytic reciprocal used on the entire right half-plane.

### Lifts and orthogonality

I checked the cusp normalization in v1025 and reconstructed the needed parts of v1027 directly, without assuming its overall conclusion or any assessment of it.
Reflection in the two vertical sides gives period two, and the two adjacent high strips have disjoint half-plane images with disjoint real side intervals modulo the period.
The uniform cusp limit and this local injectivity give the simple zero of \(J\).
For \(R(v)=4v/(1+v)^2\) and \(S(v)=v^2\), the inverse images of the three deleted points are exactly \(0,1,-1,\infty\), containing all critical points of either map.
Both restrictions are double coverings.
Lifting \(\Pi\) through \(R\) on the branch tending to zero gives a universal cover of the four-point complement, by path lifting and common evenly covered disks.
Composing with \(S\) gives another universal cover of \(\Omega\), since the sheets of \(S\) over small disks are simply connected.
Matching a point on the imaginary axis identifies the two universal covers by an automorphism preserving that axis and its upper end, by uniqueness along the interval \((0,1)\).
The automorphism is a dilation.
If \(A=J'(0)\ne0\), the squared lift has leading term \(A^2 e^{2\pi i w}/16\) along the axis, so the dilation factor is two and \(A^2/16=A\).

For fixed \(\eta\), the exponential of the slow lift agrees with the inverse germ high in the half-plane, which forces periodicity on the full half-plane.
The resulting \(c_0\) specifies the inverse branch at each \(x\), even over repeated values of \(B\).
Local lifting across regular arcs and finite coefficient extraction in (4) require no inner-disk convergence of \(W\).
For each fixed regular boundary point the absolutely convergent expansion at large real part selects the exponential \(G_\xi\) of the fast lift for every phase.
If \(\xi_n\to\xi\), boundedness of \(G_{\xi_n}\) gives locally uniformly converging subsequences.
The expansion and the identity theorem force every such limit to equal \(G_\xi\).
This gives continuity in the phases and permits integration on compact contours to prove holomorphy of the Fourier integrals.
Distinct fast indices give orthogonal characters even at equal weights.
Continuing the integrals and letting the positive depth decrease to zero in the finite Bessel bound proves (5), including the constant index.

### Leading coefficients and specialization

For \(a\in D_\sigma\), each nonlinear term of degree \(k\) has order at least \(kb+h_a>b+h_a\), including ties in (6).
Vanishing of \(H_a\) at a phase can only improve the order.
The inverse germ extends by lifting on the disk of radius \(\min(|B|,|1-B|)\) about \(B\).
Cauchy's estimate at half this radius bounds \(|B|^k|\psi_x^{(k)}(B)|/k!\) by \(2^k\max(1,|B/(1-B)|)^k\), with at most polynomial growth since \(B\) is rational.
For each fixed phase and finite vector, a common integer \(N\) thus suffices to suppress all exceptional points.
The squared denominator distance in each damping factor exceeds the squared numerator distance by \(2\epsilon(1-\Re(x\bar\zeta))+\epsilon^2\) on the closed disk.
The damped vector extends continuously by zero there at each exceptional point, so its center norm is at most one by averaging.
Removing the damping at the center leaves \(1+\sum_{a\in I}|H_a(\eta)|^2\le256\).
Neither uniformity of \(N\) in the phase nor a limit through a singular boundary integral is needed.
Each nonzero integer Laurent polynomial contributes at least one after integration, giving (8) for arbitrary finite subsets.

Outside \(D_\sigma\) a strict improvement in (6) reduces the integer part of the weight of each summand by at least one.
Induction gives both bounds from a finite set, including the vacuous case of empty support away from zero.
They survive formal inversion by additivity of exponents and the triangle inequality.
The coefficient identity transfers the bounds between the two series since the Laurent coefficient ring is a domain and the fixed order offset is absorbed by \(\lambda(a)\ge1\).
Using both signs of a separating dual basis with a common splitting controls the entire slow component.
The triangle inequality then proves the same cone inequality on sums.
Once the dual norm error is below \(\delta/2\), all semigroup elements satisfy the specialization bound simultaneously.
For every fixed \(M>0\), a contribution through degree \(M J_i\) requires weight at most \(2M\) and thus norm at most \(2M/\delta\), leaving only finitely many lattice points.
This proves the truncation assertion for both corrections, with no restriction on coincident weights and no such conclusion for nonconstant slow factors.

### Sources and limits

I accept the recorded probability convention, centered Jensen formula and disk comparison at the indicated scopes.
The ideal triangle with three zero angles gives the required covering, and the half-planes and local disks used for lifting are simply connected.
I accept the recorded covering and lifting facts and the disk Schwarz lemma for the half-plane automorphism via conjugation.
I found no unresolved source issue for these uses.
I checked the source records and applicability without repeating their primary-source inspections or auditing the original external proofs.
The review does not cover the other conclusions of the cited claims or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1029.md#statement) | All group, measure, series, phase and depth hypotheses, arbitrary norm and semigroup conclusion. |
| [Finding](#finding) | [Slow end](../../claims/Yin_C_G0345_v1029.md#end) | Saturation, separating coordinates, all three cases of (3), finiteness and inversion. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0345_v1029.md#lift) | Both lifts, local branches, (4), absolute convergence at depth, phase continuity and (5). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0345_v1029.md#orders) | Ties in (6), (7), removal of exceptional points, integer square sums and (8). |
| [Finding](#finding) | [Cone](../../claims/Yin_C_G0345_v1029.md#cone) | Induction, inverse, transfer, signed basis, all sums, uniform specialization and truncation. |
| [Finding](#finding) | [Separating row](../../claims/Yin_C_G0345_v1026.md#least) | Extreme coefficients and all-phase roots for each zero-measure polynomial. |
| [Finding](#finding) | [Cusp coordinate](../../claims/Yin_C_G0345_v1025.md#lift) | Period, simple zero, positive axis correspondence and descent by exponentiation. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0345_v1027.md#cover) | Both double covers, dilation and (11), reconstructed directly. |
| [Finding](#finding) | [Orthogonality](../../claims/Yin_C_G0345_v1027.md#bessel) | Local inversion, phase continuity and Fourier projection in (12)–(13), adapted to nonzero base value and constant index. |
| [Finding](#finding) | [Triangle coordinates](../../claims/Yin_C_G0965_v4.md#four) | Orientation and real intervals of the two vertical sides in v1025. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), nonzero centers and integrable boundary zeros. |
| [Finding](#finding) | [Root persistence](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 on a disk with strict boundary comparison. |
| [Finding](#finding) | [Ideal triangle](../literature/KRS11/Yin_U001.md#cover) | Section 2.3 before Theorem 2.6, three zero angles and covering by reflection. |
| [Finding](#finding) | [Inspection](../literature/KRS11/Yin_U001.md#inspection) | First arXiv edition, triangle statement and limits of the source check. |
| [Finding](#finding) | [Lifting facts](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 §1.3 lifting, uniqueness and covering facts, and ABR01 p. 123 Schwarz lemma in the derivative calculation. |
