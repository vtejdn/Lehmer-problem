---
author: Yin
---

# Weighted section costs at the least density of maximal poles

<a id="finding"></a>
## Independent review of C986 v38

At 2026-12-29T21:48 UTC I found the full statement and argument of [C986 v38](../../claims/Yin_C_G0986_v38.md#statement) supported, including (1)–(13).
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer outside proof development.
I verified the unassessed file at SHA-256 D0C88356A64AAA7A1BEE303578D4E004B84B9B1A8759014CBA7F604F7A5E8D17.
I formed and reported my first findings from that text and the necessary mathematical passages before consulting the selected decisions, prior findings and original source pages.
I received no development discussion, draft or author defense.

### Reduction and the least density

The root formula bounds both extreme coefficients of \(T\) by \(e^{1/2}<2\).
Consequently the integral rotation product of v31 is monic after a shift and a possible change of sign.
Its monic rational divisor \(D\) and complementary monic factor are integral by Gauss's lemma.
The complement divides each numerator over the rationals after clearing powers of the variable, so monic division gives integral \(DS_i\), including zero sections.

The power map is unramified on every nonzero fiber.
In (4) the nonzero \(b_t\) therefore index exactly the poles attaining the maximum order.
Inversion gives at least one section of that order, and the rotation formula rules out any higher order or any extra nontorsion root of \(D\).
Galois conjugation preserves the whole multiset of maximal poles with their orders.
Each such pole contributes \(l_\beta h_{\rm abs}(\beta)/h\) to the lower count in \(T\), even after cancellation, whereas \(D\) contributes \(l_\beta h_{\rm abs}(\beta)\) per fiber.
This proves \(0<\rho M\le\mu\) by the primitive height formula and positivity off torsion.
Cauchy–Schwarz and Parseval in (4) give \(h\le s_\beta|\operatorname{supp}c|\), proving the other part of (1) at a minimizing fiber, also for \(h=1\).

### The truncation and the count

Writing \(i=k+aN\) in (4) gives (6) because the mixed term \(aNdv\) is a multiple of \(h\).
Inversion in \(v\) kills every \(C_k(t)\) on an empty class, and inversion in \(t\) recovers the coefficients \(c_{k+aN}\), so every occupied group gives a nonzero \(C_k\).
The same support product inequality at length \(d\) bounds each such group below by \(1/u_j\).

Before the first crossing the average number of occupied points per nonempty class is \(h\rho/(du_j)<N/2\).
Thus the least count \(p\) gives \(1\le p\le P<2p\) and \(P\mid N\) with \(P\le N/2\).
If every class modulo \(P\) contained a zero of the frequency vector, one zero per class would give equal counts at every divisor of \(P\) and counts zero or one at every larger divisor of the dyadic \(N\).
These \(P\) rows are universal by Theorem 4 of Osgood, Siripuram and Wu.
The vector is nonzero and its transform has support of size \(p\), so inversion on those rows after extending the support to \(P\) columns would force a contradiction.
This includes \(P=1\) and either Fourier sign.
Hence a whole class of \(R=N/P\ge u_j/(2\rho)\) labels is occupied.
Reduction modulo \(N/2^a\) gathers exactly \(2^a\) labels of that class in each of its images for \(2^a\le R\).

The number of occupied classes can at most double and cannot decrease.
Thus consecutive selected \(U_j\) differ by at least one and less than two, with final unselected increase less than one.
For \(j_*>0\) this gives \(j_*\le1+2n+\log_2(1/\rho)\).
Each selected level contributes \(R/(2u_j)\ge1/(4\rho)\).
For a fixed index first charged at \(j\), the \(2^a\) original groups in its later group contain at least \(2^a/u_j\) indices through \(a=\log_2R\).
The charge there is at most \(u_j/(2^a u_{j+a})=2^{U_j-U_{j+a}}\), summing to at most two on the selected levels.
Thereafter the size starts at least \(1/(2\rho)\), never decreases and at least doubles immediately after each charge to the smaller group.
Since each charged level has \(u_i>2\rho\), the remaining charges sum to at most two.
This yields \(n\le16\rho A_h\) and (5), which is immediate for \(j_*=0\).

### Sampling above the reduced denominator

An infinite retained energy suffices for (2).
Otherwise every \(t_i\) is positive and the logarithms in (8) are integrable by the finite losses and integrability of logarithms of nonzero rational functions.
The geometric mean gives \(H_i\ge M/2\).
Jensen applied to \(W_i\max(1,|S_i|^2/t_i^2)\) gives the upper bound in (8) separately for each \(i\).
At most \(A_h/100\) indices are discarded, so \(B_i\ge1\) suffices when \(\rho A_h\ge L^2\).
For \(\rho>1/4\) no index can be discarded.
If \(M\le1/2\), v32 (5) applies to \(G_i/D\) with an actual nontorsion pole and \(M<4\eta\), hence \(L(M)\gg L(\eta)\).
Otherwise \(\eta>1/8\) bounds \(L\) absolutely.

In the remaining range the group at \(j_*\) uses all active sections in that group, including the discarded ones.
Zeroing the inactive sections preserves every leading term on the chosen fiber.
At \(x=\alpha^N\omega_d^t\) the factor \(x^a/\alpha^{k+aN}=\alpha^{-k}\omega_d^{at}\) gives (10).
Any \(2s\) columns on a cyclic interval of length \(2s\) form a Vandermonde matrix up to nonzero column factors, including across a wrap and when \(2s=d\).
The \(s\) maximal terms over \(\beta\) therefore give a nonzero vector and its unique representation with at most \(s\) terms.
Rotation shifts the labels by the negative rotation index.
This selects precisely those \(s\) points over \(\beta\) and at most \(s\) over any other \(y\), even if the actual maximum there differs from \(l\).
The first test requires \(D(y)=0\), and conjugation permutes the columns fixing \(f_0\).
The nonempty invariant selection has total height at most \((s/d)M\) by counting distinct roots of \(D\), proving (11).

### Integer tests and the size estimate

Each retained pair has nonconstant quotient and a common monomial shift preserves its height and its orders away from zero.
The adapted integral row with nonzero first entry has measure at most \(2H_i+O(1)\).
The common multiplier and improved radius give logarithmic length \(O(B_i^2+M)\) for that row and the denominator, independently of \(m(G_i)\).
A nonzero two-column minor divisible by \(\lambda_a\) bounds \(\log|\lambda_a|\) on the same scale.
Here \(M\ll B_i^2\) by (8), so this use of the proof of v36 requires no upper bound on \(h\mu\).

The regular difference in the quotient for \(P_a\) is \(X^a b_a'/\lambda_a\) on \(I_0\) and zero elsewhere.
Thus the first test is equivalent to minimum numerator order \(v=\operatorname{ord}_x D_1-l\), allowing common zeros.
The vector of order-\(v\) coefficients is the second test vector times the leading local coefficient of \(D_1\) times \((dx^{d-1})^{-l}\).
For each set of \(s\) columns, divide each of the \(r\) conjugate factors in v36 (8) by \((X-x)^v\) and evaluate at \(x\).
The resulting product in the auxiliary variable vanishes exactly when one factor does, since the polynomial ring over \(\mathbb C\) is a domain.
Distinct powers separate the minors, so this is membership in some conjugate span.
Equivalently every nonzero Laurent coefficient of the product in v36 (8) has order greater than \(rv\), where \(r\le d\).
These coefficients are integral because the product over all conjugations fixes every coefficient and the Fourier entries are algebraic integers.
Both families of sets are invariant under conjugation, and a shorter representation omitting zero extends to a set of size \(s\) omitting zero since \(d-1\ge s\).
Uniqueness therefore justifies both tests and the exclusion of identically zero coefficients from the list.
The selection consists of whole order classes with \(\operatorname{ord}_x D_1\ge l>0\).

Each term of each minor uses one last-column entry, hence at most one factor per presentation and one added shift.
At most \(d\) factors in the product fit in the stated radius with the added generator \(1\) ensuring a nonzero direction.
A lift per occupied exponent preserves every specialized length.
The logarithmic cost per factor is \(O(sB^2+s\log(2s))\) by the minor count and factorial bound.
Together with \(n\ll A\le2sB\le dB\) this gives \(Z\ll A(B+\log(2d))\) uniformly in the number of tests.
The nonempty selection bound of C147 v303 gives first \(Z\gg\eta^{-1/3}\), then \(Z\gg\eta^{-1/3}\log(2+1/\eta)=L^4\).
Equation (5) gives \(\log(2d)\ll L^2+\log(1/\eta)+\log^+M\ll L^2+B\).
Consequently \(A(A+L^2)\gg L^4\) and \(A\gg L^2\).

### Summation and the first crossing

At most \(2s|\mathcal E|\le d/25\) starts are lost, and each summand occurs at most \(2s\) times among the remaining starts.
This proves (9) since \(d/(2s)\ge1/(4\rho)\), including the full interval counted by its starts.
Now (8) gives (2) with the separate losses.
For \(M\le C\) the exponential is bounded below in terms of \(C\) and \(L(\eta)\ge L(\mu)\).

There are finitely many distinct poles, so \(\rho_h\to0\) along powers of two.
Every new maximum occurs in a previous fiber of the same maximum, giving \(\rho_{2q}\ge\rho_q/2\).
Thus the first crossing gives \(\theta/2<\rho_h\le\theta\) without any monotonicity assumption.
The correction occupies at most \(1/(100\theta)\le1/(100\rho_h)\) active indices.
For \(Y-C_0\), finite Fourier orthogonality and Cauchy–Schwarz bound each coefficient of the fiber weight in v32 (4) by \(N'/h\).
Convexity and nonnegative losses give \(\Delta_h\le N'\delta\), and integrating the nonnegative fiber sums preserves the energy identity even at infinite energy.
Using \(M\le2\mu/\theta\) gives (13), with \(N'\) counting all nonzero sections of the corrected function.
The choice \(w=1,\ \theta=\mu\) proves (3) throughout \(0<\mu\le1/2\).

### Sources and limits

I found no unresolved direct mathematical or source premise.
I checked the six cited project versions below against their selected proved decisions and independent findings.
Their texts before the appended assessments match the recorded review digests.
I relied on those findings for unchanged upstream arguments without repeating their full proofs.
I used the recorded inspections for the height conventions, Kronecker's theorem and Gauss's lemma.
I checked the general support product inequality in Tao's preprint v6, pp. 1–2, (1), as attribution for the local calculation.
I also checked the rendered preprint v1 of Osgood, Siripuram and Wu, Definition 3 on p. 5, the sufficient direction of Theorem 4 on pp. 7–8 and Theorem 9 (39) on pp. 18 and 20.
I accept the sampling implication at this scope.
I did not audit the original reference for their generalized Vandermonde lemma, the converse, either paper in full, development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0986_v38.md#origin) | The power cost in v36 and the role of universal sampling. |
| [Finding](#finding) | [Estimates](../../claims/Yin_C_G0986_v38.md#statement) | All hypotheses, (1)–(3), independent weights, exceptions, bounded measure and uniformity for every dyadic power. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0986_v38.md#denominator) | Integral common denominator, actual multiplicities, (4), support product and both inequalities in (1). |
| [Finding](#finding) | [Residue classes](../../claims/Yin_C_G0986_v38.md#truncation) | Grouping in (6), the dyadic sampling implication, (7) and the complete class at every required level. |
| [Finding](#finding) | [Mergers](../../claims/Yin_C_G0986_v38.md#count) | All selected levels, both geometric sums per index and (5), including a crossing at zero. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0986_v38.md#heights) | Equation (8) for separate losses, (9), infinite moments and both elementary ranges. |
| [Finding](#finding) | [Selected points](../../claims/Yin_C_G0986_v38.md#selection) | The truncated group, (10), both tests on every fiber and the height sum in (11). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0986_v38.md#orders) | Reduced denominator, integral presentation, span tests, common lift, logarithmic costs and (12). |
| [Finding](#finding) | [Intervals](../../claims/Yin_C_G0986_v38.md#sum) | Admissible starts, multiplicity of each contribution and conclusion of (2). |
| [Finding](#finding) | [First power](../../claims/Yin_C_G0986_v38.md#threshold) | Every threshold strictly between zero and one, sparse complex corrections, loss in (13) and deduction of (3). |
| [Finding](#finding) | [Denominator parameter](../../claims/Yin_C_G0986_v31.md#heights) | Meaning of the unrestricted measure bound used in the presentation. |
| [Finding](#finding) | [Integer rows](../../claims/Yin_C_G0986_v31.md#rows) | Individual combination, length and minor bounds without a numerator measure term. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0986_v31.md#sections) | Integral product and (8) before the unique maximum assumption. |
| [Finding](#finding) | [Jensen estimate](../../claims/Yin_C_G0986_v31.md#moments) | Individual scaling at exponent two and fiber orthogonality. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0986_v32.md#statement) | Definition of the scale function and distinction between active and nonzero sections. |
| [Finding](#finding) | [Fiber weight](../../claims/Yin_C_G0986_v32.md#weight) | Equation (4) and its proof for the corrected rational function. |
| [Finding](#finding) | [Single quotient](../../claims/Yin_C_G0986_v32.md#individual) | Second bound of (5) with positive denominator measure at most one half. |
| [Finding](#finding) | [Earlier range](../../claims/Yin_C_G0986_v36.md#statement) | Original restriction on the power times the denominator measure, for comparison. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0986_v36.md#samples) | Rotation identity, cyclic Vandermonde matrices and sparse uniqueness. |
| [Finding](#finding) | [Two tests](../../claims/Yin_C_G0986_v36.md#selection) | Rotation of labels, count by sparse support and conjugation invariance. |
| [Finding](#finding) | [Presentations](../../claims/Yin_C_G0986_v36.md#cost) | Construction and (7) with the denominator cost reconsidered here. |
| [Finding](#finding) | [Span tests](../../claims/Yin_C_G0986_v36.md#orders) | Integral coefficients of (8), strict threshold and both conjugation invariant families. |
| [Finding](#finding) | [Common box](../../claims/Yin_C_G0986_v36.md#boxes) | Generator and radius count, length estimate and the logarithmic cost of the power. |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_G0147_v293.md#upper) | Integral products and (4)–(5) for a nonconstant quotient. |
| [Finding](#finding) | [Adapted basis](../../claims/Yin_C_G0147_v293.md#digits) | Unimodular combination with controlled measure in (6). |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0147_v293.md#recover) | Uniform bound for each integral combination with one multiplier. |
| [Finding](#finding) | [Order classes](../../claims/Yin_C_G0147_v303.md#statement) | Equation (2) for arbitrary finite lists and a nonempty union of whole classes. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0147_v303.md#iteration) | Uniformity in the number of rows and the requirement of a realized class. |
| [Finding](#finding) | [Improved radius](../../claims/Yin_C_G0147_v310.md#rounding) | Equation (8) with the same integral and coefficient conclusions. |
| [Finding](#finding) | [Pole classes](../../claims/Yin_C_G0147_v310.md#poles) | Product bound at measure at most one used in v32 (5). |
| [Finding](#finding) | [Height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, boundary zeros, primitive factors, positivity and scaling under powers. |
| [Finding](#finding) | [Gauss's lemma](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, applied over the integers to the monic factors. |
| [Finding](#finding) | [Support product](../literature/Tao05/readme.md#edition) | Preprint v6, pp. 1–2, (1) for finite cyclic groups, with the normalization removed. |
| [Finding](#finding) | [Sampling edition](../literature/OSW12/readme.md#edition) | The retained 24-page preprint v1 and its numbering. |
| [Finding](#finding) | [Universal samples](../literature/OSW12/Yin_U001.md#osw12-u001) | Definition 3, Theorem 4 and Theorem 9 (39) for a complete set of representatives modulo a dyadic divisor. |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | Independent coverage of v31's rows, projection and weighted estimates. |
| [Finding](#finding) | [R2755](Yin_R_G2755_v1.md#finding) | Independent coverage of v32's fiber weight and single quotient bound. |
| [Finding](#finding) | [R2761](Yin_R_G2761_v1.md#finding) | Independent coverage of v36's cyclic samples and integer tests. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Independent coverage of the height, adapted basis and coefficient estimates of C147 v293. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | Independent coverage of the uniform simultaneous order bound of C147 v303. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Independent coverage of the presentation and pole estimate of C147 v310. |
