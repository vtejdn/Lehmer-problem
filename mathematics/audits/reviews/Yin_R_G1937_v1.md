---
author: Yin
---

# Compatible roots on periodic quotients and the cost of integral lifts

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T17:43 UTC I found the full statement and argument of [C917 v223](../../claims/Yin_C_G0917_v223.md#statement) supported, including the examples, the fixed-input limits and the conditional transfer (14).
The proof establishes no uniform interval exclusion and supplies no sequence of positive measures tending to zero.
This finding makes no Claim or Task decision.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue or proposed repair.
Before inspecting the working file I verified SHA-256 `C048C60605AF941CB8F69A405423DEAE725E027A44030A2527FAC12FB419DE59`.
The scope ends with the input notes before any later decision.
I read the assignment, rules, contracts, candidate and necessary mathematical arguments, forming my initial findings before consulting prior project review findings.
The candidate itself identifies two earlier self-reviews.
I then compared the relevant decisions, findings and their bindings at the scopes below.
I found no project erratum file.

### The same root and the same lattice

An additive root extends rationally and commutes with its own power, hence acts on the one-dimensional \(K\)-space \(K\) by a scalar.
A field root generates \(K\) since its power does, and integrality of the root and its inverse puts the automorphism on \(O\).
For each multiplication matrix \(A\), C261 applies to this invariant full lattice.
Nonsingularity of \(A^n-I\) permits the initial choice of a representative, and the sum of the weighted rounding errors telescopes to \((A^n-I)x_0\) in the prescribed class.
Subadditivity turns the determinant limsup lower bound into a trajectory entropy lower bound.
Restriction from the rational space and GBV15 with denominator one give the reverse bound.
The entropy values are \(H\) and \(H/q\) with all embeddings counted, even though rational coinvariants vanish.

For \(m\mid n\), the congruence \((n/m)s_n\equiv s_m\bmod q\) removes the power in the reduction of \(w_n\).
The exponent of \(\alpha\) in (4) is an inverse of \(q\) modulo \(m\), and raising the resulting class to \(ns_n\) returns \(z_n\).
The \(n\)-th and \(s_n\)-th power maps on the \(q\)-th roots of unity are inverse, so the two differences generate the same ideal even with nilpotents.
For a field root the lifted ideal contains \(I_n\) by the displayed factorization.
Its index gives the first norm and division gives the complementary norm, both nonzero by nontorsion.
The embedding bounds retain the costs \(d\log 2\) and \(d\log q\).
Permuting all labels gives (2) for the field root, whereas vanishing of the modular product gives only a lower bound on the sum of losses.
The reciprocal adjustment works simultaneously since \(c\) is fixed by \(\tau\) and \(c^{1-2a}=1\).

### Local choices and individual factors

In the full ring of integers the local ideals have exponents truncated at the quotient depths, giving (5) with residue-degree weights.
The empty product gives the stated trivial quotient.
Away from \(q\) a simple residue root has a unique lift at each depth by the invertible linear correction.
Above \(q\) the geometric sum reduces to the nonzero cofactor \(n/r_{\mathfrak p}\), so every occurrence has the same depth.
A common multiple therefore fixes one choice per prime.
For finite data the Euclidean identity gives the lesser common depths at the gcd, which suffice to extend the choices.
Multiplying by an inverse modulo \(q\) gives the required cofinal periods and common refinements.

Paired primes have matching depths and inverse transport preserves the loss at one.
On a fixed prime away from \(q\), trivial residue action forces the identity by oddness.
For nontrivial action the generator has orbit of size two over the fixed field, so the action is the \(Q_0\)-power map and the condition is \(u^{Q_0+1}=1\).
This explains both residue-degree qualifications and allows independent minimization over the orbits in (6) at every period.
At fixed primes over \(q\) the restricted minimum still includes (3).

For the unrestricted minimum at a prime above \(q\), the first and last binomial terms have valuations \(b+t\) and \(qt\), with all intermediate terms above \(b+t\).
At \(k\le qc\), both valuations are at least \(k\) at \(\lceil k/q\rceil\) and any smaller positive \(t\) fails strictly.
Above that range only the integral tie \(t=c\) can improve on \(k-b\).
After division the polynomial \(X^q+(q/\pi^b)X\) in the residue field has constant nonzero derivative, so the nonzero roots in (7) are simple.
This justifies lifting to the required finite depth, while at depth one the sole class is the identity.

Summing (8) over divisors recovers (5) prime by prime, including repeated appearances away from \(q\) and the single contribution at the residue order above \(q\).
The full depths give \(T_r^\circ\) by the same uniqueness.
For a field root the factorization of \(\Phi_r(X^q)\) uses precisely orders \(r,qr\), yielding (9) and the costs of degrees \(\varphi(r),(q-1)\varphi(r)\) in (10).
The label sum for each factor inherits the field-root hypothesis of (2).
The two-sided test must use the same local choice wherever one prime occurs in several factors.

### Examples

In the reciprocal quadratic the discriminant is \(1085\), the index is \(31\), and \(5^3\equiv1\bmod31\).
The field \(R_1\) permits just the two losses \(0,\log31\).
Since \(e^{D_1}<13/2\) and \(e^{E_1}<(11/2)^2<31\), the first bound excludes full loss and the second excludes zero.
The prime field has trivial involution, which raises the minimum to the full loss.

For the cubic the two relative norms are units and the irrational trace generates the cubic field.
The nonreal value of \(\alpha\) then forces degree six.
Only the real conjugate of \(\theta\) contributes a neutral pair, so conjugating any torsion ratio to that pair would force \(\alpha^2\) torsion.
The bounds on \(\theta\) give \(0.55^2<1/\theta-\theta^2/4<0.57^2\).
Inserting the stated ordinate bounds and \(0.16<(\theta-1)/2<0.165\) gives \(9<\rho^2<25\), with two expanding images.
The constant choice respects inversion and has loss at one at most \(\log27<6\log2\le D_n\) by the unit product.
At period one the ideal is \((\zeta-1)\), and the irreducible reduction of the cubic embeds a field of size \(27\) into the quotient of that size.
Every label and every choice reduce to one, so the sum of losses is three times the required value.
This refutes sufficiency of the compatible upper bounds for label one even with inversion.
The field here contains all three labels.

### Growth and the unrestricted contract

A bound on \(h_K^*\) bounds each embedding and hence all coordinates in an integral basis by invertibility of the embedding matrix.
The canonical lift bounds the minimum, also at \(n=1\).
For a nonroot the nonzero difference in (11) has norm divisible by \(J_n\), and the archimedean bound counts embeddings even for a lift in a proper subfield.
The canonical difference is a unit multiple of the modulus, and the negative power costs \((n-1)H/q\) by the unit product.
Thus the strict threshold in (12) separates every nonroot from height \(H/q\).
A field root is a candidate at every period, even below the threshold.

Ward's (2) applies to \(P\) since any torsion conjugate would make \(\alpha\) torsion.
The same root product is the absolute determinant in any integral basis, so no integral conjugacy to a companion matrix is needed.
For fixed input, \(T_n/n\to H>0\) on the full sequence.
Consequently (12) eventually applies on \(n\equiv1\bmod q\), squeezing \(qC_n/n\) to \(H\) without a field root and to zero with one.
In the weight test \(V_n\) is bounded by the fixed depths at the finitely many primes over \(q\).
For a field root (6) gives \(W_n\ge T_n-D_n-V_n\), hence \(\liminf W_n/T_n\ge 1-1/q\) on \(\mathcal D\) since \(D_n\le nH/q+d\log 2\).
For any family satisfying both bounds, \(T_n-E_n\le L_{n,\xi}\le D_n\) and \(E_n\le(q-1)nH/q+d\log q\) force \(L_{n,\xi}/n\to H/q\).
Removing the bounded contribution over \(q\) gives the actual chosen fraction \(1-1/q\) since \(T_n\) is eventually positive.
None of these limits exchanges the period with a varying field or exponent.

Each sufficient one-period obstruction excludes a field root, using all divisors of that period for the modular list.
A violation of (14) has \(0<m(F)<\log2\), excluding nonunit content, a leading coefficient of modulus at least two and constant polynomials.
After removing zero roots, additivity yields a monic irreducible factor of positive logarithmic measure whose nonzero constant term has modulus below two.
In C231 the equal moduli in each embedding fiber give \(M(\alpha)=M(\gamma)^f\) at a degree drop, with unit status preserved and degree strictly decreasing.
Smyth applies to the resulting nontorsion endpoint below \(\log\theta\).
All positive powers preserve its field, so the proposed \(\beta\) is in the field of \(\alpha\), inversion persists and \(H=qj m(\gamma)\).
The floor plus one also handles an integral quotient, giving \(A<H\le A+q m(\gamma)<B\) without a degree restriction.

For fixed \(A,B,q\), failure of the finite-list criterion gives one eligible input with solutions on every finite divisor-closed list.
Successive infinite subsequences on the exhausting lists stabilize each coordinate, and every constraint uses only finitely many coordinates.
This is equivalent to one compatible family satisfying the tests on that input.
It supplies neither a small integral lift nor a refutation of G0001.
Failure of the integral exclusion at a fixed triple gives an input with \(C_n\le H/q\) throughout the progression, hence an actual field root by (12).
A positive gap \(\delta\) excludes such roots for \(q>B/\delta\), proving the converse for the existential integral criterion.
Bounded positive \(H\) and primes tending to infinity with lifts satisfying the strict inequality after (12) would give actual minimal polynomials of positive logarithmic measure \(H/q\to0\).

### Source scope and full input

The last power-basis column reads every free reciprocal coefficient, so its restriction to the C910 space has zero kernel and rank \(d/2\).
The passage to \(O\) requires no integral power basis.
This checks the observation requirement without inferring recovery from the scalar indices.

I checked the cited original passages on ideal arithmetic, residue cyclicity and periodic growth and used the listed source inspections at their recorded depth for the other established inputs.
I accept those statements at the indicated hypotheses without a fresh audit of their proofs, including the use of Baker's estimate in Ward.
Conrad's lifting theorem identifies the simple-root principle in the completion, while the finite corrections here suffice.
The earlier C261 and C231 reviews remain self-reviews.
I checked the portions used here directly, without relying on unrelated computations or a uniform growth rate.

The three project comparisons and the graph comparison supply no proof premise.
I checked [SW21, Silver and Williams, *Lehmer’s question, graph complexity growth and links*](https://nyjm.albany.edu/j/2021/27-39p.pdf#page=20), New York J. Math. 27 (2021), 981–1008, Proposition 11.2 and Theorem 11.4 on pp. 1000–1001.
These concern Laplacian polynomials and cyclic graph quotients, with no identification of the groups used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v223.md#statement) | All hypotheses, the lattice equivalence, (1)–(3) and the stated conclusions and limits. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0917_v223.md#proof) | Compatible inverse coordinates (4), ideal equality, both norms, all labels and the common reciprocal adjustment. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0917_v223.md#components) | Formula (5), empty ring product, lifting, constant depths over the exponent prime, cofinality and finite extension. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0917_v223.md#reciprocity) | Paired and fixed primes, both residue actions and the rational-prime distinctions. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0917_v223.md#minimum) | Simultaneous (6), the sole-label obstruction, depth thresholds, exceptional equation (7) and restricted minima. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G0917_v223.md#divisors) | All local contributions in (8), factor norms (9), both costs (10) and the summed condition. |
| [Finding](#finding) | [Quadratic](../../claims/Yin_C_G0917_v223.md#quadratic) | The field of order 31, both losses, complementary obstruction and inversion. |
| [Finding](#finding) | [Cubic](../../claims/Yin_C_G0917_v223.md#cubic) | Degree six, units, all powers, measure bounds, constant choice and the forced failure of (2). |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0917_v223.md#lifting) | Attainment, proper subfields, strict separation, (11)–(13) and both progression limits. |
| [Finding](#finding) | [Weight](../../claims/Yin_C_G0917_v223.md#weight) | Available and chosen prime-ideal weights, bounded exceptional part, lower limit and forced fractions. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0917_v223.md#gap) | Both exclusion criteria, (14), diagonal selection, converse and the small-lift implication. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0917_v223.md#sources) | Full input, dependency uses and comparisons, including the linked SW21, Proposition 11.2 and Theorem 11.4 on pp. 1000–1001. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total measures, primitive reduction and unrestricted completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain, multiplicities and both alternatives for comparison with (14). |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 observation requirement and route limits only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree and scope of the rank threshold. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Definition of the rational perturbation space and injectivity at full rank. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence for the C910 rank interface only. |
| [Finding](#finding) | [Normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, product formula for roots and multiplicativity. |
| [Finding](#finding) | [C261 statement](../../claims/Yin_C_G0261_v1.md#statement) | Arbitrary invariant full lattice, periodic index and entropy. |
| [Finding](#finding) | [C261 adoption](../../claims/Yin_C_G0261_v1.md#decision-complete-retained-proof-adoption) | Selected argument and self-review at the lattice interfaces. |
| [Finding](#finding) | [C261 argument](../../claims/Yin_C_G0261_v1.md#argument) | Only (1), (10)–(12) and the rational comparison specified below. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0261_v1.md#cyclic-norm-group-interface) | Equation (1) on the additive lattice of the ring of integers. |
| [Finding](#finding) | [Lattice entropy](../../claims/Yin_C_G0261_v1.md#periodic-quotient-trajectory-surjection) | Equations (10)–(12), signs, limsup and upper bound for both multipliers. |
| [Finding](#finding) | [Rational comparison](../../claims/Yin_C_G0261_v1.md#rational-versus-integral-group-boundary) | Vanishing rational coinvariants. |
| [Finding](#finding) | [R530](Yin_R_G0530_v1.md#current-group-quotient-finding) | Self-review of the index and entropy argument, limited to a limsup for growth. |
| [Finding](#finding) | [C256](../../claims/Yin_C_G0256_v1.md#content-versus-ideal-norm) | Original-field cyclic norm and embedding upper bound used by C261. |
| [Finding](#finding) | [R527](Yin_R_G0527_v1.md#current-cyclic-table-finding) | Self-review evidence for this norm only. |
| [Finding](#finding) | [C205](../../claims/Yin_C_G0205_v1.md#rational-primary-formula) | Finite-dimensional rational formula with multiplicity one here. |
| [Finding](#finding) | [R497](Yin_R_G0497_v1.md#rational-primary-current-finding) | Self-review evidence for the rational entropy normalization. |
| [Finding](#finding) | [DGB16](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Discrete finite trajectories, subadditivity and subgroup monotonicity. |
| [Finding](#finding) | [DGB16 source](../literature/DGB16/Yin_U001.md#dgb16-u001) | Published source scope for the trajectory convention and Lemma 2.7. |
| [Finding](#finding) | [GBV15](../literature/GBV15/Yin_U001.md#gbv15-u001) | Rational Yuzvinski formula for integral monic characteristic polynomials. |
| [Finding](#finding) | [War05](../literature/War05/Yin_U001.md#war05-u001) | Full fixed-input limit including neutral nontorsion eigenvalues, with the recorded Baker dependency. |
| [Finding](#finding) | [Ward original](../../literature/pdf/War05.pdf#page=1) | Preprint v1, pp. 1–2, (2) and (4), root product and toral interpretation. |
| [Finding](#finding) | [Ward periodic counts](../../literature/pdf/War05.pdf#page=2) | Equation (4) for the companion action, with the index identified separately in C261. |
| [Finding](#finding) | [The26b](../../literature/pdf/The26b/034X--20261101.html) | Stacks 10.120.17, nonzero localizations of the Dedekind domain at maximal ideals. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=158) | III.2.27, printed p. 132, pairwise comaximal prime powers and the condition on the square of the ring. |
| [Finding](#finding) | [Sut21c principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6 and 6.7 on principal norms and multiplicativity. |
| [Finding](#finding) | [Sut21c prime ideals](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 on residue degrees for the extension of the rational field. |
| [Finding](#finding) | [Sut21c indices](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12, additive index in the full ring of integers. |
| [Finding](#finding) | [Sut21c absolute norms](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 on positive generators and absolute field norms. |
| [Finding](#finding) | [Con26j](../../literature/pdf/Con26j.pdf#page=2) | Lemma 1.6 for the multiplicative groups of finite residue fields. |
| [Finding](#finding) | [Con26e](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1, simple-root attribution for the two finite lifting arguments. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, factorization, degree and integral coefficients for (8)–(10). |
| [Finding](#finding) | [C231 statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D for positive-measure units. |
| [Finding](#finding) | [C231 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), fiber multiplicities, strict degree descent and the all-power endpoint. |
| [Finding](#finding) | [C231 adoption](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the norm argument and its actual review. |
| [Finding](#finding) | [C231 argument](../../claims/Yin_C_G0231_v1.md#argument) | Only the direct embedding-product descent in (17)–(19). |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the existence descent, without any computation premise here. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published theorem, primary inspection and scope of the coefficient lemma qualification. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for the nonzero nontorsion endpoint. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Applicability after deleting zero roots. |
| [Finding](#finding) | [C147 v152](../../claims/Yin_C_G0147_v152.md#gap) | Interval multiple comparison only. |
| [Finding](#finding) | [C345 v579](../../claims/Yin_C_G0345_v579.md#statement) | Digit order and Fourier comparison only. |
| [Finding](#finding) | [C901 v167](../../claims/Yin_C_G0901_v167.md#statement) | Powered coefficient test comparison only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities including SW21, checked against the journal article linked in the input notes. |
