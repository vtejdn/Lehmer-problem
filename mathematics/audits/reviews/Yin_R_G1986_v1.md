---
author: Yin
---

# Three congruent powers with arbitrary gaps in C933 v47

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T21:58 UTC I found the full [statement and argument of C933 v47](../../claims/Yin_C_G0933_v47.md#statement) mathematically supported, including (1)–(19) and the qualifications about minimizers, primes, boxes and records.
This covers every integer \(0<j<n\), including equal gaps and sequences with \(A/H\to0\), in all three rows.
It requires fixed \(\kappa>0\), \(n\ge d^{1+\kappa}\) tending to infinity and \(\rho=o(H)\), with no upper bound on \(M/H\).
The separated-block congruence forces all three values to vanish at sufficiently large degree.
The existence of a shrinking sequence of records remains open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, defense or earlier verdict supplied.
Before opening the candidate I verified the working SHA-256 `E0786BD1AABC1828CD9F41C7C26B59DA3C353A9C1C3759F6B2D90153C30F3EC4`.
I reviewed all 505 lines, 28,759 bytes, before any assessment append.
I received the scope, Task selection and fixed locator, read the applicable rules and Task materials, and checked the argument, necessary mathematical inputs and source statements before consulting earlier project findings.
The texts themselves identify prior checks and the assignment identified a parallel review of v46.
I checked the necessary proof of v46 independently on the 29,421 bytes preceding its assessment, SHA-256 `30E7DCBD36E65428C0F43D68E4EA4DC56D37158F5FB712AFA81D6300FD8CA259`.
I then compared the parallel finding R1985 and its bindings for that same input with my checks of the local, height and radical arguments.
The subsequent v46 decision selects R1985 and leaves the reviewed mathematical text byte-for-byte unchanged.
This finding makes no Claim assessment or Task completion decision.

### Heights and the two differences

The input includes the matrix of multiplication by \(\alpha\) in the power basis.
Its last column lists the negatives of the nonleading coefficients of \(P\).
On reciprocal perturbations of degree \(2g_0\) it recovers the \(g_0\) free coefficients, including the middle one.
The arithmetic input therefore has full rank in the sense of C910 v16.
No such recovery is inferred from a minimum or a count.

For a nonzero integral tuple, \(h([\mathbf a])+g\) is the archimedean mean of the log maximum, without truncation at one.
It is at most \(T\), and every nonzero entry has normalized log norm in \([0,T]\).
The coefficient estimate costs at most \(\log d+(d-1)h(\alpha)\) by evaluation, while the embedding norm costs nothing extra.
Both norms on nonzero tuples are at least one.
The mean for a power uses all embeddings with their multiplicities even when the degree drops.

Put \(\gamma=\kappa/(1+\kappa)\).
Rational units are torsion, so Voutier applies and yields \(H\ge 2n^\gamma/\log^3(3n)\), while \(\mu/H=d/n\le n^{-\gamma}\).
For \(E=K K_0\) with \(K_0\) fixed, write \(N=[E:\mathbb Q]\).
The spanning products with the integral basis of \(K_0\) give \(N\) independent integral columns.
The square of the absolute embedding determinant contains the square of their integral index as a factor.
The row bound and equal multiplicities over \(K\) therefore give
\[
 \delta_E\le\log N+2(d-1)h(\alpha)+O_{K_0}(1).
\]
Since \(N^{\kappa/4}\ll_{K_0,\kappa}n^{\gamma/4}\), the field cost is \(o(H)\) even at bounded degree or unbounded \(\mu\).
Also \(1+\log n+\mu=o(H)\).
For an extended ideal the orders and log norms above a prime introduce factors \(e\) and \(f\), respectively.
Summing \(ef\) preserves the normalized weight, while summing just \(f\) cannot increase the radical.
This uses every prime above the given one and requires no unramifiedness.

In a putative failure of (6) by \(\eta H\), \(T=O(H)\) and \(M-T\ge\eta H\).
A zero coordinate forces all entries into \(\mathfrak a\) by the unit congruences, whence \(T\ge M\).
With nonzero coordinates, endpoint equality forces \(T\ge h(UV)=H\).
If just one step is exact, the archimedean log maximum of that pair has mean \(L(a_1)+h_i\), since the ratio is a unit of height \(h_i\).
The other difference has excess at least \(M-\rho\).
The triple estimate of v45 bounds that excess above by \(L(a_1)+T+\varepsilon(H+T+\log 2)+o_\varepsilon(H)\).
Taking the upper limit on the \(H\)-scale before decreasing \(\varepsilon\) proves (7).
Only \(T=O(H)\) is needed here, so (7) also applies to the later minimizers.

With both differences nonzero the four terms sum to zero and their partial sums recover \(\mathbf w\).
Their common ideal has weight \(g\) since all coordinate multipliers are units.
Outside the primes of \(x_1x_2\), a charged prime has a positive endpoint order and the sum of the endpoint orders less the common minimum pays for it.
The product \(x_1x_2\) has excess at least \(2M-\rho\), since it belongs to \(\mathfrak a^2\) and its radical counts each shared prime just once.
At expanding embeddings the factor \(V\) in \(Vx_1\) pays for the factor of modulus \(|\sigma V|\) in the bound for \(x_2\).
At contracting embeddings one retains \(x_2\) and uses \(|\sigma U|\le1\).
Thus the product costs at most \(L_\infty+T+\log 2\).
The subtraction of \(g\) in the projective height cancels the subtraction in the radical bound.
This gives (8) off the exceptional locus, because height less radical is bounded above by \(\varepsilon\) times height plus the field cost.

The linear transformation to the first three terms is triangular with determinant one.
The pulled-back polynomial is nonzero and homogeneous.
Fixing \(2\varepsilon<3\eta\) makes (8) impossible eventually, using \(T\le H\) and \(3T\le2M-3\eta H\).
The locus is fixed before choosing any subsequence or geometric data.
A constant exceptional polynomial would leave no points.

### The fixed curve over varying fields

I checked the following chain in v46 for the map to the plane and the union of marks used in v47.
Over the fixed field, the minimum rule for Weil functions applies after subtracting the common divisor of the sections, since the residual supports have empty intersection.
It omits infinite terms at zeros of individual sections.
The minors against a fixed point of the closed embedding generate its maximal ideal in an affine chart, hence have minimum order one in its discrete valuation ring.
This identifies the nonnegative wedge proximities with point Weil functions up to the stated errors.
Coefficient normalizations and the archimedean norm change only add fixed local errors.
For \(w\mid v\) the bound scales by the local degree, grouping complex pairs, and vanishes off finitely many base places.
After division by the absolute field degree even sums of absolute errors over moving subsets are bounded.

For genus \(g_C\), put \(W=D D'-\deg(D')\phi^*\mathcal O(1)\) in additive notation.
It has degree zero.
Both \((g_C+1)\phi^*\mathcal O(1)\pm kW\) have degree at least \(g_C\) and admit effective representatives by Riemann–Roch.
Height additivity and the lower bounds for effective divisors give error at most \((g_C+1)\tau/k+O_k(1)\) in the degree comparison.
This includes the finite supports and allows \(\tau\) bounded.
One fixes \(k\) before taking limits.
For any one split mark the normalized sum over the chosen places is thus at most \(\tau+o(H)\) by nonnegativity.

