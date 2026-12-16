---
author: Yin
---

# Independent review of compact comparisons and signed Salem residues in C917 v234

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T01:58 UTC I found the full [statement](../../claims/Yin_C_G0917_v234.md#statement) and argument supported, including (1)–(7), the finite determinant estimate (17), the multiplier assertions and the scope of the construction.
I found no unresolved mathematical premise.
The proof gives the growth bound for the unweighted lattice length under \(n/d=o(\mu^{-1/3})\).
The bound \(t l_0>A_q\) holds without it.

I reviewed for Sheng Yin as a separate Codex agent outside proof development, with no collaborator dialogue, proposer defense or repair role.
Before inspection I verified the working file's SHA-256 as `B7239AF3A405133354B76DC7BA693FC54CAB22726BDB5824790CC18DC8C7A13D`.
I reviewed those bytes before any assessment append.
I read the assignment, local rules, Task and allocation, then the candidate and the necessary mathematical inputs.
I formed my first findings on v234 from its own argument before consulting earlier reviews.
The candidate itself cites earlier reviews, and the excerpt of the signed discrepancy input included its assessment rows.
I then compared the actual dependency findings and bindings with the versions used and checked the source passages and records below.
No `mathematics/erratum.md` was present.
This review makes no Claim or Task decision and includes no proof-assistant verification.

### Compact completions and the two size estimates

In v233 the maximal minors generate the unit ideal, so the class of \(u\) generates the quotient by \(G\mathbb Z^m\) and has order \(D\).
The scaled last row forces \(z=l(C/D+\beta_0 h)\) integral.
For integral \(z\), all scaled coefficients are integral exactly when \(l f_m\in\mathbb Z\) and \(l f_m+lb+cz\equiv0\bmod D\).
Substituting \(Dz-lC=\Delta\) gives both formulas for the parameters in (2), including the sign of \(c\Delta/D\).
For positive coupling the two extreme roots are controlled by the weak endpoint signs of the strictly increasing secular function.
For zero coupling the factor \(X-a_0\) can repeat a zero of \(Q\).
Thus the closed endpoint test is exact in both cases.
The positive residues of \(R\) sum to one, so \(R(4)-R(0)\ge1\) bounds \(\beta_0\) by four.
Together with \(0\le a_0\le4\) this gives finite ranges at each \(l\), and \(D(X-2)Q\) is integral.
The empty minor at \(m=1\) and the trivial quotient at \(D=1\) cause no exception.

On the roots of \(H\), the last-coordinate weights \(\gamma_x\) have total mass one, mean \(a\) and variance \(\beta\).
For \(\beta_0\le\beta\) the affine factor in (8) lies between \(a-a_0\) and \(x-a_0\).
For \(\beta_0>\beta\) its minimum occurs at \(\lambda\), where \(K(\lambda),H'(\lambda),\gamma_\lambda\) are positive.
In this latter case the sum \(l(a-a_0)\) is the variation.
Thus \(lt\) bounds the variation in either case, even as \(\beta\) decreases to zero.
Expansion at infinity of the proper fraction gives integral moments at all orders.
The two lifts use \(D_0=2\), so v221 (1) applies also at index zero with positive rate mass \(W_*\le lt\) and circle variation at most \(2lt\).
I checked the curvature interval and the uniform twist bound \(32\sqrt{\mu}\) in its small-parameter case.
The convolution exponential has variation at most \(e^{2\pi V}\), giving the squared constant \(2^{-10}\) and exponent \(-4\pi V\).
All three entries in that minimum are at least \(2^{-10}e^{-8\pi lt}\).
The strict inequality \(\mu<1/q\) gives the asserted strict denominator bound.

The homogeneous coefficient column \(G^{-1}(-vu+yh e)\) and the leading coefficient impose exactly \(v\in\mathbb Z,\ yh=i\in\mathbb Z,\ v\equiv ci\bmod D\).
The covolume is \(D/h=D'\).
The difference \(l(K-H)\) gives the nonzero lattice vector \(l(a-a_0,\beta-\beta_0)\).
Both unscaled parameter differences are bounded in modulus by five since \(0<a<t\) and \(0<\beta<t^2/4<5\).
For \(D>\sqrt{D'}\) the circular gap bound allows repeated residues and gives \(|Dj+ci|\le D/(J+1)<\sqrt{D'}\) with \(1\le i\le J\) and \(i/h\le\sqrt{D'}\).
The other case uses \((D,0)\).
This verifies both upper bounds in (3).

For a general shortest vector, the affine residue multiplier has at most one sign change and any zero is rational, whereas \(\lambda\) is irrational.
The moments \(b_0=v,\ b_1=av+y\) use the variance identity, which cancels the factor \(1/\beta\).
In particular, for either \(s=0\) or \(s=1\),
\[
 a_H\log\rho_0\ \ge\ \alpha\log B-a_H\log(1+t)
\]
because \(a_H\ge\alpha\) and \(\log B\ge0\).
The error divided by \(T\) tends to zero under the hypothesis of (4), as does \(a_H\log5/T\).
Thus (1) and (3) give all three limits, with the factor two for \(D'\).
The variation argument for compact comparisons alone would give no such estimate for arbitrary lattice vectors.

### Arithmetic and distances in the same determinant

The interior embedding of the totally real trace field rules out a split quadratic for \(\tau\).
Its orbit therefore has size \(2d\), with \(d\ge2\), and contributes exactly \(\log\tau\) to the total logarithmic measure.
Cancellation of \(U/H\) preserves the whole trace minimum.
The remaining lifts outside this orbit are torsion by Kronecker, since the complementary monic integral factors have nonzero constant term and roots on the circle.
The sum of the absolute coefficients of the sign polynomial is at most \(\prod_j\big((1+c_j)/6\big)\le1\).
Its pairing is strictly of one sign, so (9) and integrality give \(B\ge1\), also for the empty product.

The conductor bound gives distinct torsion trace distances at least \(16/(64N^4)^2>2\rho\).
Each midpoint therefore selects at most one nearby torsion trace.
The exclusion of primes uses all pairs of their lifts, including the two lifts of a single trace.
It costs at most \(\binom{2s}{2}\) primes and prevents any of these images from being self-inverse.
Raising the distance factor of a small weight to at least \(\epsilon_0\) adds at most \(B\) per affected trace in (10).
For \(x\in T_0\) with \(|r_x|>B/\epsilon_0\), every other contributor to either image lies outside \(T_0\), is torsion and contributes at most one lift per trace.
Their total modulus is at most \(B/\epsilon_0\) by (9), so neither large image can disappear.
The equality case belongs to the small-weight rule.

The single exterior occurrence gives degree preservation at every power by equal fiber multiplicities on an irreducible orbit.
Different powers have different exterior roots and hence disjoint Salem orbits.
Galois equivariance survives summation and cancellation, while the powered moments are a subsequence of integral moments.
Thus \(F_i,G_i\) are integral and \(G_i(z)=w_{i,z}F_i'(z)\ne0\) on the support.
Each minimum defining \(b_{i,z}\) uses a separate preimage.
Dropping the other factors, all at most one, gives \(\prod_z b_{i,z}\ge\Pi^2\), even after complete cancellation on some fibers.
The weighted sum costs at most \(2(s+1)B\) by the triangle inequality.
The monic resultant and arithmetic-geometric mean therefore give precisely one factor \(\Pi\) in (11).

A torsion orbit of order prime to \(p_i\) supplies no new nodes, and otherwise its image has size at most \(\varphi(a)/(p_i-1)\).
This gives (12) before any further losses to overlap.
For (13) the normalized Taylor columns of C230 transpose to the stated rows with no factorials.
Adjoining new nodes uses one copy of each new-to-new and new-to-intersection pair in \(V(F_i)/V(J_i)\).
The cross pairs between \(P_0\) and \(P_i\) are separate because \(J_i\) is torsion.
Full degree makes the Frobenius congruence valid for the actual minimum \(P_i\), yielding \(p_i^{2d}\) in the absolute resultant and \(p_i^{2dk}\) in the determinant.
Unused copies have constant nonnegative exponents between distinct irreducible orbits, so only complete nonzero integral resultants are discarded.
An individual distance can be below one.
The ordinary determinant on the intersection costs at most \(j_i^{j_i/2}\), including the empty intersection.

### Accounting for the powered edges

For a fixed trace pair the only possible assignments are from the lower endpoint across the gap just before the upper one and from the upper endpoint across the gap just after the lower one.
Each assigned distance is at most twice the distance to the midpoint.
At most \(2s\) marked traces can each lose a factor \((6/\rho)^s\) in (15).
This covers complete omission by the small-weight rule.
A pair retaining two assignments has both endpoints marked and distance below \(2\rho\).
At least one endpoint is Salem, and every torsion endpoint passes the strict survival test.
All lifts used by such pairs map injectively within each selected block.
The powered Salem endpoint identifies the block even when the other endpoint occurs at several powers.
Consequently these edges are distinct across pairs and primes, and none is an original edge.

The four cross distances multiply to the square of the trace distance by evaluation of the two reciprocal quadratics.
The trigonometric and hyperbolic derivative formulas for the powered trace give bounds \(p^2\) and \(p^2e^{p\mu}\), including the limiting endpoints.
For a single assignment \(2k^2\ge v_*\) suffices.
For a double assignment the original exponent \(2k^2\) and two powers of the trace distance per prime give \(2v_*\).
Applying the two individual distance bounds to \(v_*\) powers each yields (16).
An edge meeting a removed original torsion lift is reserved once among the removed factors, even if its multiplicity is \(k\).
Every other required powered edge remains in the shortened determinant.
The removed factors number at most \(4skM\) with multiplicity, and the remaining graph has at most \(4r\binom{2s}{2}\le8s^2r\) edges.
The upper and lower bounds estimate the same determinant separately.

On the shortened matrix the order-zero row replacements use original values at earlier neighbors.
The change is triangular with diagonal the inverse product of incident earlier differences, and it fixes every positive-order row.
The generating function gives \(\binom{\ell}{h}\) terms bounded by \(\max(1,|z|)^{\ell-h}\) for \(\ell\ge h\), and zero otherwise.
Thus Hadamard costs at most \(\Sigma/2\) powers of \(M\) for the original row orders and one more per graph edge.
The exterior logarithms, counted with their multiplicities, sum to at most \((k+g_p)\mu\).
These counts include an empty graph and the empty determinant convention.
The factors \(12^{sNv_*}\) and \((3p_*^2)^{4s^2r}\) cover respectively all retained assignments and all double pairs.
This verifies (14), with exactly the positive factor \(\Pi^{k^2+r}\) needed for cancellation.

### Discrepancy and the limiting constant

For (18) I checked C883 v37 with \(J=1,\ \eta=\mu,\ A=C_0,\ B=1\) in its notation.
Both the minimum and the full lift are monic integral reciprocal with constant term one.
The atom deficits are at most the centered discrepancy, so one common grid with multiplicity at most that discrepancy plus two clears all missing factors with the required parity.
The quotient keeps the exterior root and the extra grid has discrepancy at most one per copy.
The circle estimate of C904 v181 applies at an absolute threshold to that quotient.
I checked its single-exterior crossing, weighted endpoint and rounding interfaces.
The first crossing is between \(s'/(2\mu)\) and \(3s'/(2\mu)\) for \(s'=\log(1/\mu)\).
Removing the endpoint and the tail leaves squared energy bounded below by an absolute positive multiple of \(1/\mu\) on the preceding interval of length \(\lfloor1/(10\mu)\rfloor\).
The proper-divisor error per term is at most \(e^{-s'/4+o(s')}\), and the relative length times the logarithm of the crossing index stays bounded.
The localized divisor norm and the angular logarithm estimate thus apply uniformly, including repeated circle roots.
With the minimum and the empty comparison, the discrepancy is at most \(2d-2\), giving the asserted degree bound.

In (17) the cost per block before its multiplicity factor is at most \((n_i/2)\log(MA/n_i)\), using \(j_i\le M\).
The zero block takes factor \(k^2\).
For \(1\le i\le r\), the \(i\)-th allowed prime has ordinary index between \(i\) and \(i+\binom{2s}{2}\), with \(s^2=o(r)\).
The modulus-one prime number theorem and sums through \(r\) and \(r+O(s^2)\) give all three equivalents, so \(p_*\mu\to0\).
The contributions \(\alpha k\) and \((\alpha-1)O(\log r)\) in (12) are \(o(r)\).
Hence \(M\sim2dr,\ v_*\sim3r\).
After division by \(dr^{3/2}\log r\), the prime term tends to \(2\sqrt2\) and the exterior term to \(1/\sqrt2\).
The losses outside \(\log B\) are
\[
 O\left(\frac{s}{\log r}+\frac{\alpha}{\sqrt r}
     +\frac{s^2(\log(2d)+\log r)}{d\sqrt r\log r}\right)=o(1).
\]
Here \(\log(2d)/d\) is bounded even when the degree has no upper bound.
Dividing by \(v_*/r\to3\) gives \(\liminf \alpha\log B/(\sqrt r\log r)\ge1/\sqrt2\), without presuming boundedness of that quotient.
Since \(\sqrt r\log r/T\to(2/3)2^{-1/6}\), the constant in (1) is \(2^{1/3}/3\).
Fixed bounds on all three parameters would contradict (1) on any shrinking sequence.
For \(q\to\infty\), the eventual positivity and \(T>q^{1/3}\log q\) justify the smaller denominator under the same growth hypotheses.

### Compact spectra and changes of numerator

After cancellation, \(H_1'\) alternates at the remaining poles.
Each same-sign gap supplies a different compact root, and matching it to the left pole gives disjoint intervals of total length at most \(t\).
The remaining \(s+1\) matches cost at most \((s+1)t\).
At reciprocal radius \(1/10\) the product of the absolute series norms is bounded by \(\exp((s+2)t/(10-t))\).
The coefficient of \(X^{-j-1}\) is \(b_j/l\), giving (5) and the limit for \(l\) since \(\alpha(s+2)=o(T)\).

The intervals are disjoint on each branch, so each arc boundary meets at most one interval per branch, costing at most four crossings in total.
The unmatched counts are \(2s\) and \(2s+2\), and centering costs two more.
This gives \(2s+8\) even at a doubled endpoint.
Rationality makes the torsion part a complete cyclotomic product with multiplicities.
Removing the other roots costs at most \(2e_K\).
Equation (18) proves the second bound of (5), extended away from zero by the constant term on its left.
Integral \(K\) gives \(e_K=0\) by Kronecker.

For (6) a nonzero residual measure with fewer than \(k_0\) changes admits a separating polynomial in the indicated monomials.
Descartes' bound counts multiplicities, so the imposed separator zeros are simple and exhaustive.
Extending the residue signs across zero positions and multiplying by the alternating derivative signs leaves at most \(n-1-s\) changes.
The multiplier adds at most \(u_f-1\), and each exceptional mass adds at most two even on a previously occupied site.
If the residual measure vanishes, \(N\le e+u_f-1\), or \(N\le e\) for a nonvanishing multiplier.
These bounds give (7) and its refinement, including \(k_0=0\).
The prefix weights are positive by the first-coordinate recurrence.
Pairing the first \(m\) vectors gives the moments through \(2m-2\), and the shifted form gives the last moment \(2m-1\) even for \(m=1\).
There are \(n-2-b\) available equations in the stated degree example.
The cosine example has exactly the displayed \(b\) distinct zeros, so counting Laurent terms would not justify the same bound.

For (19) a segment with \(h\) removed nodes has at most \(h+1\) old changes.
If exactly \(h\) zeros occur with multiplicity, they are simple and multiply the endpoint sign ratio by \((-1)^h\).
An old count of \(h+1\) then forces a new count of one.
Extra zeros and the two exterior segments each pay for all possible lost changes.
The moment identity uses the actual later moments, and \(u_F\le d\) prevents vanishing on the \(d\) positive conjugates.
The surviving ratio can only decrease.
Applying the same zero count separately to the two degree-\(h_0\) factors gives the \(2h_0\) bound, with at most \(h_0\) new exceptional roots after an integral comparison.
Adding the specified constant to \(H'\) keeps its leading coefficient \(n\) since \(n\ge2\), while the residue signs change from constant to alternating.

### Reach and source checks

The lift columns \(z^{n-i}(z+1)^{2i}\) have distinct top degrees \(n+i\) and leading coefficients one.
They retain all \(n\) free coefficients through the middle.
The first two moments control size only after the full integral numerator and denominator have supplied all powered resultants.
The deficient-rank perturbation in C910 v16 is a comparison under its own irreducibility and power hypotheses.
For irreducible \(H\), \(N=n=d\) for every nonzero admissible numerator.
With additional factors \(N\) counts only surviving traces, whereas (4) assumes the bound on \(n/d\).
The v233 inverse applies to the squarefree trace minimum using a new primitive prefix if needed.
Its simultaneous rank argument excludes a left kernel over every prime by the degree bound on the reduced gcd.
It preserves the polynomial being represented, without transferring lattice lengths from a padded representation.
The affine compact example and its sole sextic success at \(q=2\) accord with (3), where \(A_2<0\).

The exact negation of unbounded success would exclude every length, primitive prefix and simultaneous successful pair for every integer \(q\) above some fixed threshold.
The restrictions here establish neither that exclusion nor an unbounded supply.
The exclusion would give a Salem gap only.
An unbounded supply would give genuinely positive total logarithmic measures tending to zero.
Neither alternative of the unrestricted joint contract is settled here.

I found the source evidence sufficient at the uses below.
I checked the retained EP17 preprint, Theorem 3 and the proof on pp. 2–5, including the row ordering and (3) on p. 4.
The adaptation to a shortened confluent matrix is proved locally.
I checked Sha20, Theorem 3.2, (12)–(13) on p. 5, for the weight condition and the exponent involving total edge weight only.
Neither source supplies (14).
I also checked Ked07, Theorem 4 at modulus one, and AF14, Proposition 1 and the necessary direction on pp. 2–3, in the retained originals.

Two classical identifications are useful for registration.
Bel17, pp. 3 and 6–7, gives irreducibility over the rationals and degree \(\varphi(a)\) of the primitive orbit polynomial.
This is the input behind the complete torsion orbits in (12) and (5), distinct from Kronecker's classification.
The bound \(\rho_0\le\sqrt{D'}\) is the square case of Minkowski's theorem in Fuk19, §1.3, p. 11.
The square has area \(4D'\) and the lattice has covolume \(D'\).
The circular gap proof establishes this case directly.
I checked both passages and distinguish Bel17 as an input from Fuk19 as attribution.

For the other established facts I used the precise recorded source inspections below, checking their hypotheses and conventions without auditing the external proofs in full.
The pre-assessment bodies through one final LF of C917 v233, v221, v212 and C910 v16 match the respective digests in R2015, R1927, R1920 and R1668.
The corresponding v80 body differs from R1613's digest.
Its decision records later attribution additions.
I checked the present Vandermonde, divided-difference and Gram formulas directly and used R1613 only at the identified scopes.
The self-reviews of C230 and C43 supply no independent classification of those proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v234.md#statement) | Whole statement, field degrees, root ranges, total logarithm, all hypotheses and conclusions (1)–(7). |
| [Finding](#finding) | [Signed numerators](../../claims/Yin_C_G0917_v234.md#sign-test) | Surviving nodes, ordered signs, moment window, both little-oh hypotheses, constant and fixed bounds. |
| [Finding](#finding) | [Jacobi prefixes](../../claims/Yin_C_G0917_v234.md#prefix) | All representing prefixes, (2)–(4), weak endpoints, least denominator, maximum norm and both scales. |
| [Finding](#finding) | [Moment modifications](../../claims/Yin_C_G0917_v234.md#modifications) | Compact multisets, (5)–(7), arbitrary powers, weights, sign refinement and the two changes of numerator. |
| [Finding](#finding) | [Scaled equations and variation](../../claims/Yin_C_G0917_v234.md#proof) | Both directions of (2), finite search, (8), all lifted moments, rate estimate and both bounds for the shortest vector. |
| [Finding](#finding) | [Separators](../../claims/Yin_C_G0917_v234.md#separators) | Minimum, cancellations, (9)–(10), torsion spacing, excluded primes and strict survival. |
| [Finding](#finding) | [Prime determinant](../../claims/Yin_C_G0917_v234.md#powers) | All powered supports, integral resultants, (11)–(13), first occurrences, intersection costs and simultaneous divisibility. |
| [Finding](#finding) | [Assigned distances](../../claims/Yin_C_G0917_v234.md#distances) | All assignments, omissions, surviving powered pairs, derivative bounds, removal of complete nodes and (14)–(16). |
| [Finding](#finding) | [Remaining edges](../../claims/Yin_C_G0917_v234.md#graph) | Triangular divided differences, unchanged derivatives, row counts, exterior logarithms and the exact power of \(\Pi\). |
| [Finding](#finding) | [Prime estimate and limits](../../claims/Yin_C_G0917_v234.md#finite) | Block logarithms, (17)–(18), prime sums with exclusions, all remainders, constant, subsequences and fixed bounds. |
| [Finding](#finding) | [Coefficient lattice](../../claims/Yin_C_G0917_v234.md#lattice) | Rational cancellation, two moments, transfer from \(N/d\) to \(n/d\) and every limit in (4). |
| [Finding](#finding) | [Compact spectra](../../claims/Yin_C_G0917_v234.md#comparison) | Common roots, multiplicities, matching, series, two semicircles, centering, endpoints and both parts of (5). |
| [Finding](#finding) | [Missing powers](../../claims/Yin_C_G0917_v234.md#sparse) | Annihilation, zero residual measure, coincident atoms, positivity, last prescribed moment and examples. |
| [Finding](#finding) | [Changes of numerator](../../claims/Yin_C_G0917_v234.md#multipliers) | Both directions of (19), tails, automatic survival, replacement bound and additive contrast. |
| [Finding](#finding) | [Construction scope](../../claims/Yin_C_G0917_v234.md#scope) | Full coefficient observation, affine illustration, minimal versus padded traces and exact logical alternatives. |
| [Finding](#finding) | [Source roles](../../claims/Yin_C_G0917_v234.md#sources) | Direct dependencies, recorded inspections, classical identifications and graph comparisons. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and total measure. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives and limits of a Salem exclusion. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Weighted path and arithmetic scope on 16 December 2026 UTC only. |
| [Finding](#finding) | [Path question](../../strategies/Yin_S_G0021.md#construction) | Simultaneous success and use of new prefixes only. |
| [Finding](#finding) | [Jacobi selection](../../claims/Yin_C_G0917_v233.md#decision-two-parameter-integral-completion) | Selected fixed proof and R2015 at the following interfaces. |
| [Finding](#finding) | [Prefix data](../../claims/Yin_C_G0917_v233.md#statement) | Definitions, (1)–(5), strict success, rationality and coverage. |
| [Finding](#finding) | [Earlier separation](../../claims/Yin_C_G0917_v233.md#bounds) | Weighted length in (6) for comparison. |
| [Finding](#finding) | [Affine classification](../../claims/Yin_C_G0917_v233.md#family-statement) | Unique length, parameter choice and polynomial in (10). |
| [Finding](#finding) | [Finite compression](../../claims/Yin_C_G0917_v233.md#proof) | Orthogonal coordinates, positive couplings, endpoint residues, (11) and last cofactor. |
| [Finding](#finding) | [Cyclic quotient](../../claims/Yin_C_G0917_v233.md#arithmetic) | Order of \(u\), representatives, integrality of \(\sigma\), (12)–(14) over the reals. |
| [Finding](#finding) | [Secular function and lift](../../claims/Yin_C_G0917_v233.md#transfer) | Poles, strict signs, exterior rate and unit triangular coefficient map. |
| [Finding](#finding) | [Primitive inverse](../../claims/Yin_C_G0917_v233.md#inverse) | Interpolation, simultaneous reduction, positivity and recovery for the prescribed trace minimum. |
| [Finding](#finding) | [Residues and lattice](../../claims/Yin_C_G0917_v233.md#homogeneous) | Mean, variance, rational cancellation, (18)–(19) and all coefficient conditions. |
| [Finding](#finding) | [Successful parameters](../../claims/Yin_C_G0917_v233.md#uniqueness) | Bounds (20) for \(a,\beta\) only. |
| [Finding](#finding) | [Affine congruence](../../claims/Yin_C_G0917_v233.md#offset) | Identity (21) as used in the affine illustration. |
| [Finding](#finding) | [Compact example](../../claims/Yin_C_G0917_v233.md#calibration) | Original completion, positivity, closed spectrum and (22). |
| [Finding](#finding) | [Affine evaluations](../../claims/Yin_C_G0917_v233.md#endpoints) | Recurrence and (23)–(25) in the classification. |
| [Finding](#finding) | [Other lengths](../../claims/Yin_C_G0917_v233.md#exclusion) | Integer progression (26) at length two and lengths at least four. |
| [Finding](#finding) | [Length three](../../claims/Yin_C_G0917_v233.md#sextic) | Parameters, signs, strict threshold, degree and lift. |
| [Finding](#finding) | [Initial moments](../../claims/Yin_C_G0917_v233.md#mass) | Starting vector and agreement with the compression before reaching the last site. |
| [Finding](#finding) | [Salem equivalence](../../claims/Yin_C_G0917_v233.md#scope) | Minimum and inverse directions, varying representations and quantifiers. |
| [Finding](#finding) | [Jacobi provenance](../../claims/Yin_C_G0917_v233.md#sources) | Source of the original path, starting moments and rate inequality. |
| [Finding](#finding) | [R2015](Yin_R_G2015_v1.md#finding) | Independent v233 coverage of the arithmetic, inverse, residues, affine classification, starting vector and equivalence. |
| [Finding](#finding) | [Path selection](../../claims/Yin_C_G0917_v212.md#decision-hankel-parametrization) | Adopted source of the affine calibration only. |
| [Finding](#finding) | [Path moments](../../claims/Yin_C_G0917_v212.md#statement) | List conditions and normalization in (4). |
| [Finding](#finding) | [Gram recovery](../../claims/Yin_C_G0917_v212.md#proof) | Odd powers and \(D_j=q_{2j+1}\). |
| [Finding](#finding) | [Path integrality](../../claims/Yin_C_G0917_v212.md#integrality) | Forward and reversed divisions and integral expansion for the original moments. |
| [Finding](#finding) | [Even coordinates](../../claims/Yin_C_G0917_v212.md#lattice) | Gram description of the squared path on its even sites. |
| [Finding](#finding) | [Affine list](../../claims/Yin_C_G0917_v212.md#family) | Exceptional weights, recurrence, original lift and length-three moments. |
| [Finding](#finding) | [R1920](Yin_R_G1920_v1.md#finding) | Independent checks of the affine data and adjugate convention. |
| [Finding](#finding) | [Rate selection](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | Adoption of the positive-rate estimate and R1927. |
| [Finding](#finding) | [Rate bound](../../claims/Yin_C_G0917_v221.md#statement) | Equation (1) with a single positive atom, signed circle weights and every nonnegative moment. |
| [Finding](#finding) | [Rate proof](../../claims/Yin_C_G0917_v221.md#curvature) | Crossing, twisted block sum, variation convergence and constants for this use. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | Independent coverage of (1), including small weights and the GK91 method attribution. |
| [Finding](#finding) | [Single real frequency](../../claims/Yin_C_G0147_v186.md#gap) | Paired exponential and quantitative curvature and convolution estimates. |
| [Finding](#finding) | [R1453](Yin_R_G1453_v1.md#finding) | Independent coverage of the single-rate calculation. |
| [Finding](#finding) | [Discrepancy selection](../../claims/Yin_C_G0883_v37.md#decision-common-conductor-gap-adopted) | Signed comparison and selected circle inequality only. |
| [Finding](#finding) | [Angular convention](../../claims/Yin_C_G0883_v37.md#counts) | Half-open arcs, unnormalized counts and centering. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0883_v37.md#signed) | Arbitrary cyclotomic products, parity, clearing and threshold at one exterior root. |
| [Finding](#finding) | [R562 v1884](Yin_R_G0562_v1884.md#finding) | Independent coverage of the signed comparison including empty products. |
| [Finding](#finding) | [Circle estimate](../../claims/Yin_C_G0904_v181.md#statement) | Equation (1) at \(h=1\) for the full reciprocal quotient. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0904_v181.md#location) | First index range with one maximum-modulus term. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0904_v181.md#weighted) | Kernel projection, endpoint removal and tail in (3)–(4). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0904_v181.md#rounding) | Circle case, uniform proper-divisor errors and short interval. |
| [Finding](#finding) | [R562 v1876](Yin_R_G0562_v1876.md#finding) | Independent v181 coverage for the circle estimate. |
| [Finding](#finding) | [Integral exponents](../../claims/Yin_C_G0904_v178.md#rounding) | Exterior pair and compact logarithm in the Möbius transform. |
| [Finding](#finding) | [R562 v1870](Yin_R_G0562_v1870.md#finding) | Independent rounding check with multiplicities. |
| [Finding](#finding) | [Euler product](../../claims/Yin_C_G0904_v176.md#integrality) | Triangular integrality for constant coefficient one. |
| [Finding](#finding) | [Divisor matrix](../../claims/Yin_C_G0904_v176.md#operator) | Absolute row bound yielding the short-interval norm. |
| [Finding](#finding) | [Angular energy](../../claims/Yin_C_G0904_v176.md#energy) | Parseval factor and passage to the boundary for a finite circle multiset. |
| [Finding](#finding) | [R562 v1869](Yin_R_G0562_v1869.md#finding) | Independent checks of the integer exponents, operator and energy. |
| [Finding](#finding) | [Boundary argument](../../claims/Yin_C_G0904_v171.md#phase) | Slope, jumps, mean and extension into the disk. |
| [Finding](#finding) | [R562 v1859](Yin_R_G0562_v1859.md#finding) | Independent check of the argument estimate only. |
| [Finding](#finding) | [Conductor cutoff](../../claims/Yin_C_G0904_v156.md#grid) | The prime-power proof of \(\varphi(a)^2\ge a/2\) and torsion trace degree. |
| [Finding](#finding) | [R562 v1836](Yin_R_G0562_v1836.md#finding) | Independent check of the cutoff at its original scope. |
| [Finding](#finding) | [Powered orbits](../../claims/Yin_C_G0904_v160.md#powered) | Unique exterior occurrence and preserved degree only. |
| [Finding](#finding) | [R562 v1842](Yin_R_G0562_v1842.md#finding) | Independent power-degree check. |
| [Finding](#finding) | [Near-minimality comparison](../../claims/Yin_C_G0904_v207.md#statement) | Extra hypotheses and moment convention excluded from the present test. |
| [Finding](#finding) | [Sign polynomial](../../claims/Yin_C_G0904_v207.md#short) | Orientation at surviving nodes only. |
| [Finding](#finding) | [R562 v1920](Yin_R_G0562_v1920.md#finding) | Independent check of the earlier sign argument within its own hypotheses. |
| [Finding](#finding) | [One-prime selection](../../claims/Yin_C_G0147_v178.md#decision-torsion-degree-cost) | Adopted numerator and cancellation argument. |
| [Finding](#finding) | [One-prime assumptions](../../claims/Yin_C_G0147_v178.md#budget) | Nonzero combined weights, integral moments and degree guard. |
| [Finding](#finding) | [Powered fractions](../../claims/Yin_C_G0147_v178.md#determinant) | Integral moment numerator and nonzero resultant in (3). |
| [Finding](#finding) | [R1435](Yin_R_G1435_v1.md#finding) | Independent coverage of the powered support and resultant. |
| [Finding](#finding) | [Multiprime selection](../../claims/Yin_C_G0147_v184.md#decision-multiprime-salem-mass) | Adopted unfiltered union argument. |
| [Finding](#finding) | [Total variation comparison](../../claims/Yin_C_G0147_v184.md#ratio) | Degree ratio and the different size quantity used in (4) there. |
| [Finding](#finding) | [Union determinant](../../claims/Yin_C_G0147_v184.md#determinant) | First occurrences, torsion intersections, disjoint orbit resultants and size bound. |
| [Finding](#finding) | [R1447](Yin_R_G1447_v1.md#finding) | Independent coverage of these union arguments and the normalized derivatives. |
| [Finding](#finding) | [Degree guard](../../claims/Yin_C_G0230_v1.md#finite-prime-confluent-hypotheses) | Full prime degrees and distinct nontorsion levels. |
| [Finding](#finding) | [Normalized determinant](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Taylor coefficient proof for distinct nodes of any positive multiplicities. |
| [Finding](#finding) | [Prime divisibility](../../claims/Yin_C_G0230_v1.md#confluent-arithmetic-lower-bound) | Unsquared base-to-powered resultant with degree \(2d\). |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-finite-confluent-finding) | Self-reviewed finite construction, Taylor normalization and simultaneous factors only. |
| [Finding](#finding) | [Attribution history](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Recorded additions after the earlier independent review. |
| [Finding](#finding) | [Vandermonde](../../claims/Yin_C_G0917_v80.md#determinant) | Kra99 (2.1), p. 5, and the local alternation proof. |
| [Finding](#finding) | [Row bounds](../../claims/Yin_C_G0917_v80.md#differences) | Dub20 Theorem 12 and LS20 (1) at the monomial and positive definite Gram interfaces. |
| [Finding](#finding) | [Recursive definition](../../claims/Yin_C_G0917_v80.md#divided-differences) | Order zero, distinct nodes and evaluation on original rows. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Independent v80 row calculations and precise Kra99, Dub20 and LS20 source checks only. |
| [Finding](#finding) | [R1967](Yin_R_G1967_v1.md#finding) | Kra99 power determinant as an integral identity before reduction. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0910_v16.md#statement) | Irreducible all-power hypotheses and limits of a deficient observation. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the free reciprocal coefficients. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of this rank distinction only. |
| [Finding](#finding) | [Cosine identity](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | DLMF 18.5.1 and the normalization \(2T_j(Y/2)\). |
| [Finding](#finding) | [R240](Yin_R_G0240_v1.md#chebyshev-damping-whole-finding) | Recorded self-review relationship and first-kind source identification only. |
| [Finding](#finding) | [R240 corrected extraction](Yin_R_G0240_v1.md#c43-v2-corrected-extraction-finding) | Scope of the v2 correction outside the scalar identity. |
| [Finding](#finding) | [Smy08 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product with leading coefficient and multiplicities, natural logarithm. |
| [Finding](#finding) | [Smy08 definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Real algebraic integer of degree at least four, inverse and circle conjugates. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 at the retained edition, monic integral factors without zero roots. |
| [Finding](#finding) | [Spectral theorem](../literature/Bin22/Yin_U001.md#bin22-u001) | Sections 1–2, finite real symmetric matrices in orthonormal coordinates. |
| [Finding](#finding) | [Interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 for the distinct real nodes of the inverse. |
| [Finding](#finding) | [Second-kind convention](../literature/Miy22/Yin_U001.md#word-polynomials-and-reversal) | Monic recurrence in the affine illustration only. |
| [Finding](#finding) | [Scalar locator](../literature/Miy22/Yin_U001.md#definition-recheck) | Published edition and recurrence attribution. |
| [Finding](#finding) | [Divisibility](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.2, 3.9 and 3.11 for coefficient combinations and polynomial gcds. |
| [Finding](#finding) | [Primitive factors](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, via recorded checks of monic factors over the integers. |
| [Finding](#finding) | [Embeddings](../../literature/pdf/Hun74.pdf#page=286) | V.3.8, pp. 260–261, via the recorded extension to a common splitting field. |
| [Finding](#finding) | [Adjugates](../../literature/pdf/Hun74.pdf#page=379) | VII.3.7–8, pp. 353–354, integral adjugate identity via R1920. |
| [Finding](#finding) | [R1626](Yin_R_G1626_v1.md#finding) | Hun74 primitive factorization source check only. |
| [Finding](#finding) | [R1975](Yin_R_G1975_v1.md#finding) | Hun74 primitive products and extension of embeddings only. |
| [Finding](#finding) | [Power sums](../literature/MV25/Yin_U001.md#mv25-u001) | Theorem K.3, p. 350, normalized one-term use in the crossing argument. |
| [Finding](#finding) | [Mat96 edition](../literature/Mat96/Yin_U001.md#mat96-u001) | Original Russian pagination and limits of the finite inspection. |
| [Finding](#finding) | [Finite prime comparison](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Printed p. 417, (5)–(7), nontorsion orbit of preserved degree only. |
| [Finding](#finding) | [Resultant](../literature/Lou97/Yin_U001.md#lou97-u001) | Monic product convention on p. 75 only. |
| [Finding](#finding) | [Primitive orbits](../literature/Bel17/Yin_U001.md#bel17-u001) | Characteristic-zero cyclotomic irreducibility, degree and complete primitive sets. |
| [Finding](#finding) | [Bell definition](../../literature/pdf/Bel17--author-2017.pdf#page=3) | Primitive roots and the divisor factorization. |
| [Finding](#finding) | [Bell degree](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Pages 6–7, Theorem 7 and subsequent irreducibility and degree statements, accepted without a proof audit of irreducibility. |
| [Finding](#finding) | [Minkowski attribution](../literature/Fuk19/readme.md#edition) | Spring 2019 edition and print pagination. |
| [Finding](#finding) | [Volume threshold](../../literature/pdf/Fuk19.pdf#page=14) | Section 1.3, pp. 10–11, compact equality case. |
| [Finding](#finding) | [Square case](../../literature/pdf/Fuk19.pdf#page=15) | Theorem 1.3.2 and lattice extension with Problem 1.13, attribution only. |
| [Finding](#finding) | [R1902](Yin_R_G1902_v1.md#finding) | Earlier recorded Fuk19 compact equality check only. |
| [Finding](#finding) | [Prime counts](../literature/Ked07/Yin_U001.md#ked07-u001) | Theorem 4, absolute error specialized to modulus one. |
| [Finding](#finding) | [Ked07 original](../../literature/pdf/Ked07.pdf#page=3) | Prime count definition and asymptotic with fixed exponent greater than one. |
| [Finding](#finding) | [Descartes](../literature/AF14/readme.md#positive-roots) | Positive real roots with multiplicity for a sparse polynomial. |
| [Finding](#finding) | [AF14 original](../../literature/pdf/AF14--arxiv-v2.pdf#page=2) | Proposition 1 and the necessary direction, pp. 2–3, distinct exponents. |
| [Finding](#finding) | [EP17 edition](../literature/EP17/readme.md#edition) | Retained arXiv:1606.06572v1 pagination. |
| [Finding](#finding) | [EP17 theorem](../../literature/pdf/EP17--arxiv-v1.pdf#page=2) | Theorem 3 and proof, pp. 2–5, simple graph on distinct nodes. |
| [Finding](#finding) | [EP17 ordering](../../literature/pdf/EP17--arxiv-v1.pdf#page=3) | Lemmas 5–6 and nondecreasing moduli. |
| [Finding](#finding) | [EP17 operation](../../literature/pdf/EP17--arxiv-v1.pdf#page=4) | Equation (3), one factor per edge and row estimates through p. 5. |
| [Finding](#finding) | [Sha20 edition](../literature/Sha20/readme.md#edition) | Retained arXiv:2005.07843v1 pagination. |
| [Finding](#finding) | [Sha20 comparison](../../literature/pdf/Sha20--arxiv-v1.pdf#page=5) | Theorem 3.2, (12)–(13), vertex products and total edge weight only. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Bibliographic keys and edition distinctions for the inspected references, including GK91, Kra99, Dub20, LS20, EP17 and Sha20. |
