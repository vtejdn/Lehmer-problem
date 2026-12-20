---
author: Yin
---

# Earlier powers, split preimages and the logarithmic covolume in C147 v258

## Finding

At 2026-12-20T20:40 UTC I found Theorems 1 and 2, the corollary and the scope statements of [C147 v258](../../claims/Yin_C_G0147_v258.md#statement) mathematically supported with the stated constants and quantifiers.
In particular the dyadic bound by half the normalized logarithmic covolume applies to the quadratic form recomputed on the selected principal matrix.
I found no proof gap or unresolved mathematical premise.
This is a key-step review and makes no Claim adoption or Task completion decision.

I reviewed for Sheng Yin in a fresh isolated Codex context outside development and repair of the proof.
I checked the entire 535-line working file before any later decision, with SHA-256 `34E5FDDB9A7E1ADD4D5199CE18F09EB00C995C4E77E1FC8AE71CDEFAF59C8334`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I read the candidate and the necessary mathematical passages first.
The excerpt containing v249 (15) also displayed the start of its assessment, including its status and reason, before I finished forming my initial findings.
I checked the Taylor argument directly and drew no inference from that assessment.
I consulted earlier review findings only after forming my initial findings, then checked their relationships, bindings and applicability against the selected sources.

### Powers, witnesses and the volume identity

The degree hypothesis gives \(d\) distinct powers for every exponent, so \(m(B_n)=n\,m(F)/A>0\).
Reciprocity at the base makes inversion a permutation of each powered list.
Distinct exponents give distinct irreducible polynomials, and \(m(B_{A/2})<1\) follows from the strict upper endpoint \(m(F)<2\).
The circle mean uses the full leading coefficient and multiplicities, with any power of \(X\) removable before the centered formula.
Boundary logarithms are integrable.
Thus \(h\ge m(F)\), even with a nonprimitive cofactor or additional copies of \(F\), and \(G=F\) gives a finite upper bound for \(b\).

With \(W=d(x-1)>0\), the strict bound \(\deg P<aW\) gives exactly \(\lceil aW\rceil\) coefficient positions, including integral \(aW\).
For \(s>b\) a witness exists and bounds every nonnegative infimum from above, giving finite support and \(\Delta(s)<W\).
These infima decrease weakly as the feasible set grows, and they vanish for \(s>\log\ell(F)\).
The identification in v249 (6) only needs an initial witness strictly below \(s\), available also after increasing \(a\) to the exact multiplicity of \(F\).

I checked v254 (3) at fixed \(F,x\) and empty prescribed support.
The rank bound there uses common divisors for one direction and products and shifts of finitely many separate approximants for the other, with the strict degree margin allowing the shift range to grow.
The number of scaled logarithms of successive minima at least \(s\), divided by \(a\), is bounded by \(W+1\) and vanishes above \(\log\ell(F)\).
For \(0<s<b\) its limit is \(W\), and for \(s>b\) its limit is \(\Delta(s)\).
The product bounds in the span cost \(O(a\log(2a))\) in logarithms, negligible on division by \(a^2\).
The integral of the squared modulus of the evaluation determinant equals the factorial of the rank times the squared covolume.
The factorial and coefficient norm corrections in logarithms have the same negligible order.
The empirical mass tends to \(W\), the truncated diagonal error tends to zero at fixed truncation, and the regularized lower bound loses at most \((Wd+W^2)|\log r|/2\) as the smoothing radius \(r\) increases to one.
This gives the stated energy with half the pair integral.
Multiplication of \(Wb+\int_b^\infty\Delta(s)\,ds\) by \(2/d\) gives (2) without a uniform limit in the tower parameters.

### The odd parts in (1)

Only finitely many exponents occur in \(G\), so a maximizing \(i=i_r\) exists for each contributing odd part.
For v252 take \(p=2\), base \(\alpha^r\), level \(i\) and exact multiplicity \(a_*=a s_{r2^i}\).
These choices include \(i=0\) and require no measure window for this new base.
The integral rows after primitive cancellation are the same in every application.

For a residue of multiplicity \(q\), the initial depth is at least \(1/q\) by the unique least term test over the unramified coefficient ring.
At level \(i\) the lower bound on \(q\) times each depth is \(\min_{0\le k\le i}(2^k+q(i-k))\ge i+1\).
Counting ordered pairs within each fiber, including the diagonal, gives \(E\ge i+1\).
A decomposition group lift of Frobenius transports the depth multisets even at ramified primes, and forward powering increases the depths.
This proves the required valuation comparison with \(W(z)\) and also gives the pairwise floor in v252 (7).
Over a parent, the child depths sum to the parent depth by evaluation at the common lift.
Truncating each at a fixed depth gives a sum at least the truncated parent depth.
Replacing the positive parts in the multiplicities of \(V\) by signed differences thus gives a lower bound that telescopes past the last occupied level.
The result in v252 (9) is at least \(a_*dE\).

The positive parts of forward differences in \(U\) dominate the signed differences, which telescope to \(a_*\) copies because squaring has nonzero derivative at each unit in characteristic zero.
Equality of two preimages at depths \(k,k'\) would force \(r2^{i_r+k'}=r'2^{i_{r'}+k}\), hence the same odd part and depth.
The selected roots in \(V\) with multiplicity comprise full conjugacy classes, independently of the valuation weights.
They give integral monic factors, leaving integral quotients even for nonmonic rows.
Each retained forward copy therefore costs at least \(a_*dE\) in resultant valuation.
The products \(U_r\) are coprime across odd parts and their product divides \(U\) integrally.
Multiplicativity in the first row with the second row fixed justifies adding the contributions \(a_*^2dE\) without summing a bound on the full resultant repeatedly.