The marked Belyi map can be fixed over the field of definition.
In the given construction the pair consisting of the maximal algebraic degree and the number of values attaining it decreases lexicographically in the polynomial steps.
For a rational value \(a/c\) outside the three distinguished values, the logarithmic derivative has numerator \(a-cz\).
The three orders \(a,c-a,-c\) have both signs, and the additional critical point maps to one.
Thus the remaining reduction decreases the number of values and keeps all branch values covered.
If \(b\) is the map degree and \(E_{\rm red}\) the reduced inverse image of the three points, the ramification divisor is the full inverse image less \(E_{\rm red}\) in characteristic zero.
Riemann–Hurwitz gives \(\deg E_{\rm red}=b+2-2g_C\).

The chart equations for this reduced divisor generate the maximal ideals at its points, including nonsplit closed points.
Homogenizing and multiplying by the chart coordinate leaves those ideals unchanged on the chart and does not add a common zero elsewhere, since the charts cover the curve.
The minimum of the resulting hyperplane functions on monomial coordinates is nonnegative and at finite places an integral multiple of the log prime norm in the evaluation field.
Away from finitely many base primes the comparison with the full pullback forces this minimum to be positive at every prime in the radical of \((x,-1,1-x)\), where \(x\) is the Belyi value outside the three fibers.
It therefore pays the entire truncated prime cost even at ramified primes.
Above the remaining fixed primes the normalized truncated sum is bounded by the residue-degree inequality.
Charging the moving finite set once and subtracting the mark proximities at all selected places, including infinity, gives v46 (10).

