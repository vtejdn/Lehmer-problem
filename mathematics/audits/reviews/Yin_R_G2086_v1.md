---
author: Yin
---

# Independent review of squaring and optimal logarithmic tests in C147 v262

## Finding

At 2026-12-20T21:14 UTC I found Theorems 1–3, the corollary, the cyclotomic proposition and the stated limitations of [C147 v262](../../claims/Yin_C_G0147_v262.md#statement) mathematically supported.
I found no proof gap or unresolved mathematical premise at this scope.
The result gives conditional restrictions on shrinking records and an example with torsion roots.
It establishes neither alternative for the positive total logarithmic Mahler measures of all nonzero integer polynomials.

I reviewed for Sheng Yin in a fresh isolated Codex context outside proof development and repair.
I verified the entire working file of 620 lines and 37,777 bytes before any later decision, with SHA-256 `49F425EFAD86BA8B3960975B9DC3B6AF91E8CDBE5962308401B22B27FD281804`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting dependency assessments, earlier findings or source inspections.
I then checked the relevant source records, selected decisions, review relationships and exact bindings.
This is a review of a proof step only, with no adoption or completion decision.

### Passing between a fixed charge and a strict degree allowance

Full degree makes each conjugate list simple and complete, so the positive total logarithmic Mahler measure doubles at each step and the minimal polynomials are distinct.
If all conjugates had modulus at most one, the bounded integral coefficients of the full power polynomials would give only finitely many powers of the unit.
Inversion pairs the roots without fixed points, giving even degree and reciprocity at every level.
The circle mean retains the leading coefficient and multiplicities, with zero roots removed by monomials and integrable logarithms at circle roots.

Fix \(i\) before varying \(W\).
For the endpoint in v260 one keeps a bounded symmetric density near a maximum fixed as \(W\downarrow0\) before shrinking the arcs.
Along any sequence \(W\downarrow0\) with bounded charges, \(I_{\rho_W}(P_i)=b(W)+W\tau_W\to M\), and a weak limit has integral at least \(M\) by upper semicontinuity.
It must live on the finite maximum set, since the nonzero top Fourier coefficient precludes a constant squared modulus.
An atom makes the diagonal logarithmic integral minus infinity, contradicting the bounded energy inherited by lower semicontinuity.
At the other end \(0\le W\tau_W\le M-m_i\).
Continuity from v259 therefore supplies every positive \(\tau_i\).

The identity \((d+W)\tau_i=xt_i\) for \(W=d(x-1)\) changes the free objective to \(J_{\nu,\tau_i}(P_i)-xt_i\).
At an allowance realizing the charge, uniqueness for that allowance gives uniqueness at the prescribed charge.
The same maximizing probability attains the free objective at every minimizing \(x_i\), without a uniqueness assumption on \(x_i\).
The strict condition is exactly \(\deg H<aW\), including the integer endpoint where the cofactor dimension is \(\lceil aW\rceil\).
For a fixed witness the infimum of \(h+xt_i\) over \(x>D\) is \(h+Dt_i\), also for \(D=1\).
Thus the infimum over witnesses agrees with the attained minimum in (1).
At prime two and depth \(i\), v252 gives \(3Dh\ge(i+1)\log 2\) even with extra copies of \(P_i\) and at \(i=0\).
The geometric mean gives the factor \(2\sqrt{c(i+1)t_i}\), and bounding both \(D\) and \(h\) by their maximum at level \(j\) gives \((1+t_j)B\) after taking the infimum.

### Both comparisons and their equality cases

Exact multiplicity removes the coordinate of \(P_i\) without increasing either charge.
The least vector in v261 is feasible by simultaneous approximation on growing finite sets under the same strict allowance.
In particular its weighted degree and measure sums are finite, and monotone convergence of the degrees gives the stated right limit of the rank.
The comparison in v261 (4) applies to that vector, with left side \(b_i-I_\eta(P_i)+W_i\tau_i=A_i-J_{\eta,\tau_i}(P_i)\).
The test inequalities and the summable upper bounds on the logarithms justify termwise integration, including at zero remaining rank.

Squaring preserves conjugation symmetry and doubles polynomial degree under composition.
The product over the two square roots has degree \(n_R\) in the squared variable, with leading coefficient \((-1)^{n_R}\operatorname{lc}(R)^2\).
Averaging its logarithm supplies exactly the half in (11), also for constants.
The pointwise identities at zeros and the original tests give finiteness for both transformed tests.
Even \(d\) and the full powered lists give \(P_{i+1}(X^2)=P_iP_i^-\) with leading coefficient one.
The transformed objectives are consequently \(A_i+J_i(P_i^-)\) and \(A_{i+1}/2\).

On odd Fourier indices the difference \(\nu-L\eta\) has the coefficients of \(\nu\), and the even indices contribute \(E(U\nu-\eta)/2\).
Since \(2\tau_i=\tau_{i+1}\), the two transformed values of \(q\) in (14) are \(E_{\rm odd}(\rho_i)\) and zero.
In (15) at level \(i+1\) this gives \(w_{i+1}^*e_i\).
At level \(i\) doubling cancels the halves in the objective, each polynomial test and the distance term, giving \(w_i^*e_i\).
The nonnegative sums in (3) are bounded by the finite objective differences.

At \(s=b_i+u\) the count gives \(\mathcal F_{i,s}(w\rho^c)=ws-C\).
Expansion along the segment towards \(w\eta\) contributes \(v(1-v)w^2 E(\eta-\rho^c)/2\) above the affine interpolation.
Dividing by \(v\) and taking \(v\downarrow0\) gives the nonnegative loss \(w^2 E(\eta-\rho^c)/2\).
The weighted degrees sum to \(W_i-w\), leaving \(w^2(\tau_i-E(\eta)/2)\) in the competitor value.
Division by \(w>0\) gives (16) with error \(u-C/w\).
Concavity from the open left endpoint and monotonicity bound \(C\) between \(uw/2\) and \(uw\), even if \(w_i^*>0\).

The two substitutions now give exactly \(-\delta_{i+1}(u)\) and \(-2\delta_i(u)\) in (5).
Each comparison separately bounds its supremum, with no need for common or attained maximizing offsets.
As \(u\downarrow0\) the polynomial sums increase to (3), and strong Fourier convergence of the count probabilities gives both distances by (13).
If \(e_i>0\), each distance squared eventually exceeds \(e_i/2\) and both rank ratios to \(u\) diverge at the fixed inputs.
This dominates even the doubled error and proves both strict improvements without a lower bound uniform in the tower.
Zero distance implies vanishing odd coefficients, which characterize invariance under negation by Fourier uniqueness.
Under that invariance \(J_i(P_i^-)=A_i\), so (4) forces doubling, which strict improvement precludes for positive distance.
Positivity in (1) gives strict increase also in the doubling case.

### Blocks and contacts at preceding levels

The inequalities give \(0\le z_i\le\widehat z_i\le A_{i+1}/A_i-1\le1\), with \(\widehat z_i>0\) in both cases.
The chord of \(\log_2(1+z)\) on this interval is \(z\).
Telescoping and \(t_k=2^{k-j}t_j\) give the term \((j-k)/2\) and the residual logarithm in (6).
Since \(B\ge1\), the stated sublinear logarithmic hypothesis bounds that residual above by \(o(j)\) on a block of length \((1-\theta)j+O(1)\).
For \(t_j\) in a fixed compact subinterval of \((0,\infty)\) and \(B=O(\sqrt j)\), the factor \(\sqrt{k+1}\) gives the uniform upper bound there.
Conversely a fixed positive excess of the mean over \(1/2\) on such a proportional block forces exponential growth of \(B\) when \(1/2\le t_j<1\).

If \(P_k\nmid H\), integrality and the telescoped congruence modulo \(2^{k+1}\) give the lower log resultant \(ad(k+1)\log 2\).
The upper bound divided by \(ad\) is \(h+D m_k\), so taking the infimum loses strictness at \(x_i\) but (7) still gives a strict gap above \(b_i\).
This use does not require the first dyadic window.
For fixed \(s\) inside that gap, \(d v\log(\mathrm e d x_i/v)\to0\) as \(v\downarrow0\) rules out arbitrarily small multiplicities below \(s\).
First taking lower limits along one approximating sequence and then decreasing \(s\) gives all the required weights simultaneously.
In v257 the auxiliary price is \(b_i/x_i>0\), the objective is \(b_i\), and the distance parameter is \(dx_i\).
At the maximum each positive weight forces a zero test value and the nonnegative loss vanishes throughout the support.
For a circle root at chord distance \(u>0\), taking time \(2u\) gives \(r_{i,P_k}^*(\log 5)/2-dx_i u\le0\), proving (8).

Shrinking strict records eventually give reciprocal nontorsion units.
If \(\mathbb Q(\alpha^n)\) were a proper subfield of \(\mathbb Q(\alpha)\), grouping extensions of equal modulus would give a lower-degree relative norm of positive logarithmic measure at most the record.
Since \(m_0\to0^+\), first entry gives \(j\to\infty\), and doubling gives \(m_k/t_i\le m_j/(2t_j)\) for \(k<i\).
Using \(b_i>0\) and \(A_i\le A_j\), (9) bounds \(b_i+x_i m_k\) by \(o(j)\) uniformly over the indicated pairs, where \(k+1\ge\theta j\).
At \(t_j=m_j/2\) one has \(1/2\le t_j<1\), \(t_i=m_{i-1}\) for \(i\ge1\), and (9) reduces to \(B=o(j)\), sufficient for the mean estimate.
For every charge the two Fourier norms in (10) are \(\sqrt{2\tau_i}\) and \(\sqrt{\tau_i}\).
The squared difference norm times \(d\) lies between \((\sqrt2-1)^2t_i\) and \((\sqrt2+1)^2t_i\).
This proves positivity and the constant in (10), with the stated growth on substituting \(t_i=2^{i-j}m_j/2\) and \(i\ge\theta j\).
The numerical inequality (10) holds independently of the forcing condition used for preceding contacts and support gaps.

### The zero-measure input

The hypotheses \(m(F)>0\) in the earlier optimization theorems prevent direct application to \(\Phi_3\).
For \(D_0=2+W\), the derivative estimate on the closed disk and \(\binom{N_G}{a}\le(\mathrm e N_G/a)^a\) apply since \(2a\le N_G<aD_0\).
The two halves of the arc about a single root give the normalized logarithmic loss \(a/(\pi\mathrm e D_0)\), so \(b>0\) for each fixed finite \(W\).

I checked the reused proofs of the count and its variation with this input.
The shifts of \(F^a\) bound the scaled log minima by \(\log3\), and integrality bounds them below by zero.
For a common exponent \(a_0\) and cofactor gcd \(C_0'\), the shifted products in v254 span dimension at least \(\lceil aW\rceil-\lfloor a/a_0\rfloor\deg C_0'\) eventually by strict slack.
Approximating the finitely many relevant multiplicities gives the rank limit, while products with variable proportions give concavity.
The lattice errors are \(O(a\log(2a))\), and the evaluation determinant in the Gram integral has degree per variable at most \(2a+\lceil aW\rceil-1<aD_0\).
The truncated upper estimate and Poisson smoothing for the lower estimate allow boundary zeros.
At the prescribed common powers the sublattice loses only \(o(a)\) ranks with log minima \(O_s(a)\).
Continuity of the integrated rank handles ties, giving the same maximum \(ws-C\) for the weighted measure functional.

The total mass in the potential estimate is \(w+2+\sum_R n_Rr_R(s)=D_0\).
The contact inequality for Poisson averages thus gives \(\mu\le D_0\sigma\) and the angular exclusions with denominator \(32D_0\).
This domination controls logarithmic integrals under finite coordinate changes, including a new coordinate at zero.
Differentiating \(w_t s-V(t)\) gives \(-n_R(s-c_s)-I_\mu(R)\), nonpositive with equality at positive coordinates.
The identities for \(C\) and \(I_\mu(F)\) follow by summing the active equalities.
In particular \(s-c_s>0\) and \(I_\mu(F)\ge ws-C\ge wb\), giving the missing test at \(F\).
Division by the indicated powers of \(w\) yields (18).

The bound \(q\ge0\) uses conjugation symmetry and all integral tests independently of \(F\).
The cofactor test bounds every free objective by \(b\).
For fixed \(W>0\), (18) bounds the charges near \(b\), and the two rank estimates give the common limit \(q_*\), including zero for infinite rank ratio.
For an optimizer the same variational comparison with arbitrary charge gives \(C\le w(s-b)-w^2q\), hence \(q\le(s-b)^2/(4C)\).
Every cluster point attains \(b\) and has \(q\ge q_*\), so equality holds.
Strict convexity of energy at fixed mass and the objective fixing the charge for each probability give a unique such limit.
Convergence of the norms from (18) upgrades weak convergence of the bounded Fourier vectors to strong convergence before any assertion that \(q_*=0\).

Suppose \(q_*>0\), forcing \(w\to0\).
The product takes each active factor once, giving distinct roots, integral nonzero discriminant and the summed equality \(-N\tau_s^c\).
With \(u=w/(ND_0)\) for \(N>0\), the smoothed logarithm difference has mean zero and negative part at most \(u/2\).
The density bound \(D_0/w\) gives error at most \(1/(2N)\) after normalization.
In v259 (12) the diagonal contributes at most \((\log(2ND_0)+Y)/N\) after division by \(N^2\), and the smoothing remainder is at most \(1/N\).
This yields (19) with the full leading coefficient in \(h_s\).

If \(N=o(Y)\), absorbing the square root in \(Nh_s\) gives \(h_s=o(Y)\), including the empty product separately.
Reversal and powering exclude every nonreciprocal active factor, including \(X\).
Thus the angular derivative is real and equals \(iS/T\), with degree \(l=2+N\) and leading coefficient \(p\operatorname{lc}(T)/2\ge1\) for \(S\).
Bounded mean absolute potential and the support equality give mass at least \(3/4\) on the set where \(\lvert\phi_s-c_s\rvert\le C_0w\) for one fixed \(C_0\).
The cuts have zero mass and leave at most \(3l+1\) arcs.
On the steep arcs the relevant pieces have chord diameter at most \(2C_0\sqrt w\), giving the coefficient \(Y/2-\log C_0\) in the kernel estimate.
Cauchy–Schwarz makes their total mass \(o(1)\).
Normalizing the remaining mass of at least \(1/2\) costs at most a factor four for the nonnegative kernel.
The monic bound of v259 (16) applies separately at each index, giving energy at least \(Y/(3l)\to\infty\) because \(\log\ell(T)=o(Y)\).
The contradiction yields \(Y=O(N)\) and \(N\to\infty\).

Now (19) bounds \(h_s/N\) by a constant times \(1+\sqrt{h_s/N}\), and bounds the smoothed energies.
For a subsequential limit \(h_0,\eta\), the varying smoothing has no effect on a fixed Fourier coefficient in the limit.
At fixed smoothing time \(v>0\), the discriminant estimate divided by \(N^2\) bounds every limiting damped partial sum by \(2h_0+v\).
Taking \(v\downarrow0\) before increasing the number of terms gives \(E(\eta)\le2h_0\).
Weak convergence of the bounded smoothed vectors against the strongly convergent count vectors therefore gives \(h_0+\tau\le E(\rho)/2+h_0\), contradicting \(q_*>0\).
All maximizers consequently have \(q=0\) and coincide.
Zero charge would give arclength and objective zero, contradicting the finite-allowance bound.

### Scope of the cyclotomic example and source evidence

As \(W\to\infty\), \(W\tau\le\log3\) and \(E(\rho)=2\tau\) imply weak convergence to arclength.
Upper semicontinuity then gives \(b\to0\).
For \(r\ge1\), the order after powering by \(2^{r-1}\) and equality of degrees give \(Q_r=\Phi_6(X^{2^{r-1}})\) of degree \(2^r\).
That power permutes the two primitive third roots, and multiplying the values \(-2z\) there gives absolute resultant four.
Omission of \(Q_r\) thus costs at least \(2^{-r}\log4\).
For fixed \(K\), first take \(W\) large enough for \(b<2^{-K}\log4\), then fix \(s\) strictly between them.
Removing normalized multiplicity \(v\) costs at most \(2^r v\log(\mathrm e D_0/v)\), tending to zero at fixed \(W,r\).
This gives positive forced multiplicities for all \(r\le K\), whose angular exclusions persist as the threshold decreases and pass to the weak limit on open arcs.
The residual cofactor test forces the corresponding \(J\)'s to vanish.
Since \(J(F)=b+(W+2)\tau\) and \(0<E(\rho-L\rho)\le(1+\sqrt2)^2\tau\), the degree two denominator gives (17).
This rules out a uniform bound of the proposed kind on this torsion family for any fixed finite number of preceding contacts.
There is no assertion of infinitely many contacts at one allowance, and only the last step from order six to three preserves degree.

I found the source evidence adequate for the uses below.
I matched the pre-assessment bytes of the twelve direct Claim inputs to the digests in their selected independent findings and checked the relevant arguments and changes of hypotheses.
I used the recorded source inspections at their stated depths without re-auditing original external proofs.
The [v254 decision](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) and [v259 decision](../../claims/Yin_C_G0147_v259.md#decision-zero-difference-and-unique-test) supply the Andréief and monic capacity attributions raised in R2076 and R2081 respectively.
Both determinant calculations stand locally, with the square Vandermonde identity following from its linear factors, degree and leading monomial.
The comparison for the least vector uses feasibility from simultaneous witnesses and the forward implication of v261, without the converse construction of exterior orbits.
I made no assessment of strategy history, later revisions or the full Task chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | The unrestricted positive total logarithmic gap, the alternative of arbitrarily small positive values and the separate review duties. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | The selected objective and the question about forced factors in short multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, including constants, with multiplicities, leading coefficient and no division by degree. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v262.md#origin) | The mathematical comparison with v261 and its Task scope only. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v262.md#statement) | All definitions and hypotheses, strict degree, price, uniqueness, energy and every minimizing allowance in (1). |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v262.md#dynamics) | Both maps, multiplicities and limits in (2), sums in (3), inequalities in (4), strict increase and all equivalences. |
| [Finding](#finding) | [Positive offsets](../../claims/Yin_C_G0147_v262.md#finite) | Count probability, error bounds, (5), convergence, separate suprema and improvement at vanishing limiting ranks. |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0147_v262.md#block) | Normalization, all bounds in (6), proportional blocks and the two growth hypotheses. |
| [Finding](#finding) | [Corollary](../../claims/Yin_C_G0147_v262.md#records) | All indices, strict condition (7), contact and distance (8), simultaneous range under (9), normalization and scope of (10). |
| [Finding](#finding) | [Choice of allowance](../../claims/Yin_C_G0147_v262.md#proof) | Both endpoint limits, weak compactness, finite maximum set, charge selection, infima and constants in (1). |
| [Finding](#finding) | [Squaring](../../claims/Yin_C_G0147_v262.md#maps) | Test preservation, degree, signs, product identities, both energies and the two values of \(q\) in (11)–(14). |
| [Finding](#finding) | [Limiting comparison](../../claims/Yin_C_G0147_v262.md#limit) | Applicability of the least vector, convergence of both sums, (15) and both substitutions. |
| [Finding](#finding) | [Count comparison](../../claims/Yin_C_G0147_v262.md#variation) | Segment expansion, mass factors, (16), errors, limits, strictness and the negation criterion. |
| [Finding](#finding) | [Block proof](../../claims/Yin_C_G0147_v262.md#sum) | Chord inequality, telescoping, base change and both remainder bounds. |
| [Finding](#finding) | [Predecessor proof](../../claims/Yin_C_G0147_v262.md#predecessors) | Resultant without a window, removal, simultaneous weights, chord radius, record hypotheses, all constants and growth in (7)–(10). |
| [Finding](#finding) | [Cyclotomic proposition](../../claims/Yin_C_G0147_v262.md#torsion) | All \(W>0\) for the optimizer, fixed \(K\) before large \(W\) for the contacts, support exclusions and (17). |
| [Finding](#finding) | [Positive minimum](../../claims/Yin_C_G0147_v262.md#torsion-minimum) | Taylor remainder on the closed disk, binomial estimate and normalized integration on one arc. |
| [Finding](#finding) | [Count for \(\Phi_3\)](../../claims/Yin_C_G0147_v262.md#torsion-count) | Extension of rank, count, variation, density and threshold arguments to zero mean, (18) and strong convergence. |
| [Finding](#finding) | [Limiting equality](../../claims/Yin_C_G0147_v262.md#torsion-energy) | Squarefree smoothing in (19), degree contradiction, both orders of limits, uniqueness and positive charge. |
| [Finding](#finding) | [Cyclotomic contacts](../../claims/Yin_C_G0147_v262.md#torsion-powers) | Large allowance limit, root orders, evaluation, division, support gaps, contact and final factor two in (17). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v262.md#scope) | Exponential consequence of the block estimate, changing degrees in the example and the unresolved unrestricted alternatives. |
| [Finding](#finding) | [v225 powers](../../claims/Yin_C_G0147_v225.md#proof) | Simple powered lists, positivity by finite power polynomials and the distinct-level resultant from (9). |
| [Finding](#finding) | [v225 boundary limit](../../claims/Yin_C_G0147_v225.md#energy) | Radial convergence in arclength \(L^1\) and uniform potentials for bounded densities. |
| [Finding](#finding) | [v225 real determinant](../../claims/Yin_C_G0147_v225.md#direct-energy) | Conjugation symmetry, (15) and unrestricted polynomial tests with the lower bound rescaled in v255. |
| [Finding](#finding) | [v225 discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Ordered pairs and the integral discriminant in (21), including the leading coefficient and degree one. |
| [Finding](#finding) | [v226 boundary reproduction](../../claims/Yin_C_G0147_v226.md#proof) | The radial limit of each boundary logarithm against a fixed bounded Poisson kernel. |
| [Finding](#finding) | [v229 prices](../../claims/Yin_C_G0147_v229.md#statement) | The maximum price (1) at \(\lambda=1\) and the probability mass convention of (3) used through v257. |
| [Finding](#finding) | [v229 duality](../../claims/Yin_C_G0147_v229.md#dual) | Positive degree price, finite separation, truncation and attainment for the fixed-width change in v257. |
| [Finding](#finding) | [v229 smoothing](../../claims/Yin_C_G0147_v229.md#source) | Single-root logarithmic loss under convolution only. |
| [Finding](#finding) | [v245 polynomial facts](../../claims/Yin_C_G0147_v245.md#proof) | Primitive division, integral factorization and absolute resultants, including a constant cofactor. |
| [Finding](#finding) | [v246 reversal](../../claims/Yin_C_G0147_v246.md#proof) | Exact multiplicity and exclusion by reversing all copies under strict slack, also for the monomial. |
| [Finding](#finding) | [v246 product span](../../claims/Yin_C_G0147_v246.md#spanning) | Equation (8) for a finite list with common gcd one, including constant quotients. |
| [Finding](#finding) | [v246 removal bound](../../claims/Yin_C_G0147_v246.md#multiplicity) | The individual estimate (5) with \(n=d\) and \(D<x_i\). |
| [Finding](#finding) | [v246 division proof](../../claims/Yin_C_G0147_v246.md#division) | Cost per copy from the binomial bound with degree \(N_G<aD_0\) for the cyclotomic use. |
| [Finding](#finding) | [v246 evaluation](../../claims/Yin_C_G0147_v246.md#tower) | Only the zero-multiplicity evaluation underlying (6), with the first-window restriction removed by direct verification. |
| [Finding](#finding) | [v252 product](../../claims/Yin_C_G0147_v252.md#statement) | Equations (1)–(2) at prime two and every depth \(i\), allowing any nonzero integral cofactor. |
| [Finding](#finding) | [v252 depth](../../claims/Yin_C_G0147_v252.md#proof) | Depth iteration and the lower bound \(i+1\), including the diagonal. |
| [Finding](#finding) | [v252 preimages](../../claims/Yin_C_G0147_v252.md#branches) | Complete preimage sum, surviving integral factors and the coefficient three in the price bound. |
| [Finding](#finding) | [v254 lattice](../../claims/Yin_C_G0147_v254.md#statement) | Strict cofactor bound, ceiling rank and normalized multiplicities. |
| [Finding](#finding) | [v254 rank](../../claims/Yin_C_G0147_v254.md#energy) | Functional (2), strict rank limit (3), finite support at a fixed threshold and concavity. |
| [Finding](#finding) | [v254 count](../../claims/Yin_C_G0147_v254.md#count) | Integrated closed count (4) and equality at the forced vector for \(s>b\). |
| [Finding](#finding) | [v254 dimension](../../claims/Yin_C_G0147_v254.md#proof) | Exact exponent, common powers, finite approximation, shifts and convexity for the zero-mean application. |
| [Finding](#finding) | [v254 minima](../../claims/Yin_C_G0147_v254.md#lattice) | Successive minima in the actual span, count error and integration with upper bound \(\log3\) for \(\Phi_3\). |
| [Finding](#finding) | [v254 covolume](../../claims/Yin_C_G0147_v254.md#vandermonde) | Gram formula, coordinate degree bound, truncation and approximation with integrable boundary logarithms. |
| [Finding](#finding) | [v254 sublattices](../../claims/Yin_C_G0147_v254.md#maximum) | Prescribed powers, occupied rank and strict versus closed count for positive remaining mass. |
| [Finding](#finding) | [v254 attribution](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Identification of the weighted evaluation integral with Andréief's formula after R2076. |
| [Finding](#finding) | [v255 count tests](../../claims/Yin_C_G0147_v255.md#statement) | Probability, charge, logarithmic count and normalization of the optimizing pair. |
| [Finding](#finding) | [v255 bounds](../../claims/Yin_C_G0147_v255.md#two-sided) | Finiteness in (5), density and exclusion radii for the count measure. |
| [Finding](#finding) | [v255 test energy](../../claims/Yin_C_G0147_v255.md#energy) | Formula (6), atoms, strict convexity, uniqueness from Fourier coefficients, \(q\ge0\) and the cofactor test. |
| [Finding](#finding) | [v255 maximizing measure](../../claims/Yin_C_G0147_v255.md#proof) | Existence and uniqueness for (7), finite logarithms and first variation for the two choices of \(F\). |
| [Finding](#finding) | [v255 support](../../claims/Yin_C_G0147_v255.md#density) | Contact on support, total mass, averaged Poisson bound, angular radii and sharp density before normalization. |
| [Finding](#finding) | [v255 coordinates](../../claims/Yin_C_G0147_v255.md#derivative) | Two-sided and right derivatives in (11), equality on active factors, signs and (12)–(13) at \(m(F)=0\). |
| [Finding](#finding) | [v255 threshold](../../claims/Yin_C_G0147_v255.md#limit) | Concavity at the open endpoint, both rank ratios, maximal \(q\) and limiting contact. |
| [Finding](#finding) | [v257 loss](../../claims/Yin_C_G0147_v257.md#statement) | Single approximating sequence and the chord bound (3) with the actual factor weight. |
| [Finding](#finding) | [v257 strict allowance](../../claims/Yin_C_G0147_v257.md#fixed-width) | Equations (5)–(6) with \(W_i=d(x_i-1)\) and the optimizing pair from (1). |
| [Finding](#finding) | [v257 variation](../../claims/Yin_C_G0147_v257.md#proof) | Local averaging at time twice the chord length and vanishing of the nonnegative loss on the support. |
| [Finding](#finding) | [v257 change of price](../../claims/Yin_C_G0147_v257.md#fixed-proof) | Strict budget, auxiliary price \(b_i/x_i\), rescaling and parameter \(dx_i\). |
| [Finding](#finding) | [v259 optimizer](../../claims/Yin_C_G0147_v259.md#statement) | Test domain (1), uniqueness, saturation and derivative in (2)–(4) for positive measure, with only the optimization definition transferred directly to \(\Phi_3\). |
| [Finding](#finding) | [v259 rank ratio](../../claims/Yin_C_G0147_v259.md#rank) | The unconditional first limit in (5) at each fixed \(P_i,W_i\). |
| [Finding](#finding) | [v259 convergence](../../claims/Yin_C_G0147_v259.md#proof) | Count contacts, convergence of norms and strong Fourier convergence in (11). |
| [Finding](#finding) | [v259 squarefree estimate](../../claims/Yin_C_G0147_v259.md#product) | Equations (12)–(14), distinct roots and both smoothing scales, with \(D_0=2+W\) in (19). |
| [Finding](#finding) | [v259 monic estimate](../../claims/Yin_C_G0147_v259.md#small) | The local determinant proof of (16) for each monic polynomial and finite-energy restriction. |
| [Finding](#finding) | [v259 derivative argument](../../claims/Yin_C_G0147_v259.md#oscillation) | Reversal, real derivative, number of arcs, mass loss and degree contradiction with \(\Phi_3\). |
| [Finding](#finding) | [v259 identification](../../claims/Yin_C_G0147_v259.md#equality) | Pairing of weak and strong vectors, vanishing of the optimal \(q\), uniqueness and identification of the count limit. |
| [Finding](#finding) | [v259 moving allowance](../../claims/Yin_C_G0147_v259.md#continuity) | Bounded charges on compact positive intervals and secant bounds for (4). |
| [Finding](#finding) | [v259 attribution](../../claims/Yin_C_G0147_v259.md#decision-zero-difference-and-unique-test) | The capacity normalization and monic polynomial inequality identified after R2081. |
| [Finding](#finding) | [v260 endpoint](../../claims/Yin_C_G0147_v260.md#statement) | Theorem 1 at \(W\downarrow0\) for each positive-measure polynomial separately. |
| [Finding](#finding) | [v260 endpoint proof](../../claims/Yin_C_G0147_v260.md#proof) | Bounded symmetric densities around maxima and the order of the two limits. |
| [Finding](#finding) | [v261 least vector](../../claims/Yin_C_G0147_v261.md#least) | Feasible simultaneous vector, right limit and domain of (4), including zero remaining rank. |
| [Finding](#finding) | [v261 escaping factors](../../claims/Yin_C_G0147_v261.md#proof) | Weighted degree and measure summability and the finite Fourier estimates for a realizing sequence. |
| [Finding](#finding) | [v261 potential](../../claims/Yin_C_G0147_v261.md#polarization) | Forward implication to the pointwise bound, cross integrability and identification of the remaining mass. |
| [Finding](#finding) | [v261 attainment](../../claims/Yin_C_G0147_v261.md#simultaneous) | Finite lists, common exponent and integer choices, strict slack and the diagonal limit. |
| [Finding](#finding) | [v261 stability](../../claims/Yin_C_G0147_v261.md#stability) | Equation (4) integrated for the feasible least vector against each transformed test. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease (9), all integer competitors, eventual unit and reciprocity, and norm descent for every positive power. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence (3) at consecutive powers of two. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Integral companion congruence, local proof and Mazur–Petrenko Theorem 1.1(ii) attribution only. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#statement) | Integrated Sylvester bound (1) on coprime rows of positive degree sum through v252. |
| [Finding](#finding) | [C345 v366 boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity, reciprocal conjugate pairing and the analytic root. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Triangular division, column norms and the exact degree coefficient. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total natural logarithm with probability arclength, without the disputed height normalization. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, centered formula (1.2) with the recorded boundary justification after removing zero roots. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2, resultant root product and coefficient length conventions only. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Bell, pp. 3 and 6–7, primitive roots, degree and Theorem 7 integrality, with irreducibility at statement depth only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker criterion for irreducibles, p. 322, with the finite power argument in v225. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 polynomial discriminant convention only, with integrality checked locally. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169 strict multiplicative threshold in the inspected article for the eventual monic irreducible record. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | Printed p. 246 unramified coefficient ring, with odd-order representatives at two in v252. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Tags 09EC–09ED for residue Frobenius lifts at a possibly ramified prime, with the recorded short proof scope. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | Preprint Theorem 1.3, statement only for a symmetric full-dimensional body in the lattice span. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson probability and continuous reproduction on pp. 12–15, with singular boundary limits supplied locally. |
| [Finding](#finding) | [BV04](../literature/BV04/Yin_U001.md#bv04-u001) | Section 2.5.1, Example 2.20, finite-dimensional strict separation through v229. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Survey p. 2 scalar Fejér–Riesz attribution for the strictly positive case proved in C345 v366. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Section 1.3 strict-volume attribution for the real determinant argument in v225. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Preprint v1, p. 2, (1.7), attribution for the local Gram integral in v254. |
| [Finding](#finding) | [Saf10](../literature/Saf10/readme.md#monic) | Preprint v1, Lemma 1.14 and Theorem 1.18(a), attribution for the monic inequality with the negative logarithmic kernel. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of v225 (9), the real determinant and the discriminant estimate. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 prices, separation and the single radial loss. |
| [Finding](#finding) | [R2065](Yin_R_G2065_v1.md#finding) | Independent coverage of v245 primitive division and integral resultants. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent coverage of v246 reversal, product span, division and earlier-level evaluation. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent coverage of v252 (1)–(2) and the analytic resultant input. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent coverage of v254 rank and count for positive measure, with the separate attribution recorded in v254. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of v255 energy, count variation and threshold, including a direct check of the square determinant. |
| [Finding](#finding) | [R2079](Yin_R_G2079_v1.md#finding) | Independent coverage of v257 fixed allowance and local losses, excluding its separate comparison qualification. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent coverage of v259 (1)–(5) and the product and oscillation proofs, with the attribution for (16) recorded in v259. |
| [Finding](#finding) | [R2083](Yin_R_G2083_v1.md#finding) | Independent coverage of the v260 endpoint proof at positive measure. |
| [Finding](#finding) | [R2084](Yin_R_G2084_v1.md#finding) | Independent coverage of v261 feasibility, the least vector and its comparison with all tests. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 (9), reciprocity and the degree descent on strict records. |
