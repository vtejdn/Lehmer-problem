---
author: Yin
---

# Three small rational lines in a polynomial pencil

<a id="finding"></a>
## Independent review of the gap and its consequences

At 2026-12-29T08:42 UTC I found the full statement and argument of [C345 v1036](../../claims/Yin_C_G0345_v1036.md#statement) valid at SHA-256 `CD8CFCB663AEC19B6F70B2E52341F8C65029E9C79E97B4E2890FAB991A1BCB33`.
The gap is absolute for nonzero integer polynomials with unit common gcd and a rational relation with all three coefficients nonzero.
It concerns the sum of the three original logarithmic measures and allows unbounded degrees, multiplicities and relation coefficients.

Yin is the record author.
I worked as an isolated Codex reviewer outside proof development.
I received the unassessed claim and read the mathematical inputs, including the conventions for measure, Jensen's formula and the zero case.
I reported my initial findings before consulting the input claims' assessments and earlier project reviews.
I received no development discussion, author defense or prior verdict on the candidate.

### Reduction and the two starting cases

After removal of the initial monomial, centered Jensen bounds the measure below by the logarithm of the modulus of the initial coefficient.
This proves nonnegativity and forces each initial coefficient to be a unit once the sum is below \(\log 2\).
The entries are then primitive, and proportional primitive integer polynomials differ by a sign.
If any two are proportional, the relation makes all three proportional and the gcd condition forces units, contradicting a positive sum.
At least one constant is nonzero by the gcd condition and at least two by the relation.
Permuting entries and changing their signs preserves the measures and gives the prescribed initial terms.
The signs can be absorbed into the primitive vector of relation coefficients.
The rank-two hypothesis of v1032 now holds, and its bound \(O((1+\mu_i)e^{\mu_i})\) leaves only finitely many primitive vectors on the tail.
Subselection fixes the three signed weights and the choice between zero and positive order.

At order zero the weights satisfy \(a=b+c\).
The rank-zero presentation by three ones has length two for the quotient, trivial separation and no nonzero direction.
Since \(f_i(0)=1\) and \(f_i\ne1\), the order \(J_i\) is finite and at least one.
The old map has norm zero even along a subsequence of bounded orders.

At positive order \(a=c\), and the coefficient at \(b_i\) in \(A_i-C_i\) gives the nonzero integer \(b/a\).
The first extraction in v1035 gives separation, a generating support of positive weights in a strict cone and agreement to order \(K_i\) with \(K_i/b_i\to\infty\).
These are the hypotheses of v1033 at \(Q=1,\ H=F,\ N_i=b_i\ge1\).
The second discrepancy is \(-b/c\) times the first by the two relations, so the orders agree, including at exact indices.
In both applications of v1033 an infinite subsequence of exact indices would give zero measures eventually there after removal of the common gcd.
That gcd is a unit, contradicting \(\mu_i>0\).
The finite branch supplies a short integer presentation and, after subselection, a reduced presentation with all three required measures zero on the lattice and after specialization.
The normalized leading terms and the discrepancy are preserved.
The first extraction gives \(\|d_i\|=O(b_i)=o(K_i)\).
Since a derivation killing \(F\) vanishes on each occupied exponent by coefficient comparison, generation gives all directions.

### Passing to a larger rank

For any attainable data the initial terms give \(J_i>b_i\).
The fixed support of \(P\) gives \(b_i=O_P(\|e_i\|)=o(J_i)\).
All the hypotheses for the correction in v1035 hold, including the old measures before and after specialization.
The new lattice strictly increases the rank, the new maps agree eventually on the old basis and the limiting weight vanishes there.
The identities \(aQ=bP+cT=bPU+cTV\) use the same fixed weights.
The integrality, constant terms, positive weight bound, finiteness below each weight bound, absolute convergence and nonvanishing for every character and positive depth give all the remaining hypotheses of v1034.
This includes the constant old triple and requires no saturation.

Choosing the dual norm error of \(d_i/J_i-\lambda\) below \(\delta/2\) gives \(d_i(v)\ge J_i\lambda(v)/2\) simultaneously on both correction supports.
Only terms of weight at most \(2L\) can then contribute through degree \(\lfloor LJ_i\rfloor\).
The recovery in v1035 at \(2L\) includes all of them and agrees through at least this degree.
This works on one subsequence for every fixed \(L\ge1\), with the onset allowed to depend on \(L\).
Multiplication by \(P_i/Q_i\), regular at zero, cannot lower the order of agreement.
Thus \(K_i/J_i\to\infty\), independently of whether \(J_i\) tends to infinity.

In the slow case of v1033 the numerator is \(H=PU\) and the complementary numerator is \(TV\).
The cone applies to the corrections, and the old factors satisfy their separate hypotheses on the subgroup.
Here \(N_i=J_i\ge1\) and the two discrepancies again have the same order.
The finite branch restores the normalized data and \(\|d_i\|=O(J_i)=o(K_i)\).
The bound \(C_0\) holds before cancellation and is independent of the old denominator, the weights and the rank.
The comparison in v1033 removes the column factors from the cross quotients and cancels their total cost by omitting a column of minimum weight modulus in the product inequality.
The subsequent coefficient tests retain positions from the two short lists after clearing the denominator, so its length never multiplies the bound.

In the series ring of v1031 each nonzero sum has a least weight, and the lowest parts multiply in the Laurent domain.
Consequently the cleared identity \(Q_*PU=P_*Q\) identifies the new rational function with \((P/Q)U\) in the fraction field.
If \(D_u\) kills this function then
\[
 ((D_uP)Q-PD_uQ)U+PQD_uU=0 .
\]
The weight-zero part forces the restriction of \(u\) to kill \(P/Q\), hence to vanish on the old lattice.
Cancellation gives \(D_uU=0\), so \(u\) vanishes on its support and therefore on the whole new lattice by v1035.
This argument tests the quotient independently of cancellation in either presentation.

If the exponent differences of the short pair failed to span the rational space, a nonzero rational form constant on the union of the supports would kill the quotient.
Thus the rank is at most the size of that union minus one, hence at most \(C_0-1\) by integrality.
The attainable ranks form a nonempty finite set, and applying the increase to its maximum contradicts maximality.
The proof needs no subsequence surviving infinitely many selections.

### Common factors and rational lines

For common gcd \(G\) the sum decreases by \(3m(G)\ge0\) on division, preserving the relation.
Below the gap all three reduced entries have measure zero, so Kronecker's characterization leaves each noncyclotomic irreducible factor other than \(z\) with precisely its multiplicity in \(G\).
For \(A+B=C\) the common gcd equals the gcd of \(A,B\) up to sign, giving the comparison with v1031.

Any two distinct rational lines in the plane span it.
Their primitive representatives have no common nonunit divisor under the hypothesis on the plane, and a relation on three distinct lines has full support.
Choosing any eligible line and two others gives a sum strictly below \(\epsilon\), so all three have measure zero.
Conversely, given a threshold \(\tau>0\) for the pencil assertion, a positive sum below \(\min(\tau,\log 2)\) would give three distinct primitive lines by the reduction above.
A common nonconstant rational divisor would give a primitive common integral divisor by clearing denominators and applying the content formula.
Thus the plane qualifies, and the pencil assertion rules out the positive sum.

For coprime primitive \(A,B\) of positive combined measure, proportionality is impossible.
Clearing denominators and removing content from the given combination leaves a full-support relation and the triple still has unit gcd.
Its sum is positive, proving the stated lower bound for \(m(C)\).
If a primitive \(A\) has \(0<m(A)<\epsilon/3\), then \(A,1\) are distinct eligible lines and any third would force \(m(A)=0\).
This last assertion is conditional on such an \(A\) existing.

### Source evidence and limits

I checked the selected decisions and independent findings R2614–R2618 against the actual uses below.
The mathematical texts of v1031–v1035 before assessment history, with LF endings and one final LF, match their reviewed SHA-256 digests.
I accept the recorded source evidence for total measure with natural logarithms and Haar probability, centered Jensen including circle zeros, the measure-one characterization with products and multiplicities, and the primitive product formula.
I found no unresolved source issue for these uses.
I relied on the prior findings for the underlying analytic estimates, lifts and coefficient constructions without repeating all their proofs or reopening the original publications.
I checked the comparison with the unrestricted question only for scope.
This review supplies neither a construction of a third small line from an arbitrary input nor a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G0345_v1036.md#statement) | All quantifiers, unscaled measures, common factors, zero case and both directions of the pencil formulation. |
| [Finding](#finding) | [Fixed weights](../../claims/Yin_C_G0345_v1036.md#inputs) | Positive sequence, unit coefficients, proportionality, constants, signs and subselection. |
| [Finding](#finding) | [Attainable ranks](../../claims/Yin_C_G0345_v1036.md#rank) | Data, upper bound, bounded orders, both starting cases, exact indices and generation. |
| [Finding](#finding) | [Increase](../../claims/Yin_C_G0345_v1036.md#increase) | Extension, cone, truncations, order limit, both presentations, derivatives and maximal rank. |
| [Finding](#finding) | [Third line](../../claims/Yin_C_G0345_v1036.md#scope) | Primitive part, positive sum, lower bound and conditional two-line example. |
| [Finding](#finding) | [Signed sum](../../claims/Yin_C_G0345_v1031.md#statement) | Comparison of the relation, gcd and measure convention. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G0345_v1031.md#directions) | Formal domain, derivations, dimension bound and transfer in (2)–(4). |
| [Finding](#finding) | [Coefficient bound](../../claims/Yin_C_G0345_v1032.md#statement) | Primitive relation on three pairwise nonproportional entries and uniformity in (1). |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G0345_v1032.md#minors) | Primitive kernel and zero or nonzero initial coefficients. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G0345_v1032.md#coefficient) | Cancellation and absorption in the bound for the maximum coefficient. |
| [Finding](#finding) | [Presentations](../../claims/Yin_C_G0345_v1033.md#statement) | Scale and separation, (1)–(5), equality of orders and exact agreement after removal of the gcd. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0345_v1033.md#comparison) | Independence of the height bound from the column factors. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0345_v1033.md#lifting) | Coefficientwise identity and absolute length before cancellation. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0345_v1033.md#reduction) | Integrality of the third entry, leading terms, six zero measures and persistence of order. |
| [Finding](#finding) | [Slow denominator](../../claims/Yin_C_G0345_v1033.md#slow) | Old subgroup, (10), both corrections, weight zero, rank zero and both outcomes. |
| [Finding](#finding) | [Positive order](../../claims/Yin_C_G0345_v1033.md#first) | Initial numerator, scale, integral ratio, cone and exact or finite discrepancy. |
| [Finding](#finding) | [Cone hypotheses](../../claims/Yin_C_G0345_v1029.md#statement) | Unchanged lattice, measure, support and phase conditions in v1034. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0345_v1029.md#cone) | Dual norm and cutoff for the correction series alone. |
| [Finding](#finding) | [Weighted cone](../../claims/Yin_C_G0345_v1034.md#statement) | Two weighted relations, hypotheses inherited from v1029, arbitrary norm and dependence of the constant. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G0345_v1034.md#ends) | Applicability at equal orders with fixed nonzero weights. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0345_v1034.md#orders) | Strict minima, weak induction and transfer between supports. |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0345_v1034.md#constants) | Cone for the rank-zero start with three unit entries. |
| [Finding](#finding) | [Extractions](../../claims/Yin_C_G0345_v1035.md#statement) | Both sets of hypotheses, (1)–(5), generated lattice, convergence and quantifiers for recovery. |
| [Finding](#finding) | [First series](../../claims/Yin_C_G0345_v1035.md#first) | Signed scaling, integrality, generation, cone and full specialization. |
| [Finding](#finding) | [Two corrections](../../claims/Yin_C_G0345_v1035.md#relative) | Orders, including bounded orders, joint recovery, old shifts and common cosets. |
| [Finding](#finding) | [New lattice](../../claims/Yin_C_G0345_v1035.md#fiber) | Finite generation, strict rank growth and eventual extension of the old maps. |
| [Finding](#finding) | [Signed sum decision](../../claims/Yin_C_G0345_v1031.md#decision-gap) | Selected statement and direction argument. |
| [Finding](#finding) | [Weights decision](../../claims/Yin_C_G0345_v1032.md#decision-weights) | Selected primitive relation bound. |
| [Finding](#finding) | [Length decision](../../claims/Yin_C_G0345_v1033.md#decision-length) | Selected presentations and both applications. |
| [Finding](#finding) | [Cone decision](../../claims/Yin_C_G0345_v1034.md#decision-centers) | Selected weighted statement including constant slow polynomials. |
| [Finding](#finding) | [Extraction decision](../../claims/Yin_C_G0345_v1035.md#decision-extract) | Selected first and later extractions. |
| [Finding](#finding) | [R2614](Yin_R_G2614_v1.md#finding) | Comparison with the signed sum and independent coverage of derivations. |
| [Finding](#finding) | [R2615](Yin_R_G2615_v1.md#finding) | Independent coverage of the uniform coefficient estimate. |
| [Finding](#finding) | [R2616](Yin_R_G2616_v1.md#finding) | Independent coverage of absolute length, reduction, both scales and exact agreement. |
| [Finding](#finding) | [R2617](Yin_R_G2617_v1.md#finding) | Independent coverage of the weighted cone and specialization. |
| [Finding](#finding) | [R2618](Yin_R_G2618_v1.md#finding) | Independent coverage of extraction, rank growth and truncation at fixed multiples. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithmic measure, Haar probability and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered identity after monomial removal, including boundary zeros. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Page 322 with the recorded multiplicity qualification for arbitrary integer polynomials. |
| [Finding](#finding) | [Primitive products](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for the integral gcd in the converse for pencils. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison of conventions and scope only. |
