---
author: Yin
---

# Independent review of the index-two cyclic shift and its minimum expansion

<a id="finding"></a>
## Whole-proof finding on C926 v50

At 2026-12-15T20:46 UTC I found the [fixed claim](../../claims/Yin_C_G0926_v50.md#statement) mathematically supported throughout its stated scope.
This includes the strict estimate in (2), both residue classes, the minimum in (9) and the implication from (16) to (17).
I found no blocking defect or unresolved premise for these deductions.
The proposed upper bound (16) remains open.

Sheng Yin is the human author of this record.
I reviewed as a separate Codex agent outside proof development and repair, with no collaborator dialogue, proposer defense or development discussion.
I verified the working-file SHA-256 `AC0D3A55A1CA83DA6BB551145809DA3FC2AC0B3ADA77DCE9AB6A10C5EBD8D68A` before inspecting the 35,699 bytes preceding any decision append.
I read the assignment, applicable rules and Task scope, then the candidate, its necessary mathematical inputs and source passages.
The texts themselves identify earlier evidence.
I formed my first findings before consulting the earlier project verdicts, then checked the applicable decisions, review passages, relationships and bindings.
I found no project erratum file.
This finding covers the identified argument only and makes no Claim or Task decision.

### The pencil and the exterior logarithm

The last column of \(A\) recovers each of the \(g\) free coefficients on the reciprocal perturbation space, with minus sign.
Thus the arithmetic problem retains the whole input even though the single residue (1) would lose it.
For \(S_0\) the last even column forces the even diagonal backwards, and the last odd column occupies row one and forces the odd shifts.
For \(d=2\) only \(Xe_0,-e_1\) remain.
This gives \(X^g\) in all cases.
Right factoring \(S\) gives the leading factor two, and \(\det A=1,\det B=-1\) give constant term \(-2\) in even degree.

By (1) the odd middle coefficient excludes content two and makes \(F(1)\) odd, excluding the only possible reciprocal sign.
A nonconstant integer factor with both endpoint moduli one would have positive degree and nonzero constant term modulo two while dividing \(X^g\).
This also excludes repeated factors, since the square of each endpoint of a repeated factor would divide two.
In a proper factorization exactly one irreducible has leading coefficient two and a different one has constant term of modulus two.
These exhaust the factors, and the monic one has root product of modulus two.
In general the nonreciprocal factors are present and together have root product of modulus one.
If none of these factors had an exterior root, all their roots would lie on the circle, forcing inversion symmetry on each factor.
Hence C934 v13 applies to a primitive nonreciprocal irreducible with nonzero constant term and positive exterior sum at \(K=2\).
This gives the separate \(\delta(2)\) comparison.

For the explicit bound, \(J\) is integral of order \(k\le g\), and the coefficients of \(1/Q\) below order \(g\) are integral by recursion from \(Q(0)=1\).
Thus the first possible nonintegral coefficient of \(R\) is at or beyond \(k+g\).
The factors of \(V\) remove every interior pole, and conjugation matches multiplicities of circle zeros in \(F,F^*\).
The resulting functions have real coefficients, common constant \(s\in(0,1)\) and unit boundary modulus.
Their analyticity past the circle justifies the squared coefficient norms by integration.
The two retained coordinates with \(|b|=1/s\) give \(s+|[z^k]u|/s\le1/s\) with the matching sign.
The difference at \(k\) is \(s a_k\), giving (12) with the exterior product \(M=1/s\).

Truncating multiplication by \(U/s,V/s\) costs at most \(M\) in each degree.
If \(k<g\), then \(2k<k+g\), precisely enough for C345 v903.
In its late branch inversion exchanges \(a_{2k}\) and \(1-a_{2k}\) after \(|a_k|=1\).
After ordering the series so that \(a_{2k}=0\), the three-coordinate bounds force \(1-c^2-c^3\ge0\), impossible for \(c=1/M'\) with \(M<M'<\theta\).
The early branch uses the shorter calculation below.
Thus \(M<\theta\) forces \(k=g\), and (12) forces \(|f_g|=1\).

Now \(J=f_g X^g\).
A first nonconstant term of \(Q\) at \(0<i<g\) gives the next quotient coefficient \(a_l=f_g[X^i]Q\) at \(l=g+i\).
Strict contraction after scaling by \(c\) gives \(0<|a_l|c<3(1-c^2)<2c\), so \(|a_l|=1\).
Inversion negates both coefficients through \(l\).
After ordering to get \(a_g=1\), the two four-coordinate tests in C345 v903 use equality of the series coefficients at \(i\) and at \(g-i\), also when these indices coincide.
With \(t=c^2,\ D=4t^2-9t+4,\ A_0=5-8t\), one has \(9/16<t<(9-\sqrt{17})/8\), so \(D,A_0>0\).
With \(x=-a_l u_i\) in this ordering, maximization in the two test parameters leaves
\[
  5t/4+t/A_0+(A_0/D)\big(x+c(1-2t)/A_0\big)^2\le2 .
\]
Dropping the square gives the stated quartic inequality.
The quartic increases on \((\beta,\theta)\) and at \(\theta\) is \(\theta^2(40\theta-53)<0\), since the cubic at \(53/40\) is \(77/64000\).
This contradiction never uses integrality at \(2g\).
Vanishing of the earlier coefficients and reflection leave just the two trinomials, including when \(g=1\).
The \(g\) roots over the outer quadratic root each contribute \(\log(\beta)/g\).
This establishes sharpness in the stated polynomial class without requiring realization by a prescribed companion.

### Strictness and the two denominators

The exterior norms in a singular basis include degree zero and respect composition.
Inversion permutes the conjugates of \(A\), so normality gives \(\mathcal E_H(A^{\pm j})=j\mu\) even if some powered eigenvalues coincide.
A wedge of one eigenvector from each exterior eigenline of \(T\) expands by \(e^{e(F)}\).
For a trinomial the outer quadratic root \(t\) gives \(\dim V_t=g\), and this wedge spans \(\wedge^g V_t\).
Equality in the product bound would force every nonzero coordinate of the wedge of \(BV_t\) to include all exterior lines of \(A\) and omit all interior lines.
Neutral lines do not change this necessity.
Wedging with an exterior eigenvector of \(A\) gives zero, so its line lies in \(BV_t\).
Since \(A\) preserves the line, it also lies in \(ABV_t=V_t\).

There is such a line since \(\mu>0\).
For its eigenvalue \(x\), a nonzero eigenvector over \(\mathbb Q(x)\) gives \(t\in\mathbb Q(x)\) by a nonzero coordinate.
The embeddings transport the eigenvector equation for rational \(T^g\) to every eigenline of \(A\) by irreducibility and separability of \(P\).
Thus \(T^g\) commutes with \(A\) and \(A^{-1}T=B\).
Its restriction to the rational fixed line of \(B\) would yield a rational eigenvalue.
The two possible values are irrational because their quadratic has discriminant \(17\).
This excludes equality, while the other polynomials already have \(e(F)\ge\log\theta>\log\beta\).

The monic polynomial \(F/2\) has logarithmic measure \(e(F)\).
At a prime \(p\), \(b_0=1\) makes the finite maximum exactly \(p^{v_p(D_b)}\).
The central entry is nonzero, so the small-height hypothesis of C872 v3 would force multiplicity \(d-r>125d/128>1\) at a finite linear factor.
Squarefreeness excludes this, and \(e(F)\le\kappa_1\) gives the second strict inequality in (3).
The ordinary denominator is two by parity, whereas for a trinomial the only nonintegral normalized entry is \(\pm1/(2\binom{2g}{g})\).

### Lattice estimates and their limits

The primitive kernel quotient maps isomorphically to \(UL\), with determinant modulus the product of the positive singular values in the quotient and image metrics.
The image index \([UL:UL']\) divides \(q\) because the quotient is an image of \(L/L'\).
Thus (13) loses only one factor of \(q\) in the denominator.
Rescaling the metric cancels in the rank-\(r\) volume ratio.
At covolume one the orbit determinant of a nonzero lattice vector has modulus at least one and equals \(\lvert\operatorname{disc}P\rvert^{1/2}\prod_i|v_i|\) in orthonormal eigenvectors.
The same calculation applies to the adjoint on the dual, so both squared minima are at least \(D_P\).
The open cube has all pairwise distances strictly below \(\sqrt{D_P}\).
Applying its volume bound to \(UL'\) and \(L^*\cap N_{\mathbb R}^{\perp}=(L/N)^*\) gives two factors \((D_P/r)^{r/2}\), including for full rank.

The other estimate uses the first slope for the possibly nonsaturated image and the last slope for the quotient.
In v1 the unique choice of all positive increases gives a maximal exterior component unchanged by orthogonal lifts.
Its primitive tensor factors leave a nonzero integral scalar, and semistability of the graded pieces gives the sum of the crossed jumps as a lower bound for logarithmic expansion.
Irreducibility crosses every proper cut, giving spread at most \(\mu\) and thus the term \(e^{-r\mu}\).
These arguments use no degree hypothesis on powers.
For (14) the volume of each of the \(2^r\) terms is bounded by the product of the two group volumes by orthogonal projection, also when a group is empty or dependent.
The determinant signs force \(r_j>0\), and \((B-A^j)\Lambda\subseteq L\) allows \(q=2\).
The norm triangle inequality and (14) give both upper bounds in (4), and taking the \(r_j\)-th root gives (15).
For \(S_0\) the penultimate column of \(B-A\) equals \(e_{d-1}\), the last has \(e_0\) coefficient \(3/2\), and the rest vanish.

The lattice \(\{v\in L:Bv\in L\}\) contains \(\Lambda\) of index two and cannot equal \(L\), since an integral \(B\) would make every coefficient of \(F\) even.
It is therefore exactly \(\Lambda\).
The domain is unchanged for \(X_j\).
An involution would take this domain onto itself, implying \(A^j\Lambda=\Lambda\).
For \(j=1\) this invariance would give \(AB\) an integral lattice matrix and again contradict (1).
The kernel \(L_1\) on \(\Lambda\) of \(X_j-I\) modulo two has index \(2^{h_j}\) there because left multiplication by \(A^{-j}\) preserves the binary rank.
Since \(Y=(X_j-I)/2\) maps \(L_1\) into \(L\), the kernel \(L_2\) of \(v\mapsto Yv+L_1\) on \(L_1\) satisfies \([L_1:L_2]\le[L:L_1]=2^{h_j+1}\).
Thus \(Y^2+Y\) is integral on a domain of index at most \(2^{2(h_j+1)}\).
Dividing \(X_j^2-I\) by four costs \(4^{-t_j}\) on its top nonzero wedge, leaving \(2^{-t_j}e^{2\kappa_j}\) after (14).
Comparison with both terms of (13) gives exactly (5).

For \(1\le t\le D_P\) the concave first term has endpoint values \(\log(2D_P)\) and \(D_P\log2\).
For \(t\ge D_P\) the second term gives \(D_P(\log2-\mu)\) as a lower bound when \(\mu<\log2\).
This includes \(D_P=1\).
In v32 the single orbit in v18 has \(N=d,\ M=\mu\), with all powers separable and the different exponents disjoint by their distinct positive total measures.
In the squared norm of the prime average, the diagonal bound is divided by the prime count and only upper bounds on the real parts of the cross terms are needed.
It gives \(1\ll X+X^2\) for \(X=(1+E_{2/d}/d)\mu^{1/3}\).
The ordered off-diagonal distances give the full polynomial discriminant, and \(1-e^{-2/d}\ge1/d\) bounds the diagonal term.
Thus \(\log D_P\ge c_0\mu^{-1/3}-1-2\mu\) eventually with an absolute positive constant.
On the stipulated degree-preserving sequences with \(\mu\to0^+\), both terms in (6) diverge, and (5) forces \(\eta\to\infty\) for bounded \(h_j+j\mu\) under noninvariance, even for varying \(j,S,H\).

The first residue fixes the two independent reduced columns \(e_{d-1},e_0\).
For the second, \(P_5\) is a permutation and correcting the determinant sign preserves its reduction.
The shifts by six and four each have exactly two parity cycles.
In each determinant the missing shift at \(d-6\) forces the even diagonal and the missing diagonal at \(d-1\) forces the odd shift.
This yields \(X^g\) and then determinant one modulo two, giving both full first ranks.
At the fifth power the first \(d-6\) columns agree, and the reduced hyperplane contains \(e_{d-6}\) whose image is outside it.
Thus \(h_5\le6\) and noninvariance holds for every lift.
The conclusion assumes a shrinking sequence in the specified degrees.

### One metric and a genuine minimum

The distinct eigenlines in embedding coordinates are orthogonal exactly for the normal metrics, and the conjugate weights agree exactly when the diagonal Hermitian form comes from a real metric.
Their products give \(W_k\) for the same weights in every degree.
The squared operator inequalities therefore characterize the stated cost, since \(a\ge0\) covers degree zero.
Their diagonal entries give \(p^{\mathsf T} M_k\le e^{2\eta}p^{\mathsf T}\), so diagonal similarity gives the column-sum bound.
No sufficiency of (8) is used.

The cyclic average \(E=v\ell\) has rank one over the rationals.
A nonzero rational polynomial in \(A\) of degree below \(d\) is invertible by coprimality with \(P\), so the row and column orbits are both bases.
Consequently \(E_0\) has no zero entries.
When \(\eta\le a\), the bound \(\|E\|_H\le e^{(d-1)a}\) gives \(|(E_0)_{ij}|\sqrt{w_i/w_j}\le e^{(d-1)a}\) in both index orders.
After fixing \(w_1=1\), continuity on the resulting positive compact box gives attainment on any nonempty finite sublevel.

For varying \(B\), the trace entries are \(\ell A^{i+j}v\) and \(\ell A^i B A^jv\), giving \(U^{-1}V=Q^{-1}BQ\).
The power basis recurrence gives \(AQ=QA\), including the last column.
The single inverse \(S^{-1}\) in each \(B^b\) gives the common denominators \(2d,4d\) for \(U,V\).
The trace bound uses \(i+j\le2(d-1)\) and at most \(d\) factors of cost \(a\), so only finitely many pairs occur for fixed \(P,a\).
Equal pairs give rational conjugacy commuting with \(A\), under which pulling back metrics preserves both normality and cost.
The nonempty sublevel furnished by \(S_0\) therefore has finitely many represented class minima, one of which is global.
Neither a bound uniform in \(P\) nor finiteness of integral bases follows.

### Quantifiers of the transfer

At each bounded degree the coefficient ceiling from \(M(f)\le2\) gives finiteness and includes the constant two.
For \(0<m(f)\le1/5\), the least degree attaining the bounded-degree minimum is positive and gives a strict decrease.
The minimizing polynomial has unit endpoints after excluding a removable zero root, and a proper factorization would yield a lower-degree positive competitor.
The signed monic choice satisfies the strict Smyth threshold because \(1/5<\log(5/4)<\log\beta<\log\theta\).
It is reciprocal of even degree since inversion has no fixed root.
If a power lowered the degree, the conjugates over each embedding of \(L=\mathbb Q(\alpha^n)\) would share a modulus.
For \(\gamma=N_{\mathbb Q(\alpha)/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\), contradicting the strict decrease even if the two measures agree.

At an attaining pair (2) gives \(W(P)>\log\beta-\mu\ge\log\beta-1/5>0\).
Under (16), solving \(y^2+Ky>\log\beta\) at \(y=\sqrt\mu\) yields (17) for the original \(f\), retaining leading coefficient, content and multiplicities.
The same reasoning permits \(\delta(2)\) with a weak inequality.
Failure of the unrestricted gap would supply strict records tending to zero, on which the ratio \(W(P)/\sqrt\mu\) diverges even along subsequences.
Thus the proposed bounded-subsequence condition suffices.
By attainment, failure of (16) is equivalent to the following assertion.
For each \(K>0\) there is a single \(P\in\mathcal P\) with \(\mathcal E_H(SCS^{-1})>K\sqrt\mu\) for every admissible \(S\) and every allowed \(H\).
These quantifiers impose no convergence to zero on the measures of the chosen records.
The argument establishes neither alternative of the unrestricted Task.

### Source checks and limits of reliance

I checked [Saunders, Sau18, Theorem 1.3, p. 71 and the comparison on pp. 72–73](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/75751AB2240F684938EE79C0A89B707A/S0004972718000217a.pdf/mahler-measure-of-almost-reciprocal-polynomials.pdf#page=2) in the published edition.
The matches below \(k\) are \(2 f_i=-2 f_{d-i}\), the discrepancy is \(4|a_k|\), and \(2k\le d\).
Dividing the source bound for \(M(F)\) by two gives exactly (12).
This is attribution for a local calculation.
I used the recorded Smy71 inspection for the disk tests and the theorem on algebraic integers, with the latter applied only to the monic record.
The finite truncation and its shorter early branch were checked separately.
I reused the recorded Tro22 and Fuk19 inspections for the square exterior identities and the volume comparison, checking the singular-basis and strict open-cube arguments directly.
The Grayson source recheck supersedes the earlier attribution caveat.

For C934 v13 I checked the bounded pair presentation, finite descent, retention of the primitive leading coefficient and separation above its logarithm.
The stabilized relations give Lawton's hypothesis for one fixed Laurent polynomial.
For one retained specialization the unique top term gives the same lower bound on every twist, and an exterior root would make it strict on a positive-measure neighborhood by Rouché, contradicting the Haar average.
I compared the current pair argument by passage, without assuming the earlier R1473 byte image.
For C872 v3 I checked the nonzero middle-entry branch through the small relation, its height and the common phase forcing a single projective root.
The same phase is needed for both terms of the determinant, and the relation gives \(r=s-1<3A\) in that claim's notation.
The later sharp minimum in C872 v3 and the code estimates of C933 v35 play no role.
I found no unresolved source issue affecting these uses.
I relied on the source inspections identified below at their recorded depths, without a new audit of all original proofs or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v50.md#statement) | All hypotheses, normalizations, admissibility, sharp polynomial alternatives, strictness and (1)–(3). |
| [Finding](#finding) | [Rank assertions](../../claims/Yin_C_G0926_v50.md#ranks) | Every comparison exponent, (4)–(6), noninvariance and all sequence qualifications. |
| [Finding](#finding) | [Metric assertions](../../claims/Yin_C_G0926_v50.md#minimum) | Common weights, Hermitian order, spectral necessity, attainment and finiteness of the represented conjugacy classes in (7)–(9). |
| [Finding](#finding) | [Pencil and factors](../../claims/Yin_C_G0926_v50.md#proof) | Parity chains including degree two, endpoints, primitivity, factorization and the exterior factor. |
| [Finding](#finding) | [Coefficient proof](../../claims/Yin_C_G0926_v50.md#analytic) | Orders, integrality range, poles, circle cancellation, norm tests, (10)–(12), both branches and precise exceptions. |
| [Finding](#finding) | [Strictness](../../claims/Yin_C_G0926_v50.md#strict) | Exterior equality, neutral lines, Galois transport and the rational fixed line. |
| [Finding](#finding) | [Binomial normalization](../../claims/Yin_C_G0926_v50.md#binomial) | Both denominators, finite maxima and the contradiction with simple roots. |
| [Finding](#finding) | [Domain index](../../claims/Yin_C_G0926_v50.md#volume) | Quotient and image, both lower bounds in (13), multilinearity in (14), (4), (15) and the two columns. |
| [Finding](#finding) | [Binary rank](../../claims/Yin_C_G0926_v50.md#binary) | Exact domain, square, two kernel indices, constants in (5), concavity and divergence. |
| [Finding](#finding) | [Prescribed classes](../../claims/Yin_C_G0926_v50.md#examples) | All lifts, existence, both parity permutations, full first ranks and the fifth comparison. |
| [Finding](#finding) | [Normal forms](../../claims/Yin_C_G0926_v50.md#metric) | Real structure, exterior Gram matrices, both implications of (7) and the necessary test (8). |
| [Finding](#finding) | [Fixed operator](../../claims/Yin_C_G0926_v50.md#compact) | Rational projection, cyclic rows and columns, two-sided weight bounds and compactness. |
| [Finding](#finding) | [Operator classes](../../claims/Yin_C_G0926_v50.md#classes) | Trace reconstruction, commuting basis, denominators, bounded traces, conjugacy and the global minimum. |
| [Finding](#finding) | [Conditional transfer](../../claims/Yin_C_G0926_v50.md#transfer) | Record definition, (16) as hypothesis, (17), weaker comparison, subsequence statement and exact negation. |
| [Finding](#finding) | [Input roles](../../claims/Yin_C_G0926_v50.md#origin) | Full arithmetic observation, comparisons, provenance of the proposed test and Saunders attribution. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective and assignment scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted positive gap and criteria for either answer. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and total measure in the transfer, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC scope and full observation requirement only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Integral reciprocal input, degree preservation and domain of the observation comparison. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rational affine rank on the reciprocal perturbations. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root product, multiplicity, constant inputs, actual leading coefficient and finite-degree bound. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, inspected pages and source limits. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169 for the monic irreducible record below the strict threshold. |
| [Finding](#finding) | [Coefficient inequalities](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | Section 2, both coordinate tests with constant strictly between zero and one. |
| [Finding](#finding) | [Disk functions](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Section 3, choice of signs, quotient coefficients and constant term with endpoint normalization adapted locally. |
| [Finding](#finding) | [Early branch](../literature/Smy71/Yin_U001.md#smy71-early-coefficient-branch) | Section 4, four indices, sign changes, square completion and quartic on the shorter truncation. |
| [Finding](#finding) | [Late branch](../literature/Smy71/Yin_U001.md#smy71-late-coefficient-branch) | Section 5, inversion and cubic only where integrality extends through twice the first order. |
| [Finding](#finding) | [Sau18](../../literature/references.bib) | Published article identity and DOI for Theorem 1.3 and the coefficient comparison linked above. |
| [Finding](#finding) | [C345 v903](../../claims/Yin_C_G0345_v903.md#finite) | Norm test through twice the first order and its early calculation through the next discrepancy. |
| [Finding](#finding) | [C934 v13](../../claims/Yin_C_G0934_v13.md#statement) | Exterior sum and Theorem 1 for a positive exterior factor at leading bound two. |
| [Finding](#finding) | [Short multiples](../../claims/Yin_C_G0934_v13.md#proof) | Fixed length, common roots, bounded restrictions and preservation of nonmonic leading coefficients. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0934_v13.md#face) | Saturated relations, fixed Laurent polynomial, specialization, twists and strictness on an open set. |
| [Finding](#finding) | [Factor comparison](../../claims/Yin_C_G0934_v13.md#gap) | Reversal pair, coprimality, pair height and the positive constant. |
| [Finding](#finding) | [Record class](../../claims/Yin_C_G0934_v13.md#records) | Strict record definition and cutoff only. |
| [Finding](#finding) | [Least degree](../../claims/Yin_C_G0934_v13.md#transfer) | The minimization in (20) and quantifier comparison only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree attainment, strict decrease, reciprocal units, norm descent and shrinking sequences in (9). |
| [Finding](#finding) | [C231 v1 argument](../../claims/Yin_C_G0231_v1.md#argument) | Equations (17)–(19) only, within the full proof selected for the norm finding. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding counts, degree drop and exact norm identity (17)–(19). |
| [Finding](#finding) | [C872 v3](../../claims/Yin_C_G0872_v3.md#statement) | Rational specialization of (1)–(4) with nonzero central entry. |
| [Finding](#finding) | [Local estimates](../../claims/Yin_C_G0872_v3.md#local) | Concentration and differences for a nonzero central coefficient. |
| [Finding](#finding) | [Small relation](../../claims/Yin_C_G0872_v3.md#rank) | Vanishing minors, minimal order and the homogeneous kernel. |
| [Finding](#finding) | [Relation height](../../claims/Yin_C_G0872_v3.md#relation-height) | Complementary minors, coefficient norms and the bound on the height of the relation. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0872_v3.md#single) | Common phase, product formula, one root, descent and exact linear multiplicity. |
| [Finding](#finding) | [C872 v2](../../claims/Yin_C_G0872_v2.md#differences) | Symmetric mean, interpolation and the binomial identity used in v3. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | Product formula and extension weights only. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | Expansion including degree zero, normality and the slope spread in (2). |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive kernel, semistability, sublattice and orthogonal quotient bounds. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Positive increases, integral component, orthogonal lifts and simultaneous cuts. |
| [Finding](#finding) | [Orbit minima](../../claims/Yin_C_G0926_v1.md#ranks) | Orbit determinant in each covolume-one lattice and its dual. |
| [Finding](#finding) | [C926 v32](../../claims/Yin_C_G0926_v32.md#statement) | Power-degree hypothesis and the uniform discriminant inequality (6). |
| [Finding](#finding) | [Exterior volumes](../../claims/Yin_C_G0926_v32.md#volumes) | Normal coordinates, (9), (10) and the two volume arguments before allowing a domain index. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0926_v32.md#growth) | Single orbit at exponent one, damping and discriminant normalization. |
| [Finding](#finding) | [C926 v18](../../claims/Yin_C_G0926_v18.md#statement) | Existing single-orbit estimate (1) at exponent one and absolute constants. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0926_v18.md#energy) | Ordered pairs, reflection, diagonal and depth two divided by the degree. |
| [Finding](#finding) | [Depths](../../claims/Yin_C_G0926_v18.md#scales) | Kernel ratio, convergence and integration to both sampling depths. |
| [Finding](#finding) | [Distances](../../claims/Yin_C_G0926_v18.md#distances) | Ordered products, mixed resultants and the discriminant in (4). |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0926_v18.md#rotations) | Separable powers, integral Vandermonde quotient and damping. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0926_v18.md#primes) | Full powers, distinct lists, diagonal and cross terms and the uniform exponent. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | First congruence at exponent one for the full polynomial. |
| [Finding](#finding) | [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) | Initial elementary prime count on a fixed-ratio interval only. |
| [Finding](#finding) | [Gra84 U001](../literature/Gra84/Yin_U001.md#gra84-u001) | Slope sign, lower polygon and orthogonal quotient conventions. |
| [Finding](#finding) | [Grayson correction](../literature/Gra84/Yin_U001.md#finite-fibres) | Finite fibres for arbitrary subgroups and saturation for the primitive minimum. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Section 1.3, pp. 10–11, attribution for the strict open-cube comparison. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | Bounded integer length in (2) at the pair height of a factor and its reversal. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant, real coefficients and first surviving integer coefficient. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding bounds and order of choices for a uniform length. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Small sumset, threshold order and energy of the intermediate band. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Coordinate entropy sum, restored tails and nonzero integer presentation. |
| [Finding](#finding) | [C345 v236](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 at codimension at least two with trivial twists. |
| [Finding](#finding) | [Geometric argument](../../claims/Yin_C_G0345_v236.md#descent) | Absence of a common geometric hypersurface after removing a rational gcd. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Laurent logarithm integrability, Haar probability and the univariate root formula. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14, fixed Laurent polynomial and least relation norm tending to infinity, including torus zeros. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Monic integral cyclotomic minimal polynomials in the common divisor. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison with multiplicities for one fixed specialization. |
| [Finding](#finding) | [C926 v27](../../claims/Yin_C_G0926_v27.md#integrality) | Comparison with squaring an integral map congruent to the identity. |
| [Finding](#finding) | [C926 v44](../../claims/Yin_C_G0926_v44.md#lattice) | Comparison with equality on a full common reduction. |
| [Finding](#finding) | [C926 v45](../../claims/Yin_C_G0926_v45.md#statement) | Comparison only with simultaneous normality of conjugate actions. |
| [Finding](#finding) | [C926 v48](../../claims/Yin_C_G0926_v48.md#involutions) | Comparison only with an integral involution for an invariant form. |
| [Finding](#finding) | [C934 v16](../../claims/Yin_C_G0934_v16.md#statement) | Unequal endpoint hypothesis in the scalar field test, for comparison only. |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selection of the slope and orbit proofs and the corrected source finding. |
| [Finding](#finding) | [C926 v32 decision](../../claims/Yin_C_G0926_v32.md#decision-trace-field-and-delay) | Selection of the volume and growth arguments. |
| [Finding](#finding) | [C926 v18 decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Selection of the energy estimate and prime inputs. |
| [Finding](#finding) | [C345 v903 decision](../../claims/Yin_C_G0345_v903.md#decision-two-class-sharp-limit) | Selection of the finite test. |
| [Finding](#finding) | [C934 v13 decision](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Selection of the factor gap and record passages. |
| [Finding](#finding) | [C872 v3 decision](../../claims/Yin_C_G0872_v3.md#decision-number-field-binomial-arrays) | Selection of the two alternatives and scope of the later exposition changes. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the strict-record reduction alone. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Current norm argument and the self-review selected for it. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the short presentation argument. |
| [Finding](#finding) | [C872 v2 decision](../../claims/Yin_C_G0872_v2.md#decision-binomial-threshold) | Selection of the symmetric mean and difference calculations. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the observation convention and rank evidence. |
| [Finding](#finding) | [R1494](Yin_R_G1494_v1.md#finding) | Both branches of the finite norm test and the Smyth source scope. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Nonmonic normalization, bounded length, limiting argument, source checks and strict-record transfer. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Separation and entropy proof through the exact relation, compared by mathematical passage. |
| [Finding](#finding) | [R1959](Yin_R_G1959_v1.md#finding) | Normalization and the nonzero middle-entry branch through (4), including the external statement checks. |
| [Finding](#finding) | [R1956](Yin_R_G1956_v1.md#finding) | Symmetric means, differences, interpolation and linear multiplicity in the integral case. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Filtration, maximal component, orbit minima and attribution of the common flag basis. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Superseding reading of Grayson, Lemma 1.15, p. 608. |
| [Finding](#finding) | [R1830](Yin_R_G1830_v1.md#finding) | Exterior identities, lattice bounds, single-orbit growth and cited source limits. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Uniformity and arithmetic interfaces of the single-list energy proof. |
| [Finding](#finding) | [R1630](Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | Tro22, Winter 2022, Propositions 2.34(1) and 2.36, p. 18, square exterior composition and singular products only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of record minimization and norm descent in C933 v35 only. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the retained norm argument in C231 v1, checked here directly. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rank convention for rational observations on the reciprocal input. |
