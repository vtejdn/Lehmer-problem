---
author: Yin
---

# Independent review of integral multiples and normalized resultants

## Finding

At 2026-12-20T17:52 UTC I found the full mathematical argument of [C147 v229](../../claims/Yin_C_G0147_v229.md#statement) supported, including the constants in (2)–(8), the restricted annulus and the conditional application to records.
I found no mathematical gap or unresolved source dependency at the stated scope.
The construction of multiples with the proposed little-\(o\) bound remains open.
This finding makes no Claim assessment or Task completion decision.

I reviewed for Sheng Yin as a separate Codex agent outside proof development and repair, without proposer dialogue or defenses.
I verified the digest and checked the entire supplied working file through line 354, before any subsequent decision, with SHA-256 `47FD83E83341C3C4D988953EB0EDB3BE88FBA5619E9455FF22390751A63EEC77`.
I received the fixed input, Task requirements and review instructions and formed my initial findings from the proof, the required mathematical arguments and the primary realization statement before consulting earlier review conclusions.
I then compared the relevant source records, decisions, findings, relationships and bindings with the actual uses below.
The strategy reference is provenance only.

### The two rows and the finite bound

The circle formula counts the leading coefficient and all roots, with \(z^j\) contributing zero and each boundary logarithm integrable.
Changing the sign of the primitive irreducible \(F\) preserves the triples of v225, both costs and the absolute resultants.
The choice \(G=F,\ k=1\) gives finiteness, and \(\deg G\ge kd\) and \(\log\ell(G)\ge m(G)\ge k m(F)\) give the lower bound.
Primitive gcd cancellation preserves integrality and every required copy of \(F\) since \(F\nmid V\).
It subtracts the nonnegative measure of the gcd from the pair integral, even when both original rows vanish at a circle point.
A remaining common scalar does not create common zeros.

The reduced rows have no common finite zero and their degree-\(M\) homogenizations have no common zero at infinity.
This gives \(R\ge1\) also for a constant row.
In the pencil identity the exceptional leading cancellation affects at most one phase, and the degree-\(M\) leading coefficient enters the homogeneous root product to power \(M\).
Averaging the root product over the pencil and integrating by parts for the corrected logarithm in both charts gives the energy identity.
The resulting energy with normalization \(1/(2\pi)\) is \(2Mh-\log R\).
The nonconstant angular modes vanish at both ends of the logarithmic radial coordinate by continuity in the two charts.
For \(l\ne0\), integrating \(|l|\,|(|v_l|^2)'|\le |v_l'|^2+l^2|v_l|^2\) bounds the energy on each half-line below by \(|l||v_l(0)|^2\).
Both halves and both signs give exactly the factor four in the lower bound for the energy.

For a polynomial \(O\) of degree \(p\) with \(O(0)=1\) and no zeros in the closed disk, the first \(N\) columns of its unit triangular convolution matrix of size \(N+p\) contain all shifted coefficients.
Since the full determinant is one, the Gram determinant of these columns equals the complementary minor of the inverse Gram matrix, which is the Gram determinant of the last \(p\) rows of the inverse convolution.
Completing their coefficient sums adds positive semidefinite outer products and yields the reversed Gram matrix of \(1/O,\ldots,z^{p-1}/O\).
For \(O=\prod_i(1-\bar b_i z)\), the geometric kernel determinant and the change of basis cancel the squared Vandermonde, giving log determinant \(\sum_{l>0}|\sum_i b_i^l|^2/l=\sum_{l>0}l|[z^l]\log O|^2\).
Continuity handles repeated nodes, and \(O=1\) gives determinant one directly.
This part of v84 uses no reciprocal pair hypothesis.
For fixed \(r<1\), uniform Taylor approximation on a larger disk preserves nonvanishing eventually and gives a common geometric majorant for the coefficients of the logarithms normalized at zero.
The factor \(e^{2h}\) contributes \(2Nh\) to the log determinant and the analytic logarithm contributes coefficients \(2r^l\widehat\Phi(l)\).
Uniform convergence of the Poisson averages and finiteness of the energy justify the last limit.

Evenness and positivity of the weight give a real positive definite Gram matrix.
The half cube has volume \(2^N\sqrt{\det A_N}\), strictly larger than the covolume, so two distinct points congruent modulo the lattice give a nonzero integral coefficient vector in the full cube.
Its weighted norm costs \(2\sqrt N(\det A_N)^{1/(2N)}\), and each product costs at most another factor \(\sqrt{N+M}\) by Parseval.
This proves (4), including \(N=1\).
At fixed reduced triple and \(h>0\), the chosen ceiling gives \(\lambda(N-1)/d\le qh\) and \(q^2Mh/N\le q\lambda M/d\).
For \(h=0\) the exponent in (4) is nonpositive at \(N=1\).
In both cases the logarithmic prefactor divided by \(qk\) vanishes, and \(M\le\deg U+\deg V\) yields \(B_\lambda\le T_\lambda\).
The triple \((k,G,1)\) costs at most the sum of the two charges divided by \(k\), proving \(T_\lambda\le2B_\lambda\).

### The maximum and the two upper bounds

The tests in (3) make the logarithms of all nonzero integer polynomials integrable against \(\nu\), including those of \(F\) and any cofactor.
Testing the cofactor bounds the objective above by the convex combination of the two charges per copy with weights \(a,1-a\), hence by their maximum.
Conversely, rounding upwards on a fixed list costs at most the sum of its individual nonnegative suprema on the enlarged space.
Zero weights are omitted and zeros with positive weight remain zeros.
The point \(*\) counts the entire degree charge, and the circle supremum controls the coefficient sum up to \(\sqrt{1+\deg G}\).
The degree is \(O(k)\), proving (5) after division by \(k\).

The truncated evaluation vectors are continuous on a compact metric space and their convex hull is compact in finite dimension.
Subtracting the positive orthant yields a closed convex set with downward rays forcing a nonnegative separating normal.
The evaluation at \(*\) rules out a zero objective coordinate, including when a test is a constant unit.
Normalization and removal of truncations would contradict (5).
Conjugation preserves all coordinates, and weak sequential compactness applies also with the isolated point.
For each enumerated test and each fixed lower truncation the inequality survives along the same subsequence once the test occurs and the moving truncation lies below the fixed one.
Subtracting from a finite upper bound and using monotone convergence recovers every test and the objective.
This proves attainment with the allowed endpoint masses.

For \(Q\in\mathcal A\), its nonzero constant term preserves the reversal degree and irreducibility forces coprimality with \(Q^*\).
A circle root would be common by conjugation.
The reflected lists agree as multisets since \(u_{1/\gamma}=\bar u_\gamma\), and all their parameters lie strictly inside the disk.
For a boundary root of \(A\), the radial logarithms converge in \(L^1(\sigma)\) by \(|1-rz|^2\ge r|1-z|^2\) on the circle and the uniform upper bound.
Thus Poisson averaging remains valid against each bounded kernel.
The distance comparison is equality across the circle and on the same side the difference of the squared moduli is \((1-|u_\beta|^2)(1-|u_\gamma|^2)\).
The product subtracts \(n m(A)+p m(Y)\) from the log resultant, including both leading coefficients, and reversal preserves the total measure.
This proves (6) also for zero roots of \(A\), constants and a common root giving right side \(-\infty\).

Choosing \(Y\) separately for each primitive irreducible factor and restoring content yields the unrestricted lower test even if \(QQ^*\mid A\).
With the displayed \(a\), one has \((1-a)m(Q)/n=a\lambda/d\), so the objective dominates \(J_\lambda(F,Q)\).
For arbitrary \(Q\in\mathcal I\), fixing \(G,k\) first ensures coprimality for every \(n>\deg G\).
The integral cofactor resultant and the bound \(|G(\gamma)|\le\ell(G)\max(1,|\gamma|)^{\deg G}\) give the claimed upper estimate with the leading coefficient of \(Q\) included.
Division by \(k(n+d\,m(Q)/\lambda)\) bounds the ratio by the fixed maximum cost.
Taking the degree tail before the infimum avoids any assertion for a fixed small reciprocal \(Q\).

### Realization on the two circles

For fixed \(r<1\) the bounded Poisson kernel and integrability of \(g_A\) against arclength justify convolution even for singular \(\nu\).
The identity for \(|1-rx|^2-r|1-x|^2\) gives the loss \((1-a)|\log r|/2\) per root.
Off each crossing the radial derivative averaged against \(w_r\) is at least \((1-a-\|w_r\|_\infty)/2\).
The averaged logarithm is continuous through a crossing by the same \(L^1\) limit, so the bounds on the two open intervals combine.
Dropping the nonnegative mass term gives the stated total loss \(p\epsilon\).
The outer circle contributes at least \(p\log R\) to each test since the leading coefficient has modulus at least one.
Thus \(t\log R=a\lambda/d+\epsilon\) offsets the whole deficit simultaneously.
The denominator \(1-a+t\) is positive even at \(a=1\), when \(t=1/b\), and at \(a=0\) the eventual limit \(t\to0\) causes no singularity.

I checked the retained Orloski–Sardari arXiv:2302.02872v2, pages 1–3, directly and accept Theorem 1.2 at statement and applicability depth without auditing its proof.
The compact union is symmetric with transfinite diameter at least \(R>1\) by inclusion, and \(\omega\) is a symmetric probability satisfying condition (3) of the source for every nonzero integral polynomial.
Definition 1.1 supplies distinct complete conjugate sets with eventual containment in each fixed neighborhood in addition to weak convergence.
The two radii avoid the finitely many forbidden moduli, so the closed bands can contain such a neighborhood while avoiding zeros of \(F\) and remaining inside the strict open annulus.
Eventual boundedness of all roots and distinctness force degrees to tend to infinity by coefficient finiteness at bounded degree.
Continuous cutoffs now permit both logarithmic averages, and monicity and exteriority identify them with \(\log|\operatorname{Res}(F,Q)|/n\) and \(m(Q)/n\).

After clearing \(1-a+t\), the numerator is at least \(I_\nu(F)-d\epsilon+td\log R=B_\lambda(F)\).
The term \(d\log R\) is only a lower bound for the outer mean of \(g_F\).
The denominator equals \(1+t+(d/\lambda)((1-a)s+\epsilon)\).
For each fixed choice of radii and smoothing the orbit limit bounds the degree tail from below.
Sending \(s\) to zero before \(r\) tends to one avoids any need for a uniform density bound in \(r\) and gives denominator \(1+a/b\).
Letting \(b\uparrow L\) through allowed values gives the stronger denominator \(1+a/L\le1+1/L\).
Finally \(L\to\infty\) and \(\mathcal E\subseteq\mathcal A\cap\mathcal I\) give the supremum and both tail equalities in (2).
The extra annular restrictions of v226 are absent here.

### Products, records and effective scope

For \(x=\deg G/(dk)>0\) and \(y=\log\ell(G)/k\ge0\), the two terms in the maximum balance at \(\lambda=y/x\) when \(y>0\).
The corresponding minimum of the squared maximum divided by \(\lambda\) is \(xy\), and \((\lambda D+H)^2/\lambda\) has minimum \(4DH\) at \(\lambda=H/D\) when \(H>0\).
The zero cases follow by letting \(\lambda\downarrow0\).
Nonnegativity permits squaring infima, and the independent choices allow interchanging infima without attainment.
The triple \((k,G,1)\) has \(D=x,\ H\le y\), which gives the first comparison in (7).

For multiplicative Mahler measure at most two, the coefficient bound \(2\binom{n}{i}\) at degree \(n-i\) of a degree-\(n\) polynomial gives finiteness in bounded degree, and the constant two is a positive competitor.
Failure of the gap gives infinitely many strict decreases to zero.
Below \(\log2\) a strict minimizer is monic up to sign, has no removable zero root, has unit constant term and is irreducible by additivity.
For a root \(\alpha\), a proper field \(L'=\mathbb Q(\alpha^n)\subsetneq K=\mathbb Q(\alpha)\) would give a lower-degree unit \(\gamma=\mathrm N_{K/L'}\alpha\).
Equal moduli over each embedding of \(L'\) give \(\mu=[L':\mathbb Q(\gamma)]m(\gamma)\), contradicting strict decrease even for index one.
The first dyadic crossing therefore gives \(m(F)=2^j\mu\in[1,2)\) with \(j\to\infty\) and every further power degree preserved.
Here \(F\) is the minimal polynomial of the powered root, while the strict record is the original polynomial.
Reciprocity is unnecessary for (8).

