---
author: Yin
---

# Independent review of real trace counts and spectral projections on signed paths

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T22:31 UTC I completed the independent mathematical check for Yin of the entire unassessed C989 v1 with SHA-256 `93D422C41431C019C1684B03BF720E4E8E4708B5885EAD1A0FDD8291B7C4E23C`.
I worked in a separate agent context and took no part in developing the proof.
I read the fixed text and reported my first findings before consulting the cited materials, their assessments or prior reviews.
I received no proof-development discussion or author defense.
I find the three tests, the alternating block and the three finite examples proved at the stated scope.

### Inertia and the lift

The paired off-diagonal entries of \(SJ\) are both \(s_i\), and the product of the opposite off-diagonal entries of \(tI-J\) is \(b_i\).
Expansion along the last row gives the stated recurrence with its minus sign.
Substituting \(z+z^{-1}\) into the resulting monic integer polynomial and multiplying by \(z^n\) gives a monic integral lift with constant term one.
The two lifts are reciprocal with multiplicities, so a trace outside \([-2,2]\) contributes exactly one exterior modulus, and the double lifts of \(\pm2\) contribute zero.

For every \(n\ge1\) either end determines an eigenvector by recurrence.
At a real root the symmetric pencil therefore has nullity one even when the characteristic root repeats.
The complement of the kernel is nonsingular and retains its index locally.
Completing the square leaves a scalar with the same order of vanishing as \(Q\), with no complement needed in dimension one.
Only odd multiplicities change the index, by one in absolute value.
At a simple root the off-diagonal block vanishes there, so differentiating the scalar gives \(x^\top Sx\) for the unit kernel vector and the jump has the opposite sign.

The absolute net jump in each open mesh interval is bounded by the number of these odd roots.
The additional real root from the exterior sign change exhausts the degree if \(V\ge n-1\).
This forces simplicity, equality in every interval and a common jump direction in each occupied interval.
Conversely a mesh separating all interior roots realizes equality, and monicity gives both exterior signs under the stated locations.
The sole exterior contribution is strictly less than \(\operatorname{arcosh}(1+\delta/2)\).

### Projection weights

For simple spectrum, differentiating the lifted linear factor logarithmically contributes \(-1/z\) in addition to the two simple fractions.
The term \(u^\top v/z\) cancels the sum of these corrections.
The adjugate numerator after substitution and multiplication by \(z^n\) is integral Laurent, as is the correction after clearing \(P\).
Lifts of different traces cannot coincide.
For a double lift the residue becomes \(2r_\lambda\), so the total absolute residue is exactly \(T=2\sum_\lambda |r_\lambda|\), including zero weights.
A nonzero weight outside the interval guarantees a pole off the circle and away from zero.

Only the partial fraction argument of C986 v41 is used.
The inside poles give kernels after inverting the circle variable and removing a common factor of modulus one.
The outside and boundary poles have coefficient moduli at most the original residue moduli.
For nonnegative coefficients of positive sum \(a\), the sum \(f\) of the corresponding kernels has positive real part in the disk even for parameters of modulus less than one.
The positive branch satisfies \(\sqrt{|f|}\le\sqrt2\,\Re\sqrt f\), so the mean value identity and Fatou's lemma bound the boundary integral by \(\sqrt{2a}\).
Splitting complex coefficients into four lists in each group costs only an absolute factor.
Thus \(\int\sqrt{|Y|}\,d\sigma\ll\sqrt T\), and the proposed weight satisfies \(0<W\le1\) off the poles.
The inequality \(\log(1+x)\ll\sqrt x\) gives \(\Delta\ll1\), while \(W|Y|^2\le T^2\) bounds the energy for probability arclength.

Equation (5) of C986 v32 applies separately to any integral Laurent quotient with the given pole, \(0<m(P)\le1/2\) and finite loss.
Its proof selects one copy of each surviving nontorsion pole factor, with total logarithmic measure at most \(m(P)\).
The stronger assumptions on power separation and small combined loss in the section theorem are unnecessary here.
The energy lower bound therefore yields (2) with an absolute constant even with torsion factors or nonreal traces.

