---
author: Yin
---

# Independent review of dyadic divisibility of successive remainders in C147 v241

## Finding

At 2026-12-20T19:00 UTC I found Theorems 1–3 of [C147 v241](../../claims/Yin_C_G0147_v241.md#statement), the general prescription in (11)–(21) and the conditional calculation through (24) mathematically supported at the stated scope.
I found no proof gap or unresolved source dependency in these assertions.
The construction with a growing number of remainders fixes the tower first and does not supply the strict violation of (24) required by the proposed sufficient condition.
This is a key-step review with no Claim adoption or Task completion decision.

I reviewed for Sheng Yin in a fresh isolated Codex context outside proof development and repair.
I verified the supplied SHA-256 `082F637DFB05E62E30A0F059C12DA65C5742D019721085D89DCEEFE2BDD3648A` and checked all 552 lines of the working file before any later decision.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I read the proof and the relevant mathematical bodies first, formed my initial findings before opening earlier reviews and then compared the source evidence, decisions, review relationships and exact bindings.
The strategy link in the opening is provenance only.

### The two determinant inequalities

The leading coefficient, all root multiplicities and probability arclength give the total natural logarithm in the contracts.
For monic expanding \(Z\), the root product gives \(m(Z)=\log|Z(0)|>0\).
Reciprocity and positive measure put roots of \(F\) on both sides of the circle, so irreducibility excludes a common root with \(Z\) or \(Z^*\).
The power basis of \(O\) gives \(\nu_2(C_0)=\nu_O(Z(\beta))=e\) for the nonzero first remainder.
The last nonzero digit is monic by the leading term in successive monic division, so all subsequent prefix minima vanish, including when \(N<d\).

After removing zero precisions, the last prefix divides a monic polynomial modulo two, giving \(\deg D_T\le N\).
Each prefix has constant coefficient one and is reciprocal.
Monic division over each residue ring bounds the quotient degree by \(N-\deg D_{t+1}\), so reversal with this degree parameter preserves divisibility even if the reduced quotient has zero constant coefficient.
Multiplication by every required shift preserves the conditions too.
The successive divisions give integral coordinates with integral inverse on the \(2N\) coefficients.
In these coordinates divisibility by \(D_{t+1}\) at precision \(s_t\) kills exactly the first \(t+1\) blocks at that precision.
The strongest constraint on block \(h\) is therefore \(s_h\), giving index \(2^{\sum d_hs_h}\) with no separation hypothesis on the factors.
The empty list gives index one.

The two polynomials have degree \(N\) and disjoint roots even for reducible \(Z\) with repeated roots.
The full rank Sylvester column lattice is contained in the preceding lattice, so its absolute determinant is divisible by the index.
For these real coefficients the two boundary moduli agree.
The coprime row estimate has degree sum \(2N\), giving the upper bound in (3).
For repeated \(F\), monic division gives the exact maximum precision \(b_t\) at prefix length \(t+1\), proving (1).
Writing \(S=\sum d_ts_t/d>0\), the inequalities \(2d^2 S\log 2\le4Nd\,m(Z)\le w(Z)^2\) give (2) with the claimed factor \(1/2\), including the repeated case for \(e>0\).

### The scale and the prescribed value

The fields between the two equal-degree endpoints coincide, so powering gives full simple conjugate lists at every intervening level.
Inversion has no fixed points and the roots pair with product one, giving reciprocal monic minima and units in the actual orders.
The measures \(2^h m(P)\) distinguish the levels.
Only the finite segment is needed for Theorems 2 and 3.

No tower minimum can divide an expanding \(Y\) or its reversal by the same root argument.
The squared-distance identity for each reversed root gives strict dominance on the appropriate side of the circle and equality on it.
Thus products, including repeated factors, take the same maximizing side at a given node, proving additivity.
At least one exterior node gives a strict gain over the nonzero integral resultant, and inversion exchanges the two choices with scale \(|\gamma|^n\).
This verifies both parts of (11) and gives \(A>0\).

For the fixed tower and \(Y\), \(K_0\) is finite and \(C>1\).
Every fixed positive multiple of \(4\rho\) satisfies (12) eventually because \(T+a=o(e)\).
By maximality of \(k\), the multiple \(k+4\rho\) fails (12), so
\[
  2^a C^T k^2\le L<2^a C^T(k+4\rho)^2\exp(4\rho A/d).
\]
Since \(k\le de\log 2/A\), these bounds give (13), \(N-Td\ge n\) eventually and \(L\to\infty\).

The nontrivial automorphism \(\iota\) and the quadratic equation identify the fixed field as \(\mathbb Q(\beta+\beta^{-1})\).
The ring \(O^+\subset O\) is a full order in that field because its generator is integral.
The targets \(\log(LM_\gamma^k/(2^e|\gamma|^{kn/2}))\) sum to \(d\log L+kA-de\log 2=0\) because \(\beta\) is a unit.
The monomial in the denominator makes the targets equal on inverse pairs by (11).
Each fixed-field embedding has two lifts, so the sum downstairs is zero with each complex pair counted twice.
The intersection of the sign and reduction kernels has finite index in the unit group of that order.
Its logarithmic image has bounded covering radius in the required hyperplane, also in dimension zero.
This gives (16) with constants depending only on \(F\), while \(4\rho\mid k\) makes \(kn/2\) even and divisible by \(\rho\).
The prescribed unit is consequently positive at real places and one modulo \(9O\).

The interior and boundary data for \(D\) have uniformly bounded logarithms with conjugate choices of argument, since real data are positive and opposite arguments of magnitude \(\pi\) are permitted at paired nonreal nodes.
If the interpolated logarithm has disk bound \(M\), the exponential has lower bound \(e^{-M}\).
The truncation error and the nodal correction together cost at most \(1+H\) times the series tail at \(M\).
A common truncation therefore gives a uniform positive lower bound and uniform degree and coefficient bounds, which also bound the exterior evaluations.
At exterior nodes the parenthesis in \(E\) is bounded independently of \(Y\) and \(k\).
The finitely many factors \(|\gamma|^{d-l}\) tend to zero through multiples of \(\rho\), allowing one \(l=l(F)\) for both theorems.
The correction vanishes at the other nodes and supplies exactly the missing value at each exterior node.
Only the final summand of \(V\) has degree \(kn+l\), with leading coefficient one.
On the closed disk the second and third summands after division by \(Y^k\) cost at most \(Lc_0/4\) and \(\|F\|_\infty\), giving (17) for large \(e\).

### Integral remainders and final rounding

The unique power-basis representative of \(\eta\) agrees with \(V\) at all roots of \(F\), hence is its first remainder over the reals.
Its exact dyadic exponent is \(e\) since a unit cannot belong to \(2O\).
The progression gives \(2^e\equiv4\bmod9\), and \(\rho\mid N\) gives \(\beta^N+3\equiv4\bmod9O\).
The same basis thus forces \(C_0\equiv B_0\bmod9\).

Each later residue combines coefficientwise with \(B_t\bmod9\) because \(2^{p_t}\) is invertible modulo nine, including \(p_t=0\).
For \(H_t\) the evaluation lattice of polynomials of degree below \(d\) has real dimension \(d\).
Its covolume is \(2^{-v_H}\sqrt{|\operatorname{disc} H_t|}\) for \(v_H\) nonreal pairs.
The proposed widths have precisely this product over all roots, as the factors \(M_\gamma^k\) contribute \(\exp(k A_{i_t}(Y))\).
They respect conjugation, as does the target.
The arbitrary-translate estimate of v227 applies to each single monic irreducible separately.
After rescaling, the width divided by \(M_\gamma^k\) is \(9c_{H_t}2^{p_t}\exp(-k A_{i_t}(Y)/d)\le9c_{H_t}\).
Thus (18) holds uniformly over the finitely many lattices and all targets, regardless of earlier choices.

The quotient \(R_t\) exists before evaluation because the preceding digits have already been fixed.
The added multiple of \(D_t\) preserves them, and its quotient takes the prescribed differences at the \(d\) simple roots of \(H_t\).
This identifies the next remainder even when \(D_t\) vanishes there.
The correction is real by conjugation and \(h_t\le k\) eventually for the entire list.
Its degree is at most \((t+1)d-1+n(k-h_t)\le kn-1\).
On the boundary the powers left after cancellation cost at most \(M_\gamma^{h_t}|Y|^{-h_t}\).
Including \(D_t\) gives the bound \(K_0^{t+2h_t}\), with
\[
 t+2h_t\le (1+2d/n)t+2d/n+2 .
\]
This is \(O(C^t)\) after exponentiation with base \(K_0\), uniformly in \(t\), and the geometric sum is \(O(C^T)\).
There is no correction for \(T=1\).

The two quotient congruences agree on monicity and combine freely in lower degrees, also when \(a=0\).
The difference \(V_T-Z_0\) is a multiple of \(D_T\) of degree below \(N\).
With \(N-Td=nf+b\), one has \(f\ge0\) eventually and \(n\le b<2n\).
After removing \(D_T\), the first \(n\) shifts in (20) for every \(v\) give \(n(f+1)\) independent vectors by reduction modulo \(Y\) and successive cancellation.
Invertibility of \(Y^*\) modulo \(Y\) follows from disjoint root sets regardless of multiplicities.
These vectors fill the space of degrees below \(n(f+1)\), and shifts through \(b-n\) fill it through degree \(nf+b-1\), including \(b=n\).
Rounding any real representation suffices even with redundant vectors.

There are \(b(f+1)=O(k)\) vectors for fixed \(Y\).
Their boundary ratios are bounded by \(K_0^{T+|f-k|}\), which is \(O(C^T)\) by the displayed bound on \(|f-k|\) in v241.
The scaled coefficient errors are at most \(9\cdot2^a/2\), so the total error in (21) divided by \(L\) is \(O(k^{-1})\) by (12), independently of the residues.
All added terms preserve the degree, the first \(T\) remainders and both final congruences.
The maximum principle applies to the error divided by \(Y^k\) since \(Y\) has no closed-disk zero.
Equation (17) then excludes every closed-disk zero of \(Z\) and gives \(|Z(0)|\asymp L|Y(0)|^k\).
The constant coefficient is three modulo nine and the other nonleading coefficients vanish modulo nine, exactly the monic Eisenstein hypotheses at three.

Since \(\iota\) fixes \(\varepsilon_+\) and sends \(\beta\) to \(\beta^{-1}\), we have \(\iota\eta=\beta^{-kn}\eta\) and the exponent \(N-kn=l\) in (4).
Multiplication by the unit has determinant of absolute value one on the power basis, so the principal ideal is \(2^eO\) and the absolute resultant is \(2^{ed}\).
The constant-term estimate and \(N=kn+l\) give the two additive bounds in (15).
Since \(de\log2=kA+d\log L\) and \(\log L=o(k)\), the limiting ratio is \(A/w(Y)\).

### Two levels and the minimum sum

At price one the cost satisfies \(1\le B<\infty\) by the degree constraint and the choice \(G=F\).
The norm bound gives \(de\log2\le\log|\operatorname{Res}(F,Z)|\).
Every member of \(\mathcal E\) has nonzero constant term and is coprime to its reversal, so the individual upper bound of v229 applies at every degree.
Applying it to the output with \(T=1,a=0\) and passing to (15) proves (22) for every fixed \(Y\) without presuming an irreducible-input estimate for a reducible \(Y\).
The construction through (15) did not require (22).

The expanding degree tails in v229 give a fixed \(Q\) with resultant ratio above \((1-\delta)B\) for each \(0<\delta<1/3\).
For \(Y=Q(X)^q Q(X^q)\), the degree is \(2q\deg Q\) while the measure is \((q+1)m(Q)\), giving \(w(Y)\le2qw(Q)\).
The earlier roots map bijectively to the later ones by the \(q\)-th power and reversal commutes with substitution.
Thus the substituted factor contributes \(A_j(Q)\) at level \(i\), and \(Q^q\) contributes \(qA_j(Q)\) at level \(j\).
The other contributions are positive.
Together with \(A_j(Y)\le Bw(Y)\), these give both strict bounds in (23), including \((1-\delta)/(2q)>1/(3q)\).

For \(T=2r\), the first loss in dyadic digits is \(O(r+\log e)=o(\sqrt{er})\) since \(r/e\to0\) and \(r\ge1\).
The earlier-level budget divided by \(e\) tends to \(A_i(Y)/A_j(Y)>1/(3q)\).
This verifies (14) with the stated ceiling and floor, including \(r=1\) when the first group of later digits is empty.
Eventually \(e\ge u\ge v\), so the successive digits give both prefix conditions, including the full product modulo \(2^v\) even if the reduced factors coincide.
The two endpoint choices of \(i\) give \(q=2^j\) and \(q=2\).
In the three expansions in (7) the indicated factor has zero constant term before taking its \(r\)-th power.
Coefficients below degree \(r\) therefore vanish at the required precision, without division by factorials in a residue ring.

For (9) the choice \(Y=Q,T=1\) permits the prescribed monic quotient modulo \(2^a\), and \(a\le e\) eventually gives (8).
Both constructions work for all sufficiently large \(e\) in the progression and have \(N\to\infty\).
Thus the empty-set convention and every fixed lower degree cutoff are harmless in the limits.
Taking the limit inferior before decreasing \(\delta\) proves the lower bounds \(B/2\) and \(B\), respectively, with upper bound \(B\) in both cases.
The two-level construction may depend on \(i\).

For every member satisfying (8), a second positive precision would give \(FH_1\mid X^{N-d}F\) modulo two.
Cancelling the nonzero reduction of \(F\) would make a monic polynomial of positive degree and constant term one divide a monomial, impossible even when \(N=d\).
Taking \(H_1=F\) forces \(b_1=0\), so all subsequent minima vanish and \(S_F(Z)=e\) is minimal.

At each earlier level \(F(x_i)\ne0\) by distinctness of the minima, and \(F'(\beta)\ne0\) by separability.
Differentiation after substitution preserves coefficient congruences, and the term from differentiating the monomial vanishes at \(x_i\).
In the free abelian group \(O_i\), multiplying by a unit preserves the dyadic exponent and multiplying by \(q\) adds exactly \(j-i\).
Hence both comparison exponents in (10) are finite and independent of \(N\).
Once \(a\) exceeds their maximum over the finite set of earlier levels, the congruences imply equality of the exponents simultaneously for all members.
The inclusion \(O\subset O_i\) preserves the unit and its inverse, giving the exact exponent \(e\) for \(W(x_i)\).

### Records and the remaining quantifier

The coefficient bound at \(M\le2\) gives attainment in each bounded degree with the constant two as competitor.
Failure of the unrestricted gap would force strict decreases tending to zero.
At a strict decrease below \(\log2\), the content is one and both extreme coefficients have absolute value one, since a zero root would be removable and either absolute value is at most \(M\).
Additivity excludes any proper factorization since some factor of smaller degree would have positive measure at most the minimum.
After making the polynomial monic, Smyth's strict threshold eventually gives reciprocity because \(M\to1\) and the roots are algebraic integers distinct from zero and one.
For a root \(x\) and any integer \(s\ge1\), all extensions of an embedding of \(L'=\mathbb Q(x^s)\) give the same modulus on \(x\).
Thus the relative norm \(y\) from \(\mathbb Q(x)\) to \(L'\) satisfies \(m(P)=[L':\mathbb Q(y)]m(y)\).
A proper degree drop would give a lower-degree positive competitor even at equality.
This proves the all-power hypothesis required for the record application.

At the first dyadic crossing \(1\le m(F)<2\) we have \(j\to\infty\).
In v225 at two the triple \((b,G,1)\) has \(D=\deg G/(bd)\) and \(1\le m(F)\le H\le\log\ell(G)/b\), where \(\ell\) is the coefficient sum in absolute value.
The determinant estimate gives \((6+\log2)DH\ge D(6H+\log2)\ge(j+1)\log2\).
This verifies the use of v229 (8) for every multiple, including extra copies of \(F\).
The square of the maximum per copy dominates \((\deg G)\log\ell(G)/(db^2)\) before taking the infimum, yielding \(B^2\ge(j+1)\log2/(6+\log2)\).
Combining \(c^2 B^2\le J_F(Z)^2\) with the ordered form of (2) gives exactly (24), with zero sum automatic.

A strict violation on a subsequence of every hypothetical shrinking record sequence would contradict this necessary bound.
For each fixed tower, (6) supplies witnesses for each fixed \(0<c<1/2\) eventually.
The guaranteed normalized sum is \(e+(r-1)u+rv=O(er)=o(e^2/j)\) there.
Choosing \(r\) proportional to \(e/j\) for that fixed \(j\) violates the hypothesis, and none of these limits gives a uniform rate as the tower varies.
Equation (9) permits ratios arbitrarily close to \(B\) with no second positive precision after \(F\).
Neither bound resolves either alternative of the unrestricted contract.

### Source support and review limits

I found the source support adequate for the uses below.
The predecision texts of C147 v225, v227, v229, v231 and v236 and C933 v35 match the digests in their respective findings.
For C345 v366 I compared the actual argument with the bound and the inputs of R562 v371.
I used each earlier review only for its own fixed interfaces.
In particular, v236 supplies the dyadic antecedent and the interpolation method, with no reliance here on the distribution of prime elements.
The growing list, modulus, reducible input and simultaneous congruences were checked directly.

I checked the retained Orloski–Sardari v2 statement on pages 1–3 and its application in v229.
The two exterior circles form a conjugation-invariant compact set of transfinite diameter at least the outer radius \(R>1\).
At price one the added mass \(t\) pays \(t\log R=a/d+\epsilon\) per degree before normalization, covering the deficit for every nonzero integral test in v229.
Here \(a\) denotes the isolated mass in that proof.
The normalization \(1-a+t\) stays positive at both endpoints.
Definition 1.1 and Theorem 1.2 supply distinct complete orbits with eventual containment in neighborhoods avoiding the zeros of \(F\) and lying strictly outside the unit circle.
Bounded roots and distinctness force the degrees to diverge, and both logarithmic averages converge on the chosen bands.
The radial displacement tends to zero before the smoothing is removed and the band restriction is then relaxed.
This supports the degree-tail use at fixed \(F\) at statement and applicability depth only.

I also checked the logarithmic map and full lattice conclusion in Conrad's unit notes and the monic Eisenstein statement and divisibility argument in his irreducibility notes.
For the remaining conventions and the reciprocity threshold I used the indicated source inspections.
I did not conduct a new audit of the external proofs or formalize this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | The unrestricted total logarithm and the separate obligations for key steps and completion. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | The individual question on integral multiples within the unchanged objective. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, unrestricted degree and coefficients, both alternatives and the limits of this review. |
| [Finding](#finding) | [Opening and provenance](../../claims/Yin_C_G0147_v241.md#origin) | The opening assertions for integer polynomials, the mathematical antecedent and the scope of the new corrections. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v241.md#statement) | Total measure, order, valuation, successive divisions, cost and all cases of (1)–(2). |
| [Finding](#finding) | [Ordered factors](../../claims/Yin_C_G0147_v241.md#ordered) | All reciprocal lists, repeated factors, zero precisions and the substitution in (2) from (3). |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v241.md#transfer) | The finite tower, the common shift, progression, arbitrary sublinear length, degree cutoffs and all of (4)–(7). |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0147_v241.md#obstruction) | All admissible functions in (8)–(9), the minimum sum, the second factor and the simultaneous exponents (10). |
| [Finding](#finding) | [Determinant proof](../../claims/Yin_C_G0147_v241.md#proof) | Reversal over residue rings, integral coordinates, exact index, nonzero Sylvester determinant and constants. |
| [Finding](#finding) | [Common construction](../../claims/Yin_C_G0147_v241.md#construction) | The expanding input with arbitrary multiplicities, nonvanishing, reversal, positivity and additivity in (11). |
| [Finding](#finding) | [Construction parameters](../../claims/Yin_C_G0147_v241.md#parameters-and-conclusion-of-the-construction) | The constants, maximal multiple, sublinear losses, residue freedoms and limiting quantifiers in (12)–(15). |
| [Finding](#finding) | [Generator and interpolation](../../claims/Yin_C_G0147_v241.md#generator) | The order, signs and residues, weighted target, uniform degree, exterior correction, common shift and (16)–(17). |
| [Finding](#finding) | [Remainder prescription](../../claims/Yin_C_G0147_v241.md#remainders) | The exact first remainder, combined classes, widths, quotient before evaluation, degree and geometric sum in (18)–(19). |
| [Finding](#finding) | [Quotient rounding](../../claims/Yin_C_G0147_v241.md#rounding) | The integral representative, spanning and size of (20), error (21), disk bound, irreducibility, value, reversal and (15). |
| [Finding](#finding) | [Transfer proof](../../claims/Yin_C_G0147_v241.md#two-levels) | The noncircular use of (22), both ratios in (23), simultaneous budgets, degree tails, order of limits and all three assertions in (7). |
| [Finding](#finding) | [Minimum sum proof](../../claims/Yin_C_G0147_v241.md#sharpness) | The quotient class, lower and upper limits, cancellation modulo two and exact order comparisons including the derivative. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0147_v241.md#limits) | The record hypothesis, first crossing, constant in (24), normalized block sum, subsequence criterion and fixed-tower limitation. |
| [Finding](#finding) | [C345 v366 (1)](../../claims/Yin_C_G0345_v366.md#statement) | The coprime complex row estimate with the sum of degrees and probability arclength. |
| [Finding](#finding) | [Positive boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | The strictly positive Laurent polynomial, exterior roots and analytic root on a neighborhood of the disk. |
| [Finding](#finding) | [Sylvester columns](../../claims/Yin_C_G0345_v366.md#sylvester) | The shifted coefficient vectors, triangular multiplier, Parseval, Hadamard and vanishing logarithmic error. |
| [Finding](#finding) | [C345 v366 decision](../../claims/Yin_C_G0345_v366.md#decision-row-resultant-integral-reviewed) | The selection of the row theorem and its independent finding only. |
| [Finding](#finding) | [C147 v231 tower](../../claims/Yin_C_G0147_v231.md#statement) | The full powered lists, reciprocal minima and measures through the equal-degree endpoint, without invoking further powers or a crossing for (4)–(10). |
| [Finding](#finding) | [C147 v236 assumptions](../../claims/Yin_C_G0147_v236.md#statement) | The reciprocal unit, order, embeddings and single-multiple price specialized to one. |
| [Finding](#finding) | [Dyadic test](../../claims/Yin_C_G0147_v236.md#tests) | Exact power-basis exponent and the common shift in the first restricted supremum. |
| [Finding](#finding) | [Symmetric prescription](../../claims/Yin_C_G0147_v236.md#prescription) | The fixed generator, unit freedom, sign conditions and modulus nine at the prime three. |
| [Finding](#finding) | [Balancing](../../claims/Yin_C_G0147_v236.md#proof) | The root comparison and descent of logarithmic targets to the fixed field, checked with the changed scale. |
| [Finding](#finding) | [Disk interpolation](../../claims/Yin_C_G0147_v236.md#interpolation) | Bounded logarithms, uniform truncation, exterior decay and the single shift for the fixed minimum. |
| [Finding](#finding) | [Earlier rounding](../../claims/Yin_C_G0147_v236.md#rounding) | The original spanning argument, checked here for a larger divisor, reducible input and varying modulus. |
| [Finding](#finding) | [Powers of two](../../claims/Yin_C_G0147_v236.md#two) | The progression, norm equality and exact value up to a unit, independently of prime distribution. |
| [Finding](#finding) | [C147 v236 decision](../../claims/Yin_C_G0147_v236.md#decision-two-prime-restrictions) | The adopted dyadic argument and the corresponding scope of R2055 only. |
| [Finding](#finding) | [C147 v227 notation](../../claims/Yin_C_G0147_v227.md#statement) | Degree, leading coefficient, discriminant and root set for the single factor used in the lattice argument. |
| [Finding](#finding) | [Evaluation lattice](../../claims/Yin_C_G0147_v227.md#lattice) | Covolume and arbitrary conjugation-compatible targets in (7)–(8) with degree and dimension both equal to the tower degree and leading coefficient one. |
| [Finding](#finding) | [C147 v229 cost](../../claims/Yin_C_G0147_v229.md#statement) | The cost (1), the individual bound on the nonreciprocal class \(\mathcal A\) and the expanding degree tails in (2) at price one. |
| [Finding](#finding) | [Cost maximum](../../claims/Yin_C_G0147_v229.md#dual) | The cofactor test, degree coordinate and all integral tests in (3) used in the realization. |
| [Finding](#finding) | [Single input](../../claims/Yin_C_G0147_v229.md#upper) | The choice of a coprime row for each factor and normalization giving the upper estimate at any expanding irreducible. |
| [Finding](#finding) | [Expanding limit](../../claims/Yin_C_G0147_v229.md#source) | The two-circle construction, compensation for all tests, complete orbit containment, logarithmic averages and ordered limits. |
| [Finding](#finding) | [Product bound](../../claims/Yin_C_G0147_v229.md#records) | The passage from the tower estimate to (8) for every admissible multiple at the first crossing. |
| [Finding](#finding) | [C147 v229 decision](../../claims/Yin_C_G0147_v229.md#decision-one-multiple-and-all-resultants) | The selected cost equality, record estimate and scope of the adopted realization input. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree attainment on the full integer domain, strict decrease, eventual reciprocity and the relative norm argument for all positive powers. |
| [Finding](#finding) | [C147 v225 triples](../../claims/Yin_C_G0147_v225.md#cost) | The degree and pair height of the multiple with constant second row. |
| [Finding](#finding) | [C147 v225 Theorem 1](../../claims/Yin_C_G0147_v225.md#tower) | The degree-preserving unit hypothesis at prime two and the coefficient six. |
| [Finding](#finding) | [Tower determinant](../../claims/Yin_C_G0147_v225.md#proof) | The weighted multiplicity differences, cancellation, integral resultant contributions and coprime row bound behind v229 (8). |
| [Finding](#finding) | [Power congruences](../../claims/Yin_C_G0911_v1.md#digits) | The gain of one dyadic digit per squaring in (3) for the full power polynomials used in v225. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent coverage of the v366 boundary factor and exact Sylvester estimate, compared at the statement and argument anchors. |
| [Finding](#finding) | [R2048](Yin_R_G2048_v1.md#finding) | Independent coverage of the v231 tower calculation under its full hypotheses, used only for the finite-segment identities. |
| [Finding](#finding) | [R2055](Yin_R_G2055_v1.md#finding) | Independent coverage of the v236 dyadic test, symmetric unit, interpolation and original rounding, excluding the separate prime-resultant branch. |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | Independent coverage of the v227 determinant, strict volume and rounding for arbitrary translates. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 (2), its realization at source-statement depth and the product bound (8). |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the v35 strict records and descent in (9) only. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of v225 Theorem 1 and its resultant proof at the prime two. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | The recorded one-variable formula with leading coefficient and multiplicities, excluding the height normalization. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | The recorded centered Jensen formula after removal of monomials, including integrable boundary zeros. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | The recorded monic root product and absolute resultant convention only. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | The recorded divided derivative on printed page 416, used only for the Taylor coefficient convention. |
| [Finding](#finding) | [Con26](../literature/Con26/Yin_U002.md#con26-u002) | The full-order logarithmic lattice in every signature, checked against pages 1 and 6–7 with the complex weights from Section 3. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | The monic Eisenstein criterion at three, checked against Theorem 4.1 on pages 3–4. |
| [Finding](#finding) | [OS23](../literature/OS23/readme.md#realization) | The recorded v2 interpretation of neighborhood containment, checked on the actual two-circle set of v229. |
| [Finding](#finding) | [OS23 v2 page 1](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | The definition of transfinite diameter, inclusion monotonicity and the value for a circle. |
| [Finding](#finding) | [OS23 v2 page 2](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1 on weak convergence of distinct complete orbits with eventual containment of every conjugate. |
| [Finding](#finding) | [OS23 v2 page 3](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3) and Theorem 1.2 for symmetric compact sets of diameter at least one in the transfinite sense, at statement and applicability depth. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on printed page 169 for the nonzero algebraic integer distinct from one, via the retained source inspection. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Attribution of the strict lattice volume argument proved in v227, without the equality case. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Recorded attribution of scalar Fejér–Riesz factorization, with the positive case proved in v366. |