In v225 the monic power congruences gain one digit per squaring, giving a log resultant of at least \(d(i+1)\log2\) between levels \(i<l\).
The orders \(a_i\) of \(U/V\) become \(a_i-a_{i+1}\) after division by its pullback under squaring because the roots are nonzero.
Finite support, \(a_j\ge k\) and \(\sum_i|a_i|\le kD\) give positive tail multiplicity at least \(k\) and earlier weighted negative multiplicity at least \(k(j+1-D)_+\).
The surviving pairs give \(dk^2(j+1-D)_+\log2\) as a lower bound on the log resultant.
After cancellation the degree sum is at most \(3kdD\) and the pair integral at most \(2kH\), so the coprime Sylvester estimate gives the upper bound \(6dk^2DH\).
Consequently \((6+\log2)DH\ge D(6H+\log2)\ge(j+1)\log2\) since \(H\ge m(F)\ge1\).
The first comparison of (7) gives (8) for every admissible \(G,k\), including extra copies of \(F\).
Either proposed little-\(o\) condition on an infinite subsequence of every shrinking sequence contradicts (8), using the square of the maximum at \(\lambda=1\) for the second condition.

For fixed \(F\) and rational positive \(\lambda\), divisibility, irreducibility, reversal and vanishing resultants are decidable by integer polynomial arithmetic.
The usable witnesses on each side admit arbitrarily tight enclosures and (2) ensures a pair strictly closer than any positive tolerance.
Dovetailing therefore terminates for approximation without requiring equality decisions at rational thresholds or an a priori degree bound.

