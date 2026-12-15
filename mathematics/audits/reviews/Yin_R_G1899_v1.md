---
author: Yin
---

# Independent review of joint equidistribution at torsion nodes in C0345 v949

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T15:04 UTC I found the [full statement](../../claims/Yin_C_G0345_v949.md#statement) supported, including the two perturbations, the finite exceptional set, the single moving coordinate and the application to v938.
I found no unresolved mathematical premise or source issue affecting this conclusion.
The normalization is by the polynomial degree throughout.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the assigned scope, Task context, fixed path and digest and verified SHA-256 `F7533C07A39C876BB1919F4967BB66C8D8C4763B339376FCFDFFA7F9F64700D9` before inspecting the working file.
This finding covers that revision before any assessment append.
I read the applicable rules and Task materials, checked the candidate, mathematical inputs and primary passages for the arithmetic argument, and formed my first findings before consulting earlier assessments and project reviews.
I then compared the relevant decisions, findings and bindings and checked the remaining attributions.
There was no local mathematics erratum file.
This review makes no Claim or Task decision.

### Angles and complete orders

The identities \(w+\bar w=x-1\) and \(w\bar w=x>0\) give \(y+y^{-1}=x+x^{-1}-4\).
The positive argument derivative \((2+\sqrt2\cos\theta)/x=(x+1)/(2x)\) and the upper semicircle give the full range \([0,\pi]\).
The continuous difference \(\theta-t\) starts at zero and cannot reach either endpoint of the principal arcsine branch since its sine has magnitude at most \(1/\sqrt2\).
Differentiating \(t+\arcsin(\sin t/\sqrt2)\) gives (3), including the lower bound \(1-1/\sqrt2\) for the first derivative and the third derivative numerator \(-2\cos t(2-\cos^2t)\).
Strict decrease of \(x\circ\Theta\) separates \(t\) and \(\pi-t\) whenever they differ.
At \(t=\pi/2\) one gets \(\theta=3\pi/4\) and just one possible node at \(x=1\).
Neither endpoint contributes.

The projection in the proof is a dominant finite cover of degree two.
Every power pullback has a radicand with \(2l\) simple nonzero zeros, since the two distinct nonzero roots downstairs each have \(l\) distinct preimages in characteristic zero.
An odd order of vanishing excludes a rational function square even over the algebraic closure, and the monic quadratic remains irreducible over the Laurent polynomial ring.
This proves (PB) for the same cover for every \(l\).
In dimension one each proper torsion coset is a point.
Thus a single order threshold excludes all exceptional points of Zan10, Theorem 2.1, for all \(d\), all polynomials and every primitive parameter of every larger order.
A density-one set of good orders alone would leave open the possibility of choosing only exceptional orders.

For \(q>2\) above that threshold the fiber degree over \(\mathbb Q(\mu_\infty)\) excludes a square root of \(y^2+6y+1\) there.
The factor \(((y+1)/y)^2\) is a nonzero square there, so the discriminant cannot be square in the smaller field \(K=\mathbb Q(y+y^{-1})\).
The two degree calculations are compatible because \(K\subset\mathbb Q(X)\) by (4) and \([\mathbb Q(y):K]=2\) by nonreality.
Thus \([\mathbb Q(X):\mathbb Q]=2[K:\mathbb Q]=\varphi(q)\).
Two roots of unity with equal trace are equal or inverse, so the trace conjugates are indexed exactly by the reduced pairs modulo sign.
The product (5) is invariant under the cyclotomic Galois group and has this full degree.
Consequently one root of the actual rational \(U_d\) forces the entire factor, and the two branches supply every residue in (6) once.
Distinct orders cannot share a node.
This uses exact divisibility and does not infer arithmetic information from a marginal limit or a deficient set of linear observations.

### Uniform estimates for the moving coordinates

The discarded orders contribute \(O(d^{9/10})\) nodes even if none is complete.
The remaining disjoint sets have total cardinality at most \(d\) by injectivity of \(x\), so their weights in (7) sum to \(\tau+o(1)\).
For every fixed \(0<\delta<1\), \(q^{1-\delta}\ll_\delta\varphi(q)\le d\) follows by bounding each reciprocal Euler factor by two and absorbing the finitely many small primes.
Taking \(\delta\) arbitrarily small gives \(q\le d^{1+o(1)}\) uniformly, so both \(2^{\omega(q)}\) and \(q/\varphi(q)\) are \(d^{o(1)}\).
Counting the multiples of each squarefree divisor costs a bounded rounding error for either endpoint convention.
Dividing by \(\varphi(q)\) therefore gives an error \(O(2^{\omega(q)}/\varphi(q))\le d^{-9/20+o(1)}\) since \(q\ge d^{9/20}\), uniformly even on short subintervals.

For fixed integral \((h,k)\ne(0,0)\), opposite signs cannot cause persistent cancellation.
When \(h\ne0\), \(L/d\to2h\), while for \(h=0\) the only scale is \(T=|k|n_d\to\infty\).
Neither integrality of \(n_d\) nor a lower power bound on it is needed.
On each fixed compact interval of regularity the derivatives of \(\Theta\) through order three are bounded, so the composed error is \(o(T)\) in \(C^3\) in both cases.
For \(T\le d^{1/10}\) the positive lower bound for \(\Theta'\) gives \(|F_d'|\gg T\).
The variation cost in partial summation is \(O(1+T)\), and \(|F_d''|\ll T\) controls the integral after one integration by parts.
The total bound is \(O(T^{-1})+O(d^{-7/20+o(1)})\).

For larger \(T\) the normalized tail \(r>d^{1/20}\) costs at most \(d^{-1/20}(q/\varphi(q))2^{\omega(q)}\).
For the other divisors \(M\ge d^{2/5}\), and \(f'''(s)=\pi^2 F_d'''(\pi s/M)/(2M^3)\) has constant sign and magnitude comparable to \(\lambda=T/M^3\) away from the deleted midpoint on each fixed interval.
Here \(MT^{-1/3}\gg d^{1/15}\), so flooring preserves the scale of \(H\) and \(2\le H\le M\) eventually.
Averaging the zero extensions and expanding the square on at most \(2M\) positions proves (12) even when the support is shorter than \(H\).

On the overlap for shift \(j\), the entire segment lies in the same interval.
Thus \(|g_j''|\asymp\rho=j\lambda\) without cancellation, with \(\rho\ll T^{2/3}/M^2\ll d^{-2/15}\).
After conjugation if needed, each successive increment spacing is the integral of \(g_j''(b+u+v)\) over \([0,1]^2\) and lies between fixed positive multiples of \(\rho\).
Monotonicity of the increments suffices.
There are \(O(1+M\rho)\) relevant integers and at most \(O(\rho^{-1/2})\) excluded increments per integer.
On each surviving run the inverse difference multiplier has variation \(O(\rho^{-1/2})\) by integrating the inverse squared distance to the nearest integer from \(\sqrt\rho\) to \(1/2\) at each end.
Summation by parts and the one possible terminal term give (13), including empty and singleton overlaps.

Averaging \(j^{1/2}\) and \(j^{-1/2}\) in (12) gives the two terms \(\sqrt{H\lambda}\) and \(1/(M\sqrt{H\lambda})\).
Since \(H\asymp MT^{-1/3}\), the normalized square is \(O(T^{1/3}/M+T^{-1/3})\).
Taking square roots gives \(O(d^{-1/30}+d^{-1/60})\) in (14).
The remaining absolute weights sum to at most \((q/\varphi(q))2^{\omega(q)}=d^{o(1)}\).
Consequently (10) holds uniformly for the represented large orders, including powers of two, even when the sequence switches repeatedly between the two ranges.
The constants can depend on the fixed character and compact interval.

### Weak limit and application

For the constant character the discrepancy estimate on \(\alpha(D)\) gives (15) with Jacobian \(\alpha'/\pi\).
For a nonconstant character, at fixed \(\varepsilon\) the neighborhoods of the endpoints, midpoint and exceptional images can be taken as finitely many intervals of total length below \(\varepsilon\).
Their normalized mass is at most \(\varepsilon/\pi+o(1)\) by (7)–(8), including the small orders.
The complement lies in finitely many fixed compact intervals where (10) applies.
The sum of the weights is bounded by one, so one may first take the degree limit and then send \(\varepsilon\) to zero.
This also covers intervals reaching the boundary of \(J\), arbitrary phases at the fixed exceptional points and no uniform control near them.

Mass at most one makes uniform angular step approximation legitimate.
For each fixed Fejér order, convolution on the two circles gives finitely many characters with continuous angular coefficients.
Each factor is nonnegative, has Haar mass one and is \(O_\delta(1/N)\) at distance at least \(\delta>0\) from zero by the geometric sum.
Uniform continuity on the compact product gives uniform approximation as \(N\to\infty\), so no estimate for growing character indices is required.
Projection with \(n_d=\sqrt d\) and \(v_d=0\) proves the one-phase assertion under the sole stated perturbation bound on \(u_d\).
When \(\tau=0\) the entire degree-normalized mass vanishes, with no conclusion for normalization by the node count.

For v938 the recurrence preserves integrality and positive-degree leading coefficients.
The strict comparison \((r^d-1)/(r-1)<2^d\) at \(r=\sqrt2\) puts all \(2d\) roots of \(A\) inside the disk.
The argument change for \(k\) interior roots forces at least \(2k\) passages through levels \(\pi/2+j\pi\), giving at least \(k\) distinct interior roots of the transform.
This exhausts the degree of \(R\) and gives at least \(3d-2\) such roots for \(P\).
The simple exterior roots of the even-degree monic \(H\) force \(H(\pm r)<0\), while \(P(0)=R(0)>0\) and \(P\) is positive near positive infinity.
There is a root in each of \((0,a)\) and \((b,\infty)\), exhausting the degree and proving that \(P\) is squarefree.
Monic division gives the required squarefree integral \(U=P/R\) of degree \(d\) without any shrinking assumption.

The lemma gives no positive lower bound for \(\tau\) and leaves the nontorsion phases and both sets of crossing signs uncontrolled.
The exact negation of the proposed supply is that some \(\varepsilon>0,D_0\) force \(\max(\eta_+,\eta_-)\ge\varepsilon\) for every admissible integer pair at every even \(d\ge20\) above \(D_0\), including the case of absent pairs.
The lemma establishes neither that exclusion nor the supply.
Even the exclusion would eliminate only this construction and would settle neither alternative of the unrestricted Lehmer contract.

### Sources and previous coverage

I checked the retained Zan10 v1 definition of a cover, (PB) and Theorem 2.1, and Bel17's irreducibility and cyclotomic degree statements against the source units.
I accept these inputs at statement and application depth without a full review of their proofs or antecedents.
I also checked the strict disk comparison and multiplicity convention in Sha23.
The root count in v938 uses the correct real-part levels and avoids both source issues discussed in R1881.
I used R1881 for comparison on the quotient, angle and scope only.
The shrinking marginal in v938 supplies no moving-frequency estimate.

DK24 v2, (4.0.1), has the same plus sign and the same representatives for \(q>2\).
The substitution \(3-X\) enters in the real Weil polynomial.
Theorem 4.1 and its surrounding text display the exceptional cases and credit Madan and Pal and Robinson as indicated.
I checked the attribution against references 12 and 16 of that edition.
I did not inspect the 1977 proofs or use the exact list.

I compared R1257 and R1263 for the elementary divisor and product kernel calculations, and R1730 and R1748 for the increment estimate and finite shifts.
The latter comparison uses only (4) of C0917 v157 and the fixed-ratio second derivative argument.
The higher derivative theorem there has its own order restrictions.
I checked the consecutive shifts in [Tao08b, Lemma 1, (3) and proof](https://terrytao.wordpress.com/2008/06/14/the-van-der-corputs-trick-and-equidistribution-on-nilmanifolds/) against R1519.
The zero extension here accounts for the boundary directly.
For [GK91, Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8) I used the source identification in R1502 and R1501 for a real twice continuously differentiable phase with a fixed curvature ratio.
Both estimates are proved locally.
Doubling the identity in Smy08, §4.1, with \(K=N-1\) gives the probability normalization used here.
These checks concern attribution and the cited interfaces only.
No earlier verdict supplies the new arithmetic or uniform estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v949 statement](../../claims/Yin_C_G0345_v949.md#statement) | Full weak limit (1), every allowed subsequence, interval and real frequency sequence, zero mass and projection. |
| [Finding](#finding) | [Torsion nodes](../../claims/Yin_C_G0345_v949.md#nodes) | Rational squarefree input, count, exact order, parametrization and normalization. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_G0345_v949.md#smooth) | Both local norms in (2), finite exceptions, single coordinate and application to v938. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0345_v949.md#provenance) | Distinction from the shrinking marginal and scope of the prescribed-factor question. |
| [Finding](#finding) | [Inverse angle](../../claims/Yin_C_G0345_v949.md#proof) | Trace identity, argument branch, all derivatives in (3), equation (4), reciprocal roots and orders one and two. |
| [Finding](#finding) | [Primitive classes](../../claims/Yin_C_G0345_v949.md#factors) | All power pullbacks, fixed finite exception set, nonsquare discriminant, trace degree, minimal polynomial (5) and complete classes (6). |
| [Finding](#finding) | [Classification comparison](../../claims/Yin_C_G0345_v949.md#attribution) | DK24 formula, sign, exceptional displays and historical references at attribution depth only. |
| [Finding](#finding) | [Order reduction](../../claims/Yin_C_G0345_v949.md#orders) | Small-order cost, degree budget (7), subpower estimates and interval discrepancy (8). |
| [Finding](#finding) | [Mixed characters](../../claims/Yin_C_G0345_v949.md#modes) | Fixed indices, possible cancellation, both scales, chain rule (9) and the uniformity required in (10). |
| [Finding](#finding) | [Slow range](../../claims/Yin_C_G0345_v949.md#slow) | Variation, discrepancy error, integration by parts and arbitrarily slow divergence. |
| [Finding](#finding) | [Fast range](../../claims/Yin_C_G0345_v949.md#large) | Complete proof of (11)–(14), divisor cutoff, shift support, signed curvature, short overlaps, exponents and summation. |
| [Finding](#finding) | [Weak convergence](../../claims/Yin_C_G0345_v949.md#limit) | Equations (15)–(16), deletion and limit order, angular weights, two Haar probabilities and projection. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0345_v949.md#scope) | Zero mass, untested roots and signs, exact negation of the supply and unrestricted Task limits. |
| [Finding](#finding) | [v938 construction](../../claims/Yin_C_G0345_v938.md#statement) | Conditional nature and separation from existence. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0345_v938.md#transform) | Disk radius, interval, trace and polynomial conventions. |
| [Finding](#finding) | [Integer input](../../claims/Yin_C_G0345_v938.md#inputs) | Simultaneous hypotheses on the two polynomials and the quotient degree and simplicity. |
| [Finding](#finding) | [Division and root count](../../claims/Yin_C_G0345_v938.md#proof) | Recurrence, strict comparison, signs, winding, degree exhaustion and monic division. |
| [Finding](#finding) | [Angular parameters](../../claims/Yin_C_G0345_v938.md#oscillation) | Argument, reciprocal branches and density only. |
| [Finding](#finding) | [Earlier marginal](../../claims/Yin_C_G0345_v938.md#limits) | Shrinking hypothesis and fixed-test scope only. |
| [Finding](#finding) | [Two crossing tests](../../claims/Yin_C_G0345_v938.md#crossings) | Identification of the two sign constraints left outside v949. |
| [Finding](#finding) | [Supply](../../claims/Yin_C_G0345_v938.md#scope) | Joint quantifiers, even degrees, strict threshold and scope of the negation. |
| [Finding](#finding) | [C0147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | Primitive inclusion-exclusion and subpower divisor growth only. |
| [Finding](#finding) | [C0147 v11](../../claims/Yin_C_G0147_v11.md#sampling) | Product Fejér approximation and Haar normalization only. |
| [Finding](#finding) | [C0917 v157](../../claims/Yin_C_G0917_v157.md#differences) | Finite shift inequality (4) with zero extension and arbitrary support length up to the ambient bound. |
| [Finding](#finding) | [C0917 v134](../../claims/Yin_C_G0917_v134.md#cancellation) | One-interval increment estimate and its extension to a fixed comparison ratio. |
| [Finding](#finding) | [Zan10-U001](../literature/Zan10/Yin_U001.md#zan10-u001) | Full degree over the cyclotomic closure for one fixed cover satisfying (PB). |
| [Finding](#finding) | [Zan10 edition](../literature/Zan10/readme.md#arxiv) | January 2010 preprint and pagination. |
| [Finding](#finding) | [Zan10 pullbacks](../../literature/pdf/Zan10--arxiv-v1.pdf#page=2) | Pages 1–2, cover definition and geometric irreducibility for every power. |
| [Finding](#finding) | [Zan10 torsion fibers](../../literature/pdf/Zan10--arxiv-v1.pdf#page=6) | Theorem 2.1, degree and exceptional cosets on the one-dimensional torus, with proof context on pp. 6–7. |
| [Finding](#finding) | [Bel17-U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive root orbit, irreducibility and degree over the rationals. |
| [Finding](#finding) | [Bel17](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Notes dated 12 April 2017, pp. 6–7, statements following Theorem 7 for all positive orders. |
| [Finding](#finding) | [DK24 comparison](../../literature/pdf/DK24--arxiv-v2.pdf#page=4) | Preprint v2, pp. 4–5, (4.0.1), Theorem 4.1 and the surrounding attribution only. |
| [Finding](#finding) | [DK24 references](../../literature/pdf/DK24--arxiv-v2.pdf#page=15) | Entries 12 and 16 for MP77 and Rob77 only. |
| [Finding](#finding) | [Sha23-U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison with multiplicities in v938. |
| [Finding](#finding) | [Sha23](../../literature/pdf/Sha23.pdf#page=83) | Theorem 7.43 and Corollary 7.44, pp. 81 and 83–84, zero counts and strict comparison. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#section-4-checked-mechanisms-and-external-theorems) | Shifted geometric sum identity only. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=4) | Printed p. 325, §4.1, factor of two for the normalized Fejér kernel. |
| [Finding](#finding) | [Bibliographic records](../../literature/references.bib) | Identification of Zan10, Bel17, DK24, MP77, Rob77, Tao08b, GK91, Sha23 and Smy08 at the uses above. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Root count and division, angular parametrization, source qualifications and exact supply boundary for v938. |
| [Finding](#finding) | [R1257](Yin_R_G1257_v1.md#finding) | Earlier coverage of the elementary divisor estimates in C0147 v7. |
| [Finding](#finding) | [R1263](Yin_R_G1263_v1.md#finding) | Earlier coverage of product kernel smoothing in C0147 v11 and divisor growth in v7. |
| [Finding](#finding) | [R1730](Yin_R_G1730_v1.md#finding) | Increment spacings and variation on a single curvature range in C0917 v134. |
| [Finding](#finding) | [R1748](Yin_R_G1748_v1.md#finding) | Zero extension in (4) of C0917 v157 and fixed-ratio second derivative estimate from v134. |
| [Finding](#finding) | [R1519](Yin_R_G1519_v1.md#finding) | Consecutive shifts in Tao08b, Lemma 1, (3) and proof, for attribution only. |
| [Finding](#finding) | [R1502](Yin_R_G1502_v1.md#finding) | Source check of GK91, Theorem 2.2, p. 8, for a fixed curvature ratio. |
| [Finding](#finding) | [R1501](Yin_R_G1501_v1.md#finding) | GK91, Theorem 2.2, endpoint convention and phase hypotheses only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active objective and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted degree and both completion alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure over all nonzero integer polynomials and the two alternatives. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full arithmetic data and role of the construction only. |
| [Finding](#finding) | [S19](../../strategies/Yin_S_G0019.md#prescribed-factor) | Actual quotient and simultaneous integer feasibility as the remaining question. |
| [Finding](#finding) | [C0910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the denominator detection obstruction for comparison only. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank convention only, with no transfer of the seed hypotheses. |
