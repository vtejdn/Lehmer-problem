---
author: Yin
---

# Independent review of the sharp cost of two simple zeros and the gap for a third factor

<a id="finding"></a>
## Verdict and scope

At 2026-12-29T16:38 UTC I found no mathematical gap in the [statement and proof of C981 v5](../../claims/Yin_C_G0981_v5.md#statement) for the specified sequences of reciprocal units and selected points.
I reviewed the working text with SHA-256 9FE8F6DBC501DEE5E47FFCAA4029E5CFAD0709B8D07A43281C5C274C81847BBD as an isolated agent for Sheng Yin with no role in developing the proof.
I formed and reported my initial findings from that text and its necessary mathematical inputs before consulting dependency assessments, earlier review bindings or source inspections.
I received no proof discussion or author defense.

The extension to unbounded total multiplicity uses the [support bound in C981 v4](../../claims/Yin_C_G0981_v4.md#support) at \(H=2c_0\).
I checked that bound and the [strict comparison](../../claims/Yin_C_G0981_v4.md#scalar) independently before reading the [v4 decision](../../claims/Yin_C_G0981_v4.md#decision-thresholds) and its selected [review](Yin_R_G2701_v1.md#finding).
The mathematical text preceding that decision matches the revision reviewed in R2701, which covers both inputs.
This review covers neither the other results of v4 nor completion of Lehmer's problem.

## Multiplicities, angles and heights

The height sum counts each selected point once regardless of multiplicity, exactly as in v4.
Distinct choices cannot have torsion quotient, since raising to a common denominator and comparing heights forces the same positive rational exponent and hence a torsion quotient of the original conjugates.
Writing \(L\) for the term bound of C904 v284 at \(2c_0\), the sparse pair has exponent spans at most \(2LN\) after removing the monomial.
The Vandermonde bound at nonzero points gives \(N\le Lk\).
If \(k\ge8L\), at least half the points have height at most \(2\sum_j h(\beta_j)/k\).
One entry vanishes at no fewer than \(k/4\) of these points, giving at least \(L\) distinct labels since at most two points use each label.
The second derived subgroup in v4 still maps onto the alternating group on the unused labels, since this group is perfect for size at least five.
The first derived subgroup fixes the roots of unity and therefore acts by commuting multipliers on earlier radicals, so the second fixes those radicals.
Each nonzero power of the next radical has at least \(b-L+1\) images over the preceding field, by raising back to a power of its conjugate.
For an entry with \(l\) terms, the quotient heights in each evaluation row are at most \(4L^2\sum_j h(\beta_j)\).
The degree and height criteria thus apply eventually for every \(2\le l\le L\), while one term cannot vanish.
An earlier row span containing the next row would give a relation over the preceding field by taking a vector in the earlier kernel.
The resulting invertible matrix cannot annihilate the nonzero coefficient vector, so \(k<8L\) and \(N<8L^2\) eventually on the indicated sublevel.
The onset may depend on the bound for the total measure, but \(L\) does not.

For \(s=2,3\), each fixed nontrivial character of \((w_j/w_1)_{2\le j\le s}\) has exponents on the points summing to zero.
Clearing denominators preserves their signs.
A singleton inverse label survives, or the only nonzero terms are opposite in sign on an inverse pair and reinforce after inversion.
Moving a surviving label by a supported three-cycle leaves the other occupied roots fixed after taking the fourth power of the lift.
The nontorsion quotient condition gives distinct images even for varying nonzero exponents.
The character monomial has degree at least that of its cleared power, tending to infinity, and height tending to zero.
The phase estimate over \(\mathbb Q\) forces the character mean to tend to zero, and adjoining the independent common rotation gives the claimed product Haar laws.

For the reduced monic factors, each finite coefficient maximum is one before scaling, and each occurrence of a root contributes its own height by the circle mean and embedding average.
Combining the scalar terms by the product formula gives exactly \(B\) in twice the cost and \(2h(\lambda)=B+\mathbb E_\sigma|t_\sigma|\).
The nonnegative radial remainder has integral \(\tfrac12|\log|\sigma\beta_j||\), so restoring the constant shift at most doubles that error.
For bounded \(N\) the resulting error in (3) tends to zero uniformly in the scalar and the monomial exponent.

## Quantiles, equality and strict separation

Folding after rotation gives the absolute difference \(2|\cos v-u|\), including \(u=0,1\).
Every finite log level has a null preimage and each open subinterval of the support has positive mass.
These facts give joint continuity of the distribution and, by bracketing each quantile, continuity of its inverse for interior probabilities.
The interval \(u-1/2<\cos v<u+1/2\) gives the displayed probability, strictly increasing up to \(u=1/2\) and strictly decreasing thereafter.
Thus the mean quantile has strict opposite signs at \(1/3,1/2\), and its unique zero gives a bounded nonconstant shift of mean zero.

The conditional test has mean \(m=1/2-p_*>0\) and uniquely saturates the absolute value at the shift \(-q(r)\), since any change of threshold crosses positive mass.
The half-circle test has conditional mean zero, including the zero test at \(r=-1\), and so its pairing is unchanged by that shift.
Symmetry followed by exchange of \(X,-Y\) gives half the absolute difference mean, with the odd-frequency sum \(4\sum_{n\ {\rm odd},\,n>0}n^{-3}/\pi^2=c_1\).
Conditioning on one logarithm gives \(c_1>c_0\) since the other crosses almost every such value with positive probability on both sides.
The different test means force strict loss against the shifted sum, the nonzero shifts force strict loss at zero on a set of positive measure, and opposite signs force strictness in the triangle inequality.
This verifies all comparisons in (1).

Truncation of translated logarithms costs uniformly little in \(L^1\), and the moving indicator converges almost everywhere because the limiting level has zero measure.
This gives continuity of the integrated tests and losses, including coincident phases for the sum.
For the difference the reflection exchanges the terms, giving the displayed positive-part formula even at coincidence.
Every nonzero shift has positive loss there or near a nonsingular midpoint in the distinct case.
For either pair the scalar remainder in (4) is at least \((1/2-|m|)B\) with the appropriate test mean.
The same positive slope in (5) controls the tail of \(|t_\sigma|\) uniformly, and on bounded ranges compactness controls the probability of every fixed deviation from the unique minimizing shift.
Boundedness of the minimizing shifts therefore gives convergence of the mean absolute deviation to zero, and the Lipschitz bound gives the converse for the loss.
Inversion negates the scalar logarithm and preserves the cost.
The single-factor sign test has mean \(1/6\) and gives at least \(2c_0-o(1)\) for a repeated factor on the bounded sublevel.

For simple factors the strict event at the third point has limiting probability at least \(p_*\) on each subsequence of fixed third sign.
A fixed positive margin retains positive mass, and the sum of the pair collision probabilities can be made smaller than half that mass using only the absolute bound on \(N\).
On the resulting compact set the third singularity has sign opposite to the test on a punctured arc for each finite shift.
Continuity and uniform growth in (5) turn that positive loss into a uniform positive minimum over all shifts and the finitely many patterns.
All further linear test terms vanish in the limit by the three-point law separately.
Taking the smaller gap with \(2c_0-c_2\) handles the complement of the bounded sublevel and repeated factors.
Passing to subsequences of each possible configuration now gives both eventual classifications.

## Scalar realization and sources

For (6), averaging over extensions of each embedding gives equal logarithms on conjugate embeddings and cannot increase the integral by convexity.
Removing their mean costs at most \(B\), while the finite-dimensional objective grows at least as the mean absolute coordinate minus the fixed mean norm of \(V_\sigma\).
The weighted coordinates of the centered vector sum to zero with complex weight two.
Rational combinations of the logarithmic unit lattice approximate them coordinatewise, including the trivial zero-dimensional case.
Clearing denominators and taking a root of a unit realizes the divided logarithms over every extension, with zero finite cost.
For two zeros, conjugation invariance of \(q\) permits approximation over \(\mathbb Q(\beta_1/\beta_2)\) alone, and the centering error tends to zero by the two-point law.
Equation (3) then gives the claimed strictly positive limiting scalar height for every sequence satisfying (2).
No uniform bound on the root degrees is needed.

I found the source identifications and applicability sufficient at the scopes below.
I used the recorded inspections of the height conventions, Jensen's formula with boundary zeros and Conrad's weighted lattice theorem for the full ring of integers.
I checked the cited project arguments and their interfaces at the indicated steps without repeating the external proofs or the entire proofs of the earlier block and sparse presentation theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C981 v5 statement](../../claims/Yin_C_G0981_v5.md#statement) | All sequences, signs, multiplicities, constants, equivalences, realization and eventual classifications. |
| [Finding](#finding) | [Angular laws](../../claims/Yin_C_G0981_v5.md#angles) | Characters on at most three points, moving exponents and the height reduction (3). |
| [Finding](#finding) | [Conditional quantile](../../claims/Yin_C_G0981_v5.md#quantile) | All phases, continuity, centering, uniqueness and strict comparisons in (1). |
| [Finding](#finding) | [Loss](../../claims/Yin_C_G0981_v5.md#loss) | Uniform scalar bounds (4)–(5), repeated factors and both directions of the pair criteria. |
| [Finding](#finding) | [Third point](../../claims/Yin_C_G0981_v5.md#third) | Both signs, uniform separation and compactness over all permitted patterns. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0981_v5.md#attainment) | Fixed-list formula (6), scalar approximation in extensions and limiting height in (2). |
| [Finding](#finding) | [C981 v4 hypotheses](../../claims/Yin_C_G0981_v4.md#statement) | Selection per conjugate, rational powers and height sum without multiplicities. |
| [Finding](#finding) | [C981 v4 support](../../claims/Yin_C_G0981_v4.md#support) | Bound at twice the single-factor constant, including radical degrees and the sparse evaluation argument. |
| [Finding](#finding) | [C981 v4 scalar](../../claims/Yin_C_G0981_v4.md#scalar) | Single-point comparison with the difference mean and finite normalization. |
| [Finding](#finding) | [C981 v4 decision](../../claims/Yin_C_G0981_v4.md#decision-thresholds) | Selection of the multiplicity estimate and scalar comparison. |
| [Finding](#finding) | [R2701](Yin_R_G2701_v1.md#finding) | Correspondence of the reviewed v4 text and coverage of the two invoked inputs. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#statement) | Reduced Laurent pair height (1), arbitrary number fields, inversion and monomial factors. |
| [Finding](#finding) | [C904 v287 hypotheses](../../claims/Yin_C_G0904_v287.md#statement) | Record comparison, inverse pairs, degree stability, finite orders and height inequalities. |
| [Finding](#finding) | [C904 v287 rank](../../claims/Yin_C_G0904_v287.md#rank) | Supported three-cycle lifts fixing the other occupied roots in (4). |
| [Finding](#finding) | [C904 v287 pairing](../../claims/Yin_C_G0904_v287.md#pairing) | Calculation of (9) applied occurrence by occurrence to distinct unit factors with multiplicities. |
| [Finding](#finding) | [C904 v287 radial estimate](../../claims/Yin_C_G0904_v287.md#inverse) | Nonnegative radial remainder, translation continuity and trigonometric approximation. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | Inequality (3) over the rationals for each fixed character monomial. |
| [Finding](#finding) | [C147 v22](../../claims/Yin_C_G0147_v22.md#constant) | Folded quantile and product Haar difference integral only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height and total logarithmic measure. |
| [Finding](#finding) | [Con26](../literature/Con26/Yin_U002.md#con26-u002) | Section 3, pp. 4–7, full lattice in every signature and complex weights. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) for linear factors with nonzero center, including circle zeros. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Section 2, integer orders and absolute prime norms. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Conditional comparison with shrinking strict records and the norm descent. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | Block size and independent alternating actions at fixed measure bound. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Simplicity and hence perfectness of the alternating groups of sufficient degree. |
| [Finding](#finding) | [C953 v1](../../claims/Yin_C_G0953_v1.md#inputs) | Pure alternating action on the unused positions in the support argument. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | Sparse representation and exponent span from (2)–(3) over the coefficient field. |
| [Finding](#finding) | [C904 v271 rank criterion](../../claims/Yin_C_G0904_v271.md#statement) | Degree and height thresholds for row independence in the support bound. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | Extension weights, product formula and power heights. |
