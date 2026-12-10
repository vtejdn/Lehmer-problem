---
author: Yin
---

# Review of least-degree representatives and simultaneous local ramification

On 2026-12-10T16:14 UTC a reviewer outside the development of G0916 physical version 14 independently checked the three sections of the registered text and their fixed mathematical interfaces.
The reviewer had previously examined related fixed-prime comparison constructions, and did not consult development notes, proposer explanations or earlier reviews of this result.

<a id="finding"></a>
## The degree minimum, the bounded-measure uniqueness and the local examples hold in the stated ranges

Taking the product of the exterior roots in conjugate pairs, and correcting the signs of the negative real roots, realizes \(\tau\) up to a rational sign as \(|a_d|\) times that product.
Thus its archimedean logarithm function is a constant plus the sum of the exterior logarithm functions, also for a nonmonic or reducible starting polynomial after discarding zero roots.
The constant is orthogonal to the mean-zero function of the Salem unit.
At least one root has a nonzero projection by the strictly positive squared norm of that function.
This implication needs no arithmetic classification of projections for general nonunits.

The signed permutation action is transitive on inverse-pair labels, and complex conjugation fixes exactly the real pair and inverts the others.
Conjugating this flip and taking pairwise products produces all even flips; for even \(g\) the original flip has odd weight and the whole flip group results.
A support of size \(0<k<g\) has at least \(g/k\) translates and \(2^k\) sign assignments per translate, since one unused label permits adjustment of parity.
This reaches \(2g\) only at \(k=1,2\).
For full support the lower bounds \(2^{g-1}\) at odd \(g\ge5\) and \(2^g\) at even \(g\) exceed \(2g\), with the allowed equality \(g=2\).
The orbit is a quotient of the conjugate set of the detected root, giving the degree minimum in the asserted range.
Equality makes those sets bijective and the polynomial a scalar multiple of one irreducible polynomial without additional zero roots.
The product identity gives inclusion of the Salem splitting field, and the pointwise stabilizer of the labeled Salem roots fixes all vectors and hence all roots of the representative.
The absolute norm of the exterior product gives \(1=|a_d|^{1-j/d}|a_0|^{j/d}\), since each of the \(d\) conjugates occurs with the same multiplicity after taking norms.
Neither \(j=0\) nor \(j=d\) is possible for an irrational Salem value, and the two integral endpoint moduli must both be one.

For \(z^4+z+1\) the modular and real-root tests give an irreducible quartic with two nonreal pairs of reciprocal moduli, one exterior and one interior.
I checked the cubic resolvent \(X^3-4X-1\) using the pair-product sums.
Its irreducibility and quartic transitivity force a subgroup of \(S_4\) of order twelve or twenty-four, with the order-twelve subgroup necessarily \(A_4\).
Both groups are transitive on two-element subsets.
The sole pair product of maximal modulus therefore has a singleton fiber under the equivariant map from pairs to products, and every product does likewise.
The six distinct products consist of one positive exterior value, its inverse and four circle conjugates, confirming the degree-six exception.

For an equal-degree representative, its root stabilizer preserves its support of size at most two.
For a reciprocal input the trace stabilizer also preserves that support, because inversion changes the sign of the projection vector without changing its nonzero positions.
The corresponding trace compositum has degree at most two over the representative trace field, and its local degree under each embedding is at most the same.
The multiplicativity of ramification in the two towers gives the stated divisibility, losing at most one factor of two and no odd factor.
At bounded measure and large \(g\), size-two supports would have to partition all labels into pairs: there are at most \(2g/4\) supports and their union covers all \(g\) labels.
A label stabilizer has index two in its block stabilizer, giving a quadratic subfield extension within the Salem trace field and hence a nonidentity rational automorphism of that field.
The cited bounded trace theorem excludes this for sufficiently large \(g\) at the prescribed bound.
A one-label vector has the stabilizer of that oriented Salem root, so equality of the orbit sizes identifies the two root fields.
In the real copy, \(\beta\iota(\beta)\) is a totally real unit of height at most \(2H/(2g)\).
The absolute totally real lower bound forces it to be torsion, and its positive value at a complex place of the quadratic extension gives \(+1\).
The rank-one relative norm kernel then makes the two full-degree generators signed powers of one generator of modulus greater than one at the expanding place.
Their measures fix the absolute exponents, proving the classification including inversion and the substitution \(z\mapsto-z\).

