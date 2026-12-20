---
author: Yin
---

# Conductor representatives and two simultaneous dyadic values in C147 v231

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-20T17:55 UTC I found all three estimates, the additional conclusions about representatives and the conditional implication for strict records in [C147 v231](../../claims/Yin_C_G0147_v231.md#statement) mathematically supported.
I found no gap in the proof or unresolved source issue affecting these claims.
The existence of the stated subsequences with small costs remains open.
This finding makes no adoption or Task completion decision.

I reviewed the entire supplied working file for Yin as a separate agent outside proof development, with no role in a repair.
Its SHA-256 was 5D01A9B029C5E6E3DB8401A67963E211CD1B8DB5FA618385B1181CFA0DF39ED1 before any later decision append.
I read the assignment, applicable rules, Task requirements, candidate and necessary mathematical passages without proposer dialogue or prior review conclusions.
After forming my initial findings I checked the relevant source records, selected decisions and prior findings at the scopes bound below.
I treated the strategy reference as provenance and used no strategy material.

### The three inputs to the estimates

Every conjugate of a powered generator occurs once since the degree stays \(d\).
Inversion pairs the conjugates without fixed points, giving even degree, constant coefficient one and reciprocal minima.
The total logarithmic Mahler measure scales by \(2^h\), so positivity separates all the minimal polynomials.
Clearing Laurent powers costs nothing on the probability circle, and isolated zeros, including common zeros, give integrable logarithms.

In v225 take \(p=2\), level \(h\) and required multiplicity \(q\).
For the signed orders \(a_i\) of \(U/V\) along the tower one has \(a_h\ge q\) and \(\sum_i|a_i|\le q\mathcal D\).
Writing \(R=U/V\) in this calculation, the orders of \(R(z)/R(z^2)\) are \(a_i-a_{i+1}\) since the roots are nonzero.
The positive parts on the tail sum to at least \(q\), and the earlier negative parts weighted by \(i+1\) sum to at least \(q(h+1-\mathcal D)_+\) by telescoping.
This includes the empty earlier range at \(h=0\).
The resulting coprime rows have resultant logarithm at least \(dq^2(h+1-\mathcal D)_+\log 2\).
Their degree sum is at most \(3qd\mathcal D\) and their pair height at most \(2q\mathcal H\), since primitive cancellation subtracts nonnegative measure.
The Sylvester estimate applies even for a constant second row and gives the coefficient six in v225, (2), hence (7) on division by six.
Thus both the product inequality and the cost infimum allow common factors in the original rows and excess multiplicity in \(U\).

For (8) the full root-squaring map fixes integer coefficient vectors modulo two and raises a positive congruence exponent by one or more, since each component is a square plus twice an integral polynomial.
Iteration and telescoping give \(2^{a+1}\) for all \(b>a\), and the norm of the nonzero evaluation supplies \(d\) copies of the modulus.
For (9) the degree condition gives one distinguished lift in each fiber and both orders contain the needed inverse units.
The residue decomposition and Fourier inversion in v227 identify the common fiber value with \(x_a^{2^{b-a}-1}P_b'(x_b)A(x_a)/P_a'(x_a)\) as \(A\) ranges over integral polynomials.
The inverse powers spanning \(O_a\) over \(O_b\) make this range exactly the conductor, including for roots on the circle.
Taking derivative norms gives the discriminant ratio in the indicated order, since the power-basis change squares the index.
Its logarithm divided by \(d\) is \(\delta_a-\delta_b\).

### Inversion, signed shifts and the adjacent multiplier

Differentiating the reciprocal identity at a root multiplies the derivative at the inverse by the factor \(-\gamma^{d-2}\) to recover the original derivative.
The signs cancel in the derivative quotient, and \(b-u+(k-1)(2-d)=u\) gives the same nonzero value of both Laurent products at \(x\).
In particular \(R(x^{-1})\ne0\) by the field automorphism.
If the difference is nonzero, clearing the same lowest power preserves this vanishing for the difference and nonvanishing for the other row.
Hence \(w\ge d\), the degree sum is at most \(2w\), and equal boundary moduli give height at most \(m(B)+m(R)+\log2\).
In (7) this gives the denominator \(12w\) and loss \(\log2+c_*=(7/6)\log2\).
For primitive irreducible nonreciprocal \(B\) with nonzero constant term, a substituted Bézout identity gives coprimality in the rational Laurent ring.
The identity \(A_1=A_2\) would then force \(B(X^k)\mid R(X)\) in that ring.
Primitivity survives substitution and makes the quotient integral after a monomial shift.
Cancellation at the prescribed value then forces a unit norm, impossible under the strict index condition since the remaining nonzero integral norm has modulus at least one.

For \(G=P_{j-1}\), differentiating \(G(X)G(-X)=F_0(X^2)\) yields \(c=-J(\beta_0)\) and \(xc=E(\beta_0)\).
The two exponents of \(R\) differ by the nonzero odd number \(2v-1\), so \(R(x)\ne0\) by nontorsion.
Removing a Laurent monomial leaves a binomial with unit leading coefficient and only roots of unity, giving \(m(R)=0\) also for negative \(v\).
The least-exponent equality would equate an even integer with \(d-1+2v\), independently of the representative.
The two product supports together lie in the stated interval of length \(d+2+8Cd\le(2+8C)d\), even for \(d=2\).
This gives (2) for the whole shift, while reversal with the stated degree parameters verifies the pure-section identities even with vanishing endpoints of \(J\).

For \(R=F_0\) the value belongs to \(2^jO_j\) by (8) and the conductor inclusion.
With a uniform degree multiple, (1) excludes bounded measure off the identity along \(j\to\infty\).
In the identity case \(l(B)+p(B)=d-1+u\), so \(u=0\) puts all coefficients in \(2^j\mathbb Z\) by the power basis.
For \(u=1\) the even projection of \(G(-X)F_0(X)\) is integral and monic after halving the exponents and has the required value.
All representatives of degree at most \(d\) differ from it by \(nF_0\) with integral \(n\).
The cancellation at \(n=-1\) again gives the lower-degree exclusion, and otherwise the leading coefficient bounds \(|1+n|\) by \(\exp m(B)\).
This is only a necessary condition on the remaining choices.

### Simultaneous values and weighted distances

Monic division and reversal give the two quotients of degree \((\ell-1)d\) and constant coefficient one.
The endpoints survive projection from degree \(3\ell d\) to \(3d\).
The two quotients contribute \(3(\ell-1)\mu\) to \(m(H)\) and the last factor contributes \(4(\ell+2)\mu\), giving \(m(H)<14+10/\ell\le19\).
Over each \(\beta_i\) all lifts except \(x_i\) vanish in \(D_i\), and differentiation cancels the averaging denominator \(\ell\).
Distinctness within each pair of minima keeps the other quotient nonzero with normalized log norm \(r_{j,j+1}-r_{01}\ge0\) by integrality.
The factor \(P_2(x_i)^{\ell+2}\) supplies \(2^{(i+1)(\ell+2)}\) in \(O_i\).
This proves the two memberships and exact norms in (3), also when \(j=1\) and \(F_1=P_2\).
Neither minimum divides \(Q\).

Each distinct root contributes its full weight once and its squared weight on the diagonal.
Products of ordered off-diagonal distances give the absolute discriminant within one factor and the squared absolute resultant between factors.
Consequently (10) has the stated signs and multiplicities even when \(Q\) has repeated factors.
For \(r=1-1/d\) the series converges absolutely and the diagonal cost is at most \(\log d\) per squared weight.
The damping identity holds on the closed disk, and reflection gives equality across the circle and the nonnegative product of deficits on the same side.
The radial contribution is at most \(2dLM\), and \(-\log r\le2/d\) bounds the remaining cost by \(dL^2\).
Division by \(d\) yields \(0\le\mathcal E\le Z\), including zero auxiliary weights.

### Multiplier, limits and optimization

Damping by \(\sqrt r\) in (12) costs at most \(-dL\log r/4\le L/2\), and the smoothed series is continuous and invariant under conjugation.
At fixed tower, rational weights and \(\sigma>0\), take \(q\) through common multiples of the denominators.
The maximum is positive on distinct nodes, so the diagonal subtraction in (13) costs \(-n\log(1-\eta)/2\) and the distance comparison costs \(-n(n-1)\log\eta/4\).
Together these are \(O(n\log(2n))=o(qn)\).
Completing the square leaves \(q^2(r/\eta)^h|\tau_h|^2/(2h)\) at frequency \(h\).
Eventually \(r/\eta\le\rho<1\), so \((dL)^2\rho^h/h\) dominates the series after removing \(q^2/2\).
The limit \(d\mathcal E\) and \(n/q\to\sigma d\) give exactly (14).

Phase variation proves real spanning, and expanding real parts averages complex Vandermonde determinants with unchanged weights under node conjugation.
This gives \(0<b\le\mathcal V\), and row replacement bounds each coordinate by one in modulus.
The half-sized inverse image of the box has volume \(2^n>1\), so counting translates on a unit cube gives a nonzero lattice difference in the original body.
Maximizing over phase gives the factor \(2n\mathcal V^{1/n}\) with degree at most \(N\).
No avoidance of \(F_0\) is needed in this multiplier.

The constructed integral product contains at least \(q\) copies of \(F_0\) and the second row is one.
The positive part of the normalized log supremum bounds the normalized pair height, with positive limiting upper bound in (12)–(14).
The normalized degree has upper limit at most \(L+\sigma\), so nonnegativity permits the sum and product upper bounds in (15) on the same triples.
Continuity at fixed \(\sigma\) extends them to all real nonnegative weights before optimization.
The two variable costs are \(\sigma+Z/(2\sigma)\) and \(\sigma C_0+LZ/(2\sigma)\), with infima \(\sqrt{2Z}\) and \(\sqrt{2LC_0Z}\).
This gives both inequalities (5), using the one-sided limit in \(\sigma\) when \(Z=0\).

### Reduction and the unrestricted question

Frobenius and cancellation give \(\bar H=\bar P(X^\ell)^3\), hence \(\bar Q=\bar P^3\).
Squaring \(\sum_A e_A m_{Az}=3b_z\) and using \(m_{Az}^2\ge m_{Az}\) gives \(\sum_A e_A^2 n_A\le9dB_2\), without assuming separability or disjointness after reduction.
Nonzero integral discriminants and cross-resultants in characteristic zero give the upper bound on \(D_Q\).
At \(a=t=1\) the terms \(2LM+L^2\) equal \(30m(F_0)+10m(Q)+25\).
Using \(m(F_0)<2\), \(\delta_h\le\log d\) and the two lower bounds from (3) gives the coefficient six and loss \(85\) in (6).
Since \(B_2\ge1\), the stated growth regime makes all the subtracted terms in (6) of order \(o(\ell)\).

At the ceiling supplied by the constant two, the coefficient at exponent \(n-i\) of any degree-\(n\) competitor has modulus at most \(2\binom ni\) by the root formula including the leading scalar.
Thus the minimum positive logarithmic measure is attained among all nonzero integer polynomials up to each fixed degree bound.
Failure of the gap would force infinitely many strict decreases tending to zero.
At a strict decrease below \(\log2\), a zero root is excluded by removal, and the content and both endpoint coefficients have modulus one since their moduli are at most \(\exp m(P)<2\).
Additivity excludes reducibility at a strict decrease.
Smyth's strict threshold applies eventually to the nonzero nontorsion algebraic integer.
Over each embedding of \(K'\) the moduli agree because the \(n\)-th powers agree.
The norm therefore has positive total logarithm \(\mu/[K':\mathbb Q(y)]\) in smaller degree if \(K'\) is proper, contradicting strict decrease even at equality.
This proves degree preservation for every positive power on these records and gives the first crossing \(1\le2^j\mu<2\) with \(j\to\infty\).

On the proposed subsequence bounded weights give bounded \(L\), and (11) gives \(0\le Z\le\max(D,0)+2LM+L^2=o(j)\).
After division by \(\sqrt j\) the right side of the second inequality in (5) tends to zero while the left tends to \(\sqrt{c_*}>0\).
The first inequality also bounds the pair cost under the stronger uniform assumptions.
The estimates supply no such weights, no uniform measure bound for the section and no separate conductor membership for its irreducible factors.
Neither alternative of the unrestricted Task follows unconditionally.

### Sources and review limits

I checked the cited mathematical uses separately from the prior review relationships.
I rechecked the power-basis and norm calculations directly because C231 selects the self-review in R515.
The other project findings below supply independent coverage only at their indicated scopes.
I accept the one-variable formula, the centered Jensen formula and Smyth's strict threshold at statement and applicability depth using the recorded primary-source inspections.
The questioned height normalization in Den09, the malformed general display in the electronic Hay59 and the constant-function endpoint in the Smy71 coefficient lemma are outside these uses.
Mazur and Petrenko and the Blichfeldt and Minkowski theorems identify steps also justified locally.
I reused the recorded source checks for those attributions and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and comparisons](../../claims/Yin_C_G0147_v231.md#origin) | The two-factor test and progression antecedent serve as context only. |
| [Finding](#finding) | [Tower and normalizations](../../claims/Yin_C_G0147_v231.md#statement) | All hypotheses, inverse pairs, degree, total log measure, pair height, crossing and signed invariants. |
| [Finding](#finding) | [Inversion statement](../../claims/Yin_C_G0147_v231.md#obstruction) | All Laurent representatives, norm threshold, either alternative in (1), and both signs and all allowed shifts in (2). |
| [Finding](#finding) | [Simultaneous section](../../claims/Yin_C_G0147_v231.md#section) | The two quotients, degrees, reciprocity, measure, nonzero conductor values and exact normalized resultants (3). |
| [Finding](#finding) | [Weighted test](../../claims/Yin_C_G0147_v231.md#test) | All multiplicities, real nonnegative weights, signed deficit (4), both estimates (5) and both bounds (6). |
| [Finding](#finding) | [Common inputs](../../claims/Yin_C_G0147_v231.md#proof) | Equations (7)–(9), including arbitrary valid triples, congruence, norms, order inclusions and discriminant signs. |
| [Finding](#finding) | [Laurent comparison](../../claims/Yin_C_G0147_v231.md#inversion) | Automorphism, nonvanishing, width, boundary integral, coprimality after substitution, integral division and norm exclusion. |
| [Finding](#finding) | [Signed shifts](../../claims/Yin_C_G0147_v231.md#shifts) | Derivative identities, parity, actual support bounds, other representatives and the pure sections. |
| [Finding](#finding) | [Adjacent multiplier](../../claims/Yin_C_G0147_v231.md#adjacent) | Both choices of exponent, coefficient divisibility, even projection, cancellation and eventual necessary condition. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0147_v231.md#projection) | Division, endpoint preservation, measure of the product, averaging, derivative, other quotient and both norms. |
| [Finding](#finding) | [Weighted distances](../../claims/Yin_C_G0147_v231.md#energy) | Distinct roots with repeated weights, (10), convergence, diagonal, radial and damping costs in (11). |
| [Finding](#finding) | [Integral multiplier](../../claims/Yin_C_G0147_v231.md#multiplier) | Smoothing, weighted determinant, diagonal and square in (12)–(14), fixed-data limit, real rows, volume and supremum. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0147_v231.md#optimization) | Admissible product, normalized limits (15), rational approximation and both infima including the case of vanishing \(Z\). |
| [Finding](#finding) | [Reduction modulo two](../../claims/Yin_C_G0147_v231.md#reduction) | Frobenius, inseparability, shared reductions, squared multiplicities and constants in (6). |
| [Finding](#finding) | [Record implication](../../claims/Yin_C_G0147_v231.md#limits) | All competitors, descent, first crossing, subsequence quantifiers, conditional contradiction, growth regime and remaining limits. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithm, either alternative and separate review obligations as scope only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | The unchanged individual objective attached to the assigned step. |
| [Finding](#finding) | [Common Task](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the unbounded quantifiers for comparison only. |
| [Finding](#finding) | [C147 v225 conventions](../../claims/Yin_C_G0147_v225.md#statement) | Probability arclength, integrability and logarithmic pair height. |
| [Finding](#finding) | [Pair cost](../../claims/Yin_C_G0147_v225.md#cost) | Definition (1), admissible triples, common factors, degree normalization and infimum. |
| [Finding](#finding) | [Tower inequality](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1, (2) at two for every level and positive required multiplicity. |
| [Finding](#finding) | [Proof of the tower inequality](../../claims/Yin_C_G0147_v225.md#proof) | Finite differences of orders, cancellation, retained resultants and both row bounds only. |
| [Finding](#finding) | [Reflected distances](../../claims/Yin_C_G0147_v225.md#discriminant) | The diagonal and pairwise comparison in (21), rechecked here with weights. |
| [Finding](#finding) | [Real determinants](../../claims/Yin_C_G0147_v225.md#direct-energy) | Conjugate rows, maximal determinant and lattice construction only. |
| [Finding](#finding) | [C147 v227 conductor](../../claims/Yin_C_G0147_v227.md#conductor) | Both inclusions and norm in (17) for equal-degree powers without hyperbolicity. |
| [Finding](#finding) | [Primitive division](../../claims/Yin_C_G0147_v227.md#lattice) | Only the reduction modulo primes and integral quotient argument applied after clearing Laurent powers. |
| [Finding](#finding) | [Earlier sufficient test](../../claims/Yin_C_G0147_v227.md#one-cofactor) | Comparison with the single irreducible representative and discriminant condition (18)–(19) only. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for the full power lists at two, followed by telescoping and a nonzero norm. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient contraction underlying (3), including repeated residues. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Mazur and Petrenko, Theorem 1.1(ii), p. 184, for the integral companion and the local exterior-power justification. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#statement) | Only (1) on nonzero coprime complex rows with positive degree sum, including one constant. |
| [Finding](#finding) | [Boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity, exterior root selection and analytic root used in the row estimate. |
| [Finding](#finding) | [Sylvester estimate](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncated column norms, determinant and vanishing logarithmic error in the tower input. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Parts A and D for the index and relative norm only. |
| [Finding](#finding) | [Retained C231 proof](../../claims/Yin_C_G0231_v1.md#argument) | The two calculations specified below in the selected argument. |
| [Finding](#finding) | [Power-basis change](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full degree, determinant and discriminant ratio in (1)–(3) for the two monogenic orders. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), fiber multiplicities, preservation of units and positive total measure in lower degree. |
| [Finding](#finding) | [C904 v12](../../claims/Yin_C_G0904_v12.md#folds) | Comparison with the constant divisor bound under the nonzero odd-part hypothesis only. |
| [Finding](#finding) | [C345 v666](../../claims/Yin_C_G0345_v666.md#compatibility) | Fiber averaging and derivative precedent only, excluding hyperbolic energy claims. |
| [Finding](#finding) | [C926 v18](../../claims/Yin_C_G0926_v18.md#distances) | Reflected distance and ordered products underlying (3)–(4), without importing a weighted inequality. |
| [Finding](#finding) | [C147 v205](../../claims/Yin_C_G0147_v205.md#application) | Strict-volume argument by integration on the unit cube only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), all integer competitors, attainment, reciprocity and the degree-drop contradiction. |
| [Finding](#finding) | [C147 v226](../../claims/Yin_C_G0147_v226.md#records) | Reduction to shrinking records and the first dyadic crossing only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pp. 1–2, total one-variable logarithm with leading scalar and multiplicities only. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) on center-nonzero factors including boundary zeros, with powers at zero removed. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Spring 2019, §1.3, Theorems 1.3.1–1.3.2, attribution for strict volume and a lattice difference only. |
| [Finding](#finding) | [Smy71 edition](../literature/Smy71/readme.md#published-1971-edition) | Published article and recorded page-image inspection of the scanned copy. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold and exact reciprocity for the monic irreducible minimum. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the recorded primary inspection on pp. 169–175, without independent isolation. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The coefficient-lemma endpoint has no bearing on the strict threshold used here. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the v225 tower determinant, conventions, distance comparison and real rows. |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | Independent coverage of the v227 conductor, primitive division and earlier two-factor test. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of the C911 power congruence and full norm exponent. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Independent check of the matrix congruence and recorded inspection of Mazur and Petrenko, pp. 184–187. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent review of the analytic row estimate, including the constant-row case. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Selected C231 self-review, restricted here to the order index and relative norm. |
| [Finding](#finding) | [R562 v1324](Yin_R_G0562_v1324.md#signed-shifts-and-measures) | Independent coverage of the earlier signed-shift divisor comparison. |
| [Finding](#finding) | [R562 v803](Yin_R_G0562_v803.md#finding) | Independent coverage of the earlier fiber calculation in its original setting only. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Independent review of reflected distances and unweighted mixed and diagonal products. |
| [Finding](#finding) | [R1482](Yin_R_G1482_v1.md#finding) | Independent check of the strict-volume step and recorded primary check of the Fuk19 attribution. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent check of the strict records, threshold and norm descent in C933 v35. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of the record reduction in C147 v226, excluding its unproved uniform hypothesis. |