The equal-field triple inequality has no exception and the height of the triple dominates \(h(x)\), also where the finite order of \(x\) is negative.
Combining the radical bound and the degree comparisons gives the coefficient
\[
 2-2g_C+\frac{b\varepsilon}{1+\varepsilon}+\frac{2(g_C+1)}{k}
\]
as an upper bound for the coefficient of \(\tau\).
Points on those fibers outside the marks have bounded total proximity by the full height bound.
The map, marks and field of definition are fixed before choosing the triple parameters.
Taking limits first at fixed parameters gives the total bound \(2\tau+o(H)\) needed in (13), without uniformity in the curve or the degree \(b\).

### Removing the plane exception

The two differences from \(w_0\) generate the same ideal locally as those from \(w_1\).
Their minimum order pays at least the modulus order, and subtracting the minimum coordinate order costs at most \(g\) in total.
Hence \(Q_{\rm fin}\ge M-g\ge\eta H\).
This quantity is invariant under scaling and extension with the full set of primes above the support.
Each fixed projective point other than the diagonal has bounded total finite proximity in its field of definition.
The diagonal itself would force both differences to vanish.
Consequently one can take distinct points on one fixed reduced geometric component and discard any finite set of points.

The smooth projective model is geometrically integral and birational to that component over a fixed number field.
On the common open sets the inverse map lifts the points over the compositum with this field.
The finitely many omitted points cause no loss, and one fixed enlargement splits the marked divisors.
This justifies both the field estimate and counting all branches above a singular image point.
The map is nonconstant, its coordinate sections have no base point, and the nonzero values ensure that the five sections used for the degree bounds are nonzero.
Each zero divisor has degree \(D>0\).

The diagonal orders \(e_z\) are positive only where all three sections are equal and nonzero.
For \(\delta_z>0\) exactly one adjacent pair vanishes.
The diagonal orders sum to at most \(D\) by either difference divisor, and \(\sum_z\delta_z\le D\) by the divisor of \(s_1\).
At a point of positive loss the corresponding difference has order at least \(\delta_z\) in addition to its orders over the diagonal.
Thus \(\delta_z+E_*\le D\).
These arguments use orders on the smooth model throughout.

The finite comparison for the difference pair gives (11).
For the archimedean height difference the common finite parts cancel and centering at \(V\) changes the mean by zero.
For \(|\sigma\alpha|\ge1\) the centered denominator dominates the pair \(w_1,w_2\), and otherwise it dominates \(w_0,w_1\).
The two pair proximities are nonnegative and their common-zero divisors have disjoint support, so their sum bounds the possible loss with the coefficients \(\delta_z\) in (12).
The comparison is valid also at modulus one.
Here \(D\tau\le H+T\) and the extended set of finite places has radical weight at most \(\rho\).
Thus the preceding checks give (13) for this same set and the same points.

By (10) the two largest coefficients among the two disjoint lists sum to at most \(D\), including a mixed pair.
For \(c'\ge c''\) the total weighted loss is at most \((c'-c'')(\tau+o(H))+c''(2\tau+o(H))\).
A missing second coefficient contributes zero and empty support gives zero loss.
It follows that \(Q_{\rm fin}\le h([\mathbf a])+o(H)\).
Adding back \(g\) gives \(M\le T+o(H)\), contradicting the fixed saving.
This eliminates the exceptional locus for (6) without any lower bound on the smaller gap relative to \(n\).

### Minima, prime orders and counts

For a nonzero step difference, evaluation gives \(M\le L(x_i)\le T+h_i+\log 2\).
The two equalities define a line over \(K\) and fixing the shorter equality defines a plane, choosing either in a tie.
Their rational dimensions are \(d,2d\), and rational and real ranks of lattice vectors agree in integral coordinates.
Thus the thresholds at \(d+1,2d+1\) are at least \(M-B,M-A\) up to \(o(H)\).
Together with (6) and monotonicity these give all the lower levels in (1).

