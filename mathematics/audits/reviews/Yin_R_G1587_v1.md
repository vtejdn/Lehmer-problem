---
author: Yin
---

# Independent review of entropy and Gaussian overlap under congruence gluing

<a id="finding"></a>
## Whole-proof finding for G0926 v7

At 2026-12-13T01:10 UTC I reviewed the [fixed candidate](../../claims/Yin_C_G0926_v7.md#statement), lines 1–233, SHA-256 `A7B3CBF893C12DA9759F99D043D3FA206A3F884E832EAE073D3DA75177978442`, for Yin.
I was the independent reviewing agent and took no part in proof development.
I received the fixed text and review instructions without proposer discussion, defense or development account.
I formed my findings from the statements, proofs, contracts and necessary mathematical inputs before consulting the project review findings on those inputs.

**I recommend adoption of the entire argument at its stated scope.**
I found no mathematical gap, missing hypothesis in an application, circular dependency or error in the constants.
The proposed overlap criterion leaves a universal assertion about shrinking sequences open.
The digit obstruction concerns a particular way of certifying a necessary mass bound.
This finding makes no adoption decision and gives no completion verdict for Lehmer's problem.

### Gluing and the least slope

An additive map of these quotients commutes with integer scalars and hence with scalars modulo \(q\).
The difference map is onto by varying \(y\) alone, so its kernel has rank \(2d\), index and volume \(q^d\), and mean slope \((\log q)/2\).
For \(S=X\oplus Y\) the difference transforms by the invertible reduction of \(Y\), giving \(S\Gamma=\Gamma\).
Normality holds in the orthogonal sum and the singular values are the eigenvalue moduli with real multiplicities.
Thus \(E(S)=M_0\) with no division by degree.

The rational span is the full direct sum by finite index.
Bézout for \(Q,R\) gives the two projections as polynomials in \(S\) over \(\mathbb Q\), so every invariant rational subspace splits into invariant subspaces in the two simple summands.
No coprimality modulo \(p\) is needed.
The primitive axis intersections are \(qL_i\) by injectivity of \(A\) and \(A(0)=0\).
Their slope \(\log q\) exceeds the mean, whereas the initial average at each interior vertex is strictly smaller than the mean by strict increase of successive segment slopes.

I checked the crossing estimate in v1 at the full lattice.
At fixed rank, bounded nonzero integral basis wedges determine only finitely many planes.
Taking saturations gives the minima, and projection followed by saturation gives submodularity of log volume.
Minimizing after subtracting slope times rank gives nested primitive vertices, with semistable quotient segments by lifting sublattices.
In the two-flag decomposition the sum of positive increases of permutation positions counts each jump with its crossing rank.
Choosing exactly those positions in one exterior power uniquely maximizes the increase.
Triangular factors cannot raise it, and equality preserves each block, so the extremal component survives as a rank-one tensor of decomposable factors.
In integral lifts its primitive factor generators leave a nonzero integral scalar.
Orthogonal lifts preserve this component by triangular changes with identity diagonal.
Semistability bounds the target wedges from below and the quotient bound does the same for the source dual wedges, giving norm at least the exponential of the sum of increases.
This verifies the sign and simultaneous nature of v1 (1).
Every proper cut here has positive crossing rank, so the range is at most \(M_0\), with range zero for one segment.
Consequently \(\lambda(\Gamma)\ge(\log q)/2-M_0\) without a rational lift of \(A\).

### Entropy, affinity and sharpness

I checked that the upper estimates of v5 apply at arbitrary positive covolume.
Gaussian decay permits unfolding and differentiation, with Fourier coefficients \(s^n e^{-\pi s^2\|w\|^2}/\operatorname{vol}L\) at \(w\in L^*\).
This gives duality and the centered maximum, also after a positive definite change of variables.
In the mass optimization, \(-\pi^{-1}\log\rho_{A'}(x)\) is a supremum of continuous affine functions of \(A'\) by completing the square on its image and testing its kernel.
This gives upper semicontinuity of each weight even at changes of support, and bounded trace supplies a summable Gaussian majorant.
As the trace \(t\) tends to zero, the shortest nonzero length gives an exponentially small bound in \(1/t\) for the nonzero mass.
At large trace, duality bounds the log mass by \(O_L(1+\log t)\), so the objective tends to zero at both ends.
At a maximizer \(A'\) the variation on its image gives \(\pi (A')^+\Sigma (A')^+=\Phi I\) there for the discrete Gaussian covariance \(\Sigma\), forcing the support lattice to span that image.
The sum and difference bijection modulo twice that lattice and Cauchy–Schwarz give the shifted covariance lower bound by taking the log Hessian at equality.
Thus the normalized density in v5 satisfies \(\nabla^2(-\log g)\succeq4\pi\Phi I\).
In image dimension \(h\) its integral is one by periodization and evenness gives \(\nabla g(0)=0\).
The supporting lattice has volume at least \(e^{h\lambda}\), so integration of \(g(x)\le g(0)e^{-2\pi\Phi\|x\|^2}\) gives \(1\le e^{-h\lambda}(2\Phi)^{-h/2}\), hence \(\Phi\le e^{-2\lambda}/2\).

For a law of finite second moment, comparison to a Gaussian centered at its mean has finite cross entropy.
In a covariance eigendirection of variance \(v>0\), minimizing \(\pi v/t+\Phi t\) gives \(2\sqrt{\pi\Phi v}\), and the kernel contribution tends to zero as \(t\downarrow0\).
The multiplier of the ordinary real trace is at most \(2\sqrt{\pi\Phi(\Gamma)}\le\sqrt{2\pi}\,e^{-\lambda(\Gamma)}\le\sqrt{2\pi/q}\,e^{M_0}\), proving (11) even for singular covariance.
A point mass gives equality at zero.
Taking the scalar mass parameter \(2s^2 I\) in rank \(2d\) yields \(\log\Theta_{\sqrt2 s}(\Gamma)\le 2ds^2 e^{2M_0}/q\).

The coset probabilities are positive and sum to one on each side, so bijectivity and Cauchy–Schwarz give \(0<\mathcal B_A\le1\).
Within each matched product of cosets use \(\sqrt{\sum w}\le\sum\sqrt w\) on the products of the unnormalized weights.
The products of cosets partition \(\Gamma\), and the square roots change the scale to \(\sqrt2 s\).
Nonnegativity and convergence justify summation.
The denominator in (12) is at least \(s^d\) by the zero dual frequencies.
The derivative \(4s e^{2M_0}/q-1/s\) changes from negative to positive at \(s_*\), where the quadratic term is \(1/2\), giving (13).
The minimization concerns the upper bound only.

On each \(L_i\), v1 (2) and mean zero bound the last slope by \(m_i\).
For a primitive rank-\(k\) sublattice of \(L_i^*\), the quotient of \(L_i\) by its annihilator has volume at most \(e^{km_i}\).
The given sublattice is the dual of this quotient.
Nonsaturated sublattices only increase volume in the same span.
Thus \(\lambda(L_i^*)\ge-m_i\), giving the proposed upper bound for \(\Theta_s(L_i)\) by duality at \(1/s\).
The two zero cosets each contain the origin.
Taking the square root of the product gives the penalty \((e^{2m_1}+e^{2m_2})/(4s^2)\) per degree, at most \(e^{2M_0}/(2s^2)\) since \(m_i\ge0\).
At \(s_*\) the latter is \(2e^{4M_0}/q\), while \(-\log s_*=-\tfrac12\log q+\log 2+M_0\).
Both errors relative to this last expression are bounded uniformly in \(d\) for bounded \(M_0\).
This proves the coefficient \(-1/2\) along any such family with \(q\to\infty\), without asserting existence of a family, optimal additive terms or a nonzero-residue lower bound.

### Powers and the fixed threshold

Full degree makes each powered list the distinct conjugates of its generator, with total logarithmic measures \(a\mu\) and \(pa\mu\), so the minima differ.
The coefficient map for powering by \(p\) has entries \(c_i^p+pH_i(c)\) with integral \(H_i\) by symmetric functions modulo \(p\).
It fixes integral inputs modulo \(p\) and gains one digit on differences already divisible by \(p^u\) for \(u\ge1\) by binomial expansion.
After the initial congruence and \(j\) gains this gives \(Q\equiv R\bmod p^{j+1}\), including \(j=0\), \(p=2\) and repeated residue roots.
Monic division gives free power bases and the same reduced polynomial presentation for the two orders even over the ring modulo \(p^{j+1}\).
Identifying the variable classes intertwines the multiplications, whose inverses are integral polynomials in the generators by the unit constant terms.
The embedding lattices have full rank by separability, and real scalars and complex similarities act normally on the orthogonal embedding blocks.
Separate metric rescalings preserve normality and the abstract residue identifications.
This supplies one admissible choice, while (11)–(13) hold for every admissible choice.

Here \(a=2^9,\ q=2^{10},\ M_0=1536\mu\) and \(2s^2/q=1/2\) at \(s=16\).
For \(0<\mu\le1/30720\), the exponential series gives \(e^{3072\mu}\le e^{1/10}<10/9\).
The derivative of \(\log x-2(x-1)/(x+1)\) is \((x-1)^2/(x(x+1)^2)\), so \(\log(16/9)\ge14/25>5/9\).
Thus the upper bound on the \(d\)-th root is strictly below \(1/9\) even at the endpoint, and the bound tends to \(\sqrt e/16\) as \(\mu\downarrow0\).

Failure of the full gap gives positive total logarithmic Mahler measures tending to zero.
After discarding zero roots, content and the absolute leading and constant coefficients of every primitive irreducible factor are bounded by the total multiplicative measure.
Below two they must all be one, and multiplicativity leaves a positive-measure unit factor of no greater measure.
This covers constants, multiplicities and arbitrary integer inputs.
When a power drops the degree, the norm to its field is a unit of strictly smaller degree.
All extensions of each embedding of that field give the same absolute value on the original unit.
Grouping them proves that the new logarithmic measure is the old one divided by the degree of the power field over the field of the norm.
Positivity survives and descent terminates with all positive powers preserving degree.
I accept Smyth's theorem at the [recorded primary statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), printed p. 169, corroborated by [Smy08, §5.1, (15)](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number).
The endpoint is nonzero and nontorsion, and eventually its multiplicative measure is below the root \(\theta>1\) of \(x^3-x-1\).
This gives reciprocity at the endpoint.

Every infinite subsequence of these endpoints reaches the strict upper-bound range, uniformly in the chosen realizations and identification.
The proposed \(9^{-d}\) lower bound is therefore impossible on the tail of any actual shrinking sequence.
The universal assertion would exclude all such sequences, and a gap would make it vacuous.
The unresolved assertion concerns this universal quantifier.
Neither the order identification nor the threshold \(1/30720\) establishes a positive gap.

### Integer digits and the direction of the mass test

For a nonzero projection \(w\) and its operator with irreducible polynomial \(F=Q\) or \(R\), the first \(d\) orbit vectors span by simplicity and their volume is at least one by integrality and covolume one.
Unitary diagonalization preserves the absolute determinant and gives \(|\operatorname{disc}F|^{1/2}\prod_j|w_j|\) with all \(d\) complexified coordinates.
Arithmetic–geometric mean on the squared moduli gives \(\|w\|^2\ge d/|\operatorname{disc}F|^{1/d}\).
One projection suffices in the orthogonal sum, giving \(D_*\) without scaling \(\Gamma\).

Put \(t_i=\sqrt{2/q}\,\|v_i\|>0\).
The comparison on \(\mathbb Z\) with weights \(e^{-\pi t_i^2(k-\mathbb E\xi_i)^2}\) has finite cross entropy and normalizer at most \(\Theta_1(t_i\mathbb Z)\) even for a nonintegral mean.
The countable comparison follows by summing \(p\log(q'/p)\le q'-p\) first over finite subsets of the support and then exhausting it.
The resulting finite marginal entropies justify comparison with the product of the marginals on their supports.
Grouping by \(Z\) cannot increase entropy since the negative logarithm of each grouped probability is at most that of any constituent atom.
No injectivity or linear independence of the directions is needed.
In the energy, pairwise zero covariances eliminate all cross terms of the centered sum.
The variance costs \(\pi t_i^2\operatorname{Var}\xi_i\) cancel exactly, leaving the sum of the log normalizer bounds minus \((2\pi/q)\|\mathbb EZ\|^2\).
This includes independent digits, deterministic digits and arbitrary fixed translations in \(\Gamma\).

Monotonicity in \(t_i\ge\sqrt{2D_*/q}\) proves the first digit bound without a size restriction.
For \(u=2\pi D_*/q\ge2\pi\), the nonzero mass is at most \(2e^{-u}/(1-e^{-u})\le3e^{-u}\).
Using \(\log(1+x)\le x\) gives the second bound.
At \(\sqrt2 s=\sqrt{q/2}\) the denominator in (12) is at least \(16^d\), so the proposed overlap requires log mass at least \(d\log(16/9)\).
Cross entropy against the centered law at this width bounds \(H(Z)-(2\pi/q)\mathbb E\|Z\|^2\) **from above** by that log mass.
For this expression itself to certify the threshold requires \(r\ge d\log(16/9)e^u/3\) when \(D_*/q\ge1\).

On a hypothetical shrinking sequence both powered units remain nontorsion and preserve degree under every further power, and their measures \(512\mu,1024\mu\) tend to zero.
The lower bound in G0219 v10 forces each \(D\) to diverge since bounded \(D\) would keep \(\max(2,\log D)\) in a compact interval with positive lower bound for the measure.
I also checked the exact needed consequence using the [one-prime determinant](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap).
For any fixed prime \(\ell\), the absolute discriminant of \(F_{[\ell]}\) equals that of \(F\) times the squared index of the smaller power order in the original one, and their resultant is divisible by \(\ell^d\) by Frobenius.
The two polynomials are irreducible of distinct measures, so their root lists are disjoint.
Hadamard on the combined Vandermonde gives \(\log(\ell/(2D))\le(2-1/d)(\ell+1)m(F)\).
Choosing \(\ell>2B\) excludes a subsequence with \(D\le B\) for either minimum.
Thus \(D_*\to\infty\), and at fixed \(q\) the upper bound for the digit expression with \(r=O(d)\) is \(o(d)\).
This is one-sided and gives no upper bound on the mass by that expression.
Correlated digits are outside the cancellation argument, and a large mass alone cannot reverse (12).

### Source completeness and scope

I found no unresolved source requirement for v7 at the uses inspected.
I checked the local proofs and reused the recorded source inspections, without a new audit of the original papers.
For v1 I compared [R1491](Yin_R_G1491_v1.md#finding) including its [source correction](Yin_R_G1491_v1.md#source-recheck) on Grayson's finite fibres.
For v5 I compared [R1584](Yin_R_G1584_v1.md#finding) on RS17, Theorem 2.1 and Corollary 3.2, LRR26 v2, Lemmas 3.2–3.4 and the density argument, and the information inequality.
In particular the local optimization supplies the extension to general covolume.
The Hellinger step uses the displayed definition and elementary inequalities.
The [congruence and descent review](Yin_R_G1126_v1.md#finding) and [discriminant review](Yin_R_G1463_v1.md#finding) agree at the inputs used here.
Neither the window hypothesis nor the twist estimates enter.

The [denominator examples](../../claims/Yin_C_G0910_v6.md#range) checked in [R1241](Yin_R_G1241_v1.md#finding) have genuinely nonintegral monic minima, impossible as characteristic polynomials of integral matrices.
The [cyclotomic products](../../claims/Yin_C_G0147_v125.md#tests) checked in [R1378](Yin_R_G1378_v1.md#finding) have coprime factors giving additional rational invariant subspaces by polynomial projections within a summand.
These are scope comparisons only.
The strategy supplies no proof premise.
This review covers the identified mathematical text alone, with no claim of formalization, novelty or coverage of subsequent changes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v7.md#statement) | All hypotheses, definitions, quantifiers and conclusions of (11)–(13) and the announced applications. |
| [Finding](#finding) | [Gluing](../../claims/Yin_C_G0926_v7.md#gluing) | Full proof of (11)–(13), finite identification, invariant cuts, entropy, matched cosets and optimal scale of the bound. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0926_v7.md#sharpness) | Dual slopes, zero residue, both penalties, uniform leading coefficient and limits. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0926_v7.md#powers) | Powered minima, all moduli in the construction, orders, normal metrics and general admissible realizations. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0926_v7.md#threshold) | Fixed values, strict endpoint, limit and universal subsequence implication for the full polynomial domain. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0926_v7.md#digits) | Orbit minimum, arbitrary finite digit sums, both estimates, certificate size, discriminant limit and direction of implication. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v7.md#scope) | Mathematical provenance, both comparisons and scope of the unresolved problem. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0926_v1.md#statement) | Normality, total expansion and (1)–(2) on the sum and individual summands. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive vertices, quotient volumes, semistable pieces and dual bounds. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Simultaneous crossing ranks and the integral extremal component in orthogonal lifts. |
| [Finding](#finding) | [Two summands](../../claims/Yin_C_G0926_v1.md#graph) | Index and exclusion of invariant vertices using only finite reduction. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0926_v1.md#powers) | Normal companion realizations and identification of the reduced power bases. |
| [Finding](#finding) | [Orbit volumes](../../claims/Yin_C_G0926_v1.md#ranks) | Single nonzero vector in either unscaled covolume-one lattice. |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G0926_v5.md#statement) | Mass and entropy upper estimates used in v7. |
| [Finding](#finding) | [Gaussian conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Weights, scales, translates and centered laws. |
| [Finding](#finding) | [Probability conventions](../../claims/Yin_C_G0926_v5.md#probabilities) | Countable entropy in nats, covariance and ordinary real trace. |
| [Finding](#finding) | [Least slope](../../claims/Yin_C_G0926_v5.md#slope) | Least slope and first bound in (3) on the sum and the two duals. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0926_v5.md#entropy) | Upper bound in (10) for finite second moments. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_G0926_v5.md#duality) | Fourier normalization, centered maximum, zero frequency and shifted covariance. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0926_v5.md#optimization) | Attainment, support, first variation and integrated upper bound for arbitrary covolume. |
| [Finding](#finding) | [Entropy proof](../../claims/Yin_C_G0926_v5.md#entropy-proof) | Countable cross entropy, product comparison, covariance optimization and kernel limit. |
| [Finding](#finding) | [Logarithm](../../claims/Yin_C_G0926_v5.md#variation-proof) | Scalar derivative comparison at 16/9 only. |
| [Finding](#finding) | [Congruence and reduction](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3), factor selection and all-power reciprocal endpoints. |
| [Finding](#finding) | [Coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction for arbitrary residue multiplicities. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree, unit preservation, total logarithm and termination for existence. |
| [Finding](#finding) | [Nonreciprocal gap](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Statement and multiplicative normalization at the descended unit. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded primary statement and applicability below the strict threshold. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0219_v10.md#bound) | Divergence of each minimal-polynomial parameter as its fixed powered measure shrinks. |
| [Finding](#finding) | [Bounded parameter](../../claims/Yin_C_G0219_v10.md#overshoot) | Bounded-parameter branch on degree-preserving units only. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Direct verification of the bounded-parameter exclusion for both powers. |
| [Finding](#finding) | [Finite determinant](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Single selected prime with preserved degree, nontorsion and discriminant normalization. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0910_v6.md#range) | Genuine denominator of the monic minimum only. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0147_v125.md#tests) | Coprime cyclotomic factors and additional rational subspaces only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and unrestricted domain of the sufficient implication only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison with the individual positive-gap objective only. |
