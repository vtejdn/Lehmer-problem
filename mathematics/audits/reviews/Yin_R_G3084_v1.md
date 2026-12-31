---
author: Yin
---

# Independent review of the first nonzero restriction on products of conjugate sets

## Finding

At 2026-12-31T09:17 UTC I found the full argument of [C1014 v1](../../claims/Yin_C_G1014_v1.md#statement) sound under its stated hypotheses.
The reviewed working file has SHA-256 `0B3B2A9E281A6A3DDE6E136081B3876CB4BA15681D66B35AA0BD6E91F9975519`.
The support minimum holds throughout \(d\le L<2d\).
The length minimum holds for \(L=d,d+1\) and for \(L=d+2<2d\) under either stated condition.
This finding covers an intermediate proof only and makes no Task decision.

Sheng Yin is the human record author.
I reviewed as a separate agent in a fresh context with no role in developing the proof.
The delegation supplied the problem, coordination facts and a list of earlier adoptions.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the applicable decisions, historical proof passages following those decisions, cited source records and earlier reviews at the interfaces below.
I used no proposer dialogue, defenses, private materials or earlier verdict on this candidate.

### Records and normalization

A ceiling \(M\le2\) bounds every coefficient in degree \(j\) by the corresponding binomial coefficient times two.
This gives attainment at bounded degree, and failure of the common gap would force infinitely many strict decreases with degrees tending to infinity.
At a strict decrease below that ceiling the leading coefficient has modulus one and a zero root could be removed with no change of measure.
The constant coefficient is therefore a nonzero integer of modulus at most \(M<2\), so the root is a unit.
A proper factorization into positive-degree integer factors would give a positive lower-degree competitor by additivity and nonnegativity.
The strict Smy71 threshold applies eventually since \(e^\mu\to1\), and irreducibility excludes the roots \(1,-1\).
In a degree drop to \(E=\mathbb Q(\alpha^n)\), all extensions of a fixed embedding of \(E\) give the same modulus on \(\alpha\).
Thus the norm \(\gamma\) down to \(E\) satisfies \(m(P)=[E:\mathbb Q(\gamma)]m(\gamma)\).
Even equality of the two positive measures contradicts strict decrease because the degree of \(\gamma\) is smaller.
This verifies the conditional use of C933 v35 for every positive exponent.

Den09 v1 supplies the Haar probability convention.
At radius one the interior zeros in Hay59 (1.2) cancel their logarithms in the constant term after any power of \(X\) is removed.
At boundary zeros the logarithmic singularities are integrable and the Jensen correction is zero.
The leading term contributes \(\log|a|\), equal to zero here since \(a=1\).
The division by \(d\) in \(h(\alpha)=\mu/d\) belongs to the absolute height.

### The grids and the prime factors

By the splitting field facts in Mil22 each \(Z_n\) is one orbit of size \(d\).
The sum of positive logarithms over this orbit is \(n\mu\) because the power map on the original orbit is injective.
Intersecting orbits would agree, so positivity of \(\mu\) separates different exponents.
Monic division splits a line of \(L+1\) coefficients into its remainder and its multiple of \(P\) over the integers.
Taking the tensor basis proves uniqueness in (1), with the integral line kernel of C345 v787 in the multiple slot.

On a grid indexed by \(S\) only terms indexed by subsets of \(S\) survive.
For \(|S|<t\) all these terms have zero coefficient polynomial.
At \(|S|=t\) only the \(S\)-term can contribute, and all its displayed factors of \(P\) are nonzero everywhere on the grid.
Every degree of \(A_S\) is below \(d\), including the bound \(w<d\) at changed coordinates.
For \(|S|=t\) successive interpolation in the independent coordinates therefore detects every nonzero \(A_S\) for every choice of primes.
The same minimizing set works throughout, although the point witnessing nonvanishing may vary.

Reduction in \(\mathcal O_K/p_i\mathcal O_K\) sends \(P(\beta_i^{p_i})\) to \(P(\beta_i)^{p_i}=0\).
Each factor can be divided separately by its own \(p_i\) in \(\mathcal O_K\), so repeated primes give their full multiplicity even at ramified primes.
At a common nonzero value the quotient by their product has nonzero integer norm.
After taking logarithms and dividing by \(D\), the monomial bound charges each coordinate \(L n_i\mu/d\) since each conjugate occurs \(D/d\) times.
The embeddings act on the whole tuple, and only the individual sums are used.
Moving the changed costs to the other side gives (2), including the empty sum when \(t=0\).

### Support and rank

The split tensor basis identifies \(W_{k,r}\) with the sum of components indexed by sets of size at least \(r\).
The first nonzero restriction criterion gives both directions of the asserted vanishing test.
For \(k\ge2\) and \(1\le r\le k\), the decomposition \(W_{k,r}=C\otimes W_{k-1,r-1}+V\otimes W_{k-1,r}\) places each first-coordinate slice in \(W_{k-1,r-1}\).
If all lie in \(W_{k-1,r}\), induction on one nonzero slice suffices, and this case is impossible for \(r=k\).
Otherwise a rational functional separating one slice from \(W_{k-1,r}\) leaves a nonzero member of \(C\).
Its support forces at least \(s\) nonzero slices with disjoint first exponents, each contributing at least \(s^{r-1}\) terms.
The cases \(r=0\) and \(k=r=1\) start the induction.
Clearing denominators preserves support, and the product in \(r\) distinct variables attains \(s^r\) over both rings, including the empty product.

The minimizing relation involves \(s\ge2\) distinct powers because \(\alpha\ne0\).
Every pair quotient has degree \(d\) even for a negative exponent difference, and its height is \(|a_i-a_j|\mu/d\le u\) by the unit norm.
Writing \(h\) for the height of each quotient under consideration, I checked C904 v271 (1) with base \(\mathbb Q\) and dimension loss at least one.
For these units the nonzero differences of distinct conjugates are integral, which gives the required lower bound on their averaged logarithms by the norm.
Reflection and the logarithm series at \(1-1/d\) bound the squared modulus of the reflected mean by \(2h+(2\log d+1)/d\) before the phase change, which costs at most \(4h\).
The two off-diagonal Gram entries per pair thus cost at most \(12h+6\log(2d)/d\).
Projecting onto the actual relation space adds twice the squared row error, at most \(4h\) per pair.
This gives (3) without the extra height hypothesis of the later consequences in C904.

### Length over the splitting field

Specializing only the unchanged coordinates kills every other summand and leaves a nonzero product \(G\) by evaluation at the witness.
Its cofactor is integral over \(\mathbb Z\) coefficient by coefficient and has separate degrees at most \(w\).
Collecting coefficients can only decrease the triangle bound, and averaging over all \(D\) embeddings gives (5) with exactly \(k-t\) costs of \(u\).
This also works for a proper subfield of specialized coefficients.
The scalar case of (6) is the absolute norm bound, which handles \(t=0\).
At each later step a nonzero slice \(B_j\) is the product of the remaining factors of \(P\) and a cofactor \(H_j\) of separate degrees at most \(w\).

For real linear cofactors, reversal in the padded degree preserves length and swaps the two magnitudes after sign alignment.
Convexity gives (7), also with a zero endpoint.
Real projection after a common rotation commutes with multiplication by real \(Q\), and the mean factor \(2/\pi\) cancels.
Two nonzero integral coefficients have total magnitude at least two, so (7) and the monomial case give exactly (8).
Summing (7) coefficientwise gives \(C(Q)\) times the arithmetic mean of the two slice lengths as a lower bound in each embedding.
Bounding that mean below by the geometric mean and multiplying over embeddings gives (9).
A lone slice contributes the factor \(\|Q\|_1\).
With \(Q=P\) these alternatives supply at least \(\lambda_L(P)\) per step for \(w=0,1\).

For ternary \(P\) and \(w=2\), averaging with the reversal for real endpoints of the same weak sign reduces (10) to the function \(f\) when their absolute sum is positive.
All nonconstant terms inside its absolute values have slope \(\pm1\) and integral intercept.
Linear interpolation between consecutive integer values therefore preserves the lower bound \(\lambda_{d+2}(P)\).
Opposite signs give the same bound from the half difference and the cofactor \(1-X^2\).
Two zero endpoints give a zero right side.
Rotation proves the complex estimate, and summation followed by geometric averaging uses both nonzero endpoint slices.
If an endpoint slice vanishes, a monomial shift if needed leaves the linear estimate in that variable with \(\lambda_{d+1}(P)\ge\lambda_{d+2}(P)\).
The remaining variables still allow quadratic cofactors.

For the other condition, evaluation at \(\epsilon\) contracts length in every embedding.
A nonzero specialized cofactor suffices already at equality \(|P(\epsilon)|=\lambda_{d+2}(P)\).
If it vanishes identically, division by \(X-\epsilon\) preserves integrality and the other degree bounds.
The reversal sign of \(Q=P(X)(X-\epsilon)\) is \(-\epsilon\).
Each candidate in (8) for this \(Q\) is admissible for \(\lambda_{d+2}(P)\), so (9) and the single-slice case again close the induction.
For \(k=t\ge1\) a product of minimizing integral multiples has only the full-set component and length \(\lambda_L(P)^t\).
This gives the stated minimum over \(k\ge t\).

### Calibration and thresholds

I verified \(P(X)=X^3 T(X+X^{-1})\) by expansion and obtained \(T(-2),T(-1),T(0),T(1),T(2),T(3),T(12)\) equal respectively to \(-9,8,-1,-30,-73,-124,47\).
The rational-root test and sign changes give an irreducible cubic with two interior roots and one root \(y>3\).
A real conjugate makes \(y^2-4\) negative, so adjoining \(\alpha\) doubles the degree to six.
The four roots above the two interior roots lie on the unit circle, leaving \(\alpha>1\) and its inverse.
The unique maximum modulus gives a singleton fibre for every positive power, and transitivity makes every fibre a singleton.
Here \(\alpha>2\), so this input exceeds the record ceiling.

I recomputed the coefficient lists by convolution.
For \(Q(X)=P(X)(1-X)\) the lengths of \(Q(X),Q(X)(1-X),Q(X)(1+X)\) are \(46,48,80\), respectively.
Below \(73=|P(1)|\) an integral cofactor must vanish at one, so (8) proves the exact minimum \(46\).
The cofactor \(5-8X+5X^2\) gives length \(166\), hence division by five violates (10) at equal unit endpoints.
The sign condition still proves (4) for this example.

For \(t\ge1\) the geometric mean of the prime terms is at most \(B(u)\), and a repeated prime realizes each scalar choice.
Taking \(k=t=1\) gives \(\lambda_L(P)\ge B(u)\).
By (3) and \(u<2\mu\), the minimum support tends uniformly to infinity on shrinking records.
Integrality gives \(A(F)\ge e^{(k-t)u/t}s_L(P)\), excluding any bounded set of primes from improving this bound eventually, even for varying \(k,t\).
Improvement requires this last lower bound to be strictly below \(B(u)\le1/(\mathrm e u)\).
To test (3) alone numerically, take \(k=t\), \(d=L=2p^2\) and \(u=1/p\) for a large prime \(p\).
Both \(s=\lceil\sqrt p\rceil\) and \(s=p\) satisfy (3) and lie on opposite sides of \(B(u)=p/\mathrm e\).
This tests only the inequality and asserts no realization by records.
A direct contradiction requires an independent bound \(A(F)<B(u)\), equivalently a saving \(\lambda_L(P)-A(F)>\lambda_L(P)-B(u)\).
For \(k=2,t=1,w=2\), a strict scalar saving alone requires \(\|F\|_1<e^{-u}\lambda_L(P)\), a coefficient of \(P\) of magnitude above one and both sign values strictly below \(\lambda_L(P)\) in modulus.
Existence of such an integral witness and the unrestricted gap remain open.

### Source coverage

I found no unresolved source issue affecting this argument.
I used the recorded inspections at the stated passages without reauditing the original publications.
BV09 gives the finite-field comparison, and the earlier signed distance applies to binary differences.
The rational intermediate support bounds are proved locally.
Mig78 and C217 v2 identify the scalar precedent, and the proof here supplies the repeated factors directly without a prime interval theorem.
The earlier reviews support only the interfaces checked above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1014 v1 · question](../../claims/Yin_C_G1014_v1.md#origin) | I checked the conditional source of the inputs and the scope of the earlier tensor results. |
| [Finding](#finding) | [C1014 v1 · statement](../../claims/Yin_C_G1014_v1.md#statement) | I checked all hypotheses, the two minima, the independent grids and the quantifiers in (1)–(4). |
| [Finding](#finding) | [Division](../../claims/Yin_C_G1014_v1.md#division) | I checked the integral basis, disjoint power orbits and interpolation at the first nonzero restriction. |
| [Finding](#finding) | [Prime factors](../../claims/Yin_C_G1014_v1.md#primes) | I checked divisibility with repetitions, nonvanishing and the simultaneous embedding average in (2). |
| [Finding](#finding) | [Support](../../claims/Yin_C_G1014_v1.md#support) | I checked the filtration, both slice cases, sharpness over both rings and the rank estimate (3). |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G1014_v1.md#cost) | I checked (5), the integral cofactor in (6) and the induction over the full field. |
| [Finding](#finding) | [Linear cofactors](../../claims/Yin_C_G1014_v1.md#linear) | I checked reversal, complex projection, the exact scalar minimum and the two slice bounds in (7)–(9). |
| [Finding](#finding) | [Quadratic cofactors](../../claims/Yin_C_G1014_v1.md#quadratic) | I checked both sufficient hypotheses, (10), the induction and attainment of (4). |
| [Finding](#finding) | [Degree six](../../claims/Yin_C_G1014_v1.md#example) | I checked the field degree, every power, the exact integral minimum and the rational counterexample. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1014_v1.md#limits) | I checked the prime supremum, uniform support growth and the distinct strict thresholds for savings and contradiction. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited resumption as context for this intermediate review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full domain and total logarithmic normalization used for the record implication. |
| [Finding](#finding) | [S78 comparison](../../strategies/Yin_S_G0078.md#first) | I checked the comparison requested for repeated primes and unchanged coordinates as context. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, strict decrease, reciprocity and the degree of every positive power on late records. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#records-and-the-variable-rank) | I checked the prior review of the record reduction through the norm multiplicity and equality case. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used by C933 v35. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope and the endpoint qualification for the record input. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the relative norm and extension counts used in the descent. |
| [Finding](#finding) | [C345 v782 · line equations](../../claims/Yin_C_G0345_v782.md#dimension) | I checked the kernel in each rational tensor slot at side length \(L+1\). |
| [Finding](#finding) | [C345 v782 · distance](../../claims/Yin_C_G0345_v782.md#distance) | I checked the signed slice argument as a precedent for the support proof. |
| [Finding](#finding) | [C345 v787](../../claims/Yin_C_G0345_v787.md#kernel) | I checked the integral splitting on the full grid. |
| [Finding](#finding) | [BV09](../literature/BV09/Yin_U001.md#bv09-u001) | I checked the finite-field comparison and its distance convention. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithm. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local root deduction with its leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and the boundary-zero convention. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height of the unit and the counting of complex embeddings. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, the fixed field, conjugate orbits and the embedding counts. |
| [Finding](#finding) | [Mig78](../literature/Mig78/Yin_U001.md#proposition-5-length) | I checked the attribution of the scalar divisibility and nonvanishing argument. |
| [Finding](#finding) | [C217 v2](../../claims/Yin_C_G0217_v2.md#argument) | I checked the fixed-prime Frobenius calculation with full multiplicities. |
| [Finding](#finding) | [C217 v2 · length](../../claims/Yin_C_G0217_v2.md#bounded-length-gap) | I checked the scalar norm bound for comparison with (2). |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#statement) | I checked inequality (1) over the rationals for the powers in a minimizing relation. |
| [Finding](#finding) | [C904 v271 · phases](../../claims/Yin_C_G0904_v271.md#phases) | I checked the phase bound for unit quotients and its constants. |
| [Finding](#finding) | [C904 v271 · rank](../../claims/Yin_C_G0904_v271.md#rank) | I checked the relation projection, pair counting and row normalization in the rank bound. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | I checked the height conventions used in C904 for units. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I checked the prior verification of C904 v271 through the deduction of (1). |