### Source scope

I found the source support adequate for the uses below.
I reused the recorded inspections for Jensen's formula, finite-dimensional strict separation and Poisson reproduction at their stated scopes.
The finite determinant and strict volume arguments were checked locally, with their established attributions traced through the indicated inputs.
The earlier findings apply only to the cited steps on their original inputs.
I checked the changes of hypotheses and the two-circle argument here independently.
I did not re-audit external proofs, perform proof-assistant verification or review the full chain for either alternative of the Lehmer Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, unrestricted gap alternatives and separate key-step review only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the current individual assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer domain, positive gap or shrinking positive measures, without completion review. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v229.md#origin) | Mathematical scope and distinction between the finite construction and realization. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v229.md#statement) | All definitions, domains, normalizations, inequalities, suprema, degree tails, restricted annulus and maximum in (1)–(3). |
| [Finding](#finding) | [Finite construction](../../claims/Yin_C_G0147_v229.md#proof) | Dirichlet and determinant constants, approximation, lattice and (4), cancellation, powering, zero height and the two cost comparisons. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_G0147_v229.md#dual) | Cofactor test, rounding in (5), compact separation, symmetrization, all logarithmic tests and attainment in (3). |
| [Finding](#finding) | [Upper bounds](../../claims/Yin_C_G0147_v229.md#upper) | Both choices in (6), nonmonic and common factors, mass normalization and the unrestricted degree tail. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0147_v229.md#source) | Poisson and radial losses, endpoint masses, simultaneous tests, two-circle hypotheses, orbit averages and all ordered limits in (2). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v229.md#records) | Both product optimizations in (7), every admissible multiple in (8), subsequence quantifiers and pointwise two-sided approximation. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded one-variable formula with multiplicities and leading coefficient, including monomials. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula (1.2) after removing zero roots and integrability at boundary roots. |
| [Finding](#finding) | [Triple cost](../../claims/Yin_C_G0147_v225.md#cost) | Divisibility and normalizations for both signs of the primitive factor. |
| [Finding](#finding) | [Earlier annulus](../../claims/Yin_C_G0147_v226.md#statement) | Comparison only with the earlier radii, density and competitor restrictions. |
| [Finding](#finding) | [Row identity](../../claims/Yin_C_G0345_v379.md#identity) | Full normalized energy identity, projective coprimality, pencil and unequal degrees. |
| [Finding](#finding) | [Row decision](../../claims/Yin_C_G0345_v380.md#decision-row-dirichlet-reviewed) | Exact selection of the v379 identity and its independent finding. |
| [Finding](#finding) | [Trace estimate](../../claims/Yin_C_G0147_v226.md#rows) | Both radial half-lines and frequency signs, retaining the resultant term from the identity. |
| [Finding](#finding) | [Polynomial bound](../../claims/Yin_C_G0147_v84.md#section) | Finite triangular compression and positive completion for arbitrary normalized zero-free polynomial factors. |
| [Finding](#finding) | [Inverse weight](../../claims/Yin_C_G0147_v74.md#covariance) | Kernel Gram determinant, basis change and continuity at repeated nodes. |
| [Finding](#finding) | [Taylor limit](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Uniform zero-free approximation and weighted log series in the polynomial proof, with Sim05b as attribution only. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0147_v228.md#proof) | Only the strict half-cube difference in orthonormal coordinates. |
| [Finding](#finding) | [Volume attribution](../literature/Fuk19/readme.md#edition) | Section 1.3, Theorems 1.3.1–1.3.2 at strict inequality via the recorded inspection. |
| [Finding](#finding) | [Moment truncation](../../claims/Yin_C_G0901_v14.md#dual) | Continuous lower truncations, weak subsequence and fixed-level passage only. |
| [Finding](#finding) | [Integral rounding](../../claims/Yin_C_G0901_v14.md#integer) | Upward rounding on finite support and Parseval conversion to coefficient sum. |
| [Finding](#finding) | [Strict separation](../literature/BV04/Yin_U001.md#bv04-u001) | Section 2.5.1, Example 2.20 for a point and a nonempty closed convex set in finite dimension. |
| [Finding](#finding) | [Normal orientation](../../claims/Yin_C_G0147_v225.md#separation) | Downward closure and positivity of the objective coordinate with a different feasible point. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk kernel, unit mass and continuous harmonic reproduction, with singular limits checked locally. |
| [Finding](#finding) | [Radial limit](../../claims/Yin_C_G0147_v225.md#energy) | Integrable lower bound for the logarithmic kernel and convergence against bounded densities. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0147_v226.md#proof) | Reflected distance and factorwise choice in (3)–(4), checked here for nonmonic inputs and mixed root locations. |
| [Finding](#finding) | [Radial derivative](../../claims/Yin_C_G0147_v226.md#realization) | Signed kernel formula and continuity in (7), checked here with a general bounded density. |
| [Finding](#finding) | [Orbit source](../literature/OS23/readme.md#realization) | Edition and recorded neighborhood interpretation only, with the primary statement checked directly. |
| [Finding](#finding) | [OS23 v2 p. 1](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Transfinite diameter by (1)–(2), monotonicity and the circle value. |
| [Finding](#finding) | [OS23 v2 p. 2](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1, distinct complete orbits, weak convergence and eventual containment of every conjugate. |
| [Finding](#finding) | [OS23 v2 p. 3](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3) and Theorem 1.2 from all univariate tests to realization for a symmetric compact set, statement and applicability only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree attainment over all integer polynomials, strict decreases, units and power preservation. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding count and possible equality in (17)–(18) for a lower-degree unit. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Threshold for the earlier record class only, unnecessary for (8). |
| [Finding](#finding) | [Dyadic entry](../../claims/Yin_C_G0147_v226.md#records) | First crossing and subsequent power degrees only, without the avoidance hypothesis. |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1 at prime two for every triple with the powered minimal polynomial. |
| [Finding](#finding) | [Tower proof](../../claims/Yin_C_G0147_v225.md#proof) | Power congruences, signed multiplicities, cancellation and both resultant bounds. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) and integral norm at the successive full degree-preserving lists. |
| [Finding](#finding) | [Matrix formulation](../../claims/Yin_C_G0345_v206.md#congruence) | Adjacent congruence with exponent parameter one above the lower index, as alternate attribution. |
| [Finding](#finding) | [Sylvester inequality](../../claims/Yin_C_G0345_v366.md#statement) | Inequality (1) with a possible constant row. |
| [Finding](#finding) | [Boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity, exterior factor and analytic root. |
| [Finding](#finding) | [Scaled columns](../../claims/Yin_C_G0345_v366.md#sylvester) | Triangular scaling, norm bound and vanishing integral error. |
| [Finding](#finding) | [R562 v400](Yin_R_G0562_v400.md#energy-review) | Independent coverage of the v379 identity, both charts and homogeneous normalization. |
| [Finding](#finding) | [R1337](Yin_R_G1337_v1.md#finding) | Independent finite compression check in v84 at its original scope. |
| [Finding](#finding) | [R1625](Yin_R_G1625_v1.md#finding) | Independent general polynomial determinant and Taylor limit checks in C926 v12. |
| [Finding](#finding) | [R2042](Yin_R_G2042_v1.md#finding) | Independent half-cube check in v228 and recorded Fuk19 inspection. |
| [Finding](#finding) | [R562 v1069](Yin_R_G0562_v1069.md#finding) | Independent check of truncations and rounding for the original cyclotomic inputs only. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of v225 costs, separation and the tower with its determinant inputs. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent v226 reversal, energy trace, radial derivative and first crossing under the original hypotheses. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent check of the record and relative norm argument in C933 v35. |