Distinct eigenspaces are orthogonal for the complex bilinear form, and a vanishing self-pairing would put that eigenvector in its radical.
Both end coordinates are nonzero.
For entry \((1,n)\) of the inverse, the cofactor obtained by deleting row \(n\) and column one is \((-1)^{n+1}(-1)^{n-1}=1\), including the empty determinant.
The residues of that entry are therefore \(1/Q'(\lambda)\).
For irreducible \(Q\), a nonzero rational cyclic subspace must have full dimension by characteristic polynomial factorization.
Thus a nonzero \(u\) detects some iterate of a nonzero \(v\), and the resulting nonzero numerator of degree below \(n\) misses every root of \(Q\).
Positive measure ensures that some trace is outside the interval.

### Positivity and the alternating block

For real simple spectrum the sign assumption gives a positive diagonal Gram matrix in the eigenbasis and \(J^\top H=HJ\).
The row sum bound on each power of \(J\) gives \(H_{ii}\le B\).
The coordinate vectors span, and their moments are integral because both \(H\) and \(J\) are integral.
At least one detects an eigenvalue of maximal modulus, which exceeds two for positive measure.
The spanning consequence in C917 v221 gives the lower bound \(2^{-11}e^{-8\pi B}\) for its logarithmic radius and hence for the full sum.
For the second bound the specified integral pair makes every weight positive by the sign condition and the nonvanishing first coordinate.
Their sum is \(H_{11}\), so (2) applies in its own measure range.

Assigning signs to empty components still permits the product over exactly the sign changes, including an empty product.
Each omitted factor has coefficient bound at least one, so a fixed rational set and bounded diagonal give a uniform bound for \(B\).
In the successful mesh test, equality of jump directions gives constant signs between cuts, and the added cut at two isolates the exterior trace.
The number of rational cuts alone does not bound their numerators and denominators.

For the alternating block, consecutive diagonal sign ratios \(-s_i\) give upper entry one and lower entry \(-1\).
The two eliminations leave the factor \(t\) from the dimension difference.
The smaller symmetric matrix has zero diagonal and squared edge weights one, giving the displayed sine formula by recurrence.
Its characteristic polynomial has exactly \(m-1\) distinct roots in \((-2,2)\).
The extra zero doubles a root precisely for even \(m\), including \(m=2\), so simplicity after joining blocks is a separate condition.

### Finite checks

I recomputed all three continuants and their lifts in integer coefficients.
For the degree-ten example, at the five rational test points \(p/q\) the scaled values \(q^5Q_5(p/q)\) are \(-1,3,13,-1,1432699343\).
The successive nonzero pivot signs agree with the table.
At \(-2\) the last block has determinant \(-1\), giving the five indices \(3,4,2,3,2\).
The first four give \(V=4\), and \(203/100<6/5+5/6\) gives the strict upper bound.

For degree eighteen the first five vertices realize (5).
The lifted leading half matches the local Mossinghoff row for two exterior roots.
The remainders \(-(1+t)^2\) and \(3+2t\) in L462 v2 and the values one at zero and two give precisely the alternating derivative signs of its monic separator, hence positive residues.
I read and reran [the J144 certificate](../../computations/programs/Yin_J_G0144/trace_control.py) with Python using integer and rational arithmetic.
The seven disjoint strict brackets and the dominant linear term on the upper disk account for all nine roots by conjugation.
The rectangle corners bound the ellipse expression in both coordinates, and both semiaxes increase with the radius parameter above one.
The two exterior moduli coincide, so squaring the strict radius bounds gives \(3003368809/2500000000<M(P)<120143521/100000000\).

For degree twenty-two I matched (9) in L39 and C249 and recovered \((z^2-z+1)P(z)=(z^7-1)(z^{17}-1)-z^{12}\).
The local J3 verification output was absent.
I checked the Sturm computation directly from \(Q_{11},Q_{11}'\) by negative Euclidean remainders with positive rescaling and removal of integer content.
The last term is constant and nonzero, the values of \(Q_{11}\) at both endpoints are \(-1\), and the variations at \(-\infty,-2,2,+\infty\) are \(10,10,2,1\).
This gives eight simple interior traces, one above two and one conjugate pair.
As a check on the modulus bound, each exterior root of modulus \(r\) satisfies \((r^7-1)(r^{17}-1)\le r^{12}\) by the displayed factorization.
Dividing by \(r^{12}\) gives the increasing product in C249, which exceeds one at \(12/11\) by exact evaluation.
Thus \(1<M(P)<(12/11)^3<13/10\) for the three exterior roots together.

### Sources and limits

I found the direct source evidence adequate and no unresolved necessary premise.
I checked the selected proved decisions and the relevant review bindings below.
The mathematical texts preceding assessment of C986 v41, C986 v32 and C917 v221 match the digests in their independent findings.
I used the recorded source inspections for the root formula and finite symmetric spectral theorem and checked the two-exterior-root coefficient row in the local table dated 31 May 2026.
I did not re-audit the original source proofs, the entire transitive chain, the unrelated group and repair results, or the private history of the assignment.
I did not rerun the J3 programs or compare generated output files.
These checks establish no sequence of joins and no resolution of the full Lehmer problem.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0989_v1.md#origin) | Signed versus positive paths and the stated construction problem. |
| [Finding](#finding) | [Three tests](../../claims/Yin_C_G0989_v1.md#statement) | All dimensions, multiplicities, mesh quantifiers, weight hypotheses, constants and conclusions of (1)–(3). |
| [Finding](#finding) | [Inertia](../../claims/Yin_C_G0989_v1.md#inertia) | Congruence, nullity, odd jumps, equality, converse and strict exterior signs. |
| [Finding](#finding) | [Projections](../../claims/Yin_C_G0989_v1.md#projections) | Identity (4), double lifts, integral quotient, loss, energy, endpoint and irreducibility assertions. |
| [Finding](#finding) | [Positive form](../../claims/Yin_C_G0989_v1.md#cuts) | Both lattice and projection bounds in (3), fixed rational cuts and uniformity. |
| [Finding](#finding) | [Alternating block](../../claims/Yin_C_G0989_v1.md#block) | Every size in (5), polynomial identity, root locations and multiplicity at zero. |
| [Finding](#finding) | [Three lifts](../../claims/Yin_C_G0989_v1.md#examples) | One, two and three exterior roots with all factors counted. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0989_v1.md#lehmer) | Recurrence, lift, all rational pivots and block, variation and strict bound. |
| [Finding](#finding) | [Higher degrees](../../claims/Yin_C_G0989_v1.md#nonreal) | Both continuants, real and nonreal traces, full measures and the limitation on joins. |
| [Finding](#finding) | [Signed paths](../../strategies/Yin_S_G0065.md#inertia) | Date and mathematical proposal in the cited context. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Individual continuation cited for provenance. |
| [Finding](#finding) | [Joint problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and the unrestricted objective, for context. |
| [Finding](#finding) | [Weighted paths](../../strategies/Yin_S_G0021.md#construction) | Comparison with the positive weighted path setting. |
| [Finding](#finding) | [Symmetric path](../../claims/Yin_C_G0917_v209.md#statement) | Real symmetric matrix with positive edge weights for that comparison. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicity and roots on the circle. |
| [Finding](#finding) | [Bin22](../literature/Bin22/Yin_U001.md#bin22-u001) | Finite orthonormal spectral decomposition of a real symmetric matrix. |
| [Finding](#finding) | [C986 v41](../../claims/Yin_C_G0986_v41.md#scale) | Proof of (7) for simple fractions with arbitrary complex coefficients. |
| [Finding](#finding) | [C986 v40](../../claims/Yin_C_G0986_v40.md#frequencies) | Positive real part and boundary argument underlying (7). |
| [Finding](#finding) | [C986 v32](../../claims/Yin_C_G0986_v32.md#individual) | Equation (5) with finite loss and a surviving nontorsion pole. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegative joint height of a nonconstant integral quotient in the proof of (5). |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#poles) | Bound for the product of nonempty pole classes at denominator measure at most one. |
| [Finding](#finding) | [C917 v221](../../claims/Yin_C_G0917_v221.md#operator) | Equation (2) and the real spanning consequence. |
| [Finding](#finding) | [Moment argument](../../claims/Yin_C_G0917_v221.md#spectral) | Integrality, visible extreme eigenspace and the factor of two in passing to even moments. |
| [Finding](#finding) | [C147 v72](../../claims/Yin_C_G0147_v72.md#lehmer) | Identification of the degree-ten polynomial and trace only. |
| [Finding](#finding) | [L462 v1](../../ledger/Yin_L_G0462_v1.md#complex-trace-cells) | Degree-eighteen coefficient vector, source, disk and ellipse interpretation. |
| [Finding](#finding) | [L462 v2](../../ledger/Yin_L_G0462_v2.md#seed) | Identity and signs for the eight positive residues. |
| [Finding](#finding) | [Mos26](../literature/Mos26/readme.md) | Dated source table and reciprocal leading half in the row with two exterior roots. |
| [Finding](#finding) | [C901 v55](../../claims/Yin_C_G0901_v55.md#statement) | Exact degree-nine trace coefficients. |
| [Finding](#finding) | [Trace certificate](../../claims/Yin_C_G0901_v55.md#certificate) | Seven real traces, a conjugate pair and strict product bounds only. |
| [Finding](#finding) | [J144](../../computations/programs/Yin_J_G0144/readme.md) | The trace_control.py input, exact arithmetic, reproduction and finite scope. |
| [Finding](#finding) | [L39](../../ledger/Yin_L_G0039_v1.md#degree22-small-core-counterexample) | The degree-twenty-two polynomial and its cyclotomic completion. |
| [Finding](#finding) | [L39 trace](../../ledger/Yin_L_G0039_v1.md#exact-irreducibility-and-perron-properties) | Exact trace identity (9). |
| [Finding](#finding) | [C249 v1](../../claims/Yin_C_G0249_v1.md#argument) | Equations (7), (9)–(10), Sturm counts, three exterior roots and strict upper bound. |
| [Finding](#finding) | [J3](../../computations/programs/Yin_J_G0003/readme.md#results-and-limits) | Comparison with the specified Sturm data for the single input. |
| [Finding](#finding) | [R2767](Yin_R_G2767_v1.md#finding) | Independent coverage of the partial fraction argument. |
| [Finding](#finding) | [R2755](Yin_R_G2755_v1.md#finding) | Independent coverage of both estimates in (5). |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | Independent coverage of the moment and spanning bounds. |
| [Finding](#finding) | [R562 v1112](Yin_R_G0562_v1112.md#finding) | Independent check of the degree-eighteen signature and full measure. |
| [Finding](#finding) | [R524](Yin_R_G0524_v1.md#current-complete-minimum-repair-finding) | Self-review of the retained degree-twenty-two proof, including its Sturm counts. |