The difference map is onto by successive lifting and the row map is onto by the first coefficient.
Their indices are \([S:I]^2\) and \([S:I]\).
For the contracted ideal the loss from \(M\) is \(d^{-1}\log[O:R+J]\), bounded by the power-basis index term of v45 (5).
It vanishes in the other two rows.
The ambient covolume per component is one in coefficient coordinates or \(\exp(d\delta_K/2)\) in embedding coordinates with the complex pairs scaled by \(\sqrt 2\).
The inscribed cube in the Euclidean ball gives logarithmic cost \(O(d\log(2d))\) for the product bound.
The primal levels sum to \(2M\) in each of the three ranges and agree at both transitions.
The negative deviations total \(o(dH)\), so the upper bound on the signed sum gives the same bound on positive deviations.
The first block average then bounds the first minimum from above.
For equal gaps the middle interval reduces to one point, and the step \(n/2\) satisfies the growth condition eventually with any smaller positive exponent.

In the separated middle range a nonzero difference at the shorter step would require \(T\ge M-A-\log 2\), and equality at both steps would require \(T\ge H\).
Both bounds exceed \(b_1\) by at least \(\eta H/2-\log 2\).
In the lower range the margins for a zero entry, exactly one equality and two equalities are at least \(\eta H/3,\eta H/6-o(H),2\eta H/3\), respectively.
At \(I=S\) the single-entry example explains the need for the lower margin.
Above the last transition by \(\eta H\) each nonzero step difference would cost at least \(H+\eta H-\log 2\).
These estimates establish the assertions about all minimizers only at the stated separations.

The column is congruent to \(a_0(1,U,UV)\) modulo \(I\), so any row satisfying the linear congruence modulo \(\mathfrak a\) pairs into \(\mathfrak a\).
Every nonzero such product has normalized log norm at least \(M\) and at most \(T(\mathbf a)+T(\mathbf c)+\log 3\).
For fixed \(\xi>0\), (2) loses at most \(o(d)\) vectors through block \(4-t\) at the cutoff \(b_{4-t}+\xi H/3\).
The remaining number exceeds \((3-t)d\) eventually, including at bounded degree.
The same vectors must be annihilated by every row below the stated mean cutoff, leaving dimension at most \(t-1\) over \(K\).
This gives the mean bound at \(t=1\) and all three lower levels after (5).
They sum to \(M\), so the row index gives (3) by the same deviation argument.
For (4) the ideal of full prime powers with order at least \(k\) has \(M\le H+T+\log 3\), hence \(\rho\le M/k=o(H)\) for any diverging real threshold.
The fixed margin below \(A\) forces the lower level to be \(M/3\).
The empty product and an impossible margin when \(A=o(H)\) cause no exception.

For (18) put \(r_i=e^{u_0}/s_i\).
The independent vectors give at least \(\prod_i\max(1,r_i/m_0)\) distinct sums by the triangle inequality and the indicated integer coefficient ranges.
This costs at most \(m_0\log m_0\) in the logarithmic lower bound.
In Henk's upper estimate each rounded factor is at most \(4\max(1,r_i)\), so even with the prefactor the logarithmic error is \(O(m_0)\).
There is a notation qualification in Hen02.
Page 2 describes ceiling using a floor glyph.
I checked the proof of Theorem 1.5 on pp. 3–5.
Its divisibility construction (2.4) uses nonincreasing positive integers \(q_i\) and \(q_i>2/\lambda_i\).
The ordinary floors in v47 satisfy these requirements, including at integral ratios, and give the strict interior test on p. 5.
Either rounding convention gives the same logarithmic error in (18).