The term at \(A\) ensures positive degree sum, and primitive cancellation leaves coprime rows over \(\mathbb C\).
In C345 v366 (1) division by the zero-free analytic function \(w\) bounds the truncated Sylvester columns by one in Euclidean norm and multiplies the determinant by \(w(0)^{-(\deg U+\deg V)}\).
The logarithmic error per column is at most \(\log 2/(2k)\) for the auxiliary power \(k\), tending to zero.
Division by the gcd subtracts its nonnegative logarithmic measure from the mean logarithmic maximum.
The resultant is a nonzero integer, so its valuation times \(\log 2\) is at most \(3adD\cdot ah\).
Division gives (1) for unrestricted \(D\), and \(s_A\ge1\) gives \(xb\ge(j+1)\log 2/3\) on taking the strict-budget infimum.

### Individual rows and the principal matrices

For \(N=\deg G\) and \(k=aw_S\), the coefficient at order \(k\) uses the linear term in each copy of \(S\) and the constant terms of the other local factors.
The residual product is a nonzero integer and the absolute derivative product is \(|\operatorname{disc}S|\), also one for a monic linear factor.
After division by \(ad\), the height and binomial terms acquire the factor \(p_S=d_S/d\), whereas the root growth term is \((N-k)m(S)/(ad)\le xm(S)\).
For \(k>0\), \(\binom Nk\le(\mathrm e N/k)^k\) and the maximum of \(w\log(\mathrm e x/w)-L'w\) is \(x\mathrm e^{-L'}\).
At \(k=0\) the binomial logarithm vanishes.
The nonpositive mixed coefficients allow replacement by the other infima before taking a sequence for the row in question.
The remaining coefficient is fixed, so either sign is valid in (6).

Increasing the diagonal on nonnegative multiplicities gives (7).
For \(0<v<\min_I u_n\), each coordinate of \(z\) must be positive, and the scaled row sums \(z_n(M_I z)_n\) are positive.
Restricting to a principal matrix only increases these sums.
The sum of weighted squares and the negative-minimum test prove positive definiteness and inverse nonnegativity respectively, both preserved on undoing the scaling.

