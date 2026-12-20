---
author: Yin
---

# Residuals of two relative norms in C933 v92

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-20T17:47 UTC I found the full argument of [C933 v92](../../claims/Yin_C_G0933_v92.md#statement) mathematically supported at the stated conditional scope.
This includes (1)–(8), the sharp rate for either class of observations and all the additional restrictions on actual residuals.
The rates have additive error \(o(a)\) in the logarithm.
In particular (4) need not give a vanishing upper bound when \(h\) approaches \(D\).
The argument neither supplies a shrinking sequence nor excludes one.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with the fixed assignment, Task requirements, applicable rules and necessary mathematical inputs.
I verified SHA-256 `84560C1AB2E18E23DA6D95A60D48006D1DC6EFDDFF0EF5FEA0FADB0B5B5BFEDF` for the 22,128 working bytes, lines 1–352, before any assessment append.
I formed my initial findings from the candidate and mathematical inputs before consulting prior findings, treating review references in the proof as locators.
I then compared the applicable decisions, actual findings, relationships, bindings and source evidence with the uses below.
I received no proposer discussion or defense.
This review makes no adoption or completion decision.

### Hypotheses, period and embeddings

The Task uses the total natural logarithm of the measure, including the leading coefficient and all multiplicities.
For the strict records in v35, bounded degree and \(M\le2\) give finitely many coefficient vectors by the elementary symmetric function bounds.
Below \(\log 2\) a strict decrease forces the minimizing degree, unit extreme coefficients up to sign and irreducibility by removal of zero roots and additivity on factors.
Smyth's strict threshold gives reciprocity eventually on a shrinking sequence.
The argument in v92 applies to every sequence in its statement without the record minimum or any degree condition on powers.

The root is a nontorsion unit with inverse in \(O\), and inversion fixes \(\theta=\alpha+\alpha^{-1}\) but moves \(\alpha\).
The quadratic relation gives the direct decomposition over \(\mathbb Z[\theta]\) by independence of \(1,\alpha\) over \(\mathbb Q(\theta)\).
Invariance forces the second coefficient to vanish, giving \(F=\mathbb Q(\theta)\), \(O^+=\mathbb Z[\theta]\) and \(d=2D\).
Thus \(n/2\) is integral and the two nonzero anti-invariant factors give a nonzero \(s\in O^+\).
The determinant of multiplication on this full lattice gives \(e^t=|N_{F/\mathbb Q}s|\), with no maximal-order assumption.
Passing to \(K\) squares that norm, and removing the unit \(\alpha^{-n/2}\) gives the displayed formula for \(2t\).
The remaining factor \(\alpha-\alpha^{-1}\) has nonzero integer norm of absolute value at most \(2^d e^{2\mu}\), since the sum of absolute logarithms over \(K\) is \(2\mu\).

Voutier's bound for this root gives \(a>2d^2/\log^3(3d)\), so \(d^{3/2}\log d=o(a)\).
The varying-degree regime of v81 (15) applies with \(M_0=\kappa=1\) eventually, including at the composite period \(d^2\).
In detail the height of \(\alpha^n\) is \(H_0=a/d\) by embedding multiplicities, even if its field is smaller.
The power basis determinant bound in v81 gives \(\log|\operatorname{disc}K|/d\le\log d+2\mu\), so \(d^{1/2}(1+\log|\operatorname{disc}K|/d)=o(H_0)\).
The height tends to infinity and hence excludes the finite zero and pole sets of each fixed nonzero rational function of one variable eventually.
This verifies the unit and evaluation hypotheses of v54 (3) for \(T-1\), whose two monomials have projective height \(H_0\).
The error \(o(H_0)\) there becomes \(o(a)\) on multiplying by \(d\).
Thus \(\log|N_{K/\mathbb Q}(\alpha^n-1)|=a+o(a)\) and both \(t\) and \(U\) equal \(a/2+o(a)\).

At each \(\tau\) the two extensions send \(\alpha\) to reciprocal values, so the positive parts of their log moduli sum to \(u_\tau\) and \(\sum_\tau u_\tau=\mu\).
This gives the product bound \(n^2 e^{nu_\tau}\) for \(Q(x)\) throughout \(\mathcal S\), which contains both sums by their digit bounds.
The triangle inequality on the two factors gives \(4e^{(n/2+1)u_\tau}\) for \(|\tau s|\).
Consequently \(g_\tau\ge0\), \(H_\tau\ge n^2/2>1\), and summing the logarithms gives (5) with both embeddings of every complex pair.
No lower bound at an individual place or conjugacy between the two extensions is required.

### Divisors, boxes and relative norm fibers

For both maximal orders the degree formula bounds the number of primes above a rational prime by \(d\), including ramified primes.
Thus at most \(d\sqrt d\) prime ideals have norm at most \(\sqrt d\).
For a fixed upper bound on \((\log\mathrm N J)/a\), their exponents cost \(O(d^{3/2}\log d)\) in the log divisor count, since each is \(O(a)\) and \(a\le d^2\) eventually.
The remaining exponent sum is at most \(2\log\mathrm N J/\log d\), so the inequality \(e+1\le 2^e\) gives total log cost \(o(a)\).

In (6) the intervals have length at most \(L_\sigma/(2q_*)\), and even the complex diagonal is strictly shorter than \(L_\sigma/q_*\).
A nonzero difference in one cell of a translate would lie in \(I\) with absolute norm strictly below \(\prod_\sigma L_\sigma/q_*^m\le\mathrm N I\), contradicting inclusion of its principal ideal in \(I\).
The \(m\) real coordinate directions give at most \((5q_*)^m\) cells, also when the volume product is below the ideal norm.
In particular \(\#\mathcal S\le e^{a+o(a)}\) and \(\#\mathcal B\le e^{U+o(a)}\).

Only zero maps to zero under \(Q\).
In a nonempty nonzero fiber, \(q\) is integral and \(x\mathcal O_K\) divides \(q\mathcal O_K\) with the latter of log norm \(2\log|N_{K/\mathbb Q}x|\le2A_0\).
For each possible principal ideal \(I\), the sum of the floor errors is in \([0,d)\), so the reduced product of radii is less than \(e^d\mathrm N I\).
The number of tuples costs \(O(d\log d)\) in the logarithm and the count per tuple is at most \(5^d e^d\).
This proves (1) uniformly in \(q\), including all unit multiples.

### The two conditional estimates

The empty and singleton equations are exactly the binary returns because the additive group of \(O\) has no two-torsion.
In v88 (5), four and three binary colorings give sixteen and eight labels and ranks five and four, respectively, with \(d\log(8n)=o(a)\).
Since \(\mu\le1/10\) eventually and tends to zero, the corresponding errors in the exponents are \(o(a)\).
Given \(W,\mathcal E\) the four valid sign choices are independent and uniform on the support, including the empty support.
The law of \(W\) has already been weighted by their joint success.
The two disjoint pairs consequently give identically distributed independent norms given that word and the returns.
The reduced collision probability is at least \(e^{-t}\) by the sum of squares bound.
For the unreduced law the translate by \(sr\) preserves the sum of squared masses on \(O^+\).
Thus the autocorrelation is largest at zero, and this survives averaging over \(W\) and dividing by the common congruence probability for \(r\in O^+\).

For the first observation with all outside digits, the four negative-coordinate sums fix the singleton entries once \(z_{\{1,2\}}\) is given, and the total then fixes \(z_\varnothing\).
A change \(v\) in the free cell gives the changes \(-v,-v,v\) in the first two singletons and the empty cell.
The product characters therefore give changes \(4v,0\) in \(Y,Z\).
A prescribed \(Y\) fixes all six sums if feasible, and \(Z\) is determined on \(\mathcal E\).
The six random sums are independent before imposing the equations, conditional on this observation.
Conditioning on the second bits bounds each difference mass by its single-word maximum.
The product estimate v88 (8) applies to these six fixed labels under the original label law, even when some cells are empty.
This gives (7) after averaging.

For the second observation \(Z\) is known and \(M\) vanishes outside the observable event \(\mathcal E_0\).
For each fixed \(k\ge1\), raising the maximum mass to the \(k\)-th power and bounding by the sum of the powers gives the joint-copy bound after averaging.
There is one shared word and the three observed colorings are shared.
The \(4+2k\) rows consist of the constant, \(3+k\) singletons and \(k\) distinct pair characters on \(3+k\) signs.
Orthogonality gives full row rank, and translating a basis of columns uniformly gives equal inclusion probabilities since translation acts by row signs.
The fresh signs and the observed ones together have independent uniform labels before conditioning.
Thus v89 (2) bounds each prescribed atom with error \(o_k(a)\), even though all product targets are equal.
The sum over \(\mathcal S\) gives \(\mathbb E M^k\le e^{-(3+2k)a+o_k(a)}\).
Using \(\Pr(\mathcal E_0)=e^{-4a+o(a)}\) in the conditional power inequality gives \(4(1-1/k)+(3+2k)/k=6-1/k\).
Taking the normalized upper limit for each fixed \(k\) before sending \(k\) to infinity gives (7) without uniformity in \(k\).

On the returns either full observation fixes \(Z\), so each \(r\) leaves at most \(e^{o(a)}\) choices for \(Y\) by (1).
This gives (8) and summing over the box yields \(\Pr(C,\mathcal E)\le e^{-6a+U+o(a)}\).
The collision lower bound gives the matching exponent \(-5a-t\).
For each observation of positive conditional weight, multiplication by that weight cancels the observation-specific denominator in the posterior maximum.
Observations with zero conditional weight have zero joint masses in (8).
Consequently division by \(\Pr(C,\mathcal E)\) gives (3), and taking a coarser observation can only decrease this average by convexity of the maximum.
This is an average under the conditional law, with no bound asserted at every individual observation.
The same reasoning bounds the largest atom with no observation, while the reciprocal box count bounds it below.
This proves (2) and the two support bounds without using sharpness of the polynomial tests.

### Polynomial spaces and the matching rate

Since \(V/D\to\infty\), the modulus-one prime count on \((x,2x]\) for \(x=2e^{V/D}\) has main term at least \(x/\log(2x)\) and error \(O(x/\log^2 x)\).
The strict lower bound on \(p\) rules out equal coefficient vectors modulo \(p\) at distinct box points by \(p^D>2^D e^V\).
Here division of a congruent difference by \(p\) stays in \(O^+\), irrespective of splitting.
Products of the \(D\) singleton polynomials over \(\mathbb F_p\) have degree at most \(L=D(p-1)\) and give full row rank on any subset.
An integer minor nonzero modulo \(p\) remains nonzero over \(\mathbb C\), and the invertible embedding matrix preserves this degree filtration.

The zero space and nonzero constants give no witnesses.
For each exceptional point one rational basis coordinate can be normalized to one, leaving at most \(h-1\) shared rational parameters.
At actual degree \(l\) the leading coefficient survives every embedding and higher coefficients vanish at the chosen parameters.
In reducing a power \(i\le L\), each substitution lowers the exponent by at least one, spending one leading factor and introducing one affine factor.
The unused factors give parameter degree at most \(L\) per embedding, including \(i<l\).
The row scaling is nonzero pointwise and does not require the witness coefficients to survive reduction modulo \(p\).
Thus the rank per group is at most \(l^D\binom{DL+h-1}{h-1}\).
Summing over the coordinates and degrees gives the stated factor \(h b^{D+1}\) times the binomial.
Using \(\log(DL+h)\le V/D+O(\log d)\), \(h\le D\) and \(d\log b=o(a)\) bounds its total log count by \((h-1)U/D+o(a)\).
The count is uniform over spaces chosen from the observation and includes every possible witness, so (3) gives the upper bound in (4) and the stated fixed-margin consequence.

For fixed \(0<\delta<1/2\), \(T_0\to\infty\) and the logarithmic subdivision cost is at most \(U-\delta a+D\log3+D\mu\).
This is strictly below the log support size eventually, yielding a nonzero same-cell difference \(x\) with the stated \(\sqrt2\) diagonal allowance.
The trace powers after \(e_0=1\) are triangular with leading coefficient one in the power basis, using the separate initial polynomial \(\theta^2-2\).
Multiplication by \(x\) preserves independence, and \(2\sqrt2 e^{(j-D)u_\tau}\le3\) gives the required bound on each translated direction.
Integral combinations in the given range stay in the box since \(h-1\le D\).
Their log count is at least \((h-1)(U-\delta a)/D-O(D\log D)\), also for the empty family at \(h=1\).
Distinct rational cosets give disjoint translates inside the doubled box, whose log count increases in the upper estimate by only \(D\log2\).
The most probable coset therefore gives the lower bound with loss at most \(\delta a+o(a)\), uniformly through \(h=D\).
Its test has dimension \(h\) and degree one since the only nonconstant generator is \(T-c\), and its zero condition is exactly \(r-c\in L_0\).
The coset can be chosen from the law before observing a sample.
Taking the normalized lower limit first and then \(\delta\downarrow0\) gives the matching rate for fixed tests.

### Consequences for actual residuals

For a list chosen from the prescribed information, multiplying (3) by the maximum list length bounds its success probability.
For a coset of an ideal of log norm at least \(v\), (6) bounds the log count by \(\max(0,V-v)+D\log5\).
Combining this with (3) gives \(-\min(v,U)+o(a)\) in the log probability.
Each order class lies in a coset of \(s\mathcal O_F\), whose log ideal norm is \(t\), and there are at most \(e^t\) order classes in the support.
This proves the support exponent \(a/2\) modulo \(sO^+\) without identifying the two quotients.
The sum ideal contains both \(R\) and \(s\), so the divisor count for \(s\mathcal O_F\) permits the claimed union bound.

For the small absolute norm event, zero costs \(e^{-U+o(a)}\).
Each nonzero integral norm has modulus at least one, giving \(\sum j_\tau\le V\) and log tuple count \(O(D\log(1+V))=o(a)\).
The floor errors increase the product of the actual moduli by at most \(e^D\) in the reduced box.
Equations (6) and (2) give log probability at most \(-U+\max(0,U-\delta a)+o(a)\), including \(\delta\ge1/2\).

Fixing the common class and the residual class leaves log counts at most \(a-t+o(a)\) for \(Q(Z)\) and \(\max(0,U-t)+o(a)=o(a)\) for \(R\).
The lifted values determine \(Q(Y)=Q(Z)+sR\), so (1) costs only \(o(a)\) more in the logarithm for the pair \((Y,Z)\).
Applying v89 (10) to the seven distinct characters bounds the unconditional probability of the returns with a prescribed pair by \(e^{-7a+o(a)}\).
After normalization the bound per pair of classes has exponent \(U-7a+5a+t=-a\), up to \(o(a)\).
The upper count \(e^{2t}\) matches the resulting lower rate.

The empty and singleton equations kill the constant and single-indicator terms in each product expansion, leaving \(Y,Z\in4O\).
Thus \(sR\in16O^+\) and the inverse image subgroup contains \(16O^+\), giving the index bound \(16^D\).
The pair exchange preserves both conditioning events, and injectivity at each real embedding leaves exactly the zero atom outside the two strict signs.
A list of size at most \(e^{(1/2-\delta)a}\) selected from allowed information has success probability at most \(e^{-\delta a+o(a)}\), incompatible with the proposed event of probability \(e^{-o(a)}\).
The argument supplies no such list or event.

### Source completeness and limits

I found no unresolved source or applicability issue for these uses.
I reproduced the reviewed prefix digests of v35, v54, v69, v81, v88 and v89 from the respective first 438, 609, 815, 378, 336 and 323 lines.
For v67 the first 633 lines excluding the added discriminant attribution at line 605 reproduce R2011's digest.
For v68 the first 358 lines excluding the added attributions at lines 277–278 reproduce R2010's digest.
Neither addition alters a step used here.
I used prior independent findings only for the unchanged inputs indicated below.

For v88 (8) the six cell maxima cannot increase when sites are added, so v69 (12) applies with full retention and the unused functions equal to one.
The one-site exclusive multiplier is bounded above by the product of the independent multipliers, preserving the marginals.
Each individual retention probability is \(1/16\) in v68 (1).
For v89 (2) the nonnegative characteristic factors allow the same bound at every target.
Convexity averages the exponential over column bases and each nonsingular integer basis map preserves product Haar probability by surjectivity.
The v68 integral parameter is the reciprocal of the row count.
Replication at fixed polynomial and row count precedes variation of the inputs, so no uniform initial cutoff is needed.
I relied on the prior Gaussian and Gram estimates at their reviewed scope.

For (15) of v81 I accept the relative Jacobian inequality (J) at the recorded statement and applicability scope for revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
I compared the retained declaration, definitions and invocation with the one-variable use in v54.
Taking both fields equal to \(K\) gives relative degree one and zero relative charge.
The constant rate \(1/2\) works for every fixed source function of the rate by the field cost bound above.
Each fixed rational expression evaluates with the required eventual laws and height \(O(H_0)\).
The tuples \(T,T-1\) in the basis \(d\log T\) give determinants \(1,T/(T-1)\).
The first gives zero local contribution and the second controls the positive logarithmic loss at infinity with the indicated multiplicities.
The eventual estimate allows all place selections after fixing the list and tolerance, excluding a violating subsequence by the ultrafilter argument in v54.
The external comparison concerns the final SharpHigherABC theorem invoking this declaration and supplies no separate challenge comparison for (J).
I performed no Lean replay or audit of its transitive proof.

I used the retained primary-source checks for Smyth, Voutier, Kedlaya and Sutherland at the scopes below.
The prime degree sum follows also by taking the norm of the ideal of a rational prime, so no scalar action by arbitrary lifts on a prime-power quotient is needed.
The interpolation formula is classical attribution and the finite-field product is verified directly.
I did not independently re-audit the external proofs, the unrelated parts of earlier Claims or the full chain for Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate statement](../../claims/Yin_C_G0933_v92.md#statement) | Sequence, orders, law, both information sets, (1)–(4), all parameter ranges, witness timing, support and uniformity. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v92.md#origin) | Opening mathematical assertions, relation to the residual question and extension to both observation classes and all signatures. |
| [Finding](#finding) | [Period](../../claims/Yin_C_G0933_v92.md#proof) | Involution, fixed order, determinant, (15) of v81, normalization, conjugate pairs and (5). |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0933_v92.md#fibers) | Maximal-order divisors, translated grid (6), generators including unit multiples and the zero and empty fibers in (1). |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G0933_v92.md#conditioning) | Collision, maximum at zero, six cells, common-word copies, (7)–(8), limits, normalization and coarsening in (2)–(3). |
| [Finding](#finding) | [Spaces](../../claims/Yin_C_G0933_v92.md#spaces) | Strict prime interval, rank, charts, reduction at actual degree, parameter count and upper bound in (4). |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0933_v92.md#sharpness) | Subdivision, trace basis, integral translations, rational cosets and lower rate for predetermined linear tests through both endpoints. |
| [Finding](#finding) | [Restrictions](../../claims/Yin_C_G0933_v92.md#restrictions) | Lists, cosets, both tails, single and joint class counts, exact congruence, signs and the proposed sufficient contradiction. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted question, normalization and separate key-step and full-chain obligations. |
| [Finding](#finding) | [Active scope](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | The colored returns part of the individual assignment only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithm for every nonzero integer polynomial and both alternatives, without a completion finding. |
| [Finding](#finding) | [Residual question](../../ledger/Yin_L_G0466_v1.md#residual) | Fixed mathematical setup, pairs, collision and cell variation as provenance, with the estimates checked in v92. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases in (9), bounded-degree attainment, irreducibility and eventual reciprocity only. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record argument and its evidence. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent verification of the strict-record reduction and Smyth threshold. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold on a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Smyth evidence](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Recorded full inspection and the unused endpoint qualification. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Author manuscript pp. 1, 3–4, Corollary 2 for a nonzero nontorsion root of degree at least two, at statement scope. |
| [Finding](#finding) | [Ideal facts](../../claims/Yin_C_G0933_v67.md#sources) | Sut21d Corollary 3.13, Sut21e Corollary 5.27 and Theorem 5.35, Sut21c Propositions 6.7 and 6.12, Theorem 6.10 and Remark 6.13 for number fields. |
| [Finding](#finding) | [Bins](../../claims/Yin_C_G0933_v67.md#bins) | Floor errors, divisibility direction and complex diagonal in (9)–(10), with the translated form checked in v92. |
| [Finding](#finding) | [Ideal input decision](../../claims/Yin_C_G0933_v67.md#decision-primes-on-joint-returns-at-powers) | Selection of the bin count and lecture statements only. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent checks of the grid and maximal-order facts, including the degree formula via ideal norms. |
| [Finding](#finding) | [Degree qualification](../literature/Sut21e/readme.md#quotient) | Lecture 5 p. 11, exclusion of the arbitrary-lift explanation for ramified primes. |
| [Finding](#finding) | [Period range](../../claims/Yin_C_G0933_v81.md#periods) | Nontorsion units in the varying-degree regime and the full order quotient. |
| [Finding](#finding) | [Lattice index](../../claims/Yin_C_G0933_v81.md#reduction) | Determinant on either full lattice, with the Sut21c pp. 7–8 index calculation. |
| [Finding](#finding) | [Period size](../../claims/Yin_C_G0933_v81.md#cost) | Equation (15) for the total log norm at the square period and the field cost bound. |
| [Finding](#finding) | [Period decision](../../claims/Yin_C_G0933_v81.md#decision-products-on-a-cube) | Selection of the period-size estimate and relative Jacobian source. |
| [Finding](#finding) | [R2027](Yin_R_G2027_v1.md#finding) | Independent period, determinant and rank-one unit verification, retaining the source limits on (J). |
| [Finding](#finding) | [Unit estimate](../../claims/Yin_C_G0933_v54.md#statement) | Equation (3) for one unit in the original field with target \(T-1\). |
| [Finding](#finding) | [Place selection](../../claims/Yin_C_G0933_v54.md#proof) | Evaluation laws, logarithmic differential basis, fixed list, maxima and ultrafilter passage in (6). |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0933_v54.md#single) | Archimedean logarithmic derivative estimate (8) for the linear target. |
| [Finding](#finding) | [Monomial height](../../claims/Yin_C_G0933_v54.md#multiplicities) | Two support terms, mean archimedean loss and conversion to total norm. |
| [Finding](#finding) | [Unit decision](../../claims/Yin_C_G0933_v54.md#decision-fixed-laurent-targets-at-units) | Adopted argument for (3) and source scope of the Jacobian inequality. |
| [Finding](#finding) | [R1993](Yin_R_G1993_v1.md#finding) | Independent checks of (J), its evaluation hypotheses and the archimedean estimate. |
| [Finding](#finding) | [Jacobian edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and distinction between the challenge and theorem. |
| [Finding](#finding) | [Jacobian statement](../literature/Ope26u/Yin_U001.md#jacobian) | Equal fields, unbounded absolute degree, height scale, nonzero determinants and order of quantifiers. |
| [Finding](#finding) | [Conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Absolute height, weights, step, differential and single penalty for the selected tuple. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Accepted statement and applicability only, without separate challenge comparison or local replay. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded external comparison for the solution of Theorem B only. |
| [Finding](#finding) | [Theorem entry](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, declaration and immediate proof term. |
| [Finding](#finding) | [Quantifiers](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost and place selection after the eventual condition. |
| [Finding](#finding) | [Evaluation](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four evaluation laws and the local penalty. |
| [Finding](#finding) | [Differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, normalization of the logarithmic differential. |
| [Finding](#finding) | [Heights](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 31–47, degree in the generated field and adjoining one. |
| [Finding](#finding) | [Places](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, absolute values, degrees and weights. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge for the identity extension. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, logarithm divided by the absolute degree. |
| [Finding](#finding) | [Theorem B](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, actual invocation of the relative Jacobian theorem. |
| [Finding](#finding) | [Cell experiment](../../claims/Yin_C_G0933_v88.md#statement) | Monic irreducible setting, uniform labels, binary differences and constants in (2). |
| [Finding](#finding) | [Binary returns](../../claims/Yin_C_G0933_v88.md#color) | Equation (5) with four and three binary colorings and the tilted law of the common word. |
| [Finding](#finding) | [Cell probabilities](../../claims/Yin_C_G0933_v88.md#cells) | Equation (8) for six specified labels among sixteen before conditioning on successes. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0933_v88.md#interpolation) | Norm separation, singleton products, integer minor and embedding coordinates, rescaled over the fixed field. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0933_v88.md#elimination) | Deterministic rational parameter count (7), with the new box and degree scale checked separately. |
| [Finding](#finding) | [Rates](../../claims/Yin_C_G0933_v88.md#asymptotics) | Modulus-one prime interval and the logarithmic estimate for the binomial cost. |
| [Finding](#finding) | [Cell decision](../../claims/Yin_C_G0933_v88.md#decision-parameter-count-and-joint-colorings) | Selected color, interpolation and elimination inputs. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Independent verification of (5), (7)–(9), the tilted law, original numerical statements and interpolation attribution. |
| [Finding](#finding) | [Prime interval](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, printed p. 3, modulus one with error exponent two, at statement scope without an effective threshold. |
| [Finding](#finding) | [Interpolation attribution](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2) for the classical formula only. |
| [Finding](#finding) | [Sign atoms](../../claims/Yin_C_G0933_v89.md#statement) | Basis marginals (1) and finite all-target bound (2) for each fixed number of rows. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0933_v89.md#products) | Equation (5), support restriction, signs and the empty and singleton equations. |
| [Finding](#finding) | [Basis argument](../../claims/Yin_C_G0933_v89.md#basis) | Characteristic factors, convexity, Haar pushforward, integral parameter and disjoint replication. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0933_v89.md#moments) | Orthogonality and transitive action for every distinct set of rows used here. |
| [Finding](#finding) | [Common word](../../claims/Yin_C_G0933_v89.md#test) | Conditional independence with replacement and (10) for two product targets and five zeros. |
| [Finding](#finding) | [Sign decision](../../claims/Yin_C_G0933_v89.md#decision-rank-of-the-observations) | Selected finite atom, character and sampling arguments. |
| [Finding](#finding) | [R2038](Yin_R_G2038_v1.md#finding) | Independent review of the fixed-input limit, arbitrary targets, valid signs and (10) for distinct products, specialized here to seven rows. |
| [Finding](#finding) | [Retention](../../claims/Yin_C_G0933_v68.md#statement) | Equation (1) on an interval with retention probability one sixteenth. |
| [Finding](#finding) | [Gaussian majorant](../../claims/Yin_C_G0933_v68.md#proof) | Retained central term and factor of the integral parameter in (8). |
| [Finding](#finding) | [Integral limit](../../claims/Yin_C_G0933_v68.md#integrals) | Equation (11) at fixed polynomial and positive parameter, with absolute error constants. |
| [Finding](#finding) | [Binary amplitude](../../claims/Yin_C_G0933_v68.md#random) | Single-bit maxima, averaging over thinning and removal of the initial cost by replication. |
| [Finding](#finding) | [Retention decision](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Selection of the integral and expected maximum estimates. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent coverage of the Gram limit, omitted updates, Gaussian tails and replication. |
| [Finding](#finding) | [Exclusive labels](../../claims/Yin_C_G0933_v69.md#colors) | One-site comparison in (12) for nonnegative decreasing functions under full retention. |
| [Finding](#finding) | [Color decision](../../claims/Yin_C_G0933_v69.md#decision-first-digit-cubic-error) | Selection of the disjoint color comparison. |
| [Finding](#finding) | [R2013](Yin_R_G2013_v1.md#finding) | Independent coverage of (12) with exclusive assignments and preserved marginal laws. |
