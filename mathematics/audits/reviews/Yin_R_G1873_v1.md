---
author: Yin
---

# Mixed derivatives and prime weights for independent square roots

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T12:43 UTC I found [C933 v27](../../claims/Yin_C_G0933_v27.md#statement) supported throughout its stated scope.
The vanishing is simultaneous at the original lifts, including each color separately.
For the new simultaneous colors, a short solution with nonzero value requires an exponentially small fraction of the base prime weight under (5).
The asymptotics and the availability of independent binomials on a tail retain the external input specified below.
Neither the existence of a polynomial negating the proposed criterion nor either Lehmer alternative follows.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
I received the assignment, fixed locator, digest and Task context.
Before inspection I verified working-file SHA-256 `2155434C3F510254E85350794B340C05B5D20D0A367CB43CD226D90814F7B690`.
This finding covers all 30,233 bytes, lines 1–493, before any assessment append.
I read the applicable rules and Task materials, then the candidate, mathematical inputs and source evidence.
I formed my first findings before consulting the earlier project verdicts and checking their bindings.
I found no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Arithmetic data and the two prime selections

The reciprocal monic polynomial has constant term one, and positive total logarithmic measure excludes torsion.
Counting both complex embeddings gives \(A(u)=d h(u)\) for integral \(u\), including elements of proper subfields by equal embedding multiplicities.
The full polynomial, embeddings and actual ideals are retained.
On \(X^g J(X+X^{-1})\) with \(\deg J<g\), primitive dyadic values impose vanishing at \(N/4\) distinct inverse-pair traces for the kernel.
Their monic product of linear factors is rational by Galois invariance.
Division therefore gives rank \(\min(g,N/4)\), eventually \(g\) at fixed \(P\).

I checked the specialization of C933 v2 to every sufficiently large integer order \(i\), with \(\kappa=1\) and \(i\ge d^2\).
In its twist argument the integral lattice has a tower basis, so the absolute field discriminant divides the squared absolute embedding determinant.
The latter is at most the product of the squared row norms.
The resulting normalized cost is bounded using \(\log f+2\mu\) for the normalized log discriminant at degree \(f\).
Away from primes dividing the twisting order the twisting roots of unity remain distinct, and the relative residue degrees above any prime ideal sum to at most the extension degree.
Thus each such contact is charged at most once in the radical before descent.
The field and bad-prime error \(O_\varepsilon(i^{3/16}(1+\log i+\mu))\) is negligible against \(\varphi(i)h\) at fixed positive \(h\).
The extra cyclotomic factors have degree \(o(\varphi(i))\) and total logarithmic length error \(i^{o(1)}\).
Taking the lower limit before decreasing \(\varepsilon\) gives the radical asymptotic alongside the log norm estimate.
The inequality \(\mathbf1_{v=1}\ge 2-v\) for \(v\ge1\) and the loss of at most \(\log i\) in normalized weight over divisors of \(i\) give the same asymptotic for simple exact-order ideals by separability elsewhere.
Undoing the division by \(d\) yields \((1+o_P(1))\mu\varphi(i)\).

At dyadic \(N\ge4\), \(\Phi_N=1+X^{N/2}\).
At an odd divisor of \(Q_N\), \(\bar\alpha^{N/2}=-1\) gives order \(N\) and \(1-\alpha^{N/2}\) is a unit.
Conversely order \(N\) forces odd characteristic and this same sign, so the two valuations in the simple divisor test agree.
The finitely many ramified ideals have fixed orders and eventually contribute nothing.
This gives (1) for the smaller set, and the larger lies between that weight and the log principal norm bounded by \(\mu N/2+d\log 2\).
For the binomial tail the all-integer assertion is essential.
At the simple ideal of the largest index in a nonempty product, all smaller factors are units, giving odd valuation one and hence square-class independence.

### The moment equations on faces

In either field, \(X^{q-1}-1\) has unit derivative at every nonzero residue root, so the unique lifts in the completion multiply.
Within one simultaneous color their product is fixed at each place.
Expansion in the remaining maximal-ideal increments gives the inclusion sums as coefficients.
Below order \(m\) these vanish, and every remaining term has valuation at least \(m\).
For \(m>|H|\) there are no remaining terms, even for \(H=\varnothing\).
Coprimality of distinct prime ideals and the embeddingwise triangle bound give (10) for nonzero values without a ramification restriction.

Multiplication by the residue tuple for \(B_1\) is injective.
Excluding the forbidden coordinates by (11) uses only tests of size at most \(|T|+j<r\).
This gives every moment below \(r-j\) in each remaining color, including for an array first restricted to one original color.
With \(B_1=B\) differentiation simply deletes the required variables from surviving monomials.
The coefficient norm cannot increase, proving (3) for arbitrary allowed lifts, including \(B=\varnothing\).
No division by a lift in the global ring is needed.

For the consecutive binomials, \(0<i<N\) ensures local invertibility.
In \(y_B\) the terms with \(|T|<r-j\) cancel before collecting equal exponents.
Every other term has \(w(B)+w(T)\ge D_r\).
Subtracting \(\max(0,D_r-w(B))\) from the degree bound \(w(I)-w(B)\) gives at most \(w(I)-D_r\), also when \(w(B)>D_r\).
Removing this power of \(X\) preserves the absolute norm at the unit and the coefficient length is at most \(3^{k-j}\|c\|_\infty\).
This verifies (4) with the full saving for every such derivative and color.

### Uniformity and the extent of vanishing

For \(j<s=\lceil\gamma k\rceil\) one has \(j<\gamma k\), eventually \(j<r\).
Since \(W_N/k\to\mu/(2\delta)\), the lower bound divided by \(k^2\) is at least \(\mu(\rho-\gamma)/(2\delta)+o_P(1)\).
The coefficient cost is negligible because \(\log\|c\|_1\le k\log2+\log\|c\|_\infty\) and \(d\) is fixed.
The upper limits are at most \(\mu/2\) by (5) and \(\mu(1-\rho^2)/2\) by (4), since \(b\) is fixed and \(r/k\to\rho\).
The restrictions \(\gamma<\rho-\delta\) and, for the consecutive binomials, \(\gamma<\rho-\delta(1-\rho^2)\) give positive margins independent of \(B\) and the color.
The estimates apply along every allowed subsequence, with no uniform onset asserted over varying \(P\) or arbitrary error rates.
The bound \(A(1-\alpha^i)\le i\mu+d\log2\) gives (5).
For \(\ell_i+\alpha^i\) the extra cost is at most \(dk\max_i\log(1+|\ell_i|)=o_P(k^2)\) under the stated growth condition.
The local unit and nonzero requirements remain, and these shifts use only (3).

In the exact multilinear expansion (12) the surviving terms contain at least \(s\) distinct increments.
This proves vanishing after fewer than \(s\) arbitrary coordinate changes in any extension field for the same polynomial \(C\).
For polynomial lifts each increment contains \(X-\alpha\) as a factor.
The integer coefficients of \(y\) transport multiplicity at least \(s\) to every distinct conjugate, and monic division gives \(P^s\mid y\) integrally.
The strict test \(\sum_i\deg f_i<ds\) includes \(kD<d\gamma k\le ds\).
For the binomials \(w(I)\sim k^2/2\) exceeds this linear threshold eventually.
Divisibility alone does not force the zero polynomial or exhibit any nonzero multiple arising from a solution.

### New colors and the action on primes

In the induction for adjoining roots, a square root already in the preceding field would be an eigenvector for every individual flip.
Different basis products have different lists of signs, so its support would be a singleton, contradicting square-class independence after squaring.
Every quadratic step doubles the degree and permits either extension of each earlier sign choice.
This gives \(n=2^{|J|}\), including \(n=1\) for the empty set.
Each lift is integral and locally invertible above the selected primes.
Averaging over the \(n\) extensions of each embedding gives half the original logarithmic cost on \(J\) and the original cost elsewhere.
Dividing (10) by \(n\) gives the lower bound \(rW_E\) and the upper coefficient cost \(d\log\|c\|_1\) in (13).

A nonzero value supplies a color with nonzero sum and within it a pattern \(M\) with \(Y_M\ne0\).
The successive restrictions preserve all terms of this pattern and remove a differing term each time.
For \(t<r\), testing only outside \(J\) after fixing the \(t\) coordinates gives (15) by (11), including the empty test.
Cancelling \(V^M\) locally and contracting one selected prime over each base ideal puts all surviving \(U^R\) in one base color.
This uses the covering hypothesis and requires no original moment equations on \(c\).
If \(r-t>|I\setminus J|\), the expansion forces \(Y_M=0\).
For \(1\le r-t\le |I\setminus J|\), (10) gives (16) with \(\|b\|_1\le\|c\|_1\).
For \(t\ge r\) the right side is nonnegative.
When \(J=I\) the basis ensures nonvanishing for every nonzero vector, and the empty test on a single surviving coefficient forces \(t\ge r\) regardless of its size.

For a nonidentity flip on \(D\), the last flipped position supplies two terms that differ there and agree at every earlier chosen position.
The ratio \(x\) changes sign even if the differing exponent is \(-1\).
It is a local unit equal to one modulo every selected prime.
If both \(\mathfrak P\) and \(\tau\mathfrak P\) are selected, transporting \(x\equiv1\) from the former gives \(-x\equiv1\) at the latter, where also \(x\equiv1\).
Odd characteristic excludes this both for a fixed prime and for two distinct primes above the same base place.
Applying the inverse of one translate proves pairwise disjointness.
Above each base ideal the total available logarithmic weight is at most \(n\log\mathrm N\mathfrak p\) since \(\sum f_{\mathfrak P}\le\sum e_{\mathfrak P}f_{\mathfrak P}=n\).
The \(2^t\) translates each have weight \(nW_E\), giving \(W_E/W_N\le2^{-t}\), also for \(t=0\).
Together with \(t\ge0\) and (16) this gives exactly (8), and \(t\ge r\) gives \(W_E/W_N\le2^{-r}\) for \(J=I\).

Under (5) and shortness the cost in (16) divided by \(W_N\) is at most \((\delta+o_P(1))k\).
Since \(r/k\to\rho\), this gives \(W_E/W_N\le 2^{-(\rho-\delta-o_P(1))k}\) even for varying subsets, square roots, covering sets and new arrays.
Thus \(\log(W_N/W_E)=o(k)\) is impossible for these witnesses.
For the binomials the exterior embeddings give \(A(1-\alpha^i)\ge i\mu-O_P(1)\) by the positive factors \(1-|\sigma\alpha|^{-1}\).
The height part of (13) is therefore at least half the total, \(\mu k^2/4+O_{P,b}(k)\), with equality in the half-total comparison for \(J=I\).
Meanwhile \(rW_N=O_P(k^2)\) makes \(rW_E=o_P(1)\) by (9).
This compares the guaranteed bounds only and places no upper bound on the actual local orders from the disjointness argument.
Dependent radicals, other extensions and separate moment tests at individual primes lie outside this conclusion.

### The nonvanishing criterion

The base row count is bounded by \(\exp(W_N+kH(\rho))\) from the residue groups and the binomial sum.
In the strict entropy interval the row count divided by \(2^k\) is exponentially small, so a collision of binary vectors gives a nonzero ternary solution.
Its evaluated value can vanish.
For the fixed rule of v21 with uniform height error, failure of the proposed assertion requires one admissible \(P\) in the interval and a fixed \(\xi>0\) excluding nonzero values for every sufficiently large dyadic \(N\), every allowed tuple and every nonzero solution of log size at most \(\xi k^2\).
Indeed the absence of such a cutoff for a given \(P\) allows increasing conductors with budgets \(k^2/j\) for successive \(j\ge1\).
Conversely every short sequence eventually meets any fixed positive budget fraction.
No such \(P\) is produced, and the proposed assertion holds vacuously on an empty interval of admissible inputs.
Even a failure at one threshold would not supply measures tending to zero.

For the converse reduction, below \(\min(\varepsilon,\log2,\log\theta)\) a positive total logarithmic measure yields a positive-measure monic unit factor up to sign by multiplicativity and the two extreme coefficient bounds after removing zero roots.
This accounts for constants, content and multiplicities.
In C231 v1 the conjugates over \(\mathbb Q(x^n)\) have equal moduli, so the relative norm \(y\) has \(m(y)=m(x)/[\mathbb Q(x^n):\mathbb Q(y)]>0\) and strictly smaller degree whenever powering lowers degree.
Iteration terminates, and Smyth's strict threshold at the real root \(\theta>1\) of \(X^3-X-1\) gives reciprocity at the endpoint.
Inversion has no fixed root there.
A uniform exclusion in this reduced class would suffice for the unrestricted gap, and v27 supplies no such exclusion.

### Sources and prior coverage

I found the source identifications and applicability sufficient at the indicated scopes.
I checked the cited pages of Sut21c and Mil96 directly.
The conductor qualification off the discriminant suffices for the use of Dedekind–Kummer.
Milne's Theorem A.3 identifies the degree calculation proved locally, with the subgroup of square classes of order \(2^{|J|}\).
Proposition A.5 applies since \(2U_i\) is locally invertible, though the weight inequality allows ramification.
I used the remaining classical inputs at the recorded statement and applicability depth without a new audit of the source proofs.

For Ope26u family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` I checked the theorem entry and defining formulas against the source unit.
At \(n=2,\ b=1\) the exceptional polynomial is one, the identity extension has zero relative charge and the constant precedes both fields.
For a twisted unit \(x\ne1\), the integral triple \((x,-1,1-x)\) has height at least \(h(x)\), and only primes dividing \(1-x\) contribute, once each with a single absolute degree division.
I accept this external input at the recorded scope, relying on the existing normalization and comparison evidence without kernel replay or a transitive proof audit.
The finite inequalities (3), (4) and (8) use the actual weights without this asymptotic theorem.

The proof prefixes of C933 v21, v2, v14 and C910 v16 match the digests in R1867, R1812, R1857 and R1668 respectively.
The Ope26u source unit also matches R1812.
I used those reviews only at the interfaces below and checked the norm descent directly in addition to the self-review in R0515.
The earlier arithmetic examples retain their original parameters and column restrictions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v27.md#statement) | Full hypotheses, original data, both prime sets, (1)–(2), shortness, floors and subsequences. |
| [Finding](#finding) | [Derivative conclusions](../../claims/Yin_C_G0933_v27.md#mixed) | All lifts, separate colors, (3)–(7), strict ranges, coordinate changes and identity test. |
| [Finding](#finding) | [Square-root conclusions](../../claims/Yin_C_G0933_v27.md#radicals) | New equations, arbitrary covering sets, (8)–(9), full independence and binomial tail. |
| [Finding](#finding) | [Local lifting and faces](../../claims/Yin_C_G0933_v27.md#proof) | Equations (10)–(11) in both fields, all moment orders, zero padding, fixed bits and derivative norms. |
| [Finding](#finding) | [Binomial degree bound](../../claims/Yin_C_G0933_v27.md#degree) | Unit condition, cancellation, both cases for the removed exponent, coefficient length and (4). |
| [Finding](#finding) | [Simultaneous vanishing](../../claims/Yin_C_G0933_v27.md#multiplicity) | Uniform comparisons, (12), conjugates, monic division, degree threshold and shifted lifts. |
| [Finding](#finding) | [Square classes and signs](../../claims/Yin_C_G0933_v27.md#signs) | Inductive basis, individual automorphisms, embedding counts, local units and (13). |
| [Finding](#finding) | [Pattern restriction](../../claims/Yin_C_G0933_v27.md#isolation) | Nonzero group in (14), successive choices, (15), contraction, (16) and empty residual cube. |
| [Finding](#finding) | [Prime translates](../../claims/Yin_C_G0933_v27.md#disjoint) | Last flipped coordinate, fixed and distinct primes over one place, norm counting and both rates. |
| [Finding](#finding) | [Consecutive binomials](../../claims/Yin_C_G0933_v27.md#tail) | All large orders, odd valuation, exterior lower bound, half-total cost and limit of the guaranteed weight. |
| [Finding](#finding) | [Arithmetic inputs](../../claims/Yin_C_G0933_v27.md#inputs) | Dependency chain, normalizations, primary statements, attribution and external evidence limits. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v27.md#limits) | Entropy, order of limits, fixed relation versus new solutions, exact negation and unrestricted problem. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v27.md#provenance) | One-root construction, scope of earlier comparisons and questions addressed. |
| [Finding](#finding) | [C933 v21](../../claims/Yin_C_G0933_v21.md#statement) | Both weights, simultaneous colors, inclusion sums, norms and base counting statement. |
| [Finding](#finding) | [Binomial hypotheses](../../claims/Yin_C_G0933_v21.md#binomials) | Consecutive range, shift, degree normalization and tail. |
| [Finding](#finding) | [Prime weights](../../claims/Yin_C_G0933_v21.md#proof) | Order, valuation, (10) at all large integers, ramification removal and norm bound. |
| [Finding](#finding) | [Local expansion](../../claims/Yin_C_G0933_v21.md#local) | Multiplicative lifts, moment cancellation and norm inequalities. |
| [Finding](#finding) | [Low powers](../../claims/Yin_C_G0933_v21.md#degree) | Cancellation before grouping, coefficient length and absolute norm of the unit. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0933_v21.md#colors) | General row estimate and ternary solution count on the full cube. |
| [Finding](#finding) | [Nonvanishing assertion](../../claims/Yin_C_G0933_v21.md#criterion) | Shift cost, uniform error over allowed lifts, exact negation, vacuity and reduction. |
| [Finding](#finding) | [Earlier construction](../../claims/Yin_C_G0933_v21.md#provenance) | Origin of the simultaneous one-root formulation only. |
| [Finding](#finding) | [Earlier tests](../../claims/Yin_C_G0933_v21.md#examples) | Parameters and choice of columns for scope comparison only. |
| [Finding](#finding) | [Earlier limits](../../claims/Yin_C_G0933_v21.md#limits) | Exclusion of a wider inference and retained external scope only. |
| [Finding](#finding) | [Moment decision](../../claims/Yin_C_G0933_v21.md#decision-moment-kernel-obstructions) | Selected proof and R1867 at the interfaces used here. |
| [Finding](#finding) | [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) | Simple weight in (1) at fixed positive height and every sufficiently large integer order. |
| [Finding](#finding) | [Triple inequality](../../claims/Yin_C_G0933_v2.md#inputs) | Equation (3), equal fields and constant independent of the twist field. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0933_v2.md#size) | Totient scale, cyclotomic length and summed divisor error. |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0933_v2.md#twists) | Degree ratio, discriminant, unit contacts, bad primes and descent in (6)–(8). |
| [Finding](#finding) | [Cyclotomic factor](../../claims/Yin_C_G0933_v2.md#transfer) | Field cost, removal of excess degree and order of limits. |
| [Finding](#finding) | [Simple ideals](../../claims/Yin_C_G0933_v2.md#simple) | Valuation-one inequality, bad characteristics and exact order in (1). |
| [Finding](#finding) | [Weight limits](../../claims/Yin_C_G0933_v2.md#limits) | Large-order range and distinction from a gap. |
| [Finding](#finding) | [Primitive weight decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selection of the proof of (1), external input and R1812. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree, nontorsion and positive power hypotheses. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_G0910_v16.md#observations) | Rational space and coordinate rank. |
| [Finding](#finding) | [Rank formula](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with empty prefix and just the primitive dyadic values. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the rank calculation and R1668. |
| [Finding](#finding) | [C933 v14 reduction](../../claims/Yin_C_G0933_v14.md#gap) | From arbitrary integer polynomials to the small reciprocal unit endpoint only. |
| [Finding](#finding) | [Reduction decision](../../claims/Yin_C_G0933_v14.md#decision-bounded-fiber-relations) | Selection of the unrestricted reduction and R1857. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Part D on existence descent for units. |
| [Finding](#finding) | [Retained argument](../../claims/Yin_C_G0231_v1.md#argument) | Only the direct norm argument in (17)–(19). |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equal moduli, degree drop, positive total logarithmic measure and termination. |
| [Finding](#finding) | [Descent decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of part D with R0515. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and separation of the challenge and theorem. |
| [Finding](#finding) | [Ope26u source unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Identity and scope of the relative theorem used in the weight estimate. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative Theorem B for triples, degree bound one, exceptional polynomial and uniform constant. |
| [Finding](#finding) | [Triple normalization](../literature/Ope26u/Yin_U001.md#normalization) | Projective height, unit triples, absolute degree division and unequal valuations. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded comparison, proof entry versus specification and limits of external verification. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 1–25, declaration, quantifier order and proof term. |
| [Finding](#finding) | [Relative inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, ratio field and parameters. |
| [Finding](#finding) | [Height and radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, single normalization and per-ideal test. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, base cost and identity extension charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, normalized logarithmic discriminant. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, absolute height, field extension and complex multiplicities. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic definition, degree and integral divisor factorization on pp. 3, 6–7. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 in the scale estimate of C933 v2. |
| [Finding](#finding) | [Con26e](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 on p. 18 at a unit derivative in a complete non-Archimedean field. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold and exact reciprocity on printed p. 169. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Coefficient lemma endpoint issue outside the use of the main theorem. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | Lecture identity and pagination. |
| [Finding](#finding) | [Sut21c unit](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Monogenic restriction of the earlier factorization inspection. |
| [Finding](#finding) | [Sut21c title](../../literature/pdf/Sut21c.pdf#page=1) | MIT 18.785, Fall 2021, Lecture 6, 27 September. |
| [Finding](#finding) | [Principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 on field norms and multiplicativity. |
| [Finding](#finding) | [Prime and extended ideals](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 on residue degrees and the relative extension degree. |
| [Finding](#finding) | [Absolute norm](../../literature/pdf/Sut21c.pdf#page=7) | Section 6.4, positive index over the rational integers. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Sut21c.pdf#page=9) | Theorem 6.14, ramification indices in the factorization. |
| [Finding](#finding) | [Conductor](../../literature/pdf/Sut21c.pdf#page=14) | Corollary 6.33 and Remark 6.36 away from the discriminant of the minimal polynomial. |
| [Finding](#finding) | [Mil96 edition](../literature/Mil96/readme.md) | Version 4.03 and bibliography key. |
| [Finding](#finding) | [Milne title](../../literature/pdf/Mil96--v4.03.pdf#page=1) | Class Field Theory, version 4.03, 6 August 2020. |
| [Finding](#finding) | [Kummer degree](../../literature/pdf/Mil96--v4.03.pdf#page=235) | Chapter VII, Appendix A, Theorem A.3, printed p. 226, degree formula for attribution. |
| [Finding](#finding) | [Unramified primes](../../literature/pdf/Mil96--v4.03.pdf#page=236) | Proposition A.5, printed p. 227, optional local unit criterion. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities for the weight, height, lifting, norm, Kummer and reciprocity inputs. |
| [Finding](#finding) | [R1867](Yin_R_G1867_v1.md#finding) | Independent coverage of v21 weights, local argument, degree, criterion and limits. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent v2 proof, unit triple and recorded primary-source and comparison checks. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the trace kernel and exact rank. |
| [Finding](#finding) | [R1857](Yin_R_G1857_v1.md#finding) | Independent coverage of the unrestricted reduction, norm descent and Smyth threshold. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the retained norm descent in (17)–(19). |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive reduction and alternatives for completion. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and the two completion criteria, for scope only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common question and scope only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement and moment question, for context only. |