The strictly concave objective tends to \(-\infty\) with the norm, locally uniformly in \(v\).
Its maximizer exists and is unique, and continuity follows since every subsequential limit of maximizers maximizes at the limiting parameter.
On its positive coordinates the equations are equalities, and dropping the other columns of a nonnegative supersolution increases the left side.
The principal inverse gives the comparison, also trivial for empty support.
The two optimizer comparisons give derivative \(-2\lambda\sum_n w_n(v)\), from the right at zero, even when some entries of \(f\) are negative.
The optimum is zero once \(\lambda v\ge\max_n f_n\), proving (8).
For \(f=u_I\) the initial optimizer is \(y_I\), giving the bound \(2t+Q_I\) by (2).
Extending the optimizer for \(H\) by zero proves \(Q_H\le Q_I\), and positive definiteness gives \(Q_H>0\) for nonempty \(H\).

### The extra term in (3)

For each selected \(n\), \(AR/n\) is integral and \(k_n>CA\).
Raising to the \(C\)-th power therefore separates the preimage lists from all earlier lists and \(F\), and also separates different preimage lists.
Every preimage is a unit and is simple.
The index of the smaller monogenic order is a nonzero absolute determinant since both degrees are \(d\), so its square multiplies the absolute discriminant under powering.
The mixed resultant quotient is a nonzero Galois-invariant product of integral divided differences over the full lists.
In (9) the multipliers are respectively \((AR/n)^2\), \((AR/n)(AR/m)\) on \((m,n)\), and \(CA/n\) on \((A,n)\).
These give precisely the needed directions for the signed discriminant differences and the two absolute resultants.

