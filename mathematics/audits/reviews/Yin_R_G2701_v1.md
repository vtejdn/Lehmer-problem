---
author: Yin
---

# Independent review of the two sharp thresholds for conjugate factors

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T16:35 UTC I reviewed the full [statement and proof](../../claims/Yin_C_G0981_v4.md#statement) for Sheng Yin as an isolated agent who took no part in developing the argument.
The inspected revision before assessment had SHA-256 <code>30D1ED969B1057D4DC3165E50D4303BF2EDE884F00AB8963A7B83E590C45EEC7</code>.
I formed and reported my initial findings from this text and the necessary mathematical inputs before checking their assessment decisions.
I did not consult earlier review files.
I received no development discussion or author defense.

The proof establishes the boundedness of total multiplicity at bounded cost and both sharp lower bounds for every sequence satisfying the stated hypotheses.
The second lower bound applies along any subsequence with \(m_*\ge2\).
The endpoint equivalences concern convergence of the costs to the indicated constants.
The second equivalence concerns precisely one simple zero and one simple pole among the selected points.
Equality of a liminf alone would give the corresponding necessity only along a subsequence realizing it.

### Radicals and multiplicities

The full degree of every positive power excludes torsion quotients of distinct conjugates.
Each radical and its inverse are integral, and a torsion quotient of two selected points would force equal positive ratios \(u/v\) by height.
Clearing denominators would then give a forbidden torsion quotient of the original conjugates.
Thus each inverse label accounts for at most two points, and the alternating actions apply without compressing the degree.

In (3) the alternating group on the unused positions acts transitively and is perfect once at least five remain.
Restriction from the normal extension is onto, and taking commutators twice preserves this image.
The first commutator subgroup fixes the roots of unity and acts on each earlier radical through a homomorphism to a group of roots of unity.
The second therefore fixes \(E_i\).
Distinct moved labels give distinct images even after the power \(un\), including negative \(n\), proving the degree bound without any restriction on radical denominators.

Dropping the monomial preserves the finite coefficient maxima and boundary moduli.
The sparse pair can have common factors, which can only increase the required orders at the nonzero points.
The Vandermonde bound gives \(m_*\le N|S|\).
If \(|S|\ge8N\), the height cutoff, choice of side and choice of distinct labels leave at least \(|S|/8\) usable points in a single entry.
Its exponent span is at most \(2Nm_*\), so the row quotient heights are at most \(4N^2\delta\).
An entry vanishing at these points has at least two terms.
For fixed \(H\) the independence criterion applies eventually to every possible term count \(l\le N(H)\) over the actual varying field \(E_i\).
A row in the complex span of its predecessors would annihilate every vector in their common kernel over \(E_i\), which has dimension at least \(l-i+1\).
This proves invertibility independently of the field of the sparse coefficients, contradicting their nonzero relation.

### Angles and scalars

For a fixed nontrivial character on at most three points, the circle average vanishes whenever the frequency sum is nonzero.
At zero sum, moving a singleton label after clearing denominators changes the monomial by a nontorsion factor.
Without a singleton the support consists of two opposite frequencies on one inverse pair, already covered by the quotient argument.
The resulting nontorsion unit has height tending to zero and degree tending to infinity by bounded-degree finiteness.
Equal multiplicities of extensions of embeddings allow the phase bound over \(\mathbb Q\) for each character.
Product Fejér approximation gives joint convergence, and the exact uniform marginals bound the integral tails of each logarithm uniformly.
After truncation the discontinuity sets of the signs have product measure zero, even if a test vanishes identically for some individual embeddings.

In (4) the finite weights with absolute values extending the rational ones are \(d_v=[K_v:\mathbb Q_p]/[K:\mathbb Q]\).
The product formula combines twice the finite positive parts with the mean scalar logarithm to give \(B\).
Each monic unit factor contributes its height by the circle mean, including roots on the circle.
The radial replacement and omitted height term together cost at most \(3m_*\delta\) in (5), uniformly in the scalar.
It suffices to take bounded-cost subsequences realizing a finite liminf.

The one-coordinate sign has conditional mean \(s_i/3\), leaving at least \(2B/3\) of the finite cost.
The two-coordinate sign has mean zero at every embedding by oddness, so no independence of the scalar is needed.
After multiplying by \(s_i\), the limiting sign compares \(f(U_i)\) with an independent copy \(f(-s_i s_j U_j)\).
Exchangeability gives half the mean absolute difference per unit of multiplicity at each selected coordinate, while every other contribution tends to zero by the three-coordinate calculation and bounded multiplicity.
Integrating the folded quantile against \(2u-1\) gives \(4\pi^{-2}\sum_{k\ {\rm odd},\,k>0}k^{-3}=c_1\).
For almost every first value the difference takes both signs with positive conditional probability, and same-sign pairs of nonzero values have positive probability.
These give the strict inequalities \(c_0<c_1<2c_0\), covering also a single repeated point.

### Endpoint conditions and sharpness

The strict gap forces eventual simplicity at the first limit.
The density near zero gives the quadratic remainder in (6) for either sign, and convexity extends the bound linearly on both tails.
For the simple zero and pole the reflection exchanges the distances, giving the positive-part formula for the excess cost.
The midpoint of a longer arc is at angular distance at least \(\pi/2\) from both phases, so throughout its \(\pi/4\) neighborhood each logarithmic derivative is uniformly bounded.
This yields the asserted lower bound independently of phase separation, with excess exactly \(|t|\) for coincident phases.
In both cases convergence forces \(B\to0\) and vanishing mean of \(\min(t_\sigma^2,|t_\sigma|)\), hence vanishing mean absolute logarithm by Cauchy–Schwarz on the small values.
The converse follows from \(B+\mathbb E|t_\sigma|=2h(\lambda)\) and the triangle inequality.

On shrinking strict records the sum of distinct conjugate heights is at most \(\mu\).
For the separate fixed-measure examples, the reciprocal irreducible family has degree \(2k\) and no torsion quotient of distinct roots, hence full degree after every positive power.
The selected one or two points have total height at most \(2\mu/d\), and scalar one realizes both limits in their respective cases.

### Sources and limits

I checked the selected proved decisions and the mathematical interfaces of the cited project results, including the distinction between the earlier evaluation and pairing arguments and their extensions here.
The retained Smy08 normalization and Hay59 centered formula cover the source uses, with nonzero center values and integrable boundary zeros in the latter.
I found no missing substantive source for these steps.
I did not re-audit the entire chains behind the accepted inputs or the original external proofs.
This review covers the intermediate claim only and makes no decision on the existence of shrinking records or completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Thresholds](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Thresholds](#finding) | [Statement](../../claims/Yin_C_G0981_v4.md#statement) | All hypotheses, uniform quantifiers, costs, endpoint conditions and record application. |
| [Thresholds](#finding) | [Multiplicity](../../claims/Yin_C_G0981_v4.md#support) | Radical degrees, sparse orders, label count and determinant contradiction. |
| [Thresholds](#finding) | [Angles](../../claims/Yin_C_G0981_v4.md#angles) | Characters on up to three points and convergence with logarithms and signs. |
| [Thresholds](#finding) | [Scalar](../../claims/Yin_C_G0981_v4.md#scalar) | Exact cost, uniform radial error, constants and both tests for all signs. |
| [Thresholds](#finding) | [Endpoints](../../claims/Yin_C_G0981_v4.md#endpoints) | Both directions, including uniformity in the phases and scalar tails. |
| [Thresholds](#finding) | [Examples](../../claims/Yin_C_G0981_v4.md#examples) | Admissibility and attainment of both limits. |
| [Thresholds](#finding) | [Height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, logarithmic measure and field weights. |
| [Thresholds](#finding) | [Joint height](../../claims/Yin_C_G0904_v282.md#statement) | Formula (1) for the reduced Laurent pair. |
| [Thresholds](#finding) | [Height zero](../../claims/Yin_C_G0904_v282.md#parameters) | Torsion criterion for nonzero algebraic numbers. |
| [Thresholds](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Reciprocity, unit property and preservation of degree on shrinking records. |
| [Thresholds](#finding) | [Blocks](../../claims/Yin_C_G0345_v270.md#statement) | Growth of the block size and independent alternating actions. |
| [Thresholds](#finding) | [Alternating groups](../../claims/Yin_C_G0345_v270.md#partition) | Perfectness for the remaining sufficiently large sets of positions. |
| [Thresholds](#finding) | [Pure actions](../../claims/Yin_C_G0953_v1.md#inputs) | Permutations of oriented representatives fixing all other roots. |
| [Thresholds](#finding) | [Evaluation comparison](../../claims/Yin_C_G0904_v287.md#rank) | Earlier field tower and kernel argument for original roots. |
| [Thresholds](#finding) | [Sparse presentation](../../claims/Yin_C_G0904_v284.md#statement) | Field-independent term bound and support inclusion in (2). |
| [Thresholds](#finding) | [Local weights](../../claims/Yin_C_G0933_v4.md#weights) | Product formula, normalized valuations and height under powers. |
| [Thresholds](#finding) | [Relative independence](../../claims/Yin_C_G0904_v271.md#statement) | Joint degree and height thresholds over each preceding field. |
| [Thresholds](#finding) | [Phase means](../../claims/Yin_C_G0904_v271.md#phases) | Inequality (3) over the rationals for each fixed character. |
| [Thresholds](#finding) | [Inverse pair comparison](../../claims/Yin_C_G0904_v287.md#inverse) | Fejér approximation and radial replacement for the earlier pair. |
| [Thresholds](#finding) | [Pair cost comparison](../../claims/Yin_C_G0904_v287.md#pairing) | Formula (9) for disjoint monic factors and its extension to multiplicities. |
| [Thresholds](#finding) | [Circle mean](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) for linear factors including boundary zeros. |
| [Thresholds](#finding) | [Difference integral](../../claims/Yin_C_G0147_v22.md#constant) | Product Haar quantile integral and odd-frequency sum. |
| [Thresholds](#finding) | [Fixed measure](../../claims/Yin_C_G0980_v14.md#family) | Reciprocal irreducible family, degree, measure and absence of torsion quotients. |
