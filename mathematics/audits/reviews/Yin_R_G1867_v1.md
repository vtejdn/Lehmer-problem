---
author: Yin
---

# Independent review of short moment relations at dyadic primes

<a id="finding"></a>
## Finding on the complete fixed argument

At 2026-12-15T12:18 UTC I found [C933 v21](../../claims/Yin_C_G0933_v21.md#statement) supported throughout its stated scope, with the equal-field triple inequality of Ope26u accepted at the recorded external scope.
The two arithmetic examples rule out deducing a short solution with nonzero value from exponentially few rows and multiplicative independence alone.
Neither example tests the proposed full-cube assertion at arbitrarily small measure with \(0<\delta<\rho\).
The assertion and both alternatives of the unrestricted Lehmer problem remain undecided here.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development discussion or author defense.
I received the fixed locator, digest, assignment and Task context.
Before inspecting the candidate I verified SHA-256 `F92ABE96CF3AA55A1C89AA2C4581AB81C878CCF301AB8012D6D19A57C719E654` for the working file of 33,596 bytes, lines 1–546 before any decision append.
I read the applicable rules and selected Task materials, then the candidate, mathematical dependencies and relevant source passages.
I formed my first findings before consulting prior project verdicts and comparing their bindings with the inputs below.
I found no local erratum file.
This finding covers the mathematics and source uses of that revision, without a Claim assessment or Task completion decision.

### Observation, ideal weights and independence

The reciprocal perturbations are \(X^gJ(X+X^{-1})\) with \(\deg J<g\).
The \(N/4\) distinct inverse pairs at dyadic \(N\ge4\) give that many distinct traces, with a rational monic vanishing polynomial by Galois invariance.
This gives rank \(\min(g,N/4)\) by division, agreeing with C910 v16 at zero prefix.
Once \(N/2>d\), a difference of degree at most \(d\) vanishing at a primitive root is zero.
The argument retains the entire polynomial and actual ideals.

For fixed \(P\), C933 v2 applies with \(\kappa=1\) at every \(t\ge d^2\) in the limit.
The unit triple has orders \(0,0,v(1-x)\), with \(x\) the twisted power, so the normalized radical counts each relevant ideal once.
The equal-field input has no exceptional triple polynomial to avoid, no relative ramification charge and a constant uniform in the enlarged field.
I checked the passage through the twist and divisor estimates in v2.
In its notation \(\kappa=1\) gives \(\rho=1/2\), so the field cost is \(O_\varepsilon(t^{3/16}(1+\log t+\mu))\), negligible against \(\varphi(t)h\) at fixed positive \(h\).
The excess degrees are \(o(\varphi(t))\), the divisor errors are \(t^{o(1)}\), and the lower limit precedes sending \(\varepsilon\) to zero.
The inequality \(\mathbf1_{v=1}\ge2-v\) for \(v\ge1\) and removal of primes over divisors of \(t\) at normalized cost at most \(\log t\) give the simple primitive weight.
Multiplication by \(d\) gives \(W_t^*\sim\mu\varphi(t)\), including nondyadic \(t\).
A primitive ideal for the largest index in a finite relation therefore detects just its exponent, proving independence on the stated tail.

At dyadic order, odd characteristic and \(\bar\alpha^{N/2}=-1\) are equivalent here to order \(N\).
The complementary factor \(1-\alpha^{N/2}\) is a local unit, giving equality of the valuations used in (10).
Off the discriminant the conductor qualification in Sut21c permits Dedekind–Kummer without assuming a global power basis for \(\mathcal O_K\).
The finitely many ramified ideals have fixed orders, so eventually the smaller selection has weight \(W_N^*\).
The larger one lies between that weight and the log principal norm bounded by \(\mu N/2+d\log 2\).
This gives (1) for both selections, counting separate ideals even above one prime.

### Moments, colors and the size of the value

At each completion the derivative of \(X^{q-1}-1\) is a unit at every nonzero residue root.
Since \(2j\ge j+1\), the successive linear corrections are exact modulo \(\mathfrak m^{j+1}\) and unique at that precision.
Completeness and uniqueness give the multiplicative lifts.
In one color their product is constant, and each squarefree monomial in the remaining increments has exactly the corresponding inclusion sum as coefficient after removing that constant.
All degrees below \(r\) vanish, including the constant term.
For higher degrees the valuation is at least \(r\), also at ramified ideals.
Coprimality and the principal norm formula give the lower estimate in (3) for nonzero values.
The embeddingwise triangle bound contributes \(d\log\|c\|_1\) and one \(A(U_i)\) per index, including the correct multiplicities for elements of a subfield.

Under independent inclusion with probability \(\rho\), each tested subset has probability at least \(e^{-kH(\rho)}\).
For arbitrary lifts the product of residue group sizes is at most \(e^{W_N}\).
For binomial lifts inversion preserves each prime selection and gives a common multiplier \(z^{(N/2)|S|-w(S)}\) with at most \(N\) choices.
For fixed multiplier one free coordinate suffices on an exchanged pair.
At a fixed ideal inversion moves \(\bar\alpha\) because \(N>2\), and ratios of solutions are fixed by the induced nontrivial automorphism.
The proper fixed field has size at most \(\sqrt q\), giving (4) over all orbits.
No distribution hypothesis enters.
As \(W_N/k\to\mu/(2\delta)\) and \(\log N=o(k)\), the two strict entropy thresholds give exponentially small row ratios.
The fiber loss \(R\log_2(m_{\mathcal B}+1)=o(m_{\mathcal B})\) gives the stated ternary count by an injective subtraction within one fiber.

Summing the moments across colors removes every term indexed by fewer than \(r\) indices before collecting equal powers.
All remaining weights are at least \(D_r\).
If \(D_{\mathcal B}<D_r\) the polynomial is zero, and otherwise removal of \(X^{D_r}\) preserves the coefficient norm and the absolute norm at the unit.
The full sum of \(2^{|S|}\) is \(3^k\), proving (6).
The floors give \(rW_N/k^2\to\mu\rho/(2\delta)\) and \(D_r/k^2\to\rho^2/2\).
The full degree cost tends after division by \(k^2\) to \(\mu(1-\rho^2)/2\), while the cutoff costs at most \(\mu a\) even before subtracting \(D_r\).
This verifies (11)–(12) uniformly in the vector at fixed parameters.
Vanishing at the root permits a nonzero polynomial multiple of \(P\).

### The two arithmetic tests

I checked the negative completion through C905 v2 and C345 v131.
Write \(f=X^3-X-1\), \(g=X^3f(1/X)\) and \(F_n=X^nf-g\) as in C905 v2.
The cubic \(f\) has one exterior zero and two interior zeros.
Strict Rouché comparison of \(X^nf-tg\) with \(X^nf\) for \(0<t<1\) and continuity at one allow at most one exterior zero of \(F_n\), counted with multiplicity.
The derivative \(7-n\) at one and \(F_n(\theta)>0\) give that zero, and anti-reciprocity gives its inverse.
They must lie in a single monic unit factor, with any others cyclotomic by Kronecker.
I reproduced the three eliminants by integer polynomial multiplication and checked the remainders of \(X^j f-g\) over one period for each possible order above one.
The only zero classes are \(1,2,4,6\) modulo \(3,5,12,30\), respectively.
The progression gives \(2,3,8,8\), and division removes exactly the simple root at one.
The sign of \(F_{n+1}(\beta_n)\) and \(f(\beta_n)=\beta_n^{-n}g(\beta_n)\) give strict increase to \(\theta\).
If distinct conjugates had equal positive powers, a splitting-field automorphism taking the first to \(\beta_n\) would take the second to a distinct root of modulus \(\beta_n>1\).
This contradicts uniqueness of the exterior root.
This verifies the all-power hypothesis for every member, including \(n=8\).

At \(\rho=3/20\) the entropy identity follows by combining the logarithms of \(3/20\) and \(17/20\).
Exact integer arithmetic gave \(B=22335487070931092632779\) and floors \(2,6\) in (13).
I checked the degree-ten quotient by multiplication by \(X-1\), matched it to Leh33, and obtained \(P(1)=-1\) and \(1000^{10}P(1177/1000)=17933211789685458105755794649\).
Thus the first comparison applies to \(\beta_8\), and the second applies to all \(\beta_n<\theta<4/3\).
They yield (5) with factors \(19/625\) and \(7/125\) multiplying \(\log(B/C)\), respectively.
In (7) the margin \(\rho-\delta(1-\rho^2)=71/50000\) is positive only with the indicated low-degree gain in this estimate.
In (8) the excess over the mean is \(k^2/100-(b/2+1/4)k\).
The variance \(\sum i^2/4=O_b(k^3)\) therefore leaves an excluded fraction \(O_b(1/k)\).
The margins \(\rho-2\delta a=11/2500\) and \(\rho/(2\delta)-a=11/1400\) give the second positive coefficient.
Half the respective leading coefficient works for either prime selection and each fixed shift, with the onset allowed to depend on \(P,b\).
Independence is available by taking \(b\ge b_0(P)\).
The degree is fixed before \(N\) increases, and (8) concerns the retained columns only.

### Equality cases and scope of the criterion

The first nonzero inclusion sum on a smallest \(J\) forces signed mass \((-1)^{s-|D|}a_J\) on every trace \(D\subseteq J\).
Hence support is at least \(2^s\) and total variation at least \(2^s|a_J|\).
Either stated equality forces \(s=r\) and a single point per trace.
Only equality in volume forces \(|a_J|=1\).
Testing an outside bit times the absent-bit indicators off \(A\subseteq J\) uses degree \(1+r-|A|<r\) for \(|A|\ge2\).
It annihilates each higher multilinear coefficient, so each Boolean coordinate is constant, a bit or its complement.
This also covers \(r=1\) and \(r=k\).
The disjoint coordinate sets make the signed product formula valid.
A bit flip preserves color, so cancelling local units makes each difference divisible by every selected ideal.
For nonzero value the separate difference norms cost at most \(d\log2\) each plus the heights on disjoint indices, giving (9) independently of the common multiplier.
I checked the GKKK20 preprint directly.
Lemma 3 concerns unitrades and Lemma 4 concerns minimum volume of trades with the signed multiplicity convention of (1)–(2).
The local proof handles support equality separately and uses no unproved assertion about larger trades.

For \(\ell_i+\alpha^i\) the small logarithmic cost is a growth condition on the integer shifts.
The stated maximum condition suffices since \(k\sim\delta N\), while the moment argument separately requires nonzero lifts and local invertibility.
For rational prime lifts the cost is \(d\sum_i\log U_i\).
In (3) the coefficient cost of a short vector is \(o_P(k^2)\).
A leading bound \(C\mu k^2\) therefore contradicts nonvanishing along a short sequence when \(2C\delta<\rho\), and (9) gives the analogous exclusion without a coefficient bound at equality of support or volume.
For pure powers a nonempty selection fixes the weight modulo \(N\) within each color.
There are at most \((\delta/2+o(1))k\) distinct weights, so for \(\delta/2<\rho\) rational interpolation isolates each weight by a polynomial of degree below \(r\).
Multilinear reduction preserves that bound and forces zero for every solution.

With the rule and threshold fixed, failure is equivalent to the existence of one admissible \(P\) with \(0<\mu<\varepsilon\) and a positive \(\xi\) excluding nonzero values for all sufficiently large dyadic \(N\), all allowed tuples and all solutions within the stated \(\xi k^2\) logarithmic budget.
Such exclusion precludes every short sequence with nonzero values for that \(P\).
Conversely, if no such exclusion holds for a given \(P\), increasing conductors with budgets \(k^2/j\) give the required sequence for it.
Under the uniform height condition and \(\delta<\rho\), (3) makes the assertion equivalent to absence of \(P\) in the interval.
If the interval contains no admissible measure, the assertion holds vacuously.
A single failure at a fixed threshold does not give arbitrarily small positive measures.
Row-space separation over \(K\) would yield a rational kernel witness by scalar extension, hence an integer one after clearing denominators, with no bound of the required size.

For \(0<m(f)<\min(\varepsilon,\log 2,\log\theta)\) in the unrestricted contract, multiplicativity and the bounds on both extreme coefficients after removing zero roots yield a positive-measure monic unit factor up to sign.
Constants and nontrivial content already cost at least \(\log2\) when they contribute positively.
In the norm descent the extensions of each embedding of \(\mathbb Q(x^n)\) have common modulus on \(x\).
Thus for the relative norm \(y\) the log measure is divided by \([\mathbb Q(x^n):\mathbb Q(y)]\), stays positive and the degree strictly drops.
Smyth applies at the final unit, and inversion has no fixed root there.
This checks the return to unrestricted polynomials for a sufficiently small absolute threshold.
The examples have \(\delta>\rho\) and \(\mu\ge\log\beta_8>0\).

### Evidence limits

The reviewed prefixes of C933 v2 and v14 and C910 v16 match the digests in R1812, R1857 and R1668 respectively.
The Ope26u unit also matches R1812.
I used the recorded source inspection and external acceptance for the equal-field theorem at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
I neither replayed kernels nor audited its transitive proof.
R1123 covers the exact arithmetic family.
R0515 is a self-review, and I checked the descent directly in addition to consulting R1857.
I used the classical source statements at applicability depth and checked the direct local arguments, without auditing the cited papers in full or the earlier references of GKKK20.
The exact calculations above check the finite identities only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0933_v21.md#provenance) | One-root setting and distinction from trace products. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v21.md#statement) | Full hypotheses, both prime selections, normalizations, moments, (1)–(3), row and solution counts. |
| [Finding](#finding) | [Binomial lifts](../../claims/Yin_C_G0933_v21.md#binomials) | Index range, tail independence and (4)–(6), including zero shift. |
| [Finding](#finding) | [Examples and trade bounds](../../claims/Yin_C_G0933_v21.md#examples) | Both fixed tests, quantifiers, coefficient lower bounds and (9). |
| [Finding](#finding) | [Prime weights](../../claims/Yin_C_G0933_v21.md#proof) | Orders, valuations, (10), ramification, norms, both weights and independence. |
| [Finding](#finding) | [Local expansion](../../claims/Yin_C_G0933_v21.md#local) | Lifting, multiplicativity, cancellation, simultaneous divisibility and both sides of (3). |
| [Finding](#finding) | [Colors](../../claims/Yin_C_G0933_v21.md#colors) | Inversion, exchanged and fixed ideals, entropy thresholds and ternary count. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0933_v21.md#degree) | Cancellation before evaluation, norm of the unit, coefficient length, floors and (11)–(12). |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0933_v21.md#arithmetic) | Family hypotheses, power degrees, entropy identity and both exact quotients in (13). |
| [Finding](#finding) | [Full cube](../../claims/Yin_C_G0933_v21.md#full) | Degree-ten signs, threshold and strict margin in (11). |
| [Finding](#finding) | [Restricted cube](../../claims/Yin_C_G0933_v21.md#density) | Cubic bound, threshold, variance, retained fraction, margin in (12) and order of limits. |
| [Finding](#finding) | [Trades](../../claims/Yin_C_G0933_v21.md#trades) | Support, volume, multiplicities, both equality cases, factorization and (9). |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0933_v21.md#criterion) | All lift comparisons, interpolation, uniformity, negation, vacuity and full polynomial reduction. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v21.md#limits) | Arithmetic obstructions, row space, comparison scope and external reliance. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree and power hypotheses. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational coordinates and reciprocal perturbations. |
| [Finding](#finding) | [Exact rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with no prefix and one primitive orbit, value only. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of (2) and R1668. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the trace kernel and exact rank. |
| [Finding](#finding) | [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) | Equation (1) for every sufficiently large index at fixed \(P\), including the exact simple weight. |
| [Finding](#finding) | [Unit inequality](../../claims/Yin_C_G0933_v2.md#inputs) | Equation (3), uniform field constant and relative degree one. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0933_v2.md#size) | Main scale and cyclotomic length errors for the specialization. |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0933_v2.md#twists) | Enlarged field, integral lattice, degree, radical descent and bad primes. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Loss on the remaining factors, field cost and order of limits. |
| [Finding](#finding) | [Simple weight](../../claims/Yin_C_G0933_v2.md#simple) | Exact orders, simple valuation inequality, excluded characteristics and ideal count. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G0933_v2.md#limits) | Index restriction and distinction from a positive gap. |
| [Finding](#finding) | [Weight decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selection of (1), the external premise and R1812. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent proof coverage and primary-source checks for the triple inequality at the recorded limits. |
| [Finding](#finding) | [Ope26u](../literature/Ope26u/Yin_U001.md#equal-field) | Relative Theorem B with equal fields, triple, constant exceptional polynomial and field cost. |
| [Finding](#finding) | [Triple convention](../literature/Ope26u/Yin_U001.md#normalization) | Absolute height, one normalized log norm per ideal and integral unit triple. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded checks, solution versus specification, scope of acceptance and replay limits. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Fixed family 383 revision for the source unit. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 in the scale estimate of v2. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, absolute height, field extension, complex multiplicity and measure-one case. |
| [Finding](#finding) | [Smy08 scope](../literature/Smy08/Yin_U001.md#smy08-u001) | Kronecker for monic factors on the circle, excluding the unrelated resultant issue. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization, degree, integrality and irreducibility. |
| [Finding](#finding) | [Sut21c unit](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Monogenic scope of the earlier theorem inspection. |
| [Finding](#finding) | [Sut21c, p. 4](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 on principal ideals and multiplicativity. |
| [Finding](#finding) | [Sut21c, p. 5](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 on residue degrees and ideal norms. |
| [Finding](#finding) | [Sut21c, p. 7](../../literature/pdf/Sut21c.pdf#page=7) | Section 6.4 and positive generator of the absolute norm. |
| [Finding](#finding) | [Sut21c, p. 9](../../literature/pdf/Sut21c.pdf#page=9) | Theorem 6.14, exponents in the Dedekind–Kummer factorization. |
| [Finding](#finding) | [Sut21c, p. 14](../../literature/pdf/Sut21c.pdf#page=14) | Corollary 6.33 and Remark 6.36 off the polynomial discriminant. |
| [Finding](#finding) | [Con26e](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 on p. 18 at a unit derivative, for attribution. |
| [Finding](#finding) | [C905 v2](../../claims/Yin_C_G0905_v2.md#statement) | Only the entire reciprocal family, progression, degrees, exterior roots, measures and limit. |
| [Finding](#finding) | [Family proof](../../claims/Yin_C_G0905_v2.md#family) | Irreducibility, quotient at one, root count and degree-ten endpoint. |
| [Finding](#finding) | [Family decision](../../claims/Yin_C_G0905_v2.md#decision-primitive-profile) | Selection of the arithmetic input with R1123. |
| [Finding](#finding) | [R1123](Yin_R_G1123_v1.md#finding) | Independent coverage of the family and conductor exclusions only. |
| [Finding](#finding) | [Negative completions](../../claims/Yin_C_G0345_v131.md#minus) | Root location and count, monotonicity, limit and quotient at eight. |
| [Finding](#finding) | [Torsion test](../../claims/Yin_C_G0345_v131.md#torsion) | Primitive substitutions, three eliminants and four exclusions. |
| [Finding](#finding) | [Completion family decision](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Selection of the two arithmetic sections with R0562 v131. |
| [Finding](#finding) | [R0562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent checks of the root count, torsion and quotient. |
| [Finding](#finding) | [Pisot cubic](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Only the cubic discriminant, root moduli and upper bound. |
| [Finding](#finding) | [R0510](Yin_R_G0510_v1.md#current-salem-delay-finding) | Self-review of the cubic calculation only. |
| [Finding](#finding) | [Earlier progression](../../claims/Yin_C_G0904_v122.md#examples) | Identification for \(h\ge1\) only. |
| [Finding](#finding) | [R0562 v1775](Yin_R_G0562_v1775.md#finding) | Prior coverage of the same progression, without reliance on the descent construction. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 for strict disk comparison with multiplicities. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Article scan and page correspondence. |
| [Finding](#finding) | [Leh33](../../literature/pdf/Leh33.pdf#page=17) | Section 13, printed p. 477, exact degree-ten polynomial only. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=251) | Preliminary edition p. 235, Markov for a squared deviation, for attribution. |
| [Finding](#finding) | [GKKK20 edition](../../literature/pdf/GKKK20--arxiv-v2.pdf#page=1) | Authors, title and arXiv:1810.02296v2. |
| [Finding](#finding) | [GKKK20, p. 3](../../literature/pdf/GKKK20--arxiv-v2.pdf#page=3) | Section 2.1, positive strength below ground-set size, subset group and two legs. |
| [Finding](#finding) | [GKKK20, p. 4](../../literature/pdf/GKKK20--arxiv-v2.pdf#page=4) | Multiplicity, volume, signed equations (1)–(2) and symmetric difference. |
| [Finding](#finding) | [GKKK20, p. 6](../../literature/pdf/GKKK20--arxiv-v2.pdf#page=6) | Lemma 3 for unitrades and Lemma 4 for trades of minimum volume, statement and attribution only. |
| [Finding](#finding) | [C933 v14 reduction](../../claims/Yin_C_G0933_v14.md#gap) | Factorization through the reciprocal endpoint for unrestricted integer polynomials. |
| [Finding](#finding) | [Reduction decision](../../claims/Yin_C_G0933_v14.md#decision-bounded-fiber-relations) | Scope of the selected reduction and R1857. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Part D on unit descent in existence scope. |
| [Finding](#finding) | [Retained proof](../../claims/Yin_C_G0231_v1.md#argument) | Only the argument for (17)–(19). |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding multiplicities, strict degree loss, total measure, positivity and termination. |
| [Finding](#finding) | [Descent decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of part D with R0515. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of (17)–(19). |
| [Finding](#finding) | [R1857](Yin_R_G1857_v1.md#finding) | Independent coverage of the reduction, norm descent and Smyth threshold. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, exact reciprocity below the strict multiplicative threshold. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The coefficient lemma endpoint qualification does not enter the theorem used. |
| [Finding](#finding) | [C933 v16 example](../../claims/Yin_C_G0933_v16.md#arithmetic) | Same polynomial and power-degree reasoning, for comparison. |
| [Finding](#finding) | [C933 v16 comparison](../../claims/Yin_C_G0933_v16.md#statement) | Separate independent character model only. |
| [Finding](#finding) | [R1861](Yin_R_G1861_v1.md#finding) | Earlier independent coverage of the degree-ten identification only. |
| [Finding](#finding) | [Doubling criterion](../../claims/Yin_C_G0933_v14.md#criterion) | Distinction from the new nonvanishing assertion. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#collision) | Entropy collision giving an identity, for comparison only. |
| [Finding](#finding) | [Trace products](../../strategies/Yin_S_G0004.md#fiber-products) | Different lifts, for context only. |
| [Finding](#finding) | [Orbit sums](../../strategies/Yin_S_G0007.md#entropy-and-collision-interfaces) | Different collision question, for context only. |
| [Finding](#finding) | [R1864](Yin_R_G1864_v1.md#finding) | Related v18 trace-lift scope only, with no transfer of its verdict. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities and the GKKK20 preprint identifier. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and both completion alternatives, for scope. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and completion boundary. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common question only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 arithmetic observation requirement, for scope only. |
