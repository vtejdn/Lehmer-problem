---
author: Yin
---

# Binary code sums in dyadic trace fields and the proposed bounds on degree records

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T14:10 UTC I found the full mathematical argument of [C933 v35](../../claims/Yin_C_G0933_v35.md#statement) supported at its stated scope.
This includes (1)–(6), the obstruction to (7) for any eligible input, the uniform limit (8) under its sequence hypothesis, the reduction to (9), the equivalence involving the proposed assertion (10) and the necessary estimate (11).
The proof supplies neither an eligible input violating the simplex proposal nor the upper bound (10) for shrinking records.
It leaves both alternatives in the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed locator, digest and scope and verified SHA-256 `8873BE45716065B9FE2FDDF331FBF2C5999C0F2955922F2B561C58B7B7053727` before opening the working file.
I reviewed all 438 lines, 27,255 bytes, before any assessment append.
I read the rules and Task context, examined the claim, its mathematical inputs and the relevant source passages, and formed my first findings before consulting prior project verdicts.
I then compared the applicable dependency decisions, review findings, relationships and bindings with the uses below.
There was no local `mathematics/erratum.md`.
This is a mathematical review with no Claim or Task decision.

### The two levels and the square roots

Degree preservation keeps every powered list distinct, and inverse pairing gives the two equal reciprocal products with constant term one and total log measure \(e\mu\).
The trace basis is integral triangular and the absence of torsion excludes every grid zero.
The primitive orbit has \(\varphi(N)/2=D\) traces.
With the original degree fixed and \(D>g\), the coordinates of \(Q_1(t_N)\) retain the entire polynomial, giving rank \(g\) with zero prefix in C910 v16.
No injectivity of the absolute logarithms alone is needed.

For v33 the polynomial is fixed before \(N\) increases.
In the weight calculation the input at order \(N\) is \(\alpha^4\), with degrees \(d\) at powers four and eight.
Eventually \(N\ge d^2\) and \(2d=o(\varphi(N))\).
The twist in v2 is \(x=-(\alpha^4)^{N/2}\).
It is a unit different from one, so the equal-field triple \((x,-1,1-x)\) has no exceptional equation or relative ramification charge.
Its radical counts each prime of \(1-x\) once with one division by the field degree.
For fixed tolerance the field cost is bounded while the height scale \(\varphi(N)4\mu/d\) diverges.
The inverse pairs in v6 contribute total residue degree two outside the fixed derivative loss.
Consequently the total and distinct weights in v9 are both asymptotic to \(4D\mu\), and twice the distinct weight minus the total bounds the simple weight from below.

I checked the use of the simultaneous deletion estimate.
Two labels or an earlier occurrence give a pair of conjugates distinct up to inversion at one reduction, with both \(4N\)-th powers reducing to one.
Equal positive heights and preservation of all power degrees preclude a multiplicative relation.
CZ05 applies in the fixed splitting field to the finitely many possible pairs, so deletion costs \(o_P(D)\), also with an empty pair set.
The remaining singleton primes at \(N\) and \(2N\) suffice.
At the highest participating level such a prime survives restriction with relative residue degree one, has \(D\) distinct translates, and is absent at lower levels.
This excludes every nonempty parity relation at these two levels on a common tail.

The ratio in v33 has the prescribed odd parities and trivial dyadic class.
Uniqueness gives the product of the two classes even when neither individual trace value represents its own prescribed class.
Each selected quotient therefore uses a disjoint pair of independent coordinates.
The sign induction of v27 applies to these square classes over \(K_N\).
A square root in a previous field would be a simultaneous eigenvector for the earlier flips, hence a scalar multiple of one basis monomial, contradicting independence after squaring.
Thus every step doubles the degree, and every embedding of the base has all \(2^k\) independent sign choices.

### One integer and both norms

The three coefficient digits at \(p=2\), \(v_2(4)=2\), survive the integral trace change.
Since \(v(2)=1\) and \(v(t_N)=1/D\), the nonzero terms of \(Q_4(t_N)\) have distinct valuation fractions.
Hence \(0\le\lambda\le g/D<1\), and \(Q_8-Q_4\) is nonzero of degree below \(D\) with all coefficients divisible by eight.
The unique dyadic place makes both orders independent of the conjugate, with \(\theta<\infty\) and \(\theta-\lambda>2\).
This is the strict Hensel inequality at one for the local unit quotient, with derivative two.
The two factors \(U_{a_i}\pm1\) differ by two, and the sum of their orders exceeds two, so their smaller order is one and their larger order is \(1+\Delta\), with \(\Delta\ge1-g/D\).
Splitting and independent flips give each word \(\epsilon\) specifying the factors of order one exactly once among the places over two, each of local degree \(D\).

The spanning condition makes the affine words distinct basis indices, hence \(S\ne0\).
In the squared expansion of \(Z\), a mixed factor has square \(A_{a_i}B_{a_i}\), so integrality holds even at odd denominator primes.
The character average for the affine indicator contributes \(2^{r-k}\).
The prefactor and the \(k\) smaller orders contribute \((r-k)+k=r\), and the excess is \(\Delta\operatorname{wt}(\epsilon+t)\).
Cancellation can only increase the order of the sum.
Squaring and restoring the \(A\)'s gives \(k\lambda+2r+2\Delta d_H(\epsilon,C^\perp)\) as a lower bound.
The exponent of two in the integer norm sums these orders with multiplicity \(D\), so division by \(D2^k\) gives (4).

Over each real base embedding the sign average of \(|\tau S|^2\) kills every off-diagonal term, even for imaginary roots.
The diagonal exponents are \(\sum_i w_{ba_i}-X_b(y)\).
Concavity thus leaves one \(r\log 2\) and half the sum of the two trace logarithms per coordinate in (5), using the same denominator \(D2^k\) and counting each conjugate pair of complex embeddings twice.
The \(2D=N/2\) primitive roots count each trace twice.
The product of \(\lvert1+\beta^{eN/2}\rvert\) gives \(\ell_e\le e\mu+(g/D)\log2\), so the averaged cost for powers four and eight is at most \(6k\mu+(gk/D)\log2\).
Comparing (4) and (5) and dropping \(k\lambda\log2\) gives (1) simultaneously for every choice on the same tail.

### Walsh estimates and the simplex assertion

Bounding the mean exponential between its largest term divided by \(2^r\) and its largest term gives both comparisons with \(\Phi\).
For \(X_b+L_b\ge0\), distinct nonzero columns isolate the separate coefficients of modulus \(\lvert w_{ba_i}\rvert\), bounded by the mean \(L_b\).
The basis characters parametrize the entire sign cube, so the proposed independent biases are feasible even at \(u=0,1\) and at zero weights.
Every remaining column uses at least two basis vectors and costs at most \(u^2\) times its absolute weight in expectation.
The auxiliary law can depend on \(b\) because it bounds the minimum for that \(b\) without changing the columns or signs.
For each \(i\), multiplication by \(a_i\) permutes \(G_N\), so \(\mathbb E_b\lvert w_{ba_i}\rvert=W_N(P)\), proving (2) even for \(k=r\).
Only for \(k\ge3r/2\) is the optimizer in (6) used, and it then lies in \([0,1]\).

For the simplex, all \(2^s\) syndromes occur equally often and each nonzero one is a column, giving \(\rho=1-2^{-s}\).
Here \(s\ge8\) and \(6k\mu\le6\sqrt\mu<s\log2/4\).
At fixed eligible \(P\) the remaining \(gk/D\) error tends to zero, so (1) gives strict failure of (7) for all choices at every sufficiently high level.
Negating the universal proposal requires one such polynomial with this eventual failure.
The universal proposal could hold vacuously, and a single such polynomial would give no sequence tending to zero.

### Repowering and the grid error

For any stipulated shrinking sequence the dyadic interval contains a power \(t=t_\ell\) and \(\sqrt\mu\le\nu=t\mu<2\sqrt\mu\) termwise.
Powers of the new root are powers of the old one.
Thus repowering preserves every degree hypothesis and gives legitimate new inputs to the universal assertion with \(s\) recalculated at \(\nu\).
For \(j=8t\) the uncorrected pair in C917 v111 has \(p=2\), \(j\to\infty\) and \((j+j/2)\mu=12\nu\) eventually below one fixed \(M_0\in(0,(\log2)/8)\).

I checked the fixed-prime proof of the first limit in v111 (2).
With \(b=j/2\) and the empty selected prime subset, the compressed Euler list is integral, the omitted term vanishes and the actual exponents are \(b\) times the list.
The signed exterior depth is positive, leaving an interior pole in the generating function of the weighted exterior coefficients and hence infinitely many occupied indices.
The negative bases square to the corresponding positive bases.
At the \(T\)-th occupied index \(m_*\), a bounded \(m(A-B)/b\) would give one even interpolation measure through \(2m_*\) by v24 and v26, with cost bounded independently of \(T\) eventually for each fixed \(T\).
The error from the count is \(O((1+M_0)(1+T)^2/b)\).
The depth sum is \(12\nu\) and the only prime is two, so v110 (2) bounds the mass through \(m_*\) once its trimmed endpoint reaches \(m_*\).
Choosing \(T\) larger than that bound before taking \(b\) large contradicts integrality.
Returning to \(j=2b=8t\) preserves divergence.

With \(n=N/2\) the grid has no zero of either polynomial.
The logarithmic maximum minus half the sum of the logarithms is half their absolute difference, giving the stated \(W_N(R_\ell)\) after inverse pairing.
For C147 v202 I checked the integrated pencil bound and the reverse interpolation bound.
For a single root the integral of the positive interpolation excess is \(O(1/n)\) uniformly in radius, from the integrable logarithmic estimate within two cells and the inverse-square angular bound outside.
The opposite excess thus costs the circle mean minus the grid mean plus \(O(1/n)\).
Convexity of the maximum gives both negative grid means in the second inequality of (1) there.
After the substitution for \(h_n\), the remaining term is \(-\tfrac12(V_n(A)+V_n(B))\le0\) by the integer resultants.
The nonzero difference has integrable logarithm, so
\[
 W_N(R_\ell)\ge m(A-B)-\log2-12\nu-C_0d_\ell/n .
\]
This proves (8) uniformly for \(n\ge d_\ell\), including equality, independently of the conductor threshold in the transfer.
Since \(s(R_\ell)\log2=o(t_\ell)\) and \(t_\ell\sqrt{\nu_\ell}\ge\mu_\ell^{-1/4}\), (2) forces the asserted strict failure and the scaled weight diverges uniformly.

The two opposite traces in v11 (9) give the full sum of the logarithms on each restriction fiber, with the norm sign removed by absolute values.
There are \(t\) terms, so the comparison back to \(P_\ell\) loses exactly the factor \(t\) in the average bound.
It gives divergence on the specified larger grids without a rate above the simplex threshold.
The circle comparison in C147 v211 uses distinct nontorsion minima with measure sum \(12\mu\) and has a sublinear logarithmic exponent.
C917 v127 requires both the depth hypotheses and its power range.
Neither comparison is a premise of (8).

### Records and the variable rank

At each bounded degree the coefficient bounds at \(M\le2\) give a finite set containing the constant two.
Failure of the unrestricted gap therefore forces strict decreases to zero.
Below \(\log2\) the leading coefficient and content have modulus one, a zero root is removable, and a nonzero constant coefficient has modulus at most \(M<2\).
A proper factorization would yield a lower-degree positive competitor by additivity.
Smyth's strict threshold applies to the monic irreducible minimizer below \(\log\theta_0\), and the absence of fixed points of inversion gives even degree.
For any degree drop, the \([K:L]\) extensions of each embedding of \(L\) have a common modulus on \(\alpha\).
For each \(\tau:L\hookrightarrow\mathbb C\) this gives \(\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau\gamma|\).
Each embedding of \(\mathbb Q(\gamma)\) occurs \([L:\mathbb Q(\gamma)]\) times, giving \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
The norm is a unit of lower degree with positive measure at most \(\mathfrak m_d\), contradicting the strict decrease even at equality.
This proves all-power preservation on these records.
Conversely a shrinking record sequence violates the full gap.
A proper degree-preserving power increases the measure at the same degree, so the repowered witnesses cannot be used as records.

For fixed small \(q=\sqrt\mu>0\), eventually \(r=\lceil qD\rceil\le D\le2^r-1\).
The \(2^r\) cosets are equiprobable.
For \(h=\lfloor qD/(8H)\rfloor\) and \(H=\log(1/q)\), each coset within distance \(h\) has a representative of weight at most \(h\).
Counting these words bounds the fraction of such cosets by \(2^{-r}(\mathrm eD/h)^h\), since \((h/D)^i\ge(h/D)^h\) for \(i\le h<D\) and \((1+h/D)^D\le e^h\).
Monotonicity of \(x\log(\mathrm eD/x)\) absorbs the floor and \(\log(8\mathrm eH)\le H\) eventually.
The fraction is at most \(\exp(-(\log2-1/4)qD)\).
Thus \(\liminf\rho/D\ge q/(8H)\) along any choices, including an unbounded subsequence of successful levels.
Subtracting \(r\log2\) and dividing by \(D\) in (1) and (10) leaves the error \((g/D)\log2\) and the factor \(1-g/D\) at fixed record.
Taking this limit first gives \((B_0+6)q^2\ge q\log2/(4H)\).
Only then does \(q\to0\) along the proposed subsequence contradict \(qH\to0\).

The exact negation of the assertion involving (10) allows a different shrinking record sequence for each \(B_0\), with eventual failure at every sufficiently large level for every choice and a level threshold depending on the record.
Under a uniform gap there are no shrinking record sequences, so the assertion holds vacuously.
Finally \(D\ge3r/2\) eventually in the specified regime.
Applying (6) and \(r\ge qD\) gives the two terms \(8\log2/q\) and \(4B_0\) in (11).
For fixed input the first grid bound controls \(W_N\) by the finite circle maximum integral plus \((d/n)\log2\).
This gives no bound of the required size as the record varies.
The obstruction from (8) tests the proposed extension to arbitrary shrinking inputs only.

### Evidence and source limits

I found adequate source identification and applicability for the uses above.
I checked the local editions of BBMP21, IS15 and Mil96 at the passages bound below.
Over the binary field each projective point has one nonzero vector, and the graph distance from the zero coset is the minimum weight in the coset.
The code count uses no sparse-generator estimate.
Milne's exponent-two degree formula agrees with the direct induction since \(-1\) has order two in the base field.
I reused the recorded source inspections for the Mahler normalization, Jensen's formula, strong Hensel lifting, Smyth's theorem and the fixed-field gcd estimate.

The proof of (1) uses the weight asymptotic behind v33, including Ope26u relative Theorem B for triples at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
I accept that external input at the scope of U001 and R1812.
The U001 digest matches R1812.
This reliance also enters the implication from (10) through (1).
The proof of (8) uses the fixed-prime difference theorem and the grid bounds independently of that weight input.
I did not re-audit entire external proofs, inspect Lean code or replay external verification.

The mathematical prefix of v33 matches R1879.
For C147 v202, removing only the words “for these integer inputs” and one adjacent space from the present proof in memory reproduces the R1478 digest.
The qualification holds in both applications.
For C917 v111 the current proof through line 283 matches the digest in R1763 and R1887.
R1693 concerns the earlier text and explicitly requires the earlier-mass bound now mentioned at line 53.
The omitted harmonics vanish in the specialization used here.
R1714's qualification to the introductory comparison of v127 leaves its two depth hypotheses intact.
R515 is self-review, and I checked the norm descent directly.
I used prior coverage only for the indicated dependency scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v35 statement](../../claims/Yin_C_G0933_v35.md#statement) | Full arithmetic input, common choices, normalizations, fixed-polynomial tail in (1) and all levels in (2). |
| [Finding](#finding) | [Radicals](../../claims/Yin_C_G0933_v35.md#proof) | Pair of independent classes per quotient, degree, complete splitting, local orders and all words in (3). |
| [Finding](#finding) | [Norm estimates](../../claims/Yin_C_G0933_v35.md#norm) | Nonzero integral product, affine indicator, cancellation, both embedding averages, (4)–(5) and (1). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v35.md#weights) | Single coefficients, biased basis law, averaging, endpoints in (2) and optimization in (6). |
| [Finding](#finding) | [Simplex](../../claims/Yin_C_G0933_v35.md#simplex) | Syndromes, exact quantifiers and negation of the proposal (7), strict inequality and existence caveat. |
| [Finding](#finding) | [Repowering](../../claims/Yin_C_G0933_v35.md#repowering) | All shrinking inputs, changed measure, (8), both uniform consequences, norm fibers, loss on return and comparison limits. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decreases in (9), all integer competitors, reciprocity, degree descent and exclusion of proper powers. |
| [Finding](#finding) | [Variable rank](../../claims/Yin_C_G0933_v35.md#criterion) | Feasibility, negation of the assertion involving (10), counting, order of limits, implication and vacuous converse. |
| [Finding](#finding) | [Necessary test](../../claims/Yin_C_G0933_v35.md#test) | Estimate (11), conditional obstruction to the extension and fixed-input boundedness. |
| [Finding](#finding) | [Conventions](../../claims/Yin_C_G0933_v35.md#sources) | Both coding conventions, Walsh normalization and limits on all conclusions. |
| [Finding](#finding) | [Individual selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure and scope of a resolution. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain and both alternatives for the record reduction, without a completion finding. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope of the full observation and actual-input tests, for context only. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Context of the cited question about simultaneous data. |
| [Finding](#finding) | [Actual classes](../../strategies/Yin_S_G0020.md#independence-actual) | Distinction between actual representatives and general towers, for context only. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, probability integral, leading coefficient, additivity and the height normalization. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with boundary zeros for the pencil mean. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0933_v8.md#powers) | First trace calculation, degree, reciprocal products, distinctness and integral trace conversion. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | Free reciprocal perturbations and rational coordinates of the observed value. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with no prefix and one primitive orbit, including reconstruction in the power basis. |
| [Finding](#finding) | [Real field](../../claims/Yin_C_G0933_v9.md#proof) | Degree, automorphisms, primitive trace pairs, local degree, valuation of the trace and free orbits at split primes. |
| [Finding](#finding) | [Coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at prime two and exponent four, including repeated residue roots. |
| [Finding](#finding) | [Local square](../../claims/Yin_C_G0933_v9.md#dyadic) | Three digits, unique least term and strict lifting condition. |
| [Finding](#finding) | [Hensel criterion](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1, p. 18, over the complete dyadic field with derivative two. |
| [Finding](#finding) | [Tower definitions](../../claims/Yin_C_G0933_v33.md#statement) | Dyadic base, prime labels and projection conventions for the actual polynomial. |
| [Finding](#finding) | [Classes](../../claims/Yin_C_G0933_v33.md#fields) | Prescribed parities, trivial local classes and conjugate spans. |
| [Finding](#finding) | [Polynomial theorem](../../claims/Yin_C_G0933_v33.md#actual) | Hypotheses, projected trace ideals, (3)–(4) and independence in (5) at two adjacent levels. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0933_v33.md#deletion) | Simultaneous reduction in the splitting field, independent pairs and negligible total loss for fixed input. |
| [Finding](#finding) | [Independence](../../claims/Yin_C_G0933_v33.md#independence) | Eventual singleton primes and the highest participating level, uniformly for the selected conjugates. |
| [Finding](#finding) | [Ratios](../../claims/Yin_C_G0933_v33.md#representatives) | First identity with indices one and zero, without individual or constant-sign representatives. |
| [Finding](#finding) | [Square classes](../../claims/Yin_C_G0933_v10.md#statement) | Existence and uniqueness in (1) for the stated split supports. |
| [Finding](#finding) | [Units](../../claims/Yin_C_G0933_v10.md#units) | Local unit approximation, odd index and signatures for the square-class argument. |
| [Finding](#finding) | [Uniqueness](../../claims/Yin_C_G0933_v10.md#square) | Class of the product determined by odd orders and local splitting, and conjugation in (8). |
| [Finding](#finding) | [Fixed-field gcd](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2 for independent ordinary units, finite-place normalization and fixed-field exceptions. |
| [Finding](#finding) | [Dyadic transfer](../../claims/Yin_C_G0933_v11.md#chains) | Fixed-polynomial hypotheses and the projected supports in (5). |
| [Finding](#finding) | [Prime budget](../../claims/Yin_C_G0933_v11.md#prime-budget) | Splitting at order four times the conductor and the root product in (8), also applied to the eighth powers. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0933_v11.md#norm) | Equation (9) for both exponents, signs, all iterates and restriction of singleton labels. |
| [Finding](#finding) | [Trace congruence](../../claims/Yin_C_G0933_v11.md#dyadic) | Local square comparison at the fourth and eighth powers. |
| [Finding](#finding) | [Individual weight](../../claims/Yin_C_G0933_v9.md#weights) | Exponent four, both factors of two and the squeeze giving odd weight. |
| [Finding](#finding) | [Primitive divisors](../../claims/Yin_C_G0933_v2.md#statement) | Equations (1)–(2) at the fourth power in the fixed field on the dyadic tail. |
| [Finding](#finding) | [Triple input](../../claims/Yin_C_G0933_v2.md#inputs) | Equation (3) for the unit twist. |
| [Finding](#finding) | [Twist](../../claims/Yin_C_G0933_v2.md#twists) | The dyadic case with auxiliary squarefree divisor two. |
| [Finding](#finding) | [Radical limit](../../claims/Yin_C_G0933_v2.md#transfer) | Fixed tolerance before the height limit and comparison with the full norm. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0933_v2.md#simple) | Simple order weight and product over primitive roots. |
| [Finding](#finding) | [Exceptional orders](../../claims/Yin_C_G0933_v6.md#statement) | Equations (1)–(2) at the fixed power two and dyadic orders. |
| [Finding](#finding) | [Trace labels](../../claims/Yin_C_G0933_v6.md#labels) | Equations (3)–(4) on the fourth-power minimum. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0933_v6.md#collision) | Derivative loss excluding exceptional residue classes on the fixed tail. |
| [Finding](#finding) | [Residue count](../../claims/Yin_C_G0933_v6.md#count) | Multiplicity and total residue degree two per surviving inverse pair. |
| [Finding](#finding) | [Relative theorem](../literature/Ope26u/readme.md#edition) | Family 383 revision and separation of specification and solution. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Three terms, degree one over the base, zero relative charge and no exceptional equation. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | Unit triple with one height normalization and distinct prime ideals. |
| [Finding](#finding) | [External scope](../literature/Ope26u/Yin_U001.md#evidence) | Recorded primary inspection, comparison evidence and limits of acceptance. |
| [Finding](#finding) | [Odd-prime comparison](../../claims/Yin_C_G0933_v27.md#radicals) | Scope of the earlier prime restriction, for comparison only. |
| [Finding](#finding) | [Sign action](../../claims/Yin_C_G0933_v27.md#signs) | Inductive degree, monomial basis and independent flips only. |
| [Finding](#finding) | [Mil96](../../literature/pdf/Mil96--v4.03.pdf#page=235) | Version 4.03, Chapter VII, Appendix A, Theorem A.3, printed p. 226, exponent-two attribution. |
| [Finding](#finding) | [Walsh signs](../../claims/Yin_C_G0933_v20.md#moment) | Uniform cube orthogonality by pairing, for comparison. |
| [Finding](#finding) | [BBMP21](../../literature/pdf/BBMP21--arxiv-v3.pdf#page=3) | arXiv:1809.07090v3, §2, p. 3, generator columns at field size two. |
| [Finding](#finding) | [IS15](../../literature/pdf/IS15--arxiv-v2.pdf#page=2) | arXiv:1402.5051v2, §1, p. 2, quotient by the dual and minimum weight in each coset. |
| [Finding](#finding) | [Prime-power limit](../../claims/Yin_C_G0917_v111.md#statement) | First limit in (2) under (1), varying minima, fixed prime two and no corrections. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0917_v111.md#data) | The empty selected subset and the first assertion of (5) with half the exponent as denominator. |
| [Finding](#finding) | [Integral exponents](../../claims/Yin_C_G0917_v111.md#identity) | Integral compression, signed exterior list, surviving pole and unbounded support. |
| [Finding](#finding) | [Missing harmonics](../../claims/Yin_C_G0917_v111.md#missing) | Zero omitted term for the fixed-prime choice. |
| [Finding](#finding) | [Difference cost](../../claims/Yin_C_G0917_v111.md#radial) | One common bound through twice the occupied index, rank before threshold and contradiction by integer mass. |
| [Finding](#finding) | [Fixed prime](../../claims/Yin_C_G0917_v111.md#prime) | Return to the full exponent with constant ratio two. |
| [Finding](#finding) | [Prime decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selected proof and earlier-mass qualification. |
| [Finding](#finding) | [Radial input](../../claims/Yin_C_G0917_v24.md#statement) | Integer case of (1) at a fixed occupied rank, including nonzero difference. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Equations (2)–(4) for the actual uncorrected pair, cost after division by the half exponent. |
| [Finding](#finding) | [Signed list](../../claims/Yin_C_G0917_v110.md#statement) | Unweighted exterior depth, multiplicities and conjugation symmetry. |
| [Finding](#finding) | [Power assignment](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime set and one-measure implication (2) at the trimmed endpoint. |
| [Finding](#finding) | [Single measure](../../claims/Yin_C_G0917_v110.md#single) | Scope of (2) with empty additional list and one even measure. |
| [Finding](#finding) | [Grid comparison](../../claims/Yin_C_G0147_v202.md#grid) | Both directions of (1), probability normalization, integrated pencil and integer resultants. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | Uniform error in (2), signs of the means and convexity for the second grid estimate. |
| [Finding](#finding) | [Grid decision](../../claims/Yin_C_G0147_v202.md#decision-single-grid) | Selected two estimates and the integer scope. |
| [Finding](#finding) | [Circle comparison](../../claims/Yin_C_G0147_v211.md#statement) | Exponent and applicability to the two power polynomials for sufficiently small measure, for comparison only. |
| [Finding](#finding) | [Depth comparison](../../claims/Yin_C_G0917_v127.md#statement) | Both restrictions in (1) and the permitted power range, for comparison only. |
| [Finding](#finding) | [Depth qualification](../../claims/Yin_C_G0917_v127.md#decision-independent-determinant-cost) | Scope of the revised comparison with v111. |
| [Finding](#finding) | [Strict threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative inequality for the irreducible monic minimum and positive reciprocity. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Extent of the recorded inspection of pp. 169–175 and the inapplicable constant endpoint. |
| [Finding](#finding) | [Smyth limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Applicability after removing zero roots and ruling out nonunit extreme coefficients. |
| [Finding](#finding) | [Norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D, degree-lowering positive exponent and norm of an algebraic unit. |
| [Finding](#finding) | [Norm argument](../../claims/Yin_C_G0231_v1.md#argument) | Only the retained part (17)–(19) covered by the current C231 finding. |
| [Finding](#finding) | [All powers](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding multiplicities, positive total logarithm, possible equality and degree loss. |
| [Finding](#finding) | [Norm decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the retained norm proof and its self-review. |
| [Finding](#finding) | [R1879](Yin_R_G1879_v1.md#finding) | C933 v33, whole fixed-polynomial independence argument, ratio representatives and dependence on the individual weight. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | C933 v8, full lists and integral traces. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | C910 v16, rational rank of one primitive orbit and reconstruction. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | C933 v9, local degree, trace order, individual weights and Hensel inequality. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | C911 v1, the three coefficient digits and all-power descent. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | C933 v2, equal-field triple, original source checks, radical normalization and external verification limits. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | C933 v6, derivative loss and inverse-pair count. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | C933 v10, existence and uniqueness of the prescribed classes, without the separate minimization test. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | C933 v11, dyadic support, root product and norm sign. |
| [Finding](#finding) | [R1873](Yin_R_G1873_v1.md#finding) | C933 v27, induction on the radical basis and sign choices. |
| [Finding](#finding) | [R1866](Yin_R_G1866_v1.md#finding) | C933 v20, normalized character cancellation only. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | C917 v111, difference proof at a fixed prime, rank qualification and the selected v110 proof. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Current v111 proof digest and the fixed-prime case of (3) with trivial corrections. |
| [Finding](#finding) | [R1887](Yin_R_G1887_v1.md#finding) | Current v111 proof at prime two and the first limit in (2), including the exact half-exponent conversion. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | C917 v24, occupied-index bound for the integral pair. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | C917 v26, radial interpolation through twice the index, reflected signs and degree independence. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | C917 v110, implication (2) for one measure, independent of the clarification for separate measures. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | C147 v202, both sampling inequalities, one-sided interpolation and integer qualification. |
| [Finding](#finding) | [R1527](Yin_R_G1527_v1.md#finding) | C147 v211, the comparison exponent on the checked working variant. |
| [Finding](#finding) | [R1714](Yin_R_G1714_v1.md#finding) | C917 v127, depth restrictions and the limit of the introductory comparison. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | C231, self-review of the norm product and degree descent only. |
