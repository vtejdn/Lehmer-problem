---
author: Yin
---

# Independent review of the strict cone with fixed scalar coefficients

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T08:34 UTC I completed an independent check for Yin of the full statement and proof of [C345 v1034](../../claims/Yin_C_G0345_v1034.md#statement).
The unassessed file had SHA-256 `118CCC723E90DED1A4A032748D3057715EFEDA08D7384024B45C81C34351F3ED`.
I worked as an isolated agent with no role in developing the proof.
I read the claim and necessary mathematical arguments and reported my initial findings before consulting the dependency decisions, prior reviews and source assessments.
I received no drafts, development discussion or author defenses.
I find the proof complete for every triple of nonzero complex scalars satisfying the two identities, with the hypotheses on the unscaled polynomials and the correction series retained from v1029.
The cone constant may depend on the norm and all the data.

### The slow coordinate and the two lifts

The weight vanishes on the saturation by additivity, since each element has a positive multiple in the original slow lattice.
Restriction of characters to that lattice is surjective and preserves Haar probability, hence preserves the three means.
The quotient by the saturation is free, so a single splitting works for all separating directions.
After removing the lowest power of \(x\), Jensen's formula for each polynomial and its reversal bounds the mean below by the logarithm of either extreme coefficient modulus.
Separation makes each such modulus a positive integer independent of the other phases.
Zero measure forces both to be one and rules out roots off the circle almost everywhere.
An off-circle root at any phase would persist on an open set by strict comparison on a small circle around it.
This reasoning precedes multiplication by \(a,b,c\).

The first identity rules out a unique minimum order.
The second gives \(1-BW=cTV/(aQ), bPU/(aQ), -cTV/(bPU), cTV/(aQ)\), respectively, in the four rows.
All these expressions and \(BW\) are nonzero at regular boundary points for every fast phase and depth.
Setting both corrections to one gives the corresponding omissions for \(B\) on the punctured disk.
In the third row the formal inverse has only finitely many contributing words below any weight bound because every letter costs at least one.
At sufficiently large depth the weighted absolute sum of the nonconstant part is less than one by dominated convergence, so the geometric expansion agrees with the analytic reciprocal there.

At a triple minimum, separation on the union of supports forces the three lowest exponent vectors to coincide.
Cancellation of that monomial leaves a single \(\alpha\) independent of \(\eta\), with both \(\alpha\) and \(1-\alpha\) nonzero.
The covering is surjective, and exponentiating a chosen preimage gives a common \(q\) in the punctured disk.
Local biholomorphy gives \(J'(q)\ne0\).
In the other rows the two reflected high strips in a period have disjoint half-plane images and their vertical sides map to disjoint real intervals modulo the period.
Together with the limit at the cusp this gives the simple zero of \(J\), which suffices at \(q=0\).
No numerical value of \(J'(0)\) is needed.

For \(r=0\) the disk is simply connected and \(B\) takes values in \(\Omega\) throughout, so the prescribed lift exists even for constant \(B\).
For \(r>0\) the exponential of the lift on the upper half-plane agrees with the inverse germ high in that half-plane and hence is two-periodic everywhere.
Both constructions give \(c_0(0)=q\) and continue across regular arcs by local lifting.
At each \(x\) the value \(c_0(x)\) fixes the inverse germ, even at repeated values of \(B\).
Formula (4) uses only finite coefficient sums and requires no convergence of \(W\) in the open slow disk.

At a fixed regular boundary point, imaginary translations of the depth change only the fast phase.
The omissions thus hold throughout the right half-plane, where the fast lift is fixed by the absolutely convergent expansion far to the right.
The expansion there is uniform in the fast phase.
For any converging sequence of phases, boundedness and Cauchy's estimates give locally uniformly convergent subsequences of the exponentials.
Every such limit agrees with the prescribed function for the limiting phase far to the right and hence throughout the half-plane, proving continuity in the phase.
One can therefore integrate over the character torus and continue each Fourier coefficient from large depth by holomorphy.
Distinct fast indices remain orthogonal at equal weight.
The finite Bessel inequality as real depth decreases to zero gives (5) with the constant coefficient included.

### Strict minima and the cone

For \(v\in D_\sigma\), each nonlinear term has order at least \(kr+\sum_j h_{v_j}>r+h_v\) even at \(r=0\).
The coefficient after removing \(x^{r+h_v}\) is \(\beta H_v/J'(q)\) at zero, including phases where it vanishes.
Leaving \(c_0\) unscaled retains the contribution \(|q|^2\).
Lifting on the disk of radius \(\min(|B|,|1-B|)\) about \(B\) bounds the inverse by one there.
Cauchy's estimate at half the radius bounds each derivative term after multiplication by \(B^k/k!\) by \(2^k\max(1,|B/(1-B)|)^k\).
Rationality gives polynomial growth at the finitely many exceptional points for each phase and finite vector.
For each such point \(\zeta\), the damping factor in v1029 has modulus at most one since its squared denominator distance exceeds its squared numerator distance by \(2\epsilon(1-\Re(x\bar\zeta))+\epsilon^2\).
Taking powers larger than the growth exponents makes the damped vector continuous with value zero there.
Averaging at zero and removing the damping gives the norm bound separately at every phase.
Since \(|\beta|=\kappa\) is fixed and every nonzero \(H_v\) has integer coefficients, integrating gives \(|I|\kappa^2\le(1-|q|^2)|J'(q)|^2\) for every finite subset.

Outside this finite set of strict minima the decomposition with \(\sum_j h_{v_j}\le h_v\) reduces each integer part of the weight by at least one.
Induction therefore controls both the fast norm and the negative of the lowest slow order, including ties.
Both bounds survive inversion by addition of exponents.
The Laurent coefficient ring is a domain, so \(bPU_v=-cTV_v\) gives simultaneous vanishing and the stated order difference \(p-t_0\) otherwise.
The fixed offset is absorbed since each nonzero occupied weight is at least one.
Using both signs of a separating dual basis controls the entire slow component, and the triangle inequality gives the same cone on sums.

For constant slow polynomials the full character torus of \(\Gamma\) is available because the hypotheses quantify over all characters.
At each indecomposable nonzero index the squared coefficient is at least \(|\alpha/J'(q)|^2\), so (5) leaves only finitely many such indices.
Induction on the integer part of the weight gives generation, including the empty support away from zero.
This covers slow rank zero.
For any slow rank, if \(\lambda=0\), both correction series reduce to their constant terms and every positive \(\delta\) works.

For any homomorphisms \(d_i:\Gamma\to\mathbb Z\) and positive \(J_i\) with \(d_i/J_i\to\lambda\), the dual norm error is eventually below \(\delta/2\).
This gives \(d_i(g)\ge J_i\lambda(g)/2\) simultaneously on the semigroup.
For any \(M>0\), terms through degree \(M J_i\) then have weight at most \(2M\) and norm at most \(2M/\delta\), a finite lattice range.
This proves the claimed specialization and truncation for both corrections without imposing the bound on nonconstant slow factors.

### Evidence and limits

I checked the cited source records and accept their statements at the indicated uses, including lifting and uniqueness on simply connected disks and half-planes.
I compared the prior findings only at the inputs below.
I did not repeat the primary-source inspections, audit the original external proofs or check unrelated conclusions of the earlier claims.
This finding covers the intermediate claim only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1034.md#statement) | Both weighted identities, unchanged hypotheses, any fixed norm, semigroup, specialization and truncation. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G0345_v1034.md#ends) | All four rows, common center, reciprocal, inverse branches, slow continuation and fast projection. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0345_v1034.md#orders) | Nonlinear orders at both kinds of center, damping, phase integral, induction, transfer and both signs. |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0345_v1034.md#constants) | Full lattice projection, indecomposable indices, generation and empty case. |
| [Finding](#finding) | [Original hypotheses](../../claims/Yin_C_G0345_v1029.md#statement) | Group, weight, measure, finite support below bounds, integrality, convergence and nonvanishing at every phase and depth. |
| [Finding](#finding) | [Slow end](../../claims/Yin_C_G0345_v1029.md#end) | Saturation, separation, formal inverse and agreement at large depth. |
| [Finding](#finding) | [Two lifts](../../claims/Yin_C_G0345_v1029.md#lift) | Continuation, (4), analytic reciprocal, phase continuity and (5) including index zero. |
| [Finding](#finding) | [Order comparison](../../claims/Yin_C_G0345_v1029.md#orders) | Change from (6), Cauchy bound, damping and integer square sums. |
| [Finding](#finding) | [Cone](../../claims/Yin_C_G0345_v1029.md#cone) | Weight induction, transfer, separating basis, uniform specialization and cutoff. |
| [Finding](#finding) | [Extreme coefficients](../../claims/Yin_C_G0345_v1026.md#least) | Separating direction for each polynomial of measure zero and all-phase roots. |
| [Finding](#finding) | [Cusp coordinate](../../claims/Yin_C_G0345_v1025.md#lift) | Period, simple zero and descent by exponentiation. |
| [Finding](#finding) | [Triangle coordinates](../../claims/Yin_C_G0965_v4.md#four) | Vertex order and vertical side intervals. |
| [Finding](#finding) | [Derivative comparison](../../claims/Yin_C_G0345_v1027.md#cover) | Comparison with (11), of which only nonvanishing is used. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0345_v1027.md#bessel) | Phase continuity and (12)–(13) adapted to a nonzero constant term. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) with nonzero center and possible boundary zeros. |
| [Finding](#finding) | [Root comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality around an off-circle root. |
| [Finding](#finding) | [Covering](../literature/KRS11/Yin_U001.md#cover) | Section 2.3 before Theorem 2.6, ideal triangle and reflection. |
| [Finding](#finding) | [Source scope](../literature/KRS11/Yin_U001.md#inspection) | First arXiv edition and limits of the triangle inspection. |
| [Finding](#finding) | [Lifting facts](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 §1.3, Propositions 1.33–1.34, existence and uniqueness of lifts. |
| [Finding](#finding) | [Prior cone review](Yin_R_G2612_v1.md#finding) | Comparison of unchanged lifting, damping and specialization steps in v1029. |
| [Finding](#finding) | [Cusp review](Yin_R_G2605_v1.md#finding) | Comparison of the two high strips and descent. |
| [Finding](#finding) | [Extreme coefficient review](Yin_R_G2609_v1.md#finding) | Comparison of Jensen at both ends. |
| [Finding](#finding) | [Projection review](Yin_R_G2610_v1.md#finding) | Comparison of continuity in the phases and the lifting hypotheses. |
| [Finding](#finding) | [Orientation review](Yin_R_G2577_v1.md#finding) | Comparison of the cyclic vertex order and the triangle source check. |
