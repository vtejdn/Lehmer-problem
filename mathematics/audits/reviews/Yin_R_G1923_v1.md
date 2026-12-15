---
author: Yin
---

# Polynomial corrections, companion metrics and the Salem example in C917 v214

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T16:48 UTC I found the full [statement and argument](../../claims/Yin_C_G0917_v214.md#statement) supported, including both routes to the conditional implication, all three forward orders in (7), the reverse lower bound and the word estimate.
The simultaneous upper bound in (6) remains a hypothesis.
The example has fixed prime two and a strictly positive limiting measure.
Neither alternative of the unrestricted Lehmer problem is settled by this finding.

I reviewed for Sheng Yin as a separate Codex agent outside the proposal, development and correction of the proof.
I received the task scope, fixed path and digest without collaborator dialogue or a prior verdict on this candidate.
Before opening it I verified SHA-256 `F58C67BCB16BC1E9721D8EF864C4182087B42F3894F53A275BA4ED3DBCADC3E8` for the working file of 25,251 bytes, lines 1–443, before any assessment append.
I read the applicable rules and task boundaries, worked through the candidate and the necessary mathematical inputs, and formed my first findings before consulting the earlier project reviews and their bindings.
The claim itself identifies earlier reviews at several citations.
The erratum I inspected concerned C917 v211 and v215, neither of which enters this proof.

### Division, signs and integrability

On the coefficient space the last column of \(A\) is the negative of the entire lower coefficient vector of \(P\).
Its restriction to the reciprocal perturbations sends the \(d/2\) basis vectors to independent columns, including the central coordinate.
Thus the input retains all denominators even when very few rows are adjoined to the metric.
There is no recovery assertion about the scalar cost.

In the evaluation basis \(u(\beta)=-Q(\beta)\), whereas the last coefficient functional takes the value \(1/P'(\beta)\) on the Lagrange polynomial at \(\beta\).
Thus the Laurent coefficient at \(z^{-s-1}\) is \(-b_s\).
Only \(a>s\) contributes a nonnegative power after multiplication by \(V_a z^a\), giving precisely (4), with \(V+W\) for the quotient of \(VQ\) by \(P\).
The reversed initial segments of the moment list have Euclidean norm at most \(M_k\), giving \(\|W\|_2\le\ell(V)M_k\) by the triangle inequality.
For \(k=0\) this gives \(W=0\).
The assumptions exclude \(Q=P\) and make every summand of \(S\) positive, even if a root of \(P\) is zero.
Multiplying the summands gives the two absolute resultants divided by the absolute polynomial discriminant, since each root difference occurs twice in the derivative product.
For \(d=1\) the latter product is one.
The multiplication maps modulo the monic \(P\) are integral and have nonzero determinants, so arithmetic and geometric means give (2).

The interior group includes boundary poles and has a common unimodular factor \(\bar z\).
In the exterior group the coefficient becomes \(-V(\beta)r_\beta/\beta\), of no greater modulus.
Four nonnegative pieces per group cost at most \(\sqrt2 S\) in total.
Each normalized transform has real part at least \(1/2\) and value one at zero.
After denominators are cleared both polynomials are zero-free in the open disk, so the two log means cancel.
Boundary singularities are integrable by the one-variable formula, and reflection preserves the mean.
The bound on the negative part therefore costs at most \(\log 2\) per positive log integral.
Taking logs almost everywhere and using concavity with \(\int |W|\,d\nu\le\|W\|_2\) gives (1), since solving for \(m(Q-P)\) subtracts \(m(V)\).
The last logarithm is at most \(2\log T+\log(1+\sqrt2)\) because \(T\ge1\) dominates \(\ell(V),M_k,S\).
No pointwise bound on a pole or integrability of its absolute value is required.

### The same metric for every parameter

The diagonal weights give squared norms \(S\) to \(u\) and to the dual row \(v^*V(A)\).
Conjugate weights agree, and the observation matrix is real.
For \(V=1\), orthogonality of distinct eigenlines in any normalizing metric reduces the norm minimization to Cauchy–Schwarz on these two weighted lists.
The displayed positive weights attain equality because no residue vanishes.
The signed-cycle comparison is on the common coprime domain, where the normal cycle is isometric.

For each positive exterior degree one may change the orthonormal frame in its span to put all but one vector in the kernel of the row.
The unchanged wedge and the added wedge have norms at most \(\exp E(L)\) and \(\|w\|\|\phi\|\exp E(L)\), using the preceding degree for the latter.
When \(w\perp\operatorname{im} L\) the second wedge is orthogonal to the first.
This proves both factors in (5), also for singular maps since degree zero contributes one.

For \(k\ge1\) the shift drops the first observation and leaves the last output zero, including for \(k=1\).
Its singular values are at most one, so only the diagonal action of \(A\) contributes to \(E(L)=\sum_\beta\log^+|\beta|=m(P)\).
On the ambient orthogonal sum the row \(\phi\) has squared norm \(S+\sum_{s<k}|V_s|^2=S+\|V\|_2^2-1\).
On the graph the lower powers cancel and monicity supplies exactly \(v^*A^k x\).
The graph is invariant and its induced metric adds \(J^*J\) of rank at most \(k\), without any independence requirement on those rows.
Restriction cannot increase the maximum volume.
The orthogonal estimate thus costs \(\frac12\log(S+\|V\|_2^2)\).
The first observation bounds the fixed row by one and the new vector norm is \(\sqrt{S+M_k^2}\).
The ordinary estimate on the graph gives (3) for every complex \(\lambda\).
At \(k=0\) the minimizing diagonal metric gives the first branch directly.

Triangularization places the product of the expanding eigenvalues in the appropriate exterior spectrum, including the empty product.
The last column corresponds to \((1-\lambda)P+\lambda Q\).
For \(\lambda=i/(1+i)\) this is \((P+iQ)/(1+i)\), costing \(\frac12\log2\) on restoring the scalar.
On the reciprocal pair the common phase makes both values real, giving \(|Q-P|\le\sqrt2\,|P+iQ|\) and another \(\frac12\log2\).
Since \(S+\|V\|_2^2\le T^2\) and \(S+M_k^2\le T^2\) by \(\ell(V)\ge1\), both branches give \(m(Q-P)\le m(P)+2\log T+2\log2\).
Thus the metric route has the required scale independently of the division estimate.

### Quantifiers and the full prime scale

The coefficient box \(2\binom bi\) includes all degree-\(b\) competitors of total logarithmic measure at most \(\log 2\).
With the constant two this gives attainment at every degree bound.
Failure of the gap forces infinitely many strict decreases to zero.
Below \(\log2\), nonunit content or leading coefficient costs too much, a zero root is removable, and the nonzero constant coefficient has modulus one.
In a proper factorization, additivity would give a lower-degree factor of positive measure no greater than the record.
Smyth's strict threshold gives reciprocity eventually, and the absence of \(\pm1\) gives even degree.
If \(L=\mathbb Q(\alpha^a)\) is proper in \(K=\mathbb Q(\alpha)\), all extensions of a fixed embedding of \(L\) give the same modulus on \(\alpha\).
Thus the unit \(\gamma=N_{K/L}\alpha\) satisfies \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
Its smaller degree contradicts the strict record even if the two measures agree.
This checks the reduction for all integer competitors without a hypothesis on a selected tower.

Inversion and the even degree with constant one identify the two products defining \(F_a\).
The full list is the spectrum of \(A^a\), and degree preservation makes its characteristic polynomial irreducible.
The measures \(a\mu\) distinguish it from \(P\) for \(a>1\).
At \(j=p\) prime the coefficient congruence is the first Frobenius digit, including in bad characteristic.
Writing \(F_p=P+pR\) gives \(\operatorname{Res}(P,F_p)=p^d\operatorname{Res}(P,R)\ne0\).
Thus (2) gives \(S\ge pd/|\operatorname{disc}P|^{1/d}\) since \(|\operatorname{Res}(P,V)|\ge1\).
The multiplicity problem for a shortened power polynomial does not occur.

I checked the difference limit in v111 with exponent one, both cyclotomic products one, \(\mathcal Q=\mathcal L=\{p\}\) and \(b=p\).
The negative occurrences come from \(F_1\) and their \(p\)-th powers occur positively in \(F_p\).
The unsigned exterior depth is \((p+1)\mu\le(\log2)/16<(\log2)/8\), while the signed depth \((p-1)\mu>0\) leaves a pole.
For Euler exponents \(f_i\) of \(F_1\), subtracting the two traces and dividing by \(pn\) retains \(\sum_{l\mid n,\,p\nmid l}f_{pn/l}/l\).
Thus \(a_i=f_{pi}\) is integral and the quotient exponents are \(pa-D_pa\).
The pole and bounded reflected coefficients at each input exclude finite support of \(a\).

Under a bounded normalized difference cost, at the \(t\)-th occupied index \(N\) there are at most \(2t\) such quotient indices through \(N\).
The extra radial cost divided by \(p\) is \(O((1+2t)^2/p)\).
Reflection with coefficient \(-2/p\) gives a common variation bound through \(2N\) eventually for each fixed \(t\).
For \(p>2\) omitted harmonics use only \(i<N\) there, and their quadratic norm is \(O(p^{-1}\sum_{i<N}|a_i|)\) by summing the columns at multiples of \(p\).
In v95 (4) the multiplier has constant one and all coefficients below \(N\) vanish after the earlier columns are removed.
It therefore bounds \(|a_N|\) in terms of the earlier mass and the common interpolation cost.
Induction bounds earlier mass at each fixed rank before the omission is taken to be small.
Now v110 (2) has one rank-independent variation bound and reaches \(N\) from \(2N\) once \(\log p\ge2A\) in its notation.
Fixing \(t\) above its uniform mass bound and then letting \(p\) grow contradicts integrality.
This uses no lower bound on \(p\mu\) and no trace-norm conclusion.

Consequently \(m(F_j-P)/j\to\infty\), whereas (1) under (6) gives a limsup at most \(2C\) since \(m(V)\ge0\).
The metric estimate gives the same contradiction.
The constants are independent of \(\deg V\), so even the infimum of \(\log T/j\) over allowed multipliers diverges along every such capped growing-prime choice.
The largest prime below or equal to \((\log2)/(16\mu)-1\) tends to infinity by unboundedness of primes.
Hence a sequence of strict records suffices for the contradiction.

Precisely, negating the proposed uniform hypothesis requires, for each \(C>0\), a shrinking sequence in the specified class with no admissible infinite subsequence and primes tending to infinity at that cost.
Equivalently, on that sequence there are cutoffs \(I,J\) beyond which every capped pair \(i\ge I,\ j\ge J\) and every allowed \(V\) have \(\log T>Cj\), by diagonal selection.
An obstruction for a chosen multiplier or a fixed family away from zero supplies no such sequence.
A genuine shrinking sequence would establish the second alternative of G0001.

### The family at \(n=60h+4\)

The cubic has one real root \(\theta>1\) and a conjugate pair of modulus \(\theta^{-1/2}\).
On the circle \(|t g|<|z^nf|\) for \(0<t<1\).
Rouché gives \(n+2\) interior roots and hence at most one exterior root with multiplicity in the limit \(t\uparrow1\).
The derivative \(7-n\) at one and \(N_n(\theta)>0\) locate that simple exterior root.
Anti-reciprocity supplies the inverse.
The sign \(N_{n+1}(\lambda_n)=(\lambda_n-1)g(\lambda_n)<0\) gives strict increase, and \(\lambda_n\ge\lambda_8>1\) gives \(f(\lambda_n)\to0\).

For odd order, order divisible by four and order twice an odd integer, respectively, the substitutions \(z^2,-z,-z^2\) preserve primitivity.
I checked the three eliminants by integer polynomial multiplication and the residues by reduction of \(z^j f-g\) modulo the indicated cyclotomics.
Besides one, the only possible orders are \(3,5,12,30\), with unique classes \(1,2,4,6\) respectively.
Thus \(1,3,12\) are exactly the orders here.
The phase derivative \(n-\gamma'=n+O(1)\) gives simplicity, two-sided spacing comparable to \(1/n\) and (9) by differentiating \(f(z)(z^n-G(z))\) along the circle.
This uses the phase argument at the present indices, independently of the different cofactor in C345 v288.

Removing \(D\) of degree seven leaves an integral reciprocal unit polynomial of degree \(n-4\).
Any factor missing the exterior root would be cyclotomic by Kronecker, so the remaining polynomial is irreducible.
The single largest modulus gives a singleton fiber under every power, and transitivity makes all fibers singletons.
This checks the Salem and degree assertions and simplicity of the squared list.
Direct division at eight gives the degree-ten polynomial in C345 v131, of smaller measure and smaller degree than every member under consideration.

The root-squaring sign is negative for \(N_n,D\) and positive for \(P_n\).
The primitive twelfth roots map twice onto the primitive sixth roots, so cancellation leaves \(\Phi_{12}/\Phi_6^2\) in (10).
The product \(N_n(z)N_n(-z)\) has coefficient length at most \(6^2\), so the same bound holds for \((N_n)_{[2]}\).
Reversal therefore gives a denominator with constant one and bounded coefficients, so recursion controls each fixed prefix at infinity.
This proves the claimed bound on \(M_{\deg V}\) for fixed \(V\), eventually coprime by degree.
At the exterior root the derivative term \(\lambda_n^n f'(\lambda_n)\) dominates the \(O(n)\) remainder and \(|(N_n)_{[2]}(\lambda_n)|\le36\lambda_n^{n+3}\).
Inversion changes the residue by \(-\lambda_n^{-2}\), bounding the interior contribution as well.

At each primitive sixth root \(\omega\), both square roots \(y\) satisfy \(G(y)^2=\omega^4\ne G(\omega)\).
For a nearby circle root \(\beta=y^2\), the difference \(y^{2n}-G(y)^2=G(\beta)-G(y)^2\) stays away from zero by continuity on both branches.
Since \(|y^n+G(y)|\le2\) and \(f\) has no circle zero, both \(N_n(y)\) and \(N_n(-y)\) are bounded away from zero.
The multiplicity \(a\) is the same at the conjugate points.
The nonzero fixed \(N_n(\omega)\) and the \(O(n)\) angular derivative bound prevent distances smaller than a constant times \(1/n\).
In arcs avoiding \(D\), the \(l\)-th distances on either side are therefore comparable to \(l/n\) through a number of roots comparable to \(n\).
Summing (11) gives \(n^{1-a}\sum_{l\le L_n}l^{a-2}\) with \(L_n\asymp n\), hence the three orders \(n,\log n,1\).
The remaining circle terms together cost \(O_V(1)\).

At a primitive twenty-fourth root \(\eta\) the first eliminant is nonzero and \(D(\eta^2)=0\) simply, with neither sign of \(\eta\) a zero of \(D\).
Thus the numerator in the reverse residue is bounded below by a constant times \(1/|\beta-\eta|\) near \(\eta\).
Here \(D(\beta^2)\ne0\) since \(\beta\) is nontorsion.
Differentiation gives \(2\beta Q_n'(\beta^2)=P_n'(\beta)P_n(-\beta)=O(n)\), with nonzero left side.
The distinct squared roots on one side then contribute at least a harmonic sum of length comparable to \(n\).
This gives (8) without a reverse upper estimate.

With either companion normal its norm is bounded by \(\theta^2\).
The two minimum estimates and the triangle inequality therefore force the stated \(\log n-O(1)\) and \(\log\log n-O(1)\) expansion lower bounds on the other companion.
For \(V=\Phi_6^2\), (3) at zero and one instead gives a single metric for each \(n\) with both expansions uniformly bounded.
Submultiplicativity at each exterior degree gives the bound \(C_1t\) for every word with that same metric.

### Evidence and source limits

I found the necessary source identifications and applicability checks sufficient.
I used the recorded edition and passage inspections below, including Den09 §1 for integrable logarithms, Smy71 p. 169 for the strict threshold, Bell pp. 3 and 6–7 for cyclotomics, Sha23 Corollary 7.44 for the open disk and MV226 §§2–3 for root squaring and Kronecker.
The Frobenius congruence agrees with Mazur and Petrenko, Theorem 1.1(ii) at exponent one.
The source warning about loss of multiplicity is respected throughout.
The simple-pole and exterior-volume comparisons use only the indicated elementary identities.
No new audit of complete external proofs, computation-based asymptotic inference or proof-assistant verification is claimed.

The proof of C933 v35 through line 438 matches R1890.
I independently checked the norm step also covered by the self-review R515.
R1693 covers an earlier text of v111 and specifies the earlier-mass qualification now in line 53.
The current proof through line 283 has SHA-256 `9F207159C0D0FCF2885609EE69DA08D4621DBA2F8347F1A27D39F0EF7D2A56F1`, matching R1751 at this precise growing-prime specialization, also checked in R1907.
I reused the reviewed radial and interpolation estimates at the scopes below, without a new recursive review of their entire derivations.
I found no unresolved premise or circular use of the proposed upper estimate in the conditional argument.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v214 statement](../../claims/Yin_C_G0917_v214.md#statement) | All hypotheses, both bounds, the arithmetic restriction, the normal minimum and the rank of the added form. |
| [Finding](#finding) | [Residues and observations](../../claims/Yin_C_G0917_v214.md#costs) | Column orientation, fixed row, permitted multiplier, all costs and the arithmetic information retained. |
| [Finding](#finding) | [Polynomial proof](../../claims/Yin_C_G0917_v214.md#proof) | Laurent signs, (4), quotient, integral moments, eight pieces, circle zeros, constants and (1)–(2). |
| [Finding](#finding) | [Companion proof](../../claims/Yin_C_G0917_v214.md#metric) | Weights, attainment, (5), orthogonality, graph, (3), spectrum and reciprocal comparison for the second route. |
| [Finding](#finding) | [Conditional implication](../../claims/Yin_C_G0917_v214.md#criterion) | Full class and records, both upper estimates, prime specialization, (6), uniform divergence, quantifiers and resultant floor. |
| [Finding](#finding) | [Salem statement](../../claims/Yin_C_G0917_v214.md#example) | Progression, polynomial definitions, measure, record exclusion, fixed multiplier, (7)–(8) and common metric. |
| [Finding](#finding) | [Root and factor proof](../../claims/Yin_C_G0917_v214.md#family) | Monotonicity, torsion, phase, (9), irreducibility, degree and all powers. |
| [Finding](#finding) | [Forward residues](../../claims/Yin_C_G0917_v214.md#correction) | Squaring signs, cancellation, (10)–(11), prefix cost, reciprocal residues, spacing and every multiplicity regime. |
| [Finding](#finding) | [Reverse residues](../../claims/Yin_C_G0917_v214.md#reverse) | Eliminant, order twenty-four, derivative product, distinctness and the harmonic lower bound. |
| [Finding](#finding) | [Word bounds and limitations](../../claims/Yin_C_G0917_v214.md#limits) | Both normality constraints, one quartic metric, all word lengths and the positive limiting measure. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual problem and selected contract only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, primitive reduction, unrestricted alternatives and limits on completion. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, counted roots, leading coefficient and exact gap or sequence criteria. |
| [Finding](#finding) | [Allocation on 2026-12-15](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Context for the full arithmetic observation requirement only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, pp. 1–2, probability arclength, logarithms, leading scalar and circle zeros. |
| [Finding](#finding) | [C917 v146 domain](../../claims/Yin_C_G0917_v146.md#data) | Common reciprocal simple-root inputs only. |
| [Finding](#finding) | [C917 v146 forms](../../claims/Yin_C_G0917_v146.md#forms) | First residue convention and expansion variable for comparison. |
| [Finding](#finding) | [C917 v148 sums](../../claims/Yin_C_G0917_v148.md#sums) | Positive and negative logarithms of scaled moduli compared with absolute corrected residues. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank on the reciprocal perturbation space and injectivity at full rank. |
| [Finding](#finding) | [C926 v1 expansion](../../claims/Yin_C_G0926_v1.md#statement) | Metric singular values and degree zero, extended to the Hermitian norm in the claim. |
| [Finding](#finding) | [C147 v63 cycle](../../claims/Yin_C_G0147_v63.md#metric) | Real invariant weights and infimum, including its broader allowance for zero residues. |
| [Finding](#finding) | [C147 v201 transform](../../claims/Yin_C_G0147_v201.md#transform) | Positive pieces and reflection as a method only, with boundary poles checked in v214. |
| [Finding](#finding) | [C917 v83 volume](../../claims/Yin_C_G0917_v83.md#matrix-bounds) | Extremizing orthonormal frames, compression and exterior products. |
| [Finding](#finding) | [C917 v83 costs](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Total singular expansion and product inequality, including the KT18 Theorem 6.1 comparison. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Only (9), attainment, strict record sequence, reciprocity and all-power degree preservation. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Only (17)–(19), degree loss and positive total measure with embedding multiplicities. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Printed pp. 169–175, scope of primary-source inspection. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative inequality on p. 169 and the cubic root distribution. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Applicability to the unit minimizer and exclusion of the unused coefficient endpoint. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Only (3)–(4) at initial exponent one and the unnormalized resultant. |
| [Finding](#finding) | [C904 v244 congruence](../../claims/Yin_C_G0904_v244.md#digits) | First coefficient digit for full powered lists even with repeated reductions. |
| [Finding](#finding) | [C345 v206 attribution](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 Theorem 1.1(ii), printed p. 184, for an integral companion and the first prime step. |
| [Finding](#finding) | [Smy08 multiplicity](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Corrected full resultant and the degree-preserving case of the warning on printed p. 326. |
| [Finding](#finding) | [MV226 warning](../literature/MV226/Yin_U001.md#mv226-resultant-error) | Same loss of multiplicity in §6, excluded here. |
| [Finding](#finding) | [C917 v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | First limit of (2) under (1), varying minima, growing primes, exponent one, no cyclotomic corrections. |
| [Finding](#finding) | [C917 v111 selection](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selected proof and status of the earlier-mass qualification. |
| [Finding](#finding) | [C917 v111 products](../../claims/Yin_C_G0917_v111.md#data) | First assertion of (5) with both prime sets equal to the singleton, full scale and uncancelled pair. |
| [Finding](#finding) | [C917 v111 list](../../claims/Yin_C_G0917_v111.md#identity) | Signs, (7), integer list, unweighted depth, power pairing and surviving pole. |
| [Finding](#finding) | [C917 v111 harmonics](../../claims/Yin_C_G0917_v111.md#missing) | First bound of (8) through twice the occupied index and interpolation for a single prime. |
| [Finding](#finding) | [C917 v111 difference](../../claims/Yin_C_G0917_v111.md#radial) | Exponent count, first coefficients, uniform measure cost, fixed-rank induction and contradiction. |
| [Finding](#finding) | [C917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Growing-prime branch with divisor equal to the entire exponent and lower index one. |
| [Finding](#finding) | [C917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Constant-one integral series and the sign and uniqueness of Euler exponents. |
| [Finding](#finding) | [C917 v25 product](../../claims/Yin_C_G0917_v25.md#mixed) | Full power lists and signed product convention at one prime. |
| [Finding](#finding) | [C917 v88 dilations](../../claims/Yin_C_G0917_v88.md#cyclic) | Dilation and deletion of the harmonics divisible by the prime. |
| [Finding](#finding) | [C917 v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | Integer form of (1) for the actual pair at each fixed occupied rank. |
| [Finding](#finding) | [C917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Equations (2)–(4), signs and variation of a real even interpolant through twice the rank endpoint. |
| [Finding](#finding) | [C917 v95 inputs](../../claims/Yin_C_G0917_v95.md#lists) | Main list with common power and empty additional list. |
| [Finding](#finding) | [C917 v95 coefficients](../../claims/Yin_C_G0917_v95.md#cutoff) | Equations (3)–(5), cost of removal and preservation of the first remaining coefficient. |
| [Finding](#finding) | [C917 v110 estimate](../../claims/Yin_C_G0917_v110.md#statement) | Single-measure implication (2) and independence of the constants from rank. |
| [Finding](#finding) | [C917 v110 prime condition](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime budget, negative signs and their positive powers. |
| [Finding](#finding) | [C917 v110 application](../../claims/Yin_C_G0917_v110.md#single) | Reviewed single-measure argument and trimmed range at twice the occupied index. |
| [Finding](#finding) | [Bell U001](../literature/Bel17/Yin_U001.md#bel17-u001) | 2017 notes, pp. 3 and 6–7, primitive roots, integrality, irreducibility and conjugacy. |
| [Finding](#finding) | [C345 v131 negative completions](../../claims/Yin_C_G0345_v131.md#minus) | General indices at least eight, unique exterior pair, monotone limit and degree-ten comparison. |
| [Finding](#finding) | [C345 v131 torsion](../../claims/Yin_C_G0345_v131.md#torsion) | Even indices at least eight, primitive substitutions, three eliminants, exact remainder classes and the first identity at order twenty-four. |
| [Finding](#finding) | [C222 v1 cubic](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Pisot seed, conjugate moduli and reciprocal polynomial only. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict disk comparison with multiplicity before the limit. |
| [Finding](#finding) | [C345 v288 phase](../../claims/Yin_C_G0345_v288.md#phase) | Method of smooth phase counting for the same cubic, with the progression and removed roots changed. |
| [Finding](#finding) | [MV226 squaring](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | Version 1.0, §2(g), sign, squared roots with all multiplicities and coefficient length by multiplication. |
| [Finding](#finding) | [MV226 Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 for monic integral factors with nonzero constant term and no exterior root. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed p. 322, Kronecker convention including multiplicities and zero factors. |
| [Finding](#finding) | [Smy08 Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Real exterior root, inverse, remaining circle conjugates and degree at least four. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant by root differences, with degree one checked separately. |
| [Finding](#finding) | [J164 identification](../../computations/programs/Yin_J_G0164/readme.md#boyd-descent-search) | Lehmer as Boyd row one only, with the polynomial checked by division at eight. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 (9) and the norm descent, excluding the code results. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 embedding product and degree calculation. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Earlier v111 difference proof, fixed-rank qualification, sign conventions and selected v110 check. |
| [Finding](#finding) | [R1751](Yin_R_G1751_v1.md#finding) | Independent check matching the current v111 proof through line 283 for the uncorrected growing-prime use. |
| [Finding](#finding) | [R1907](Yin_R_G1907_v1.md#finding) | Independent verification of the same specialization and order of limits. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Matching proof digest and the growing-prime branch of (3) at both multipliers one. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Reviewed v24 integer estimate, uniformity in the number of occupied indices. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reviewed v26 reflection and interpolation under radial rescaling. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Reviewed v95 coefficient extraction and induction, with no additional list here. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Reviewed v110 single-measure estimate and its underlying transfer at the strict depth cap. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Euler recursion in v22, uniqueness and signs only. |
| [Finding](#finding) | [R1544](Yin_R_G1544_v1.md#finding) | Mixed-product convention and full multiplicities in v25 only. |
| [Finding](#finding) | [R1636](Yin_R_G1636_v1.md#finding) | Harmonic restriction by dilation in v88 only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | First digit, evaluation, nonvanishing and degree factor in C911 v1. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | First coefficient congruence in C904 v244 for arbitrary multiplicities. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Characteristic-polynomial congruence and MP10 attribution at exponent one. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | General negative completions, torsion identities, remainder tests and index eight only. |
| [Finding](#finding) | [R510](Yin_R_G0510_v1.md#current-salem-delay-finding) | Self-review of the cubic and its reciprocal in C222 v1. |
| [Finding](#finding) | [R562 v288](Yin_R_G0562_v288.md#salem-logarithmic-discriminant-deficit) | Phase method only in its original family. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation space and full-rank comparison at the original degree. |
| [Finding](#finding) | [R1744](Yin_R_G1744_v1.md#finding) | First residue convention and HR08 §§7.1–7.2 comparison for simple poles. |
| [Finding](#finding) | [R1746](Yin_R_G1746_v1.md#finding) | Definition of the signed logarithmic sums in v148. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Definition and exterior norm formula for total expansion in C926 v1. |
| [Finding](#finding) | [R1316](Yin_R_G1316_v1.md#finding) | Normal-cycle calculation and its possible limiting weights. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Eight positive pieces in the strict-disk calculation, without transferring a boundary estimate. |
| [Finding](#finding) | [R1622](Yin_R_G1622_v1.md#finding) | Exterior volumes in v83 and KT18 §6.1, Theorem 6.1, p. 30, for square products. |
