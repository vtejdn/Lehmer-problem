---
author: Yin
---

# One signed cycle with a symmetric partial permutation shear

## Finding

At 2026-12-31T13:03 UTC I found no gap in the statement or any of the four argument sections of [C1017 v6](../../claims/Yin_C_G1017_v6.md#statement).
I reviewed the entire working file with SHA-256 `8E77CA2C834C31D2298A727420EE6049E1340A309134F72FCFBC5DC60EA84156`.
The construction attains the rank lower bound, has linear worst case dilation in the coefficient height and gives the stated equivalence for each prescribed divergent allowance.
The existence of a positive gap remains open.

Sheng Yin is the record author.
I was the delegated agent in a fresh isolated context and took no part in developing the proof.
The assignment supplied the fixed candidate, review questions and background identifying earlier adoptions.
I formed my initial findings from the mathematical bodies and applicable rules before consulting the selected input decisions, earlier findings or source assessments.
I then compared the relevant parts of R3109, R3110 and R1890 with the uses below.
The earlier layer and local change results explain the question.
The proof here needs no realization by twists or estimate for a perturbed matrix.

### The cycle, the coefficient bound and the rank

In cyclic order the individual coordinates follow the single cycle \(x_1,\ldots,x_G,y_1,\ldots,y_G\) with the minus sign on the return to \(x_1\).
The quarter turn and pair permutation preserve the alternating form, and the shear contributes the cancelling terms \(y^\top S^\top y'-y^\top S y'\).
For the determinant I checked the elimination in v4 with \(G\) pairs, which requires no divisibility of \(G\).
With \(y_1\) retained, the other rows give \(y_i=X^{1-i}y_1\), \(Xx_1=-y_G\) and \(Xx_{i+1}=x_i+(Sy)_i\) for \(i<G\).
The remaining expression \(Xy_1-x_G-(Sy)_G\) is
\[
 X^{1-2G}\left(X^{2G}+1-\sum_{a,h=1}^{G}S_{ah}X^{G+a-h}\right)y_1 .
\]
The \(2G-1\) pivots equal \(X\) and monicity fixes the sign, proving the polynomial identity including multiplicities.

For any admissible positive integer \(b\), degree forces \(G=gb\).
The possible positions for degree \(jb\) have \(h=a+G-jb\) and \(1\le a\le jb\), including the full diagonal at \(j=g\).
This gives \(|c_j|\le jb\).
The occupied columns of \(S\) are distinct coordinate vectors up to sign, so their number equals \(\operatorname{rank}S=\operatorname{rank}(M-J)\) by \(M-J=J(U(S)-I)\).
All exponents contributed by \(S\) lie strictly between the endpoints.
Summing the coefficient triangle inequalities gives the lower bound \(\Lambda(Q(X^b))=\Lambda(Q)\).
Conjugating both \(M\) and \(J\) preserves the rank of their difference and the characteristic polynomial, so the calculation in the initial signs suffices.

### Attainment, signs and singular values

The \(i_j\) increase strictly and the \(k_j\) decrease strictly, with \(k_{g-1}-i_{g-1}=9\).
This leaves \(a_*\) strictly between the two ranges.
Since \(q=4l+1\) and \(l\ge A\), every nonempty time list lies in \([l,2l-1]\).
At each time the selected labels are disjoint, and different times give different pairs.
For each \(j<g\) the two opposite entries have index differences \(\pm(G-jb)\), giving one term of sign \(-\operatorname{sgn}c_j\) at each of \(jb,2G-jb\) per selected time.
The diagonal contributes once per selected time at \(G\).
This proves (2) without cancellation, including \(S=0\) when all \(c_j\) vanish.
At each \(g\ge4\), the choice \(c_1=A\) and \(c_j=0\) for \(2\le j\le g\) forces \(b\ge A\) even without a bandwidth limit.
The least eligible power \(q\) gives \(b<81(4A+1)\le405A\) uniformly in \(g\), with the bandwidth limit.

Changing every \(y\) sign negates the form and \(S\), so conjugation preserves symplecticity and can make every occupied diagonal entry positive at once.
A simultaneous sign at both coordinates of one pair acts on \(S\) by the same row and column sign.
Each remaining negative edge can therefore be corrected separately at one endpoint.
Each individual coordinate sign enters twice around \(J\), preserving its sign product.
All these diagonal conjugations preserve the supports and absolute entries of both matrices, including their bandwidths.

Each occupied position \((a,h)\) contributes a block on \(x_a,y_h\) with rows \((1,\pm1),(0,1)\).
Even the transposed position for \(a\ne h\) uses two different coordinates.
There are \(k\) disjoint blocks and \(2G-2k\) untouched coordinates.
Negating the off-diagonal entries gives the inverse shear.
Left multiplication by \(J\) for \(M\) and right multiplication by \(J^{-1}\) for \(M^{-1}\) preserve the absolute entry bounds, the limit of two nonzero entries per row and per column and the count \(3k+2G-2k=2G+k\).
The Gram matrix of each block has characteristic polynomial \(T^2-3T+1\).
Thus the singular values in either direction are \(\varphi=(1+\sqrt5)/2,\varphi^{-1},1\) with multiplicities \(k,k,2G-2k\), unchanged under the orthogonal sign and order changes.
The sum of positive logarithms of eigenvalue moduli follows separately from the characteristic polynomial.

### The same spatial order in both directions

Before adding \(r\) to group one, the two interval lengths for each \(j<g\) sum to nine by the floor and ceiling increments.
The middle group has eight labels.
The group numbers rise to the central group and fall back to group one in cyclic label order, with \(r\) and \(1\) together.
Hence a transition from time \(4l\) to time zero uses bin zero on both sides within a group or the two facing bins in neighboring groups.
The rotation at the wrap stays within its moving pair.
All four runs for a label have length \(l\) and move monotonically by unit steps, since both exterior endpoints are in \(\{0,2l\}\).
Counting a junction only once gives at most four visits per bin per label and at most forty pairs per bin.
During every occupied time the labels coupled in a group share the same bin.
The shear and its inverse move support at most \(39\) pair slots, and the cycle and its inverse at most \(80\) across two consecutive bins.
Every nonzero product entry has an intermediate index, so the displacements add in either order.
Interleaving gives \(2(80+39)+1=239\) for both scalar bandwidths in one order, independently of \(q\).

### The gap and the order of the quantifiers

I used the total natural logarithm with Haar probability, counting every root and the leading coefficient.
After removal of zero roots, the centered Jensen formula adds the interior corrections to the logarithm of the absolute value of the remaining constant term, giving the root sum in Den09 U001.
The Hay59 boundary argument covers integrable logarithmic singularities on the circle.
Periodicity under \(X\mapsto X^b\) therefore gives \(m(Q(X^b))=m(Q)\), the asserted eigenvalue cost.
I used the recorded source inspections for these conventions and for Smyth's theorem, without a new audit of the original papers.

If the unrestricted positive gap fails, the minima through degree \(d\) drop strictly infinitely often toward zero.
The constant polynomial \(2\) gives a ceiling of \(\log 2\), under which the degree \(j\) coefficient bounds \(2\binom ji\) ensure attainment at every cutoff.
A strict drop below the ceiling forces exact degree, unit leading coefficient up to sign and no zero root.
The nonzero constant coefficient has absolute value at most \(\exp m(Q)<2\).
A proper factorization would give a lower degree factor of positive measure at most the minimum by additivity and nonnegativity.
For the resulting monic irreducible minimizers the hypotheses on page 169 of Smy71 hold eventually, since the roots exclude zero and one and the multiplicative measure tends to one from above.
Reciprocity and the absence of roots at \(1,-1\) give the prescribed form with \(2g\) tending to infinity.
This uses the strict record reduction through (9) and needs no condition on degrees of powers of the output.

For a root \(\alpha\) of such a record, a cube root \(\beta\) in \(\mathbb Q(\alpha)\) would be integral by \(Q(X^3)\) and generate the same field since \(\beta^3=\alpha\).
The embeddings give its minimal polynomial positive measure \(m(Q)/3\) at the same degree, contradicting minimality through that degree.
The cubic \(X^3-\alpha\) is therefore irreducible over that field.
Its root has relative norm \(\alpha\), so a cube expression upstairs would give one downstairs.
Each successive generator contains the preceding one as its cube and triples the absolute degree.
This exhausts the degree of \(Q(X^{3^j})\) for every \(j\), with no further minimality assumption.

Fix \(L\) tending to infinity before choosing the dilations.
For each record separately, \(k=\Lambda(Q)\) is finite and independent of \(q\).
Along powers of nine, \(9gq\) tends to infinity, so both \(q\ge4A+1\) and \(L(9gq)\ge k\) hold eventually without monotonicity.
The resulting \(b=9q\) is a power of three and the substitution preserves the coefficient sum.
These irreducible polynomials meet all the simultaneous restrictions with exact minimum rank and have positive measures tending to zero.
Conversely a gap for all nonzero integer polynomials applies to every positive measure in the restricted class.
The allowance may require dilation beyond the linear bound for representation alone.
The equivalence supplies neither a bounded rank assertion nor a decision of the unrestricted problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1017_v6.md#statement) | I checked the class, permitted conjugations, exact costs, uniformity and both implications for each fixed allowance. |
| [Finding](#finding) | [Coefficient bounds](../../claims/Yin_C_G1017_v6.md#lower) | I checked (3) and (4), the rank bound for every admissible dilation, the entry counts and the singular values. |
| [Finding](#finding) | [Placement](../../claims/Yin_C_G1017_v6.md#placement) | I checked all time lists, exponents, signs, attainment of (2) and the uniform upper bound on the least dilation. |
| [Finding](#finding) | [Spatial order](../../claims/Yin_C_G1017_v6.md#order) | I checked all group boundaries, bin visits, closing transitions and both products in the same order. |
| [Finding](#finding) | [Gap equivalence](../../claims/Yin_C_G1017_v6.md#equivalence) | I checked the power substitution and choice of dimension separately for each record, including equality in the rank bound. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1017_v6.md#origin) | I distinguished the earlier constructions from the inputs used in the proof. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and the meaning of a uniform gap for positive total measures. |
| [Finding](#finding) | [Earlier construction](../../claims/Yin_C_G1017_v4.md#statement) | I compared the polynomial conventions and interleaved bandwidth definition. |
| [Finding](#finding) | [Local change](../../claims/Yin_C_G1017_v5.md#statement) | I checked the motivating comparison only. |
| [Finding](#finding) | [Cyclic calculation](../../claims/Yin_C_G1017_v4.md#cycle) | I checked the determinant at arbitrary pair count and the label differences and group sizes at the chosen count. |
| [Finding](#finding) | [Linear order](../../claims/Yin_C_G1017_v4.md#line) | I checked the endpoint rules and occupancy estimate for every eligible copy count. |
| [Finding](#finding) | [Cubic tower](../../claims/Yin_C_G1017_v4.md#power) | I checked the initial same-degree contradiction, norm induction and absolute degree at every step. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, shrinking strict decreases, reciprocity, irreducibility and minimality through the record degree. |
| [Finding](#finding) | [Haar probability](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and the integrable circle average for the substitution. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities for the eigenvalue and cubic calculations. |
| [Finding](#finding) | [Boundary terms](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and its boundary convention after removal of zero roots. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked additivity and the unnormalized root product for the record selection. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold for the monic irreducible minimizers. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope of the published proof inspection on pages 169–175. |
| [Finding](#finding) | [Smyth qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the constant endpoint qualification leaves the theorem used here intact. |
| [Finding](#finding) | [C1017 v4 decision](../../claims/Yin_C_G1017_v4.md#decision-uniform-depth) | I compared the selected cycle, arrangement and cubic arguments with the uses in v6. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of (9) and the reciprocity inputs. |
| [Finding](#finding) | [R3109](Yin_R_G3109_v1.md#finding) | I compared its coverage of the v4 determinant, spatial order and power argument after my initial findings. |
| [Finding](#finding) | [R3110](Yin_R_G3110_v1.md#finding) | I compared its coverage of the v4 cycle, closing steps and norm induction after my initial findings. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared its coverage of (9) and the strict Smyth threshold after my initial findings. |
