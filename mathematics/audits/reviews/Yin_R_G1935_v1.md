---
author: Yin
---

# Independent review of the logarithmic radius gap for integer moments in C917 v224

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T17:45 UTC I found that the full [statement](../../claims/Yin_C_G0917_v224.md#statement), including the example and both classes of polynomial applications, follows under the stated hypotheses.
For each fixed finite \(V>0\) the gap for \(G=\sum_j\log|\alpha_j|\) is uniform over all nonempty finite lists of distinct visible expanding bases, with no upper bound on their count and no lower bound on angular separation or individual nonzero weight magnitude.
The two variation bounds and integrality at every positive index are essential to the argument.
It gives no numerical value of \(\delta(V)\) and makes no assertion for infinite expanding lists.

I reviewed this for Sheng Yin in a separate agent context outside proof development, with no proposer dialogue, author defense or participation in a repair.
Before inspecting the candidate I verified its working-file SHA-256 as F05099BE027CFEE195B8976E5212B0092C32A72E3BF1A641C455ADC1B15498DC.
This identifies the text before any assessment append.
I received the task scope, fixed input and requested checks, read the governing rules and task boundaries, then inspected the full candidate, the necessary mathematical arguments and the source statements.
I formed my first findings before reading the dependency verdicts.
I then compared the selected decisions and the actual findings and bindings in R1445, R1428 and R1429, checked the primary passages specified below and compared R1917 only for the trace polynomial convention.
I found no local erratum affecting these inputs.

### The common measure and the first crossing

Poisson averaging preserves the nonnegative moments, including the mass, by the absolutely convergent geometric expansions at each interior point and the point mass convention on the boundary.
Integration of the measurable probability kernel against a finite complex measure is controlled by its variation.
Reflecting the variation \(|\eta|\) of the resulting circle measure in (4) has the correct orientation because \(z^{m-k}=z^m\bar z^k\) on the circle.
The finite product is analytic beyond the closed disk for each input, has boundary modulus one and has constant term \(e^{-2G}\).
The circle mean therefore gives (2) independently of the number of zeros.

For \(mt\le1\) the factor \(\alpha^m\) multiplying the Poisson average of the Fejér mean at \(b=\alpha^{-1}\) has modulus at most \(e\).
For \(mt>1\) both \(U(b)\) and \(U'(b)\) vanish for \(U=BP\).
The \(k=m\) weight is zero and subtracting the remaining tail leaves \(+(l/m)b^l\) at \(k=m+l\), retaining the complex phase.
The absolute kernel divided by the Poisson density is \(1/(2m\sinh t)\le1/2\).
Taylor approximation and summation are at fixed input and length, so no common radius of analyticity or uniform convergence as \(b\) approaches the boundary is needed.
All lengths use the same positive \(\sigma\) of mass at most \(S\).

On the largest circle the normalized Cesàro mean square tends to the sum of squared coefficient moduli for that input.
The smaller radii and disk term vanish after normalization and distinct phases kill the mixed terms.
This supplies a finite crossing even for nearly cancelling phases.
Uniform divergence of its index \(N\) follows separately from \(\|T_m\|\le V+Ve^{mG}\) at bounded \(m\).
For \(N>1\) the shifted test reduces to \((1-1/N)T_{N-1}\).
Removing the constant of \(B\) costs at most \(2R\), giving \(|a_N|\le4S+4R\) once \(B(0)\ge1/2\).
Removing the constant of a general unit test costs at most another \(2R\), as required in (5).

### Signed integer descriptions

For \(b=\lfloor m/2\rfloor\) reversal bounds the dilated polynomial by \(u^{-b/m}\|Q\|_\infty\), and \(\int_0^1u^{-b/m}\,du\le2\) even when \(m\) is even.
This inverts every retained Fejér weight, through \(k=b\) inclusive.
The independent phase in the convex hull makes its real support function exactly \(\|Q\|_\infty\).
The resulting finite atomic approximation is simultaneous in all coordinates.
After weighting by \(z^m\) and reflecting, the exponent at index \(n\) is \(m-n\).
Multiplication of this measure by \(z^y\) then gives the signed indices \(j\) for the desired \(a_{y+j}\), preserving the variation bound.
The budget \(\lceil2H\rceil\) fixes one \(K\) before the choice of approximation error \(1/(2K)<1/K\).
All \(2KL+1\) samples lie in the available interval.
This uses neither an integer zeroth moment of the original sequence nor positivity or symmetry of the translated data.

I checked the signed part of C147 v183 through its finite formulation and integer data on the cut.
Strict error on a finite window leaves room for atomic approximation of all four positive parts of a complex measure.
The two-sorted schemes are first order, so absence of a provable numeral for the signed assertion would permit a countermodel at each standard numeral by completeness.
Any finite set of lower bounds on a new constant could then be met, giving one countermodel at an infinite parameter by compactness, as in Mar10, Theorems 2.2 and 2.4.
On the external cut all differences of a finite tuple lie in one standard multiple of \(L\).
The integer entries are standard by boundedness.
Standard parts of the four Gram forms preserve positivity first on rational complex vectors and then on all vectors by density.

The group is discrete abelian and hence locally compact, and every component function is continuous.
Tao09, §4, Theorem 57 gives positive representing measures on its compact dual, each with mass at most the integer budget.
Their signed complex sum has variation at most four times that budget.
This meets San20, §12, (12.2) and Corollary 12.4, without any countability condition.
Integer coefficients with finite \(\ell^1\) norm have finite support.
The level sets thus belong to the coset ring.
Sch70, Lemma 1.2 and Daw22, Theorem 3.2 give the needed reverse description of generating cosets by finitely many translates of those level sets.
Two-sided translates reduce to ordinary translates here.
Consequently the subgroups obtained by intersection and translation have internal representatives on the cut.
On each enlarged window every pair and its difference are still in the cut, giving simultaneous internal difference closure.
Internal induction with the least positive representative gives precisely divisibility on the window, while a zero subgroup gives a singleton.
The standard finite list has total period and offset cost bounded by a standard multiple of \(L\), so the required agreement fits inside the nonstandard window.
This verifies the uniform signed conclusion used here.
R1445 covers this argument and R1428 and R1429 cover the earlier group interface in C147 v174.
The positive specialization, rational germ and Pisot applications play no part.

### Moving the progression and controlling the endpoints

The central interval has the required \(KL_0\) margins even after rounding.
After passage to a subsequence, periods comparable to \(N\) or larger and singletons affect only boundedly many central points.
A failure of (7) would give \(D\to\infty\) and \(L=\lfloor D/(128K)\rfloor\to\infty\).
For \(D/4\le y\le N-D/4\), \(y\ge3KL\) gives \(y-KL\ge\lceil(y+KL)/2\rceil\), and \(y+KL\le N\).
Each selected dyadic piece lies in \([D,N-D]\) and requires only boundedly many intervals of diameter at most \(L\).
Thus the divergent count persists on an interval of length \(M\to\infty\) with at most \(2K\) terms for the residual.

After removing bounded exceptions and identically cancelling groups, a least period \(p\) has group least common multiple \(Q=O(p)=o(M)\) by the bounded mutual indices.
On a nonzero class modulo \(Q\), a different group's period \(q\ge p\) restricts to at most one class of period \(q/\gcd(q,Q)\).
A bounded subsequence of this quotient would force \(q\) to divide a bounded multiple of \(p\), bounding both mutual indices.
Thus the other terms affect a vanishing fraction, including the rounding error of at most one point per class.
The progression has \(M/Q+O(1)\to\infty\) terms.

Moving by one step at a time keeps its first point in the permitted range and its span at most \(L\).
Since \(Q=o(L)\) and \(L\le\lfloor N/(256K)\rfloor\), the last translate lies wholly inside the central interval.
On every chosen sequence of translates one can fix the bounded integer coefficients and pass to fixed offsets for bounded restricted periods.
Diverging periods and singletons have zero limiting density.
Every limiting nonzero proportion therefore comes from a finite periodic pattern and is rational.
Consecutive translates share all but one term, while the initial and final proportions tend to one and zero, respectively.
The change per step is at most the reciprocal of the progression length, forcing the first proportion below \(1/\sqrt2\) to tend to that irrational number.
This proves the uniform dyadic count without multiplying an error by the number of translates.

The inverse moments in (8) select \(n\equiv v_j\bmod p_j\), giving (9) with the stated sign.
On the right, at most \(2A\) spacings between \(D/2\) and the chosen occupied point cover length at least \(D/2\).
Thinning the occupied dyadic exponents by a fixed modulus retains arbitrarily many if their count diverges.
The largest spacing is at least \(D/(4A)\), whereas the previous selected index is strictly below \(D/(4A)\) by the factor greater than \(8A\) between scales.
Thus even the left endpoint of the half-open gap (10) is unoccupied.
The recursion multiplies squared norm by \(1+1/s\) because its two columns are orthogonal with that squared length.
The constant coefficient of \(Q_j\) stays one, and all frequencies added to \(P_j\) below \(k_j\) lie in (10).
Thus \(P_s\) is analytic with norm at most \(\sqrt e\) and its pairing is at least \(\sqrt s/2\) by integrality and \(k_j<N/2\).
This contradicts (9).
The index zero costs at most one more exception.
On the left \(\sum_{D\le m}2D/m\le4\) over dyadic \(D\), so (11) controls both the weighted absolute sum and the squared norm uniformly in \(m\).

### The sum over all period scales

The size groups in (12) use ratios of periods, independently of the earlier divisibility grouping.
Their number is bounded by the fixed \(K\).
For a nonempty list every quantity in the maximum defining \(C\) tends to zero, so rounding down the inverse square root satisfies all of (13).
In particular \(m=4Cp\le N\) and every larger group has periods exceeding \(m\) eventually.
An empty list already has zero variation.

For grids of orders \(a,b\), the ratio map has \(\gcd(a,b)\) preimages per value, so the noncoincident close-pair count is at most \(uab/\pi\) even below the mesh size.
At radius \(4\rho_i\) this costs \(O(p/\sqrt C)\) pairs within the group.
Against a smaller size \(q\) the larger deletion radius \(4/(\sqrt C q)\) still costs \(O(p/\sqrt C)\) such pairs, plus \(O(q)\) coincidences.
The maximal combined mass \(O(1/p)\) makes all these losses vanish.
Coincident atoms within the group were combined first.
Bounded periods cause no exception to the estimate.
The surviving arcs are disjoint across groups and avoid every smaller grid, including its deleted points.

The shifted kernels in (14) have frequencies from \(l+1\) to \(3l-1\) and coefficient bound \(O(p/l)=O(1/C)\).
At most one peak can be close, and summing the other peaks costs \(O((l\rho_i)^{-2})=O(1/C)\).
Outside \(U_i\), averaging within distance \(\rho_i/2\) keeps every peak at least that far away.
The remaining Fejér mass is \(O((m\rho_i)^{-1})=o(1)\).
The same estimates apply at a retained center with its own peak removed.
This gives the leading constant one in (15) and hence two in (16), uniformly even for atomic \(\sigma\).

Smaller periods are controlled with \(B\) left in the test by (9) and the exclusion of their grids.
Each current congruence hits at most \(1+4C\) indices, and each larger one hits at most one.
Together with (11) this proves (18) even with overlaps.
Coefficient orthogonality costs only \(O(\sqrt C)\|B-1\|_2\|P\|_\infty=O(\sqrt{CG})\) when removing \(B\) from this remaining part.
The \(O(1/C)\) coefficient bound then makes the contribution of the residual and larger periods tend to zero by their bounded weighted absolute sum.
At each surviving center the paired frequencies about \(m/2\) have mean multiplier \(1/2\), and the peak has unit height.
After multiplication by \(x^{-m}\), the choice of \(\gamma_x\) gives \(\gamma_x x^{-m/2}D_i(\{x\})=|D_i(\{x\})|\).
All discarded masses and cross terms cost \(o(1)\) by the provisional \(K^2\) bound and the uniform estimates.
Thus \(\|D_i\|_{\rm TV}/2\le2\sigma(U_i)+o(1)\).
Summing over the fixed number of groups charges at most \(4S+o(1)\) in total variation.

At \(N\) the three terms cost at most \(2S\), \(8S+o(1)\) and \(O(\sqrt G)\) uniformly over the unit ball of tests.
The last bound uses (11) with squared weights dominated by \(n/N\).
Hence \(10S+o(1)<20S+1\) contradicts the crossing.
All constants from subsequences, offsets and period comparisons enter vanishing errors only.
No growth restriction on the number of angles enters this step.

### Applications and scope of the obstruction

Merging equal bases cannot increase the absolute weight sum.
The inverse terms are disk atoms of cost at most \(V\), so the paired case uses \(2V\) and needs a surviving outgoing coefficient.
In the example the negative of the average of the \(k\) Poisson probabilities cancels the inverse moments even at zero.
Root orthogonality leaves \(2^{n/k}\) on multiples of \(k\) and zero elsewhere, with total logarithmic radius \(\log 2\) despite the shrinking maximum.

For monic \(P\), each visible distinct expanding root contributes at least once to the total logarithmic measure.
Monic division and interpolation at the distinct roots give the claimed integral top coefficient, also in degree one.
Coprimality makes every diagonal weight in the Hankel factorization nonzero.
The Vandermonde matrix on the distinct nodes uses exponents starting at zero and is invertible even with a zero node.
The availability of \(a_0\) allows this full matrix in the factorization.
The \(d\) recurrence equations therefore recover every lower coefficient at the given degree.
Invisible roots can be missed, for example when \(H_0\) vanishes on a factor.

The complementary idempotents give a direct sum of ranges and each has positive integral trace equal to its rank.
Thus some coordinate detects any chosen expanding factor even for oblique projections.
Orthogonality supplies the variation bound with \(V=q\), with integrality still required separately.
For \(P_0\) the visible weights and disk contribution each cost at most \(V\).
One can also apply the theorem with budget \(2V\) directly.
For \(P_1\) induction gives \(D_n(z+z^{-1})=z^n+z^{-n}\), including \(D_0=2\).
The recurrence gives integer coefficients, so \(q(D_n(A))_{ii}\) is an integer linear combination of the integral entries \(q(A^j)_{ii}\) from (19).
Different eigenvalues have disjoint lifts and the double roots at \(\pm1\) count twice in the disk.
The combined cost is at most \(2V\).
All diagonal data with known \(q,d\) give the traces, whose formal series determines the determinant with constant coefficient one.
Reversal at degree \(d\) retains the zero multiplicity.
This checks full recovery in the stated cases without inferring recovery from a single coordinate or integrality of a determinant from the moment bound.

For fixed \(V\), failure of the moment criterion for a monic polynomial means that every nonempty choice of distinct expanding roots with nonzero weights and a disk measure satisfying the two bounds fails integrality at some positive index.
Along any hypothetical sequence of monic integer polynomials with positive total logarithmic Mahler measures tending to zero, this failure must hold eventually for each fixed \(V\).
The claim does not produce a bounded realization for arbitrary inputs.
Failure of that mechanism establishes neither a shrinking sequence of integer polynomials nor a gap for the unrestricted contract.

### Source assessment

I accept the necessary external statements at the indicated applicability scope.
I checked Mar10 pp. 16–17, Tao09 Theorem 57, San20 arXiv v5 pp. 50–52, Sch70 p. 805 and Daw22 local p. 4 against the selected passages and source records.
The representation uses the positive character convention on the dual and the Fourier–Stieltjes norm of the signed sum, with no transfer of the finite-group theorem to an infinite group.
I used the existing source checks for the other conventions in the bindings.
I did not re-audit the external proofs.

[Fou79, pp. 211–214](https://projecteuclid.org/journals/arkiv-for-matematik/volume-17/issue-1-2/On-a-theorem-of-Paley-and-the-Littlewood-conjecture/10.1007/BF02385468.pdf#page=13) also records the squared-norm identity and the sign distinction in the polynomial recursion on pp. 211–212.
Page 213 discusses coefficients following gaps, while Theorem 6 estimates the opposite endpoints.
[Fou14, arXiv v2, pp. 4–5](https://arxiv.org/pdf/1407.1458v2#page=4) imposes positive-frequency vanishing off a strongly lacunary set in Theorem 3.1 and uses the half-open intervals in Remark 3.3.
The candidate proves its finite estimate directly without imposing that stronger vanishing condition on \(r\) or extending it to a measure with infinitely many gaps.
These passages support attribution only.
I found no unresolved source premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v224 statement](../../claims/Yin_C_G0917_v224.md#statement) | Full quantifiers of (1), merging, reciprocal terms, example and limits of uniformity. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_G0917_v224.md#proof) | Contradiction sequence, order of choices and complete proof through (1). |
| [Finding](#finding) | [Common measure](../../claims/Yin_C_G0917_v224.md#kernel) | Poisson averaging, reflection, squared product, both truncation regimes and (2)–(4). |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0917_v224.md#crossing) | Existence, divergence, (5), simultaneous approximation and the exact signed window with its budget. |
| [Finding](#finding) | [Sliding](../../claims/Yin_C_G0917_v224.md#sliding) | Floors, fixed central expression (6), progression selection, translation and both halves of (7). |
| [Finding](#finding) | [Endpoint estimates](../../claims/Yin_C_G0917_v224.md#exceptions) | Inverse moments, thinning, inclusive gap boundary, finite analytic recursion and uniform weighted bounds (8)–(11). |
| [Finding](#finding) | [Period groups](../../claims/Yin_C_G0917_v224.md#scales) | Size subsequences, (12)–(13), choice of integer scales, pair counts, coincidences and discarded variation. |
| [Finding](#finding) | [Localized tests](../../claims/Yin_C_G0917_v224.md#localization) | Frequency support, peak and tail constants, (14)–(18), smaller and larger periods, phase and summation in (12). |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0917_v224.md#conclusion) | Uniformity over the test ball, vanishing errors, empty sum and contradiction to the fixed threshold. |
| [Finding](#finding) | [Polynomial realizations](../../claims/Yin_C_G0917_v224.md#realizations) | Monic total measure, multiplicities and surviving expanding roots. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0917_v224.md#interpolation) | Integral remainder, variation, squarefreeness, Hankel recovery at fixed degree and invisible roots. |
| [Finding](#finding) | [Matrix constructions](../../claims/Yin_C_G0917_v224.md#matrix) | Both determinants, (19), oblique idempotents, repeated lifts, recovery and separate integrality requirement. |
| [Finding](#finding) | [Sources and limits](../../claims/Yin_C_G0917_v224.md#sources) | Actual dependencies and comparison scope, including the Fou79 and Fou14 passages identified above. |
| [Finding](#finding) | [C147 v183 signed statement](../../claims/Yin_C_G0147_v183.md#form) | Uniform existence of K for all lengths, strict tolerance, term and coefficient bounds and exact agreement on the shorter window. |
| [Finding](#finding) | [Finite formulation](../../claims/Yin_C_G0147_v183.md#search) | Complex lists, strict atomic approximation, first-order interpretation and uniform numeral for the signed case. |
| [Finding](#finding) | [Integer data](../../claims/Yin_C_G0147_v183.md#integer) | Standard parts, finite Gram tests, external group, internal closure, sizes and exact agreement for signed data. |
| [Finding](#finding) | [C147 v183 decision](../../claims/Yin_C_G0147_v183.md#decision-computable-moment-descriptions) | Selected signed proof and evidence only. |
| [Finding](#finding) | [C147 v174 local group](../../claims/Yin_C_G0147_v174.md#local-group) | Integer Fourier transforms, trace of translates, intersection and local divisibility argument. |
| [Finding](#finding) | [C147 v174 decision](../../claims/Yin_C_G0147_v174.md#decision-bounded-norm-pisot-gap) | Selection of the local group argument and its evidence only. |
| [Finding](#finding) | [R1445](Yin_R_G1445_v1.md#finding) | Independent signed-window coverage of v183 and the interface with v174. |
| [Finding](#finding) | [R1428](Yin_R_G1428_v1.md#finding) | Independent v174 coverage of representation, translate recovery and simultaneous closure. |
| [Finding](#finding) | [R1429](Yin_R_G1429_v1.md#finding) | Second independent v174 check of the discrete group, translate theorem and bounded-window arithmetic. |
| [Finding](#finding) | [Mar10](../literature/Mar10/Yin_U001.md#logic) | Theorems 2.2 and 2.4 for first-order schemes with an additional constant. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#positive-definite-attribution) | Checked the retained HTML directly for §4, Theorem 57, on continuous positive definite functions on arbitrary locally compact abelian groups. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#fourier-stieltjes) | Published statement record and the general discrete-group application of §12, (12.2) and Corollary 12.4. |
| [Finding](#finding) | [San20 v5](../literature/San20/readme.md#arxiv-v5) | Direct comparison with the retained preprint, pp. 50–52, for the norm and integer coset representation. |
| [Finding](#finding) | [Sch70](../literature/Sch70/Yin_U001.md#translate-algebra) | Lemma 1.2 on p. 805 for cosets inside the translate algebra. |
| [Finding](#finding) | [Daw22](../literature/Daw22/Yin_U001.md#internal-subgroups) | Definition 3.1 and Theorem 3.2 on p. 4, specialized to abelian translates. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Finite Blaschke factor convention only. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk probability and harmonic polynomial reproduction as attribution for the direct calculation. |
| [Finding](#finding) | [Sil12](../literature/Sil12/Yin_U001.md#sil12-u001) | Triangular Fejér weights with J equal to the kernel length minus one when the length exceeds one, for normalization only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable total logarithmic root formula with leading scalar and multiplicities. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 at distinct complex nodes, attribution only. |
| [Finding](#finding) | [C917 v209 moments](../../claims/Yin_C_G0917_v209.md#moments) | Initial values and symmetric Laurent recurrence only, checked directly. |
| [Finding](#finding) | [C917 v209 decision](../../claims/Yin_C_G0917_v209.md#decision-weighted-path) | Locator of the moment argument and its review, without use of the path theorem. |
| [Finding](#finding) | [R1917](Yin_R_G1917_v1.md#finding) | Independent check of the first-kind normalization in v209 only. |
| [Finding](#finding) | [C43 v2](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26 DLMF 18.5.1 and the normalization of the two reciprocal powers. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Power sums through the known degree, Problem 7(a), as attribution for formal coefficient recovery. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the deficient rational linear observation comparison only. |
| [Finding](#finding) | [C904 v205](../../claims/Yin_C_G0904_v205.md#statement) | Quantitative full-orbit comparison in (1) only. |
| [Finding](#finding) | [C904 v237](../../claims/Yin_C_G0904_v237.md#test) | Endpoint weighting as motivation only. |
| [Finding](#finding) | [C904 v234](../../claims/Yin_C_G0904_v234.md#poisson) | Poisson truncation comparison only. |
| [Finding](#finding) | [C917 v221](../../claims/Yin_C_G0917_v221.md#statement) | Positive real rate distributions and maximum-rate comparison only. |
| [Finding](#finding) | [C917 v221 spectral weights](../../claims/Yin_C_G0917_v221.md#spectral) | Orthogonal weight comparison only. |
| [Finding](#finding) | [C904 v199](../../claims/Yin_C_G0904_v199.md#statement) | Signed real-rate comparison only. |
| [Finding](#finding) | [C904 v200](../../claims/Yin_C_G0904_v200.md#statement) | Angular cost comparison only. |
| [Finding](#finding) | [C147 v188](../../claims/Yin_C_G0147_v188.md#bound) | Bounded-count comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active objective and limit of this review. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Polynomial normalization and completion alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted quantifiers for comparison, without a completion finding. |
| [Finding](#finding) | [S1 allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 scope of full arithmetic observation and control of both contributions, for context only. |