For each component \(T\) the field of a root contains the degree-\(d\) field of its \(C\)-th power.
Extension of each embedding gives the whole powered list \(p_T\) times, with \(\sum_{T\in\mathcal S_n}p_T=C\).
In the sum of rows for \(n\), each other component in the same group contributes one resultant to the coefficient of \(\rho_T\).
Together with the discriminant this gives the product of \(|H_n'(\beta)|\) over the roots of \(T\).
The unit norm removes the \(\beta^{C-1}\) factors, leaving exactly \(d_T\log C+p_T\log|\operatorname{disc}B_{k_n}|\) in logarithms.
Thus \(L'=L+\log C\) cancels the extra diagonal cost, and the same repeated list gives the cross coefficient \(-p_T c_{k_m,k_n}\) for \(T\in\mathcal S_m\).
This verifies (10) and (11) without equal component multiplicities.

The \(C\)-th powers of the roots of \(F\) give the list of \(B_{CA}\) once.
The \(C\) preimages over each root together preserve its positive logarithmic modulus, so the measure cost in (12) is \(xm(B_{k_n})\).
The threshold cost is \(C(b+v)\) and the exponential cost is \(Cx\mathrm e^{-L'}=x\mathrm e^{-L}\).
Using (9) increases the left side and decreases the right side, and the remaining difference from \(u_H\) is exactly \(e+Cv\mathbf1\).
The selected degrees enter \(\Delta/d\) disjointly with weights one and \(p_S\) respectively.
Equation (8) with slope \(C\) gives the factor \(1/C\) in the second integral.
On the ray through \(y_H\) the optimal scalar is \((Q_H-e^{\mathsf T}y_H)_+/Q_H\), proving (3) also when the added term vanishes.

### The growing set and the record implication

For each \(v>0\), choose one admissible witness below \(b+v\) for both the degree and multiplicity bounds.
Its multiplicities dominate \(M_H^{-1}(u_H-v\mathbf1)\) on \(H\) by restriction of (7) and inverse nonnegativity.
Their positive parts converge to \(y_H\), so finite sums and the maxima on its finite support pass to the limit in the cofactor degree bound and (1).
This proves (14) without attaining \(b\) or requiring simultaneous minimizers.

At fixed odd part the selected terms \(2^{j-i}/\sqrt{i+1}\) have successive ratio at most \(1/2\), so their sum is at most \(\sqrt{b/x}/12\).
Cauchy–Schwarz with (14) and \(\sum_{r\mid R}r^{-2}\le2\) gives \(b\sqrt{6/\log 2}/12\) for the weighted sum in (15) before multiplication by \(xm(F)\).
For \(x\ge2\), \(xm(F)<4(x-1)\) and \(\log 2>2/3\) give (15), with the latter strict inequality from the tangent integral.
For \(1<x<2\), the bound on \(xb\) gives \(A/n\le b\sqrt{3/\log 2}/24\) on (4), and \(xm(F)<4\) and \(\sum_n y_n\le x-1\) suffice.

In particular \(0\le e^{\mathsf T}y_H/C\le(2-1/C)t\).
The positive-part inequality in the proof is immediate by expansion for \(z\le q\) and by the nonpositive right side otherwise.
It gives \(P_*\ge Q_H/C-2(1-1/C)t\), which combines with \(P_*\ge2t\) to give \((2C-1)P_*\ge Q_H\).
This includes \(C=1\), and empty \(H\) uses only the first matrix bound.
Since \(\mathcal V>0\), (5) gives \(Q_H/\mathcal V\le1-1/(2C)\) and \(Q_H/\mathcal V\le(2C-1)(1-Q_I/\mathcal V)\).
The latter tends to zero under the stated limit for fixed \(R\).

When \(x,b\asymp\sqrt j\), the lower comparison for \(b/x\) gives the stated \(K\) since \(i+1\ge j/2\) throughout the indicated range eventually.
The upper comparison gives the converse cutoff up to a bounded additive error.
For dyadic indices \(c_{2^i,A}\ge(i+1)\log 2\) dominates \(b+2x=O(\sqrt j)\) uniformly there, since \(m(B_{2^i})<1\) and \(\mathrm e^{-L}\le1\).
Thus the full consecutive dyadic range is available, while other odd parts retain the positivity test.

For the conditional use of C933 v35, bounded degree and \(M\le2\) bound the integer coefficients and give attainment including the constant competitor \(2\).
Failure of the gap forces infinitely many strict decreases to zero.
Below \(\log 2\) the leading coefficient and content have modulus one, a zero root is removable, and the nonzero constant coefficient has modulus one.
Additivity rules out a proper factorization by strict minimality.
Smyth's strict threshold gives reciprocity eventually, and positive measure excludes torsion.
If \(L_0=\mathbb Q(\alpha^n)\) were a proper subfield of \(K_0=\mathbb Q(\alpha)\), all extensions of an embedding of \(L_0\) would give the same modulus on \(\alpha\).
For \(\gamma=\mathrm N_{K_0/L_0}\alpha\) this gives \(m(B_1)=[L_0:\mathbb Q(\gamma)]m(\gamma)\).
The lower-degree unit \(\gamma\) contradicts strict minimality even at equality of measures.
Consequently \(j\to\infty\) at first entry, with no deduction of the additional size hypothesis on \(x,b\).

The comparison gives \(J_H\ge Q_H\), so it yields no corresponding upper bound on \(J_H\).
The principal optimizer may differ from the restriction of the full optimizer.
The proof leaves open asymptotic saturation by the full earlier matrix and both alternatives for positive total logarithmic Mahler measure on unrestricted nonzero integer polynomials.

### Source coverage and limits

I found the recorded sources sufficient for the uses below.
The mathematical prefixes of C147 v249, v252, v254 and C933 v35 through lines 495, 521, 432 and 438 respectively match the SHA-256 values in R2069, R2072, R2076 and R1890 with LF endings and a single terminal newline.
I used prior findings only at the indicated scopes and checked the C231 identities directly because R515 is self-review.
The attribution left open in R2076 is addressed in the selected decision of v254 and the For19 edition note.
The finite determinant expansion there supplies the identity independently.
I checked the local source records and applicability without a new inspection of the original publications or a recursive audit of foundational proofs.
The strategy reference and assignment history supply no mathematical premise and were outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap or arbitrarily small positive total logarithmic measures and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the individual short-multiple question under the same contract. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, unbounded degree and coefficients, multiplicities and leading coefficient with no degree normalization. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v258.md#origin) | Mathematical comparison with earlier dyadic estimates and the roles of the cited inputs only. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v258.md#statement) | Window, all powers, strict budgets, total measure, arbitrary witnesses in (1), finite support and the lower bound on the product of the budgets. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v258.md#volume) | Separate infima, lattice and energy normalization in (2), admissible sets, principal matrices, all odd divisors and (3). |
| [Finding](#finding) | [Corollary](../../claims/Yin_C_G0147_v258.md#band) | Selection (4), constant in (5), both ratios, fixed odd parameter and conditional count of levels. |
| [Finding](#finding) | [Odd parts](../../claims/Yin_C_G0147_v258.md#proof) | Common canceled rows, forward factors, disjoint preimages, weighted valuation, addition and circle bound in (1). |
| [Finding](#finding) | [Taylor rows](../../claims/Yin_C_G0147_v258.md#rows) | Varying degrees, exact coefficient, zero multiplicity, signed diagonal and separate infima in (6). |
| [Finding](#finding) | [Earlier powers](../../claims/Yin_C_G0147_v258.md#matrix) | Inequality (7), principal inverses, optimizer comparison for signed data, continuity, (8) and monotonicity of the quadratic values. |
| [Finding](#finding) | [Higher powers](../../claims/Yin_C_G0147_v258.md#powers) | Integral exponents, simplicity, disjointness and all three comparisons in (9). |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0147_v258.md#components) | Embedding counts, unit norms, individual coefficients (10) and (11), costs and directions in (12) and (13). |
| [Finding](#finding) | [Additional degree](../../claims/Yin_C_G0147_v258.md#integral) | Disjoint contributions, slope and maximization on a nonnegative ray in (3). |
| [Finding](#finding) | [Height cost](../../claims/Yin_C_G0147_v258.md#estimates) | Transfer to (14), geometric sum, both ranges of the degree allowance in (15), elimination of the height term and endpoints in (5). |
| [Finding](#finding) | [Depth](../../claims/Yin_C_G0147_v258.md#depth) | Both cutoff estimates, uniform positivity for dyadic indices and separate eligibility for other odd parts. |
| [Finding](#finding) | [Records and limits](../../claims/Yin_C_G0147_v258.md#scope) | Conditional record reduction, growing depth, extra hypothesis on the budgets and distinction between the principal quadratic value and actual degree integral. |
| [Finding](#finding) | [C147 v249 setup](../../claims/Yin_C_G0147_v249.md#statement) | Strict degree and height charges, initial polynomial and class of possible cofactor factors. |
| [Finding](#finding) | [C147 v249 (6)](../../claims/Yin_C_G0147_v249.md#least) | Separate multiplicity infima above an initial witness price only. |
| [Finding](#finding) | [C147 v249 (15)](../../claims/Yin_C_G0147_v249.md#tower) | Taylor coefficient and derivative product at earlier levels as precedent for the local extension to (6). |
| [Finding](#finding) | [C147 v252 hypotheses](../../claims/Yin_C_G0147_v252.md#statement) | Theorem 1 at two, any nonnegative level, the weighted depth, the exact chosen multiplicity and (2). |
| [Finding](#finding) | [C147 v252 local estimates](../../claims/Yin_C_G0147_v252.md#proof) | Depth iteration, residue transport, (6) on each forward copy and (7) for the dyadic range. |
| [Finding](#finding) | [C147 v252 preimages](../../claims/Yin_C_G0147_v252.md#branches) | All proper preimages, truncation, multiplicities and the part of (9) usable separately for each odd part. |
| [Finding](#finding) | [C345 v366 (1)](../../claims/Yin_C_G0345_v366.md#statement) | Coprime complex rows and positive degree sum, including a constant row, without the separate prime hypotheses. |
| [Finding](#finding) | [C345 v366 factor](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive Laurent polynomial, exterior roots and zero-free analytic multiplier. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncated determinant, column norms, mean and vanishing logarithmic error. |
| [Finding](#finding) | [C147 v254 setup](../../claims/Yin_C_G0147_v254.md#statement) | Reciprocal irreducible input, strict lattice rank, coefficient norms and the excluded prescribed factor in (1). |
| [Finding](#finding) | [C147 v254 (3)](../../claims/Yin_C_G0147_v254.md#energy) | Empty vector in (2), fixed positive circle mass, covolume limit and integral of the least degrees. |
| [Finding](#finding) | [C147 v254 dimension](../../claims/Yin_C_G0147_v254.md#proof) | Strict rank limit from common powers, finite approximants, product span and admissible shifts. |
| [Finding](#finding) | [C147 v254 volume](../../claims/Yin_C_G0147_v254.md#lattice) | Product estimate in the real span, domination and integrated rank limit. |
| [Finding](#finding) | [C147 v254 energy limit](../../claims/Yin_C_G0147_v254.md#vandermonde) | Empty support in (8), determinant integral, weak limit, smoothing and sampling. |
| [Finding](#finding) | [C147 v254 tower](../../claims/Yin_C_G0147_v254.md#tower) | Dyadic lower matrix bound as the comparison case only. |
| [Finding](#finding) | [C147 v254 matrix](../../claims/Yin_C_G0147_v254.md#matrix) | Scaling, principal inverses and integrated optimization as precedents for the generalized comparison. |
| [Finding](#finding) | [C147 v254 source note](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Selected coverage and subsequent identification of the determinant integral. |
| [Finding](#finding) | [C231 v1 statement](../../claims/Yin_C_G0231_v1.md#statement) | Parts A and B on full power lists and part D on a degree drop. |
| [Finding](#finding) | [C231 v1 retained proof](../../claims/Yin_C_G0231_v1.md#argument) | Only the order index, mixed divisibility and embedding product identified below. |
| [Finding](#finding) | [Order index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Formula (3) for the two full-rank monogenic orders at a common base power. |
| [Finding](#finding) | [Mixed resultant](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Divisibility (7) for powering the complete simple root lists. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima (9), unit and reciprocal reduction and all-power preservation only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Formulas (17) and (18) on embedding fibers for the conditional record application. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total one-variable logarithmic measure and probability arclength only. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic edition, Part I, Section 1.2, centered formula (1.2) and integrable boundary zeros despite the defective theorem display. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial discriminant in degree at least two, with the linear case supplied directly. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2, resultant root product including leading coefficients and multiplicities, valid algebraically at two. |
| [Finding](#finding) | [Bui15 U001](../literature/Bui15/Yin_U001.md#bui15-u001) | Section 1, printed page 246, unramified coefficient ring and canonical odd-order representatives at two. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Tags 09EC and 09ED in the October 2026 snapshots for lifts in a finite Galois extension at possibly ramified primes. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Preprint pages 1–2, Minkowski product bound in the actual span at statement depth. |
| [Finding](#finding) | [For19 edition](../literature/For19/readme.md#edition) | Preprint v1, page 2, (1.7), recorded attribution of the Gram integral only. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Author survey page 2 for scalar Fejér–Riesz attribution, with strict positivity handled in C345. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded primary inspection of printed pages 169–175, including the inapplicable constant endpoint of the coefficient lemma. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169 for the strict multiplicative threshold on a monic irreducible minimum after the unit reduction. |
| [Finding](#finding) | [Smyth limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Scope of the main theorem with nonzero constant coefficient. |
| [Finding](#finding) | [R2069](Yin_R_G2069_v1.md#finding) | Independent coverage of v249 (6) and the earlier Taylor calculation (15). |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent coverage of v252 Theorem 1, local depths and the weighted preimage bound. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent coverage of v254 (3), the determinant limit and the earlier matrix argument, with its stated attribution limit. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the retained C231 argument for the index, mixed resultant and norm identities. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent coverage of C345 v366 (1) and its analytic proof only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 (9) and the degree argument only, without invoking any coding or weight estimate. |
