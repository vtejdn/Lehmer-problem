---
author: Yin
---

# Independent review of the finite test for congruent cyclotomic corrections

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T18:21 UTC I found the full [statement of C934 v10](../../claims/Yin_C_G0934_v10.md#statement) and its proof supported, including the example and the application to powers.
Modulo four the listed candidates exhaust the reduced pairs and still require the count test.
For \(e\ge3\), existence is equivalent to the uncorrected count bound.
The example separates the two thresholds for general input pairs.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue or proposer defenses.
I received the task, scope, checks requested and fixed input, and verified the 13,860-byte working file against SHA-256 `31BE11FCE9C0F82455D3722375311284DBF5578672EF54DACDB2FC1043FF7F87` before inspecting it.
I read the current rules, contracts and allocation, then the mathematical text, its necessary arguments and source statements.
I formed my initial findings before consulting prior project review conclusions and their bindings.
The assignment identified R1943 as a separate review of v9.
I checked the required implication directly on the 15,495-byte v9 input with SHA-256 `C7610A73823C8C88ED745A251969BA43E9884E6C93E81E0C118483B6DB353EC3` without relying on a verdict from R1943.
Both digests identify the mathematics before assessment appends.
No local mathematics erratum file was present when I checked these inputs.

### Binary precision

Cancellation preserves equal degrees and subtracts identical counts.
The common monic divisor is integral and its lift divides both products.
Each of its roots therefore lifts to roots of unity.
A common root of the reduced lifts would be nonzero and would give a common trace.
Monicity makes cancellation valid even over the residue ring, including cancellation of \(S\) in the corrected congruence when \(S\equiv T\bmod 2^e\).
In the lift of a difference at fixed degree \(l\), the highest surviving term of index \(i\) contributes its coefficient at \(X^{l+i}\).
Thus the lift detects congruence in both directions, and the denominator with constant one is a unit in the series ring.

For odd \(n\), the roots whose \(2^b\)-th powers have order \(n\) have exactly the orders \(2^j n\) with \(0\le j\le b\).
Simplicity and the constant-one convention give the product identity even for \(n=1\).
Reduction and division give the weights \(1,1,2,4,\ldots\) in (3).
After clearing denominators the distinct odd parts cannot cancel against each other, since they divide a common squarefree \(1-X^m\) for odd \(m\) as disjoint nonconstant factors.
This proves both directions of (3).
The vector of \(L_{n,a}\) has weighted sum zero and final entry \(-1\), so descending elimination is integral, terminates and gives unique coordinates.

In the divisor expansion, \(m=2^{a-1}h\) with \(h\) odd determines \(a\).
At a fixed level with an odd coordinate, taking \(h\) largest with \(d_{h,a}\) odd leaves an odd exponent of \(J_m\), since all proper multiples contribute evenly.
Modulo four, \((1+2A)^k=1+2kA\) also for negative integers \(k\).
Here \(A=-X^m/(1+X^m)\), so the least \(m\) with odd exponent survives at degree \(m\) after subtraction of one and division by two.
If the nonzero coordinates have minimum binary valuation \(s\), the product is the \(2^s\)-th power of a product with this first odd contribution.
Each squaring raises the valuation by exactly one because \(1+2^{b-1}f\) has unit constant term even at \(b=1\).
This gives exact valuation \(s+1\) and proves (4), with the all-zero array giving one at every precision.

### Multiplicities, signs and finiteness

A trace determines the unordered inverse pair of lifts and hence its order.
At an interior correcting trace the map is unramified and the originals have no jump, so the signed lift multiplicity is a jump between values in \([-1,1]\).
At \(-2\) the preceding value is zero.
At \(2\) the value is zero since both originals have \(g-1\) roots below two and both corrections have exhausted the same degree.
Thus each endpoint jump has size at most one despite the excluded right endpoint in (1).
The identities \(X(X+X^{-1}\mp2)=(X\mp1)^2\) double these multiplicities, giving \(|r_{n,a}|\le2\) everywhere.

Divisibility of the coordinates implies divisibility of the \(r_{n,a}\) by \(2^{e-1}\), which forces their vanishing for \(e\ge3\).
For \(e=2\), the last nonzero entry at level \(a\) has magnitude two and (3) forces \(a\ge1\).
The preceding weights sum to \(1+\sum_{j=1}^{a-1}2^{j-1}=2^{a-1}\).
Cancellation requires every preceding entry to equal \(2\epsilon_n\) and the last to equal \(-2\epsilon_n\), also for \(a=1\).
Conversely these coordinates give \(L_{n,a}^{2\epsilon_n}\) and satisfy (4).
Both sides of \(L_{n,a}\) have degree \(2^{a-1}\varphi(n)\) before squaring.
The squares remove the sign of \(1-X\) and make the degrees even.
The order sets are disjoint across odd parts and across the two sides.
A reduced fraction with constant terms one fixes both products uniquely.
Successively removing their outer reciprocal terms down to the middle gives unique monic integral trace polynomials, which must be coprime.

The angular coordinate reverses trace order.
Across the first two open angular gaps the original differences are respectively zero and a constant of magnitude one, also when \(g=2\).
The correction has constant parity in the interior, possibly odd because of \(-2\).
On one gap the corrected difference is therefore even and identically zero.
Coprimality precludes any hidden common jump there.
Every occurring order \(m>2\) thus misses that same interval of length \(u>\Delta\) in its primitive grid.

Counting multiples in an open interval costs at most one per squarefree divisor, including integral endpoints.
Hence \(u\varphi(m)\le2^{\omega(m)}\).
In \(\varphi(m)/(2^{\omega(m)}\sqrt m)\) the smallest factors at \(2,3,5\) are \(1/(2\sqrt2),1/\sqrt3,2/\sqrt5\), with product \(1/\sqrt{30}\).
Larger exponents only increase them and every prime at least seven contributes at least one.
Thus \(\Delta\sqrt{m/30}<1\) for each such \(m\), and the cutoff \(30/\Delta^2\) also includes orders one and two.
Both gaps have positive length, so refining rational grids eventually exhibits an interval inside each gap by algebraic comparisons.
Any positive rational smaller than both exhibited lengths works as \(\Delta\).
Only finitely many odd parts, levels and signs remain, including the empty choice.
Exact ordering with multiplicity suffices since the counts are right continuous and constant between successive roots.
One must include \(-2\) and test changes strictly below \(2\).
Common padding has no such order restriction.

### Threshold example

I expanded the two cubics and obtained \(S-T=-40y-8\).
Exact substitution at the respective five arguments gives \((-13,1,-11,-143,1)\) and \((-3,5,-1,-31,5)\).
The three disjoint open unit intervals for each cubic exhaust its degree and exclude rational roots by monicity.
An interior root has an exterior conjugate, impossible for a torsion trace.
The discriminant \(y^2-4\) is negative at an interior real embedding, so adjoining a lift doubles the cubic degree.
Each sextic has one exterior positive root, its inverse and four circle roots.
The larger exterior trace belongs to \(S\).
The interior labels in increasing order are \(S,S,T,T\), giving successive differences \(0,1,2,1,0\).
The pair \(y-2,y+2\) contributes \(-1\) throughout \([-2,2)\), with quotient \(L_{1,1}^2\) and coefficient difference \(-4\).
The empty pair fails, so modulo eight there is no solution.
The example uses different minima.

### The power corollary

In v9 the Salem minimum has degree \(2g\ge4\) and every positive power of \(\lambda\) retains full degree.
Thus each powered minimum is reciprocal and irreducible.
Their monic trace polynomials are integral by triangular subtraction and irreducible because any factorization lifts.
All interior traces are simple and nontorsion, and the strictly increasing exterior traces distinguish the minima and preclude a common trace.
For squaring, each new coefficient is the square of the old one plus twice an integral polynomial in the coefficients.
This follows from the elementary symmetric functions under reduction modulo two.
The initial congruence modulo two gains a digit at each iteration, since inputs congruent modulo \(2^s\) for \(s\ge1\) have squares congruent modulo \(2^{s+1}\).
Thus the full pairs \((4,2)\) and \((8,4)\) give congruences modulo four and eight respectively, also after passing to traces.

I checked the part of v9 giving (9) for the corrected pair.
Write \(\widehat S=S_4C\), \(\widehat T=S_2D\) and \(\widehat S^+=(y^2-4)\widehat S\).
In v9 (4) the added endpoints shift the difference by one on the half-open interval.
Below it the count is zero, and from two onwards it takes the successive values two, one and two because the exterior root of \(\widehat T\) comes first.
At ties the individual changes can stay between zero and two by moving inward at either boundary.
The two colors then each finish with one excess arrival.
The interleaving residues in (8) are positive in strict order by matching sign counts and sum to one at infinity.
Perturbation in merged order and compactness of the weight simplex give the weak case after clearing denominators, including single arrivals.
Using both inverse coordinates with squared entry \(w_i/2\) makes the columns orthonormal on disjoint supports even at endpoints.
Averaging the two fractions gives the numerator \(X^{-1}-X\), so the determinant of the compression is \((y^2-4)\widehat T(y)/\widehat S^+(y)=\widehat T(y)/\widehat S(y)\).
In (7) the skew term has zero trace and \(\det(I-O)=2(1-c)\).
Consequently (5) has coefficient \((1-X^2)^2(B_{\widehat T}-B_{\widehat S})/4\) multiplying \(2-z-z^{-1}\), integral by the corrected congruence.

For unit \(z\), the exterior power of the rotation is unitary and that of the diagonal has norm the largest product of the selected number of moduli.
Triangularization puts the product of the expanding eigenvalues on the corresponding exterior diagonal, including the empty product.
Jensen and logarithmic integrability therefore give \(m(F)\le m(B_{\widehat S})=4\log\lambda\), since all extra factors have measure one.
If this last logarithmic measure were below \(\gamma=\log(11/4)/12\), then \(m(F)<\log\theta_0\) by \(\theta_0>6/5\) and \((6/5)^{12}>11/4\).
The fixed-polynomial specializations in v1 separate the support and avoid every bounded nonzero relation eventually.
Lawton's limit and Smyth's strict bound, treating the root one separately, give the signed reversal by a fixed pairing on a subsequence.
The extreme angle exponents force zero angle shift, so for nonzero \(H\) the ratio \(f=2+B_{\widehat S^+}/H\) is real on the circle wherever defined.

For \(H\ne0\) the quadratic in the angle gives \(m(H)+h(f)=m(F)\), retaining the leading coefficient.
In v1 (5) at \(p=11\), a nonzero cleared difference would have logarithmic measure at least \(\log 11\) by coefficient divisibility and at most \(\log4+12m(F)<\log11\).
The identity case forces \(11h(f)=h(f)\).
For a reduced denominator \(V_0\), monicity forces \(V_0^{11}\mid V_0(X^{11})\).
The extreme exponents force a constant quotient, and a second term would survive in the power at a weight skipped by substitution.
The remaining coefficient is a unit since \(m(V_0)<\log2\).
Thus \(f\) is integral Laurent and bounded by two everywhere by continuity.
It is nonconstant since \(H(0)=0\) and \(B_{\widehat S^+}(0)=1\).
At highest exponent \(k\), the alternating average on the \(2k\)-th roots equals twice the nonzero integral leading coefficient.
Equality in the bound forces the alternating values and hence \(f=\pm(X^k+X^{-k})\) by the degree bound.
Solving gives v9 (2) and (3), so evaluation at \(z=1,-1\) changes only torsion factors.
For \(H=0\) the evaluations agree outright.
Both possibilities contradict the distinct exterior roots.
This verifies \(4\log\lambda\ge\gamma\), or \(\log\lambda\ge\log(11/4)/48\), without excluding equality.

### Evidence and limits

I found the mathematical inputs adequately sourced at the scopes below.
I used the recorded source inspections at statement and applicability level without a new audit of the originals.
R1932's digest matches the first 18,666 bytes of C934 v1.
The present pre-assessment text of C926 v1 did not reproduce R1491's earlier digest.
Its full file matches the revision identified in R1828, and I checked the needed diagonal exterior norm directly.
The count in C901 v541 supplies a precedent for inclusion-exclusion, with the explicit constant checked here.

At 2026-12-15T18:24 UTC I compared the subsequently available [R1943](Yin_R_G1943_v1.md#finding) with my own check of the same v9 bytes.
Its coverage of (4)–(9) agrees with the implication used here.
Its attribution qualification concerns the positive leading coefficients in the interlacing comparison.
The sign restriction belongs to the later common-interlacing statements, while Definition 3.1 itself uses weak inequalities.
All the polynomials in the residue argument are monic.
R1943 identifies the exterior product bound as Weyl's inequality and records the Bozkurt, Tam and Yan reference, which I also found absent from the bibliography.
That registration remains outstanding at this inspection and has no effect on the direct exterior power proof.
The review of v9 is limited to the implication used in v10.
This mathematical review makes no Claim or Task decision and includes no proof-assistant verification.

For the fourth and second powers, failure means that for every admissible congruent pair there is some \(y\in[-2,2)\) with absolute corrected difference at least two.
By reduction this is equivalent to failure of every enumerated candidate.
The implication in (9) gives no converse from failure to \(\log\lambda<\log(11/4)/48\).
For the eighth and fourth powers modulo eight, the original count inequality itself is necessary and sufficient.
The test uses the full coefficient data and ordered spectra, and the order bound depends on the input gaps.
It proves neither universal success nor the existence of arbitrarily small positive total measures.
Excluding these corrections on an input leaves both alternatives of the unrestricted Lehmer problem undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C934 v10 statement](../../claims/Yin_C_G0934_v10.md#statement) | All input hypotheses, definition (1), corrected congruence, rational gap choice, both directions of (2), higher precision and reduced scope. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0934_v10.md#arithmetic) | Cancellation, coprime lifts, triangular comparison, series units, odd orders, (3) and uniqueness of the signed coordinates. |
| [Finding](#finding) | [Binary precision](../../claims/Yin_C_G0934_v10.md#precision) | Both implications of (4) for all finite signed arrays, divisor expansion, odd exponents, squaring and zero array. |
| [Finding](#finding) | [Order groups](../../claims/Yin_C_G0934_v10.md#orders) | Interior and endpoint multiplicity bounds, sharp threshold, forced signs, degrees, inverse lift and coprimality. |
| [Finding](#finding) | [Free interval](../../claims/Yin_C_G0934_v10.md#parity) | Both parities, angular orientation, open interval error, constant 30, small orders and exact finite decision. |
| [Finding](#finding) | [Two cubics](../../claims/Yin_C_G0934_v10.md#example) | Difference, signs, all real roots, irreducibility, degree-six Salem lifts, signed correction and impossibility modulo eight. |
| [Finding](#finding) | [Power application](../../claims/Yin_C_G0934_v10.md#scope) | Both powered pairs, success implication, exact failure, comparison claims and lack of an unrestricted conclusion. |
| [Finding](#finding) | [Cyclotomic convention](../literature/Bel17/Yin_U001.md#bel17-u001) | Bell, pp. 3 and 6–7, primitive roots, degree, integrality, irreducibility and divisor product with the order-one sign normalized locally. |
| [Finding](#finding) | [Finite inversion](../../literature/pdf/Bel17--author-2017.pdf#page=2) | Bell, 12 April 2017, pp. 1–3, divisor inversion, totient and Lemma 1 through R1753. |
| [Finding](#finding) | [R1753](Yin_R_G1753_v1.md#finding) | Recorded Bell passages for finite inversion and factorization only. |
| [Finding](#finding) | [Primitive labels](../../claims/Yin_C_G0901_v541.md#one-conductor) | Inclusion-exclusion for a primitive grid in angular coordinates only. |
| [Finding](#finding) | [Conductor selection](../../claims/Yin_C_G0901_v541.md#decision-actual-three-norm-concentration-reviewed) | Selection of the preceding count and its review only. |
| [Finding](#finding) | [R562 v1723](Yin_R_G0562_v1723.md#finding) | Prior primitive-label error up to an absolute factor, without importing a numerical constant. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Formula (3) with prime two and exponents two and four on the complete powered lists. |
| [Finding](#finding) | [Power selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of (3) and its coefficient input only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Iteration including repeated residues at two, without any boundedness hypothesis. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient polynomials, initial reduction and one digit gained by squaring. |
| [Finding](#finding) | [Contraction selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Coefficient calculation and its review only. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Coefficient contraction for arbitrary multiplicities, including characteristic two. |
| [Finding](#finding) | [Initial reduction](../../claims/Yin_C_G0904_v239.md#frobenius) | First digit under powering on the polynomial side with full multiplicities. |
| [Finding](#finding) | [First digit selection](../../claims/Yin_C_G0904_v239.md#decision-simultaneous-frobenius-observations-adopted) | Selection of the initial coefficient argument only. |
| [Finding](#finding) | [R562 v1960](Yin_R_G0562_v1960.md#finding) | Integral power operations and first congruence only. |
| [Finding](#finding) | [Symmetric polynomials](../../literature/pdf/Mil22.pdf#page=110) | Milne, Theorem 5.36, printed p. 100, symmetric integral coefficient maps and compatibility with reduction through R1881. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Recorded Mil22 inspection for the universal symmetric polynomial step only. |
| [Finding](#finding) | [C934 v9 powers](../../claims/Yin_C_G0934_v9.md#powers) | Full-degree Salem assumption, powered trace hypotheses, corrected ordering, total measure and (9). |
| [Finding](#finding) | [C934 v9 trace lists](../../claims/Yin_C_G0934_v9.md#trace) | Conditions (4)–(6) with added endpoints, congruence and distinct nontorsion parts. |
| [Finding](#finding) | [C934 v9 statement](../../claims/Yin_C_G0934_v9.md#statement) | Integral rotation, total measure, threshold and the necessary direction of (2)–(3). |
| [Finding](#finding) | [C934 v9 compression](../../claims/Yin_C_G0934_v9.md#plane) | Formula (7), determinant coefficients, unitary rotation and expanding product bound in (1). |
| [Finding](#finding) | [C934 v9 classification](../../claims/Yin_C_G0934_v9.md#classification) | Reciprocity, real ratio, scalar estimate and alternating samples forcing torsion changes only. |
| [Finding](#finding) | [C934 v9 inverse](../../claims/Yin_C_G0934_v9.md#inverse) | Ties, coloring, (8) and its limit, inverse coordinates, determinant, integrality and evaluation at both signs. |
| [Finding](#finding) | [C934 v9 provenance](../../claims/Yin_C_G0934_v9.md#origin) | Interlacing comparison only, with the construction checked locally. |
| [Finding](#finding) | [R1943](Yin_R_G1943_v1.md#finding) | Later comparison of the independent check of the same v9 power corollary, its proof and its attribution limits. |
| [Finding](#finding) | [Strict residue precedent](../literature/MS05/Yin_U001.md#ms05-circular-interlacing) | Location of Lemma 4 only, with the exact strict case identified in R1943 and the weak case checked directly. |
| [Finding](#finding) | [Strict partial fractions](../../literature/pdf/MS05.pdf#page=3) | Lemma 4 through R1943, before the limiting argument allowing ties. |
| [Finding](#finding) | [Exterior norm](../../claims/Yin_C_G0926_v1.md#statement) | Exterior operator norm in singular bases including degree zero, applied directly to a complex diagonal times a unitary. |
| [Finding](#finding) | [Norm selection](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Location of prior evidence for this norm convention only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Historical singular-basis calculation only, without assuming byte identity. |
| [Finding](#finding) | [R1491 source correction](Yin_R_G1491_v1.md#source-recheck) | The saturation correction is outside the exterior norm calculation. |
| [Finding](#finding) | [R1828](Yin_R_G1828_v1.md#finding) | Current C926 v1 digest and singular-value convention only. |
| [Finding](#finding) | [C934 v1 conventions](../../claims/Yin_C_G0934_v1.md#statement) | Laurent involution and full Haar logarithmic measure. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_G0934_v1.md#pencil) | Distinguishing the scalar constant from the smaller matrix constant only. |
| [Finding](#finding) | [Scalar estimate](../../claims/Yin_C_G0934_v1.md#scalar) | Integrable logarithms, reciprocal quadratics, trace recurrence, cleared divisibility and (5) with prime eleven. |
| [Finding](#finding) | [Rational identity](../../claims/Yin_C_G0934_v1.md#identity) | Reduced denominator divisibility, support and content, then continuity. |
| [Finding](#finding) | [Reciprocity](../../claims/Yin_C_G0934_v1.md#reciprocity) | Signed monomial reversal for the fixed two-variable polynomial below the strict Smyth threshold. |
| [Finding](#finding) | [Scalar selection](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Selection of the three preceding arguments with the external inputs used here. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Prior independent coverage of integrability, scalar lemma, identity and reciprocity with the source checks used below. |
| [Finding](#finding) | [Jensen](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure, leading coefficient and unit-circle zeros. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) after removing powers at zero. |
| [Finding](#finding) | [Root product](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Multiplicities, products and total logarithmic normalization. |
| [Finding](#finding) | [Torus convention](../literature/BM05/Yin_U001.md#bm05-u001) | Normalized product Haar measure in (1–1). |
| [Finding](#finding) | [Quadratic fibers](../literature/BM05/Yin_U001.md#source-quadratic-families) | Real reciprocal quadratic contribution through Jensen, retaining the leading factor. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative logarithmic parts on finite product spaces through R1932. |
| [Finding](#finding) | [Trace normalization](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | DLMF 18.5.1 for the first-kind polynomial rescaled to the trace variable. |
| [Finding](#finding) | [Primitive factors](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, monic factors and unique factorization before localization through R1932. |
| [Finding](#finding) | [Polynomial ring](../../literature/pdf/Hun74.pdf#page=190) | Theorem 6.14 over the integers at the same recorded scope. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169, monic irreducibles below the strict threshold excluding roots zero and one. |
| [Finding](#finding) | [Lawton](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14, printed p. 12, positive limiting measure for a fixed nonzero Laurent polynomial with shortest relation tending to infinity. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Bibliographic identification and the outstanding Bozkurt, Tam and Yan entry reported in R1943. |
| [Finding](#finding) | [Original pairing](../../claims/Yin_C_G0917_v10.md#ordering) | Comparison with consecutive disjoint pairs before corrections. |
| [Finding](#finding) | [Pairing selection](../../claims/Yin_C_G0917_v10.md#decision-dyadic-real-trace-ordering) | Selection of the uncorrected ordering comparison only. |
| [Finding](#finding) | [R1229](Yin_R_G1229_v1.md#finding) | Simplicity, disjointness and pairing convention only. |
| [Finding](#finding) | [Centered discrepancy](../../claims/Yin_C_G0904_v187.md#statement) | Comparison with free signed cyclotomic products and centered arc counts only. |
| [Finding](#finding) | [Discrepancy selection](../../claims/Yin_C_G0904_v187.md#decision-inverse-lorentz-comparison-adopted) | Selection of the comparison and its review only. |
| [Finding](#finding) | [R562 v1888](Yin_R_G0562_v1888.md#finding) | Scope of unconstrained torsion padding in that comparison only. |
| [Finding](#finding) | [Observation domain](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal input and degree preservation in the allocation restriction only. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Rank-deficient rational affine observations as a scope check only. |
| [Finding](#finding) | [Observation selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the rank comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Scope of the rank obstruction only. |
| [Finding](#finding) | [Selected task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives for the total measure. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identity of the selected joint contract only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC matrix question and full arithmetic observation only. |
