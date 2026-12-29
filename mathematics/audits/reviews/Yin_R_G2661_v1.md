---
author: Yin
---

# Radial growth from one real direction and nearby signed phases

<a id="finding"></a>
## Independent review of the common sum and both quotients

At 2026-12-29T12:25 UTC I found the full statement and argument of [C974 v4](../../claims/Yin_C_G0974_v4.md#statement) valid at SHA-256 `037152E9D728EE37F59D6856A624B03A01628568B4318DF805C8441551182DC3`.
I worked for Yin as an isolated Codex reviewer outside proof development.
I received the unassessed text and scope without proposer discussion, defenses or prior verdicts.
I checked the argument and necessary mathematical passages and reported my initial findings before inspecting the input decisions, earlier reviews and source evidence.

### From the common sum to every real direction

Removing the initial monomials leaves unit constant terms up to sign, so Jensen bounds the sum of the depths weighted by the two absolute orders by \(\mu\), even before cancellation between the quotients.
This gives the example with one line of deep vectors by taking a real normal of maximum norm one.
With a single noncyclotomic irreducible factor other than \(z\), separability makes the order vector constant at its roots in the disk.

On the circle of radius \(R\) the mean absolute log ratio equals twice the mean log maximum of \(S,P\) minus their two individual means, hence is \(O(J)\).
Removing a power of the scaled variable preserves this boundary modulus, provided the scalar is retained.
The differentiated analytic kernel has mean absolute value at most \(2q\) since \(r/R\le e^{-1/(2q)}\).
At radius \(r_{4q}\) each nonzero root inside \(R\) costs at least \(1/(4q)\).
The initial coefficient costs are nonnegative and restoring both powers loses at most \(1/2\) in the sum of the means.
The unconditional growth estimate at \(4q\) gives \(O(qJ)\) linear factors including the reflected denominators.
The five-group bound for these factors requires only real exponents and the divisor \(q\), independently of any Taylor contact.
Its logarithmic cost, the monomial term and the reflected derivative give (4) including roots on either circle.

The contact \(h=q-d\) gives a first coefficient of \(X\) of modulus at least \(1/2\), including \(a=q/2\).
A nonzero order of \(F\) gives a simple pole of \(X\) regardless of its multiplicity.
Thus (5) follows by subtracting at most \(\mu\) for the poles.
Expanding \(P-Q=S\) gives both identities with the indicated signs.
After taking the larger modulus the negative part of the log difference in (6) is bounded by \(\log 2\).
This converts the mean upper bound from (4) and (5) into the absolute estimate for each pair and hence (3).

The pair maxima now give (7) since the individual means are between \(-b\) and \(\mu\).
The three pivot rows have kernel spanned by the sum relation, so each of \(D-B\) and \(A+D\) has a nonzero integer coefficient by degree \(q\).
The two product differences are \(S(D-B)\) and \(S(A+D)\), and the corresponding log ratios are \(x-y\) and \(x+y\).
In each case \(m_r(ABCD)\le\mu\) bounds the sum of the two product means.
Applying the reverse triangle inequality from each endpoint \(t=0,1\) gives the lower bound \(2\max(t,1-t)H_N-O(b+\log J)\) throughout the segment.
This is uniform in the direction, including zero components.

### Growth, deletion and simple roots

If \(H_q\) diverges then \(q\) diverges by the radial estimate with \(p(q-p)\ge q-1\).
The growth estimate gives \(J=O(H_q)\), so (9) and propagation give (10) with a positive lower bound independent of fixed \(b\ge4\).
The onset may depend on \(b\).
For \(1\le n<q/2\) both formal log coefficients vanish even at the smallest allowed contact.
Reflection replaces each base of modulus greater than one by its reciprocal conjugate, with the opposite weight for a pole.
Real linearity gives both frequency signs and the interior correction costs at most \(\sum |w_\alpha|u_\alpha\le\mu\).

The two modulated Poisson probabilities cost at most \(2|w_\alpha|u_\alpha e^{D u_\alpha}\) through \(D\).
On each positive band multiplication by \(n\) reduces the recurrence to vanishing of the polynomial at each active \(\gamma_\alpha^{Lm}\).
The weights can be arbitrarily small, and equal powers require no division by a separation.
The inactive bands telescope for each point and the active inverse powers cost at most a constant times \(\sum_m D_m/m\le2\mu\).
All shifts stay below \(q/2\) and within \(\beta q\) by the cutoff in v2.
The active coefficients sum over bands to \(O_k(e^{-L})\) by doubling, also when the active list is empty.
Consequently the part depending on the remaining weighted sum in (1) is additive for fixed \(k,L\).
After division by \(H_q\) even a sum \(o(H_q)\) disappears in the sequence limit superior.
Letting \(b\) and then \(L\) tend to infinity contradicts (10).
The resulting uniform bound at \(q\), the growth estimate above \(q\) and monotonicity of the normalized height below \(q\) give (2) at every real scale.

Zero measure leaves the list empty and hence cannot persist along divergence.
After any bounded deletion a failure of spanning supplies a normal with remaining cost at most \(\sqrt{\mu H_q}\) at \(\beta=1/(2c)\).
Successive deletions therefore give any fixed number of disjoint independent pairs.
For (12), subtracting the two derivatives in (4) bounds the positive log integral of \(X\) at \(b=1\).
Jensen retains the log initial coefficient of \(S\) and all nonzero zeros of \(X\), with pole cost at most \(\mu\).
At a multiple root of \(S\) the excess \(j-1\) is covered by the common order \(d\) alone if \(j\le d\), and otherwise by \(d\) and the residual order \(j-d-1\) of \(X\).
The weights decrease as \(b\) increases, and \(j\le2(j-1)\) absorbs the full multiplicity.
The initial monomial contributes \(-b\), giving the stated error and the positive fraction for each fixed \(b\ge4\).

### Localization and short arcs

A sequence violating the uniform lower bound before (14) would have cost \(o(H)\) for moving directions.
For the power mean the positive total weight is at most \(\mu\).
Taking \(l-1>L\) and \(l>c\delta/2\) makes the omitted cost \(\mu e^{c\delta\Lambda/2}\) negligible against \(\mu e^{l\Lambda}\).
The bound for \(e^{nt}\) then supplies the factor \(q\) in (14).
In (15) the multiplier at \(k/q\) costs \(O(q)\) by the second-difference estimate.
It turns the subtracted reciprocal power into \(e^{-k(t_\alpha-1/q)}e^{-ik\theta_\alpha}\), so translated Poisson probabilities restore exactly the required coefficients.
The omitted shallow terms and the bound \(\sum_I |w_\alpha|\le\mu q/(c\Lambda)\) give the asserted variation.

Differentiation gives \(d'=\operatorname{Var}_{p(x)}t\).
The total decrease of \(1/d\) on the real line is at most \(q/(c\Lambda)\).
The disjoint intervals selected separately for right and left shifts thus exclude at most \(2q/(cK)\) integers in total, even for shifts outside the tested interval.
Each retained depth is at most \(\mu\) by integrality of a nonzero order vector.
Hence \(M\to\infty\), \(M/q\to0\) and \(Md\sim\rho\sqrt{\Lambda}\) uniformly for fixed \(\rho\).
Inverting (16) over the window of radius \(4M\) costs at most \(8KMd^2/\Lambda\) in \(d\).
Integration bounds both exponential moments by \(e^{32K\rho^2}\), whose excess over one is \(O_K(\rho^2)\).
This proves (17).

The modulation tests \(n+j\), always in the interpolation range eventually.
Taking \(L>c\) in (14) absorbs \(e^{2Md}\) in the shifted kernel norm.
The product formula and Cauchy–Schwarz bound the replacement cost by \(2(\mathbb E Y^2\,\mathbb E e^{4|Y|})^{1/2}\).
Depth deletion and angular truncation then cost \(O_K(T^{-2})+O(1/T)\).
At a point covered by any unmatched kernel, projection onto its phase controls half the sum of the moduli of all terms there.
This pointwise inequality counts all unmatched mass in one integration even with overlaps.
Choosing \(\rho\) small and \(T\) large gives mass at least \(1-\varepsilon\) for each good frequency.
The distance is at most \(4T/M\) and both depths are \(d(1+o(1))\).
The phase test excludes the point itself and permits reuse of a neighbor.
The constants are uniform over directions while the excluded integers may vary with the direction.

For boundedly many arcs the box count gives at least \(Q/(4\cdot16^m)\) distinct differences before discarding the small ones.
A positive proportion of \(q\) remains away from zero and below \(q/2\), so sufficiently small fixed \(\delta,\varepsilon\) leave a good difference.
Each unsigned angle is then within \(\pi/8+1/16<\pi/6\) of zero.
For separated arcs the relative distance excludes distinct arcs eventually, and the interval from \(\delta q\) to \(2\delta q\) contains a good integer with unsigned angle difference at most \(4\delta B_0<\pi/3\).
Both cases force opposite signs.

### Evidence and limits

I checked the input applications against the selected findings [R2640](Yin_R_G2640_v1.md#finding) and [R2655](Yin_R_G2655_v1.md#finding), including the scalar in the reflected polynomial and the growth argument preceding the extra depth restriction.
I checked the corresponding passages and review scopes for reflection, differentiation, the five groups, interpolation, multipliers and variance in [R1626](Yin_R_G1626_v1.md#finding), [R1661](Yin_R_G1661_v1.md#finding), [R1609](Yin_R_G1609_v1.md#finding), [R1647](Yin_R_G1647_v1.md#finding), [R1648](Yin_R_G1648_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1721](Yin_R_G1721_v1.md#finding).
I accept the recorded source evidence for the total measure convention, centered Jensen including circle zeros and the disk Poisson kernel.
Brownawell and Masser supply the omitted-column method only, and the two identities follow directly here.
I found no outstanding source issue for these uses.
I did not reopen publications, recheck original source proofs or recursively audit all earlier claims.

I checked the comparisons against the stated scopes and [R1602](Yin_R_G1602_v1.md#finding), [R2656](Yin_R_G2656_v1.md#finding) and [R2619](Yin_R_G2619_v1.md#finding).
The disjoint matching needs additional hypotheses, the rational example involves one pair and the rank increase concerns the three-line argument.
This review covers the intermediate claim alone and leaves simultaneous realization, a construction from an arbitrary shrinking polynomial and Task completion open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Growth criterion](../../claims/Yin_C_G0974_v4.md#statement) | All hypotheses, moving direction and deletions, (1)–(2), both examples and all real scales. |
| [Finding](#finding) | [Common sum](../../claims/Yin_C_G0974_v4.md#difference) | (3)–(6), scalars, radii, multiplicities, pole costs and both derivative identities. |
| [Finding](#finding) | [Real directions](../../claims/Yin_C_G0974_v4.md#directions) | (7)–(9), both product differences, pivot kernel and uniform segment bound. |
| [Finding](#finding) | [Growth proof](../../claims/Yin_C_G0974_v4.md#proof) | (10), signed real weights, cutoff, recurrence, ordered limits and passage to the normalized height. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0974_v4.md#consequences) | (11)–(12), arbitrary bounded deletion, disjoint pairs, zero measure and all simple-root weights. |
| [Finding](#finding) | [Neighbor assertion](../../claims/Yin_C_G0974_v4.md#neighbors) | (13), fixed parameters, moving directions, exceptional frequencies, mass and reuse. |
| [Finding](#finding) | [Mass and interpolation](../../claims/Yin_C_G0974_v4.md#large) | (14)–(15), power mean, omitted terms, phases, correction and total variation. |
| [Finding](#finding) | [Depth variation](../../claims/Yin_C_G0974_v4.md#variation) | (16)–(17), arbitrary shifts, integer exceptions, floor and uniform exponential moments. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0974_v4.md#local) | Shifted kernels, interior frequencies, replacement, truncation, projection and relative distance. |
| [Finding](#finding) | [Short arcs](../../claims/Yin_C_G0974_v4.md#arcs) | Both choices of good integers, opposite signs and the remaining limitations. |
| [Finding](#finding) | [Four-term estimate](../../claims/Yin_C_G0974_v1.md#test) | Ranks, integral minors, radial monotonicity and bounded height for bounded final pivot. |
| [Finding](#finding) | [Radial proof](../../claims/Yin_C_G0974_v1.md#determinant) | Omitted-column estimate, dilation and iteration proving (1). |
| [Finding](#finding) | [Two pairs](../../claims/Yin_C_G0974_v2.md#pairs) | Signs, equal shifts within pairs, common sum and both contact orders. |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_G0974_v2.md#propagation) | Bounded measure, doubling, fixed dilation and positive lower fraction in (6). |
| [Finding](#finding) | [Harmonic limits](../../claims/Yin_C_G0974_v2.md#windows) | Initial scalar, integrable errors and multiplicity alternatives for (10). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0974_v2.md#combine) | Half-disk estimate, overlap and absorption with the dilation fixed. |
| [Finding](#finding) | [Growth above the last pivot](../../claims/Yin_C_G0974_v2.md#bounded) | Maximization and the estimate following (13) before imposing a bound on the measure times the pivot. |
| [Finding](#finding) | [Two separate costs](../../claims/Yin_C_G0974_v2.md#exterior) | Comparison with (14) and the contradiction in (15). |
| [Finding](#finding) | [Reflected coefficients](../../claims/Yin_C_G0974_v2.md#frequencies) | (16)–(17), strict frequency range, constants, disk error and interpolation. |
| [Finding](#finding) | [Exceptional points](../../claims/Yin_C_G0974_v2.md#recurrence) | (18), distinct active points, inactive bands, shifted indices and dyadic sums. |
| [Finding](#finding) | [Poisson tail](../../claims/Yin_C_G0974_v2.md#tail) | Fixed cutoff ratio, decay and order of the three limits. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Center values, boundary modulus, interior factors and cancellations. |
| [Finding](#finding) | [Poisson extension](../../claims/Yin_C_G0917_v86.md#outer) | Boundary factors by radial approximation and the analytic kernel. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0917_v100.md#dilation) | First absolute moment of the reflected derivative at the scaled radius. |
| [Finding](#finding) | [Five groups](../../claims/Yin_C_G0917_v79.md#actual) | Two radial ranges, conjugation, signs and constants at zero. |
| [Finding](#finding) | [Euler derivative](../../claims/Yin_C_G0917_v94.md#real-weights) | Rational sum, exponents, scaling and integrability of the positive logarithm. |
| [Finding](#finding) | [Logarithmic integral](../../claims/Yin_C_G0917_v94.md#green) | Only (7) for dilated linear factors with signs. |
| [Finding](#finding) | [Shallow terms](../../claims/Yin_C_G0917_v95.md#cutoff) | Individual Poisson interpolation on the two frequency signs in (3). |
| [Finding](#finding) | [Smooth multipliers](../../claims/Yin_C_G0917_v25.md#interpolation) | Kernel estimate by second differences and convolution against complex measures. |
| [Finding](#finding) | [Variance](../../claims/Yin_C_G0917_v124.md#variation) | Differentiation of positive exponential weights with the scale absorbed into the depths. |
| [Finding](#finding) | [Disjoint matching](../../claims/Yin_C_G0917_v75.md#statement) | Comparison with opposite-sign pairs under the integral root and measure hypotheses. |
| [Finding](#finding) | [Rational example](../../claims/Yin_C_G0974_v3.md#statement) | Comparison with one rational pair only. |
| [Finding](#finding) | [Three-line hypothesis](../../claims/Yin_C_G0345_v1036.md#statement) | Full-support rational relation on three polynomials for comparison. |
| [Finding](#finding) | [Rank increase](../../claims/Yin_C_G0345_v1036.md#increase) | Scope of the three-line continuation only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of v1, probability normalization, natural logarithms and monomials. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), center after monomial removal, pole signs and circle roots. |
| [Finding](#finding) | [Omitted columns](../literature/BM86/Yin_U001.md#minimal-relation) | Sections 2–3, method for the minimal relation on each pair and its difference. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Pages 12–15, unit mass and continuous harmonic reproduction before radial passage. |
