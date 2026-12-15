---
author: Yin
---

# Periods of bounded Fourier lifts and the two-term numerator

<a id="finding"></a>
## Independent finding on C917 v225

At 2026-12-15T18:08 UTC I found the full [period theorem](../../claims/Yin_C_G0917_v225.md#statement), its consequences and the conditional record criterion mathematically supported at the stated scopes.
For each fixed mixed \(P\) a bounded Fourier budget bounds the least period modulo one.
For \(H_h=X^h(X^h-1)\) this period eventually equals \(4h+1\) for either spectrum.
The cost of arbitrary disk corrections therefore diverges in the mixed case even without a bound on \(A_h\).
The estimate (13) remains a sufficient condition with an unproved hypothesis.

I reviewed for Yin as a separate Codex agent outside proof development, with no collaborator dialogue, author defense or participation in a repair.
I verified the working file's SHA-256 before inspection as `5A6AB78C5BDAD5D3E7BEBE112A02462353C02E3E67CF3429D39027CE7592EF96`, before any later assessment append.
I read the assignment, governing rules and Task scope, then the candidate and the necessary mathematical arguments and source evidence.
The candidate itself names earlier reviews of dependencies.
I formed my first findings before consulting those reviews, then compared their actual bindings and reasoning at the scopes below.
There was no project erratum file.
This is a mathematical review of that revision, without a new audit of the original external proofs or a proof-assistant verification.

### Why bounded lifts have bounded periods modulo one

The shift has multiplier \(\zeta\) in the stated convention.
Irreducibility and positive measure exclude torsion roots, so the cyclic multiplier \(P(\zeta)\) is invertible on every grid.
Sanders's Theorem 1.1 applies to the integer defect at the fixed bound \(\max(1,V\sup_{\mathbb T}|P|)\).
It gives finitely many signed classes with length bounded independently of \(N\), allowing repetitions and unrelated subgroups.
The empty list gives the zero lift.
After extraction the bounded moduli and their residues are fixed.
Their common period \(D_0\), taken to be one for an empty bounded list, divides every remaining \(N_i\).
Inverting on that grid gives a real \(g_0\) whose coefficients extend by zero on larger grids.
Its norm is fixed even if the inverse multipliers on those larger grids are unbounded.

For an isolated limiting defect, the finite pairing in (2) reads \(\sum_s u_s b_s\) with exponent \(-s\) in \(D\).
For each fixed \(m\), pairing with \(K_m\) thus gives the triangularly weighted sum of the \(b_s\beta^{-s}\).
These sums converge to \(D(\beta)\), as do their dyadic Cesàro means.
For \(r=|z-\beta|>0\) the terms with \(2^jr\le2\) contribute at most four to \(r\sum_j K_{2^j}\), and the geometric tail contributes at most four.
At \(r=0\) the product vanishes.
For the averaged kernel \(T\) this gives \(\|PT\|_{\infty,\mathbb T}\le 8\sup_{z\in\mathbb T}|P(z)/(z-\beta)|/J\), using the polynomial quotient at \(\beta\).
The limit in \(i\) is taken for each fixed test before sending \(J\) to infinity.
This forces \(D(\beta)=0\), and monic division after a monomial shift gives an integral Laurent quotient, including zero.

For a smallest remaining modulus \(q\), the lcm \(D\) of its group has bounded \(D/q\).
Each outside modulus \(q_j\ge q\) has \(q_j/\gcd(q_j,q)\to\infty\), hence \(q_j/\gcd(q_j,D)\to\infty\) by (4).
Splitting into \(D\)-classes uses boundedly many offsets.
After extraction the finite clusters have fixed signed displacements, with diverging circular separation between clusters.
For each outside class and each shift, the forbidden translate indices form at most one class modulo \(q_j/\gcd(q_j,D)\), a divisor of \(N_i/D\).
The sum of their fractions tends to zero for a fixed shift.
Thus radii can grow while the union bound stays below one, the window stays shorter than \(D\) and other clusters stay outside.
This also works with no outside terms.
Each chosen window then sees exactly its cluster, including all coincident signs.

A good translate is needed only to prove divisibility for that cluster.
Since \(S^{-s}\) moves a class center by \(s\), (5) holds on the entire cyclic group, including intersections avoided in the window.
The integer sequence removed has norm at most the coefficient length of the fixed quotient because each class indicator has norm one.
Different clusters may use different windows.
After each whole group is removed the norm is still bounded on the extracted subsequence, and there are only finitely many stages.
Invertibility forces the final remainder to vanish.
Thus \(f_i-g_0\) is integral and \(D_0\) is a period modulo one, contradicting escape of the least periods.
The real periods themselves can grow as in the singleton example.

### Disk measures and specified exterior weights

Clearing the first \(d\) rational moments works bilaterally because both end coefficients are units, giving periodic states modulo \(M\).
The Poisson probabilities preserve nonnegative moments and the variation bound, with only original boundary masses contributing to singletons.
For \(Mt_{n+1}\) and \(z\,d\eta\) the general atomic reduction applies from index zero, including \(M=1\).
The moments of the atomless part have vanishing mean square and the atomic almost periods in the residue lattice have bounded gaps.
Their intersection with the good translates gives the congruence at every bilateral index by closedness.
Uniform accuracy below \(1/M\) then forces an exact period of the atomic coefficients, hence finite torsion support.
Undoing the shift gives a real \(f\) with \(\pi(f)=\pi(t)\), including empty support, and norm equal to the surviving variation.
The integral differences in (7) are precisely the Laurent coefficients needed for the polynomial numerator.
With \(q\) bounded and whole-orbit weight bounded, its integer coefficients are bounded, and \(\alpha^q-1\ne0\) makes each pair \((q,G)\) determine the vector.
Finiteness in the unit ball gives separation of nonzero vectors from zero.

In (8) the shifted exterior weights are \(\alpha c_\alpha\), with finite sum of moduli, and the shifted disk measure has variation at most \(V\).
The distinct simple interior poles persist and their logarithmic sum is at most \(m(P)\).
The transform estimate and rationality in C147 v201 thus apply.
The residue at \(1/\alpha\) is \(-c_\alpha\).
Conjugacy of the poles forces all expanding roots to occur, and the equivariant residues give rational bilateral moments.
Inverting the first \(d\) moments over the splitting field forces equivariance of any extension, so transitivity gives uniqueness.
Subtracting the nonexpanding orbit weights can increase disk variation, but no subtracted node is torsion.
The atomic reduction forces exact cancellation at every neutral orbit node and leaves the original torsion mass bounded by \(V\).
This explains why the same \(L(P,V)\) works without a contracting-weight estimate.

### All translated congruences and the full period

The \(d+N\) interpolation nodes are distinct and monic reduction is integral.
The coefficient of \(X^{d+N-1}\) in the interpolant uses the reciprocal derivatives in (10), in particular the factor \(\zeta/N\) on the grid.
The weights on the orbit are nonzero and equivariant.
Positive indices cover every grid residue, and the coefficients of \(Q\) modulo \(X^N-1\) realize all integral differences by the permutation \(n\mapsto -n-1\).
The Fourier norm dominates each coordinate, giving a minimum on each fixed grid.
Atomic reduction and passage to a common multiple give one inequality in (11), and the Fourier weights of each enlarged lift give the reverse one.
No attainment across grids is required.

For (12) put \(F=(X^q-1)H\) and let \(J\) represent \(F/P\) modulo \(X^N-1\) over \(\mathbb Q\), with \(\deg J<N\) or \(J=0\).
The simultaneous tests on all translates of (10) read
\[
  (S^q-I)f_0(n)=\frac1N\sum_{\zeta^N=1}\zeta^{n+1}J(\zeta)
              =[X^{(-n-1)\bmod N}]J .
\]
They test every coefficient, so integrality gives \(F-PJ\in(X^N-1)\mathbb Z[X]\) by monic division.
Conversely an integral ideal representation gives \(J\) by reducing its coefficient of \(P\), since \(P\) is invertible on the rational grid.
The recurrence propagates the corresponding integral differences of \(t\) backwards.
Adding \(PQ\) preserves the orbit weights and adding \((X^N-1)J\) with integral \(J\) preserves the grid while changing orbit weights by \(J(\alpha)/P'(\alpha)\).
The exact moments through \(2d-1\) recover the monic polynomial at known degree because the Hankel determinant equals \((\det W)^2\prod_\alpha w_\alpha\ne0\).
This uses the full arithmetic input beyond the deficient observations in C910 v16.

Taking \(q=N\) in (12) gives a period, so the least period \(q=\pi(t)\) divides \(N=4h+1\) by division with remainder.
In the integral quotient \(X^N=1\), so one may remove \(X^h\) and multiply by \(X(1+X^h+X^{2h}+X^{3h})\).
This gives \((X^q-1)(1-X)=0\) without dividing by \(X^h-1\).
Evaluation gives divisibility in \(\mathbb Z[\alpha]\) with nonzero algebraic integer quotient, hence
\[
 \log D_N\le\log D_q+\log D_1\le 2d\log 2+(q+1)m(P).
\]
The periodic count in C904 v1 is \(D_N\), and its two frequency bounds change \(d\log r_N\) by at most \(d\log d+(d-1)m(P)\).
For fixed \(P\) the neutral factors contribute \(O_P(\log(2N))\) by Wus02 and the bound by two, consistent with the corrected direction of Lind's exceptional inequality.
Thus \(\log D_N/N\to m(P)>0\).
If \(q<N\) infinitely often, then \(q\le N/2\) there, giving an upper limit at most \(m(P)/2\) on that subsequence.
The full period follows, and a bounded subsequence of disk infima would give actual corrections within one extra unit, contradicting (1) in mixed spectrum.

### Returns, hyperbolic examples and the conditional gap

In the finite-dimensional torus of neutral coordinates, take a convergent subsequence of powers with successive gaps tending to infinity.
The powers at those gaps tend to the identity by taking ratios of successive terms.
Along them the neutral denominators tend to \(\beta-1\ne0\), the contracting contributions decay, and each expanding quotient is \(O_\alpha(|\alpha|^{-2h-1})\) along all indices.
Thus \(A_h\to0\) along the returns, with all indices available in the hyperbolic case.
Even before using the full period, finiteness at fixed \(C,V\) excludes infinitely many simultaneous successes because a nonzero expanding weight tends to zero.
The admissible set for \(A_h\le1,\ h\ge d\) is nonempty and in mixed spectrum only finitely many indices can improve or tie one chosen cost, so the grid minimum over it is attained.

For hyperbolic \(P\) the central monomial gives decay on both sides of the circle and a bounded grid norm by the continuous Riemann sum.
The grid lift is real by conjugate symmetry and its defect is integral by periodicity and (10).
A bounded subsequence of least periods would fix one \(q\) on a further subsequence.
The first \(d\) integral differences would then tend to zero and eventually vanish together, impossible by Vandermonde inversion and nontorsion.
For the two-term numerator the uniform grid bound follows from \(|H_h|\le2\) there, despite eventual full period.

In (13) both bounds must hold for the same \(P,h\).
The minimizing lift gives all nonnegative integral moments, with combined variation at most \(1+K\) and a nonempty distinct expanding list of logarithmic sum \(m(P)\).
For (11) one extra unit suffices, and shifting positive-only moments costs at most a factor \(e^{m(P)}<2\) on the exterior part.
In C147 v201 the radial transform bound controls the logarithmic mean, while the integer germ gives separation at the first nonzero coefficient.
The energy bound and the rounding collision in v199 give a relation of bounded length.
The descent in v154 is used only through the specialized residual pair with torsion common zeros.
For reduced denominator \(D(0)=1\), the lowest coefficient of the residual denominator makes its scalar integral even when \(D\) has torsion zeros.
The records satisfy \(m(P)<\log 2<1\), so for a common variation bound \(B\) the choice \(H=1+K(B)\) in v201 is uniform.
The cyclotomic multiple of the denominator has bounded support and unchanged measure, so DS17 gives a gap for positive total expansion.
No bound on the number of grid nodes enters.

If positive total logarithmic measures approach zero, the coefficient bound \(2\binom rj\) below \(\log 2\) in each degree \(r\) gives attained positive minima through the input degrees.
Choosing the first attaining degree excludes zero roots and nontrivial factorizations by additivity.
Below \(\log 2\) the leading sign normalization gives a monic polynomial with unit constant term, and constants cannot be minimizers there.
Smyth's strict threshold yields reciprocity and constant term one eventually.
These records would contradict the uniform gap from (13).

The negation of (13) requires for each finite \(K\ge0\) a record for which **every** \(h\ge d\) with \(A_h\le1\) has \(B_h>K\).
It supplies no convergence of the record measures to zero and would refute only the proposed estimate.
The fixed-\(P\) divergence also leaves open how the best admissible index varies with \(P\).
Strictness forces every proper relative norm to be torsion, ruling out a proper power field since the corresponding power of the norm would be nontorsion.
The nonzero grid weights form full Galois orbits, so C147 v178 applies with \(B_0=1+K\) for each prime.
If \(k/d\le C\), the stated fixed prime gives a positive lower bound \((\log p/(1+C)-\log(2(1+K)))/(2(p+1))\).
The convex volume comparison needs the variation bound for every real combination in the body and independent integral germs.
Its bound follows from \(e^H=e^G(1+(1+8\sqrt2)\sqrt B)^2\) and the symmetric volume estimate.
It does not exclude a single affine lattice point.

### Source scope

I used the recorded primary-source inspections for the stated conventions, Sanders's signed cosets, the fixed-polynomial growth estimate and Smyth's threshold.
The Fejér weights and interpolation formula have matching attributions, and both computations are explicit.
The homoclinic and square-summable comparisons do not give the present norm estimate.
The earlier findings on denominator normalization and volume attribution are reflected in the current texts of C147 v201 and v205.
I found no unresolved mathematical input or missing direct attribution in C917 v225.

<a id="wiener-source"></a>
The atomless mean-square calculation in [C147 v190](../../claims/Yin_C_G0147_v190.md#atomic) has a separate attribution omission.
After checking local source records I identified it as the atomless case of Wiener's lemma and checked [Cuny, Eisner and Farkas, arXiv:1701.00101v6, p. 1, Theorem 1.1](https://arxiv.org/pdf/1701.00101v6#page=1).
The statement uses finite complex circle measures and moments with exponent \(+n\).
The atomic sum is zero here, and replacing \(1,\ldots,N\) by \(0,\ldots,N-1\) costs \(O(\|\omega\|_{\rm TV}^2/N)\).
Only the one-sided formula is relevant.
The local geometric-kernel argument proves it directly, so this is attribution alone.
The [2019 article](https://doi.org/10.1016/j.aim.2019.02.005) needs bibliography registration and the attribution belongs with that earlier calculation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v225.md#statement) | Irreducible unit polynomial of positive total logarithmic measure, all budgets and periods in (1), and the singleton example. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_G0917_v225.md#proof) | Whole argument for (1) from finite defects through the contradiction on a subsequence. |
| [Finding](#finding) | [Local division](../../claims/Yin_C_G0917_v225.md#local) | Pairing, Fejér expansion, dyadic bound, order of limits and Laurent divisibility. |
| [Finding](#finding) | [Residue classes](../../claims/Yin_C_G0917_v225.md#periods) | Multiplier, signed cosets, finite extractions and bounded-period inverse. |
| [Finding](#finding) | [Growing moduli](../../claims/Yin_C_G0917_v225.md#groups) | Reduced ratios, splitting, circular distances, forbidden fractions and windows. |
| [Finding](#finding) | [Global subtraction](../../claims/Yin_C_G0917_v225.md#subtraction) | Shift convention, all translates including intersections, uniform norm and termination. |
| [Finding](#finding) | [Disk corrections](../../claims/Yin_C_G0917_v225.md#disk) | Bilateral periodicity, sweep, shifted atoms, (6)–(7), finiteness and separation. |
| [Finding](#finding) | [Exterior terms](../../claims/Yin_C_G0917_v225.md#exterior) | Shifted germ in (8), all poles, residue signs, unique extension and original torsion budget. |
| [Finding](#finding) | [Grid construction](../../claims/Yin_C_G0917_v225.md#construction) | All hypotheses of (9), interpolation in (10), integer differences, minima and disk infimum (11). |
| [Finding](#finding) | [Integral quotient](../../claims/Yin_C_G0917_v225.md#quotient) | Both directions of (12), coefficient indices, changes of representative and exact recovery of the polynomial. |
| [Finding](#finding) | [Simultaneous returns](../../claims/Yin_C_G0917_v225.md#returns) | All three root regimes, subsequence versus full sequence, simultaneous finiteness and attainment. |
| [Finding](#finding) | [Full period](../../claims/Yin_C_G0917_v225.md#full-period) | Divisor, unit multiplication, integral norm, fixed-polynomial limit and divergence of the infimum across grids. |
| [Finding](#finding) | [Hyperbolic case](../../claims/Yin_C_G0917_v225.md#hyperbolic) | Both examples, actual bounded lifts, Riemann sum and escaping least periods. |
| [Finding](#finding) | [Record criterion](../../claims/Yin_C_G0917_v225.md#criterion) | All quantifiers of (13), alternatives for the lift and reduction from the full integer-polynomial domain. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v225.md#limits) | Exact negation, fixed versus varying polynomials, prime inequality and volume comparison. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0917_v225.md#sources) | Direct inputs, attribution, earlier findings, comparisons and fixed-polynomial qualification. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original total measure and completion alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted quantifiers for the conditional implication, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 scope of the full arithmetic observation and weight question only. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, leading coefficient, multiplicities and circle roots. |
| [Finding](#finding) | [Fourier convention](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Average on the group and absolute sum on the dual. |
| [Finding](#finding) | [Signed coset theorem](../literature/San20/Yin_U001.md#san20-u001) | Theorem 1.1 at fixed norm for integer functions on arbitrary finite cyclic groups. |
| [Finding](#finding) | [Sanders edition](../literature/San20/readme.md#arxiv-v5) | Preprint v5, pp. 1–2, statement scope. |
| [Finding](#finding) | [Fejér weights](../literature/Sil12/Yin_U001.md#sil12-u001) | Section 6 with parameter one less than the kernel length, for attribution. |
| [Finding](#finding) | [Lagrange basis](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 with distinct complex nodes. |
| [Finding](#finding) | [Disk sweep](../../claims/Yin_C_G0147_v186.md#torsion) | Probability kernels for all disk points and variation contraction only. |
| [Finding](#finding) | [Periodic atoms](../../claims/Yin_C_G0147_v190.md#atomic) | General bilateral residues modulo an arbitrary positive integer, including the shifted use and (11). |
| [Finding](#finding) | [Wiener attribution](#wiener-source) | Theorem 1.1 on p. 1 of arXiv:1701.00101v6 for the atomless calculation in v190 only. |
| [Finding](#finding) | [Integral numerator](../../claims/Yin_C_G0904_v205.md#transport) | Expansion at infinity for the integral difference sequence, allowing the zero numerator. |
| [Finding](#finding) | [Orbit comparison](../../claims/Yin_C_G0904_v205.md#statement) | Orbit-only hypothesis of (1) for comparison. |
| [Finding](#finding) | [Moment theorem](../../claims/Yin_C_G0147_v201.md#moments) | Finite nonempty expanding list, disk variation, integral indices starting at zero and gap for the sum. |
| [Finding](#finding) | [Rationality](../../claims/Yin_C_G0147_v201.md#poles) | Nonzero integral germ, radial characteristic, rational coefficients and denominator argument. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0147_v201.md#transform) | Actual poles and logarithmic mean at avoiding radii, also for the shifted measure. |
| [Finding](#finding) | [Selected expansion result](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Selection and exact support for the two different uses. |
| [Finding](#finding) | [Deficient observations](../../claims/Yin_C_G0910_v16.md#statement) | Degree-preserving reciprocal input and rank threshold for the comparison. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Aggregate rank on the reciprocal perturbation space. |
| [Finding](#finding) | [Restricted tests](../../claims/Yin_C_G0910_v16.md#filters) | Scope of tests determined by compressed data compared with full moment recovery. |
| [Finding](#finding) | [Neutral returns](../../claims/Yin_C_G0345_v579.md#slow) | Simultaneous recurrence in the neutral torus only. |
| [Finding](#finding) | [Localized comparison](../../claims/Yin_C_G0345_v579.md#compactness) | Square-summable defect and its cancellation, for comparison. |
| [Finding](#finding) | [Homoclinic comparison](../literature/LS99b/Yin_U001.md#ls99b-u001) | Example 3.4 on two-sided convergence only. |
| [Finding](#finding) | [Periodic growth](../../claims/Yin_C_G0904_v1.md#periodic) | Index, shortest frequency bounds and limiting rate for a fixed nontorsion unit. |
| [Finding](#finding) | [Lind edition](../literature/Lin82/readme.md) | Section 4, p. 55, count and limit with the exceptional inequality corrected. |
| [Finding](#finding) | [Logarithmic form](../literature/Wus02/Yin_U001.md#logarithmic-form) | Nonzero two-logarithm form with integral coefficients and fixed field. |
| [Finding](#finding) | [Neutral factors](../literature/Wus02/Yin_U001.md#unit-circle) | Logarithmic loss at each fixed neutral conjugate for every positive exponent. |
| [Finding](#finding) | [Strict record](../../claims/Yin_C_G0901_v80.md#statement) | Minimum through its degree and first attainment. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0901_v80.md#records) | Descending minima under the zero-infimum hypothesis only. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and scope of the source inspection. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict inequality for nonzero algebraic integers other than one and exact reciprocal identity. |
| [Finding](#finding) | [Power fields](../../claims/Yin_C_G0345_v588.md#norm) | Relative norm for each proper subfield and preservation of degree. |
| [Finding](#finding) | [Prime budget](../../claims/Yin_C_G0147_v178.md#budget) | Inequality (1) with all nonzero nodes, unrestricted torsion orders and full power degree. |
| [Finding](#finding) | [Prime argument](../../claims/Yin_C_G0147_v178.md#determinant) | Resultant divisibility, nonzero powered nodes and the degree-preserving bound. |
| [Finding](#finding) | [Convex volume](../../claims/Yin_C_G0147_v205.md#volume) | Symmetric body, volume threshold and independence of integral germs. |
| [Finding](#finding) | [Moment application](../../claims/Yin_C_G0147_v205.md#application) | Common exterior list and variation over the entire body, for comparison. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Real square-summable pair and separation needed in v201. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Variance bounds and choice of digit range before band energy. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform finite shift count and threshold recursion. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy and coefficient error strictly below separation. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Through the bounded residual Laurent pair with torsion common zeros only. |
| [Finding](#finding) | [Bounded relation](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on codimension at least two with trivial twists and the ALS15 comparison. |
| [Finding](#finding) | [Lattice quotient](../../claims/Yin_C_G0345_v236.md#descent) | Primitive relation, retained specialization and finite branching. |
| [Finding](#finding) | [Fixed support](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for the nonzero completed denominator of bounded length. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure versus absolute height in norm descent. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Quotient convention in the rationality comparison. |
| [Finding](#finding) | [Integral series](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 attribution in v201. |
| [Finding](#finding) | [Single prime](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Norm divisibility and disjointness for a degree-preserving prime only. |
| [Finding](#finding) | [Evaluation determinant](../../claims/Yin_C_G0147_v205.md#evaluation) | Integral Taylor minor, orthogonalization, weighted determinant and real evaluation. |
| [Finding](#finding) | [Density estimate](../../claims/Yin_C_G0147_v205.md#density) | Change of variables and cancellation of sampled values. |
| [Finding](#finding) | [Symmetric body](../../claims/Yin_C_G0147_v205.md#convex) | Projected density estimate leading to the square root of the rank. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including boundary zeros in the volume comparison. |
| [Finding](#finding) | [Determinant identity](../literature/For19/readme.md#edition) | Andréief attribution in the current evaluation argument. |
| [Finding](#finding) | [Marginals](../literature/Kla22/readme.md#edition) | Log-concavity under projection of the uniform law of a convex body. |
| [Finding](#finding) | [Lattice threshold](../literature/Fuk19/readme.md#edition) | Attribution for strict volume inequalities on the unit lattice. |
| [Finding](#finding) | [R1453 v1](Yin_R_G1453_v1.md#finding) | Disk sweep in C147 v186, without the separate Pisot estimates. |
| [Finding](#finding) | [R1464 v1](Yin_R_G1464_v1.md#finding) | Bilateral atomic reduction in C147 v190, without prime hypotheses. |
| [Finding](#finding) | [R1477 v1](Yin_R_G1477_v1.md#finding) | Both uses of C147 v201 and the scope of its normalization attribution. |
| [Finding](#finding) | [R0562 v1915](Yin_R_G0562_v1915.md#finding) | Integral numerator and orbit-only comparison in C904 v205. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Limits of the rank-deficient tests in C910 v16. |
| [Finding](#finding) | [R0562 v716](Yin_R_G0562_v716.md#finding) | Neutral returns and the localized comparison in C345 v579. |
| [Finding](#finding) | [R0562 v1278](Yin_R_G0562_v1278.md#finding) | C904 v1 periodic data and the direction of the exceptional inequality. |
| [Finding](#finding) | [R0562 v1139](Yin_R_G0562_v1139.md#finding) | C901 v80 strictness and selection of records. |
| [Finding](#finding) | [R0562 v725](Yin_R_G0562_v725.md#finding) | C345 v588 norm argument for power fields. |
| [Finding](#finding) | [R1435 v1](Yin_R_G1435_v1.md#finding) | C147 v178 determinant bound with arbitrary torsion collisions. |
| [Finding](#finding) | [R1482 v1](Yin_R_G1482_v1.md#finding) | C147 v205 moment volume restriction and attribution limits. |
| [Finding](#finding) | [R1473 v1](Yin_R_G1473_v1.md#finding) | C147 v199 separation and collision estimates used in v201. |
| [Finding](#finding) | [R1408 v1](Yin_R_G1408_v1.md#finding) | C147 v154 residual pair before the monic specialization. |
| [Finding](#finding) | [R0562 v236](Yin_R_G0562_v236.md#finding) | C345 v236 geometric codimension and lattice restriction. |
| [Finding](#finding) | [R0509 v1](Yin_R_G0509_v1.md#current-finite-prime-finding) | Self-review of the finite-prime norm step only, also checked independently in R1435. |