For \(S\) the log minima are nonnegative and sum to \(o(dH)\).
For \(\Gamma\) the positive part is one-Lipschitz, so (3) controls the counting error independently of \(t\), even under bounded shifts.
Subtracting a fiber representative bounds that fiber by the doubled kernel box.
Translating the original kernel box by one representative per image gives disjoint sets inside the doubled ambient box.
Thus the logarithm per degree is \(\sum_i\min(t,b'_i)+o(H)\).
The dual levels in order are three copies of \(M/3\), then \(A,(M-A)/2,(M-A)/2\), then \(A,B,M-H\) in the respective regimes.
In the first regime \(A\ge M/3\) and \(H\ge 2M/3\).
In the second \(H\ge(M+A)/2\).
These inequalities make the extra affine terms in (17) redundant where the levels coincide.
In the last regime the partial sums are \(A,H,M\), proving the formula throughout.
The injectivity margin absorbs the factor two in the difference radius.

### The block test and the original question

For \(n=2d^2\) one can take \(\kappa=1\).
The dyadic modulus has \(M=H+O(1)\) and radical weight at most \(\log 2\).
The length and digit bounds give \(T\le H/4+o(H)\), since \(\log n=o(H)\).
Reduction from \(qR\) to \(qO\) is sufficient.
A nonzero triple of values would require \(T\ge H/3-o(H)\), even if some entries vanish.
Distinct words with identical values do not supply a nonzero triple.

The coefficient bounds for multiplicative measure at most two ensure attainment at bounded degree, with the constant two available at the ceiling.
Failure of the full gap would force infinitely many strict decreases to zero.
Below \(\log 2\) a minimizer at a strict decrease is monic up to sign, has no zero root and has constant coefficient of modulus one.
Any proper factorization would yield a lower-degree positive competitor.
Smyth gives reciprocity eventually.
For a degree drop to \(L=\mathbb Q(\alpha^r)\), all extensions of each embedding of \(L\) give the same modulus on \(\alpha\).
For \(\zeta=N_{K/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\zeta)]m(\zeta)\), contradicting strict decrease even if the two measures agree.
Thus the invoked record reduction has the required scope.

One eligible record without witnesses anywhere in its prescribed window would negate the universal supply assertion in v45 (21), as noted in v46.
The negation of the proposed supply in v47 needs an actual shrinking sequence of strict records with an entire tail admitting no eligible triple with a nonzero value.
Such a sequence itself would disprove the uniform gap.
The exclusion proves the tail property on any such sequence.
It supplies neither the sequence nor the proposed infinitely many witnesses.
This leaves both alternatives of the unrestricted contract undecided.

### Sources and limits of reliance

I found the source evidence sufficient for these uses, with the Hen02 notation qualification above.
I accepted Ope26u, family 383, relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` only at the registered external scope.
All applications take the identity extension, relative ratio degree one and zero relative ramification charge.
The height and radical each have one absolute degree normalization.
For \(r=3\) the polynomial precedes \(u\) and the field, and for \(r=2\) it is one.
I made no Lean inspection, replay or independent audit of that external proof.

After forming my findings I compared the actual dependency decisions and review bindings.
The mathematical prefixes of v45 and v35 match the digests in R1978 and R1890.
I verified that omitting only the additional bounded-extension section of the rolling Ope26u unit reproduces the digest in R1812 and R1818.
The latter covers the equal-field statement for both arities.
R515 is self-review of the norm argument, also covered at the needed scope by R1890.
The only entry in `mathematics/erratum.md` at inspection concerned C147 v223 and affected none of these inputs.

Following R1985 I checked Voj11 (1.1) on p. 116 against pp. 117–118.
With the ordinary positive index the printed exponent there would give \(p\) for the finite norm of \(p\) over \(\mathbb Q\).
The convention actually used in v46 gives \(p^{-1}\), consistent with the product formula and the computation before (2.2).
Thus this sign discrepancy does not affect the local weights.
I checked the Voj11 height and Weil function rules, the marked map and the vF99 construction against their cited passages.
I checked the model and Riemann–Roch hypotheses in The26b and the [local ring](https://stacks.math.columbia.edu/tag/0B8Y), [degree](https://stacks.math.columbia.edu/tag/0AYQ) and [ramification](https://stacks.math.columbia.edu/tag/0C1B) formulas at the indicated scopes.
I used the remaining standard inputs at statement and applicability depth, with the specific source checks below.
No general source-proof audit, result for growing arity or uniform estimate for varying curves is asserted.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v47.md#statement) | Unit, indices, norms, ideal weights, radical condition and uniformity for all gaps. |
| [Finding](#finding) | [Primal assertions](../../claims/Yin_C_G0933_v47.md#minima) | All levels and regimes of (1)–(2), transitions, equal gaps and separated minimizers. |
| [Finding](#finding) | [Row assertions](../../claims/Yin_C_G0933_v47.md#dual) | Theorem 2, the mean bound, (3) and the uniform large-order assertion (4). |
| [Finding](#finding) | [Arithmetic proof](../../claims/Yin_C_G0933_v47.md#inputs) | Estimates (5)–(8), all zero and equality cases, composita, arities and fixed exceptional equation. |
| [Finding](#finding) | [Exceptional curves](../../claims/Yin_C_G0933_v47.md#geometry) | Inequality (9), normalized extension, distinct lifts and The26b, [§33.44](https://stacks.math.columbia.edu/tag/0AYQ), Lemmas 33.44.9 and 33.44.12 on section divisors. |
| [Finding](#finding) | [Local orders](../../claims/Yin_C_G0933_v47.md#orders) | All branches, multiplicities and disjoint supports in (10), finite minimum (11) and centered loss (12). |
| [Finding](#finding) | [Weighted sum](../../claims/Yin_C_G0933_v47.md#balance) | Moving places, individual and total limits in (13), two largest orders in (14) and contradiction proving (6). |
| [Finding](#finding) | [Primal proof](../../claims/Yin_C_G0933_v47.md#primal) | Nonzero differences (15), dimensions, indices, deviations, first minimum and all separation margins. |
| [Finding](#finding) | [Row proof](../../claims/Yin_C_G0933_v47.md#pairing) | Ideal pairing (16), complementary dimensions, mean version, deviations and full high-order factors. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0933_v47.md#count) | Both bounds in (18), fibers, all box radii, affine terms of (17) and injectivity. |
| [Finding](#finding) | [Record test](../../claims/Yin_C_G0933_v47.md#records) | All of (19), uniform digit extension, supply, exact negation and recovery of the original coefficients. |
| [Finding](#finding) | [Input scope](../../claims/Yin_C_G0933_v47.md#origin) | Provenance and roles of the single step, four summands and fixed-curve argument only. |
| [Finding](#finding) | [v45 conventions](../../claims/Yin_C_G0933_v45.md#statement) | Unit, height, integer exponent and power-degree conventions. |
| [Finding](#finding) | [Ideal costs](../../claims/Yin_C_G0933_v45.md#weights) | Prime order, absolute norm and monotonicity of excess. |
| [Finding](#finding) | [Three rows](../../claims/Yin_C_G0933_v45.md#lattices) | Rings, moduli, norms, normalized index and comparison with equal steps. |
| [Finding](#finding) | [Projective terms](../../claims/Yin_C_G0933_v45.md#proof) | Common ideal, height, radical and extension by all primes. |
| [Finding](#finding) | [Field estimates](../../claims/Yin_C_G0933_v45.md#field) | Equations (4)–(6), determinant and power-basis index, uniform field and logarithmic errors. |
| [Finding](#finding) | [Moving pair](../../claims/Yin_C_G0933_v45.md#difference) | Pointwise bound (7), triple estimate (8) and equality cost. |
| [Finding](#finding) | [Index estimates](../../claims/Yin_C_G0933_v45.md#index) | Equations (10)–(11) only, including contraction, embedding volume and product of minima. |
| [Finding](#finding) | [Single radical](../../claims/Yin_C_G0933_v45.md#progressions) | Calculation of (14) for two steps, with the unequal multipliers checked in v47. |
| [Finding](#finding) | [v45 supply](../../claims/Yin_C_G0933_v45.md#records) | Universal and sequence quantifiers for (21), for comparison only. |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selected proof and R1978 for the preceding inputs. |
| [Finding](#finding) | [v46 dependence](../../claims/Yin_C_G0933_v46.md#provenance) | Use of the equal-field theorem directly without any v45 congruence premise. |
| [Finding](#finding) | [v46 estimate](../../claims/Yin_C_G0933_v46.md#statement) | Equations (1)–(3), fixed smooth curve and marks, moving field and places, arbitrary image height of order at most H. |
| [Finding](#finding) | [v46 proof](../../claims/Yin_C_G0933_v46.md#proof) | Chain to the estimates used in v47, including the fixed field, divisor orders and order of limits. |
| [Finding](#finding) | [Local errors](../../claims/Yin_C_G0933_v46.md#normalization) | Embedding multiplicities, field normalization and (4) for sums over arbitrary subsets. |
| [Finding](#finding) | [Point and section functions](../../claims/Yin_C_G0933_v46.md#proximity) | Signs, scaling, nonnegativity and norm choices for finite and infinite places. |
| [Finding](#finding) | [Common divisors](../../claims/Yin_C_G0933_v46.md#local) | Equation (5) for both pairs, unsplit reduced divisor, The26b [Tag 0B8Y](https://stacks.math.columbia.edu/tag/0B8Y) and order one for minors. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0933_v46.md#fibers) | Orders of pulled-back ideals on separate branches above a plane point. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0933_v46.md#heights) | Riemann–Roch with both signs in (6), individual heights and (7), including bounded heights. |
| [Finding](#finding) | [Marked map](../../claims/Yin_C_G0933_v46.md#belyi) | Field of definition, reduction steps, three fibers and (8) by The26b [§53.12](https://stacks.math.columbia.edu/tag/0C1B) in characteristic zero. |
| [Finding](#finding) | [Reduced divisor](../../claims/Yin_C_G0933_v46.md#radical) | Integral local multiples, nonsplit points, bad primes, ramification and moving-set subtraction in (9)–(10). |
| [Finding](#finding) | [Triple transfer](../../claims/Yin_C_G0933_v46.md#abc) | Equal-field triple, (11), points in the three fibers and fixed-parameter limits for (1)–(3). |
| [Finding](#finding) | [v46 source scope](../../claims/Yin_C_G0933_v46.md#inputs) | Accepted height and curve inputs and limits of reliance on the external theorem. |
| [Finding](#finding) | [v46 limits](../../claims/Yin_C_G0933_v46.md#limits) | Fixed geometric data and the distinction between the single-record obstruction and a shrinking sequence. |
| [Finding](#finding) | [v46 selection](../../claims/Yin_C_G0933_v46.md#decision-proximity-on-a-fixed-curve) | Subsequent selection of the unchanged proof and R1985 at the scope used here. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree attainment, strict decreases, reciprocity, units, all powers and the converse. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Degree record reduction (9) and R1890 only. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equal moduli with full embedding multiplicities and the lower-degree competitor in (17)–(19). |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Norm part of the selected argument and relationship of R515. |
| [Finding](#finding) | [Observation domain](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal degree, irreducibility and preservation of degree under powers. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Space of reciprocal perturbations and rank of the full coefficient data only. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the observation problem and R1668. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicity, power heights and normalization. |
| [Finding](#finding) | [Prime convention](../literature/BGH21/Yin_U001.md#normalization) | Integer orders, residue degrees and absolute prime norms. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 on p. 4, valid for every nontorsion unit of degree at least two. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Existing inspection and endpoint qualification for the 1971 theorem. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict bound for the reciprocal conclusion, applied to nonzero roots other than one. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision of relative Theorem B. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Registered equal-field results only. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Formula (1), identity extension, triples and four terms, order of quantifiers and field cost. |
| [Finding](#finding) | [Absolute height and radical](../literature/Ope26u/Yin_U001.md#normalization) | Formula (2), fractions, all embeddings, finite minimum and truncated unequal orders. |
| [Finding](#finding) | [External acceptance](../literature/Ope26u/Yin_U001.md#evidence) | Inspection limits of U001 for the stated revision, without a new code check. |
| [Finding](#finding) | [Degree formula](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for finite separable extensions, local degrees and normalized costs. |
| [Finding](#finding) | [Curve theorems](../literature/The26b/Yin_U006.md#the26b-u006) | General statements of Theorem 53.2.6, Lemmas 53.2.8 and 53.5.2, applied over perfect number fields. |
| [Finding](#finding) | [Curve editions](../literature/The26b/readme.md#curves-and-finite-lattices) | Snapshots of §§53.2 and 53.5, including extension and finiteness of the maps. |
| [Finding](#finding) | [Successive minima](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3 and the Euclidean product estimate in the real span. |
| [Finding](#finding) | [Henk edition](../literature/Hen02/readme.md#edition) | Seven-page preprint and its numbering for Theorems 1.3 and 1.5. |
| [Finding](#finding) | [Vojta edition](../literature/Voj11/readme.md#edition) | Author copy and its separate page numbering. |
| [Finding](#finding) | [Belyi construction edition](../literature/vF99/readme.md#edition) | Journal edition of §6.3 and printed page mapping. |
| [Finding](#finding) | [Silverman edition](../literature/Sil24/readme.md#edition) | 2024 course notes, §4 as comparison only. |
| [Finding](#finding) | [Earlier application](../literature/The26b/Yin_U006.md#accepted-curve-lattice-inputs) | The earlier finite-field application has separate hypotheses. |
| [Finding](#finding) | [Hadamard](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, original p. 257, applied to the transpose of the embedding matrix. |
| [Finding](#finding) | [Lattice conventions](../../literature/pdf/Hen02--arxiv-v1.pdf#page=1) | Definition 1.1 and the full-dimensional symmetric body. |
| [Finding](#finding) | [Product and notation](../../literature/pdf/Hen02--arxiv-v1.pdf#page=2) | Theorem 1.3 and the rounding terminology below Conjecture 1.4. |
| [Finding](#finding) | [Count upper bound](../../literature/pdf/Hen02--arxiv-v1.pdf#page=3) | Theorem 1.5 for dimension at least two and the proof on pp. 3–5 through the strict interior test. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 on principal and multiplicative norms. |
| [Finding](#finding) | [Ideal extension](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 on prime and extended ideals. |
| [Finding](#finding) | [Ideal index](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 for additive indices in rings of integers. |
| [Finding](#finding) | [Positive norm](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 for the absolute principal norm. |
| [Finding](#finding) | [Degree sum](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Remark 15.113.6, separable extensions including the complete case. |
| [Finding](#finding) | [Extension](../../literature/pdf/The26b/0BXX--20261105.html#0BXZ) | Lemma 53.2.2 on rational maps from a normal curve to a proper target. |
| [Finding](#finding) | [Finiteness](../../literature/pdf/The26b/0BXX--20261105.html#0CCL) | Lemma 53.2.4 for a nonconstant map from the proper integral curve. |
| [Finding](#finding) | [Projective model](../../literature/pdf/The26b/0BXX--20261105.html#0BY1) | Theorem 53.2.6 for the function field of the chosen component. |
| [Finding](#finding) | [Smoothness](../../literature/pdf/The26b/0BXX--20261105.html#0BY3) | Lemma 53.2.8 over the perfect field of definition. |
| [Finding](#finding) | [Riemann–Roch](../../literature/pdf/The26b/0B5B--20261105.html#0BS6) | Lemma 53.5.2, Euler characteristic and effective representatives. |
| [Finding](#finding) | [Finite sign](../../literature/pdf/Voj11--author.pdf#page=4) | Formula (1.1) on p. 116 compared with the subsequent norm convention. |
| [Finding](#finding) | [Local weights](../../literature/pdf/Voj11--author.pdf#page=5) | Author pp. 117–118, extension and normalization. |
| [Finding](#finding) | [Hyperplanes](../../literature/pdf/Voj11--author.pdf#page=22) | Definition 7.9 and formula (7.9.1) with fixed coefficients. |
| [Finding](#finding) | [Local constants](../../literature/pdf/Voj11--author.pdf#page=28) | Definition 8.5 and Theorem 8.8 on complete varieties, pp. 140–141. |
| [Finding](#finding) | [Minimum rule](../../literature/pdf/Voj11--author.pdf#page=29) | Lemma 8.9 for effective residual divisors with no common point. |
| [Finding](#finding) | [Extension of errors](../../literature/pdf/Voj11--author.pdf#page=30) | Definition 8.11 and (8.12)–(8.13) over all places of the evaluation field. |
| [Finding](#finding) | [Global normalization](../../literature/pdf/Voj11--author.pdf#page=31) | Definition 9.1 and (9.2), division by the base degree to obtain absolute heights. |
| [Finding](#finding) | [Divisor heights](../../literature/pdf/Voj11--author.pdf#page=32) | Definitions 9.4 and 9.6, Proposition 9.5 and Theorem 9.7 on pp. 144–145. |
| [Finding](#finding) | [Belyi theorem](../../literature/pdf/Voj11--author.pdf#page=107) | Theorem 31.1 for a marked smooth projective curve over a number field. |
| [Finding](#finding) | [Rational postcompositions](../../literature/pdf/vF99.pdf#page=16) | Theorem 6.1 and its construction on pp. 60–61, with the fixed-field adaptation in v46. |
| [Finding](#finding) | [Absolute height](../../literature/pdf/Sil24.pdf#page=13) | Definitions 4.1 and 4.4–4.5, Propositions 4.3 and 4.6 on pp. 13–14. |
| [Finding](#finding) | [Ratio comparison](../../literature/pdf/Sil24.pdf#page=21) | Exercise 4.C, distinguished from the uniform additive estimate proved in v46. |
| [Finding](#finding) | [R1985](Yin_R_G1985_v1.md#finding) | Parallel independent coverage of v46 (1)–(11) and the finite sign qualification, examined after my own findings. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent v45 check at the listed arithmetic and lattice scopes, including the exception retained there. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent verification of the strict record and norm argument only. |
| [Finding](#finding) | [R1890 record calculation](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment, descent, strictness and power degrees. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the relative norm argument in C231. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation space and rank convention. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent comparison at the equal-field unit triple scope. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent comparison of the two arities, exceptional polynomial, fractions and normalization. |
| [Finding](#finding) | [Individual selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active question only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted alternatives and logical scope of the record test. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain the original arithmetic data. |
| [Finding](#finding) | [Periodic quotients](../../strategies/Yin_S_G0004.md#periodic-lifts) | Context of the question only. |