For the explicit family every local root is a unit.
At odd \(p\mid C\) its residue has \(\bar\alpha^d=-1\); a vanishing residue of \(\alpha^{d-1}+\alpha\) would force \(\bar\alpha^2=1\), impossible for even \(d\).
This gives valuation one at \(\alpha^{2d}-1\).
At two, \(4\mid C\) gives valuation exactly one at \(\alpha^d-1\).
In either case the listed residue root of prime-to-\(p\) exponent is one, and the strict lower-valuation branch can be inverted \(v_p(d)\) times starting at one, yielding denominator \(p^{v_p(d)}\).
All local factor degrees at \(p\) are therefore multiples of that power.
Summing local degrees for each monic rational factor and multiplying the divisibilities over the supporting primes proves irreducibility.
Passing to the trace costs local degree at most two and gives the displayed separate exponents.

The circle equation has strictly increasing quotient argument since \(d-1>(C+1)/(C-1)\), giving exactly \(d-2\) simple circle roots.
The values at \(C,C+1\) have opposite signs, and reciprocity gives the remaining positive inverse pair and a unique largest root.
The real equation gives convergence to \(C\) and transitivity gives full power degree.
At large degree the uniqueness result transfers the trace ramification to all minimum-degree representatives, including the trace reflection \(t\mapsto4-t\).
For \(d=2^j\) the trace degree and the lower bound on the dyadic ramification both equal \(d/2\).
For \(d=2p^j\) at odd \(p\) both equal \(p^j\), even though the factor two in \(d\) stays fixed.
Each case has one totally ramified completion at the indicated prime and hence comparison degree \(d+2\).
The examples minimize degree at their own positive measures, which stay above the fixed lower-degree competitor.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Least degree](../../claims/Yin_C_G0916_v14.md#least) | Arbitrary integral representatives, support count at all stated degrees, splitting fields, unit endpoints and the degree-six exception. |
| [Finding](#finding) | [Equal-degree representatives](../../claims/Yin_C_G0916_v14.md#equality) | Signed stabilizers, local composita, bounded-measure classification and precise loss at two. |
| [Finding](#finding) | [Simultaneous ramification](../../claims/Yin_C_G0916_v14.md#family) | Local valuations, irreducibility, Salem root pattern, transfer to all representatives and the exact single-prime degrees. |
| [Finding](#finding) | [Salem support orbits](../../claims/Yin_C_G0901_v52.md#degrees) | Even flips, supports and their orbit sizes. |
| [Finding](#finding) | [Algebraic detection](../../claims/Yin_C_G0901_v53.md#algebra) | The logarithmic inner-product implication used before integrality of the detected root is known. |
| [Finding](#finding) | [Paired labels](../../claims/Yin_C_G0901_v53.md#record) | Block stabilizer, quadratic extension and oriented stabilizer at one label. |
| [Finding](#finding) | [Bounded Salem trace fields](../../claims/Yin_C_G0901_v47.md#base) | Absence of rational automorphisms at bounded measure in sufficiently large trace degree. |
| [Finding](#finding) | [Totally real height bound](../literature/Gar07/Yin_U001.md#gar07-u001) | The real-conjugate bound with fraction one applied to the relative norm unit. |
| [Finding](#finding) | [Relative norm-one units](../../claims/Yin_C_G0901_v44.md#units) | Torsion, rank one and full-degree powers with a single expanding real place. |
| [Finding](#finding) | [Local power valuations](../../claims/Yin_C_G0916_v13.md#local) | The strict inverse valuation branch, including \(p=2\). |
| [Finding](#finding) | [Circle root count](../../claims/Yin_C_G0923_v3.md#salem) | Degree-one disk automorphism, orientation of the boundary equation and singleton largest-root fiber. |
| [Finding](#finding) | [Least comparison degree](../../claims/Yin_C_G0916_v12.md#minimum) | Twice one plus the least local trace factor degree and exact single-prime equality. |
| [Finding](#finding) | [Fixed Salem competitor](../../claims/Yin_C_G0901_v52.md#infimum) | The lower-degree positive measure for comparison with the limiting measures. |
