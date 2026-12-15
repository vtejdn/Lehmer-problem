---
author: Yin
---

# Independent review of common prime powers of shifted norms in a dyadic tower

<a id="finding"></a>
## Separation, rank and the two conditional tests

At 2026-12-15T05:54 UTC I found the full [C0917 v184 statement and proof](../../claims/Yin_C_G0917_v184.md#statement) mathematically supported, including (1)–(8), the example, recovery and both limiting applications.
The human record author is Sheng Yin.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I verified the working file's SHA-256 as `614A9F692C5A2FFDB507A6089B426FD1FB70FA219365AA44C85854898016EF64` before inspecting it.
This review covers lines 1–443 of that 27,253-byte candidate before any assessment append.

I read the assignment, current rules, contracts and allocation, then the candidate, the necessary mathematical passages and source evidence.
The candidate identifies R1801 as a review of v183.
I formed my first findings before reading the dependency decisions and prior project review findings, then compared their reasoning and bindings at the scopes below.
I found no `mathematics/erratum.md` in this working tree.
The historical objections mentioned in R1801 about torsion averages, padding and tensors do not enter these arguments.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Powered polynomials, conjugates and rank

The product of the roots of \(P\) is one and inversion permutes them.
Thus \(F_j\) equals the monic polynomial of the full powered list, with positive reversal symmetry and measure \(j\mu\).
Degree preservation makes it irreducible and forbids opposite roots by the degree of the next square.
Kronecker's characterization gives \(\mu>0\), so two successive powered polynomials are coprime by their unequal measures.
All evaluations are nonzero and the common half-degree phase gives real values in both constructions.

The field calculation uses only the dyadic conductor.
Translation by one gives Eisenstein at two, the power basis discriminant has absolute value \(n_i^{n_i}\), and the distinct valuation fractions of the translated basis exclude any index at two.
Successive squaring gives \(v_2(5^{2^h}-1)=h+2\), so for \(n_i\ge4\) the restriction of exponent five generates the real quotient and its half-order power acts there by \(\zeta_i\mapsto-\zeta_i\).
This includes \(n_i=4\) with next real field \(\mathbb Q\).
The product \(F_j(z)F_j(-z)=F_{2j}(z^2)\) gives exactly (6), with the factor \((-1)^g\) from the two centering factors in (I).

For \(n_i>d\), equality to either sign of one would give a polynomial identity by degree, impossible by monicity and degree in (I) and unequal measures in (II).
When \(n_i>2d\) this applies at the next level even for \(i=\ell\), excluding both signed inverse images under \(\tau_i\) by (6).
A signed equality with \(x_i\) itself requires an even polynomial in (I) already for \(n_i>d\).
In (II) the cleared difference has degree at most \(2d<n_i\).
The constant terms force the positive sign, and coprimality forces \(F_{a_i}(-z)=F_{a_i}(z)\).
This again contradicts separation under squaring.

A real nonzero value here has positive height on the prescribed levels, since height zero forces integrality and every conjugate to have modulus one by the norm.
Equality of conjugate heights, with the finite places included, forces equal absolute exponents in any nontrivial dependence.
The corresponding nonidentity automorphism would preserve the set of both signs of the value and of its inverse, as would the unique involution in its cyclic subgroup.
For different levels the earlier involution fixes the later value, and division by its translate forces a power of the earlier quotient to be one.
The quotient cannot be torsion since it is real and the signed equalities have been excluded.
These checks establish pairwise independence and allow the multivariable relations in (6).

In the rational span of the orbit, averaging over \(H_i\) gives \(2^{-i}[x_i]\) since norm signs disappear.
The difference with the next average gives \(2^{-i-1}[x_i/\tau_i x_i]\).
Nested averages split the span into the difference images and the invariant image.
Each difference image is cyclic with generator the projected class, annihilated by \(X^{m_i/2}+1\).
The monic translate is Eisenstein at two, including the linear case.
Thus a nonzero such image has dimension \(m_i/2\), and the invariant image has dimension one precisely when \(x_b\ne\pm1\).
This verifies (7) with every auxiliary level included.

For \(n_t=q\) the earlier dimensions sum to \((n_0-q)/2\) and \(E_t[x_0]\ne0\) because \(q>d\).
In (I) the \(t\)-th difference itself contributes \(q/4\).
This proves both bounds, including \(q=4\) and a tower prescribed only through level zero.
The distinct earlier annihilators have product \(\sum_{a=0}^{2^t-1} X^{a m_t}\).
A relation of degree below \(m_0\) is divisible by this product with quotient of degree below \(m_t\), so the exponent blocks repeat.
For repeated blocks each coset contributes its corresponding norm, giving exactly the stated residual relation up to sign.

### Local valuations and common mass

The parameters satisfy \(n_i\ge8\) and \(4\mid T_i\).
At a pole the shifted difference has valuation \(T_i v_{\mathfrak p}(x_i)\).
At a dyadic unit its valuation is one since the even power is one modulo \(\mathfrak t_i^2\) and \(1-\zeta_i^k\) has valuation one.
A positive valuation of the base gives a unit difference.
This verifies the reduced denominator and the dyadic correction with either sign of the original finite valuation, including cancellations in (II).

At an odd supporting prime the reduced base has order \(2n_iT_i=2M\).
For the least \(f>0\) with \(p^f\equiv\pm1\bmod 2n_i\), the corresponding Frobenius fixes the real value, so \(2M\mid p^f-1\).
If \(f>1\) it is even, and one factor \(p^{f/2}\pm1\) has 2-adic valuation one, forcing the other to be divisible by \(M\) and hence by \(2n_i\).
Minimality gives \(f=1\).
In the single-shift estimate of v183 the product of the absolute sines is \(2^{2-n_i}\), using the products at both signs of one.
The ideal correction costs at most \(\log 2\), giving the first error in (1) after \(n_iT_i=M\).
Conjugation exchanges opposite shifts.

Multiplication over all odd classes gives \(x_i^M+1\) with denominator \(\mathfrak b_i^M\) and dyadic numerator exponent \(n_i\epsilon_i\).
The logarithmic archimedean error lies in \([0,n_i\log 2]\) before subtracting \(n_i\epsilon_i\log 2\).
This proves the second error in (1) even for empty odd support.

I checked Corvaja–Zannier, arXiv v2, directly on pp. 2–3, 7 and 13.
Proposition 2 uses all places with absolute height and, apart from finitely many pairs, the exceptions to the bound lie on subgroups through the identity.
For distinct triples at level \(i\) whose automorphisms agree on \(K_i\), the base is the same, but the shifts are distinct even after reduction at every odd prime.
Indeed the only two extensions differ by conjugation and \(J_i\) contains no opposite pair.
Thus the local minimum vanishes in this case.

In every other case the bases are independent modulo torsion.
The pairs \((-y_\lambda^M,-y_{\lambda'}^M)\) remain independent and are units outside one fixed finite set of places of \(L_0\).
Their positive heights grow linearly in \(M\), so they eventually avoid every finite exceptional set for a fixed tolerance.
For the negative logarithm in (2.8) with its sign reversed, the finite contribution is
\[
 \frac{\log N\mathfrak P}{n_0}
 \min\bigl([v_{\mathfrak P}(u-1)]_+,[v_{\mathfrak P}(v-1)]_+\bigr).
\]
This follows from the normalized absolute values even at poles inside the chosen set.
A positive shifted exponent forces the base to be a local unit, so all other factors of the full power plus one are integral there.
The shifted exponent is consequently bounded by the corresponding positive part.
Dropping the nonnegative archimedean contributions and dividing by \(M\) gives a limsup at most \(n_0\delta\max(h(x_i),h(x_j))\) for each \(\delta>0\).
This proves (8) for the fixed tower.

Complete splitting follows from \(2n_0\mid 2M\) and separability of each reduced binomial in the integral power basis.
At a single chosen \(\mathfrak P\) over \(p\) in \(L_0\), inverse automorphisms of \(L_i\) enumerate each prime of \(L_i\) over \(p\) once.
Both residue degrees and ramification indices are one.
Thus the exponents in the comparison include exactly the summands of each rational valuation, including different primes of a single shift.
Keeping a largest summand charges each discarded exponent to a distinct pair with that winner, including ties.
The sum over these chosen primes is bounded by the full sums in (8) for finitely many pairs.
This proves (3) without truncating the winning exponent.

At most one representative retains a positive exponent at each prime, so each minimum for two different representatives is bounded by their combined discarded exponents.
Together with conjugation and positivity of the limiting heights this gives (2) and its exception.
The product of the retained norms divides the lcm of all individual norms, which divides the product over the original representatives.
Squaring the corresponding bounds for the level products works since \(R_i=U_i^2\) and the retained products are coprime across levels.
The same discarded-exponent argument bounds the cross-level log gcd by twice the loss, proving all of (4).

### Example and information retained

I checked primality of 257 by trial division through 16 and recomputed the three reductions by exact modular arithmetic.
For \(240,223,2\) the inverses are \(136,68,129\) and the respective powers \(240^{16},223^{16},2^8\) equal \(-1\).
The centered values \(116,31,124\) raised to \(4,4,8\) give \(240,120,8\), respectively, equal to the indicated shifts.
The two positive reciprocal roots stay distinct under powering.
The reductions may use different prime ideals, which suffices for the three rational divisibilities.

The \(g\) reciprocal perturbation coordinates of C0910 v16 are all visible since a polynomial of degree below \(n_i\) cannot vanish at \(\zeta_i\) unless zero.
In (I) the denominator is trivial and monicity fixes the sign in v183.
In (II) the reduced denominator is part of the data.
I checked the uniqueness input of v183 with this denominator.
The conjugation quotient is an integral unit of modulus one at all embeddings, hence a signed basis monomial by orthogonality.
The strict sector at the embedding sending the shift \(w\) to \(-e^{-\pi\mathrm i/n_i}\) leaves only \(1,-w,-w^{-1}\).
In the last two cases order the compared values \(x,y\) so the quotient is \(-w\).
Equation (5) of v183 and \(4\mid T_i\) bound the numerator norm of \(1+x^2\) by four, since the common denominator makes \(y\) integral wherever \(x\) is a unit.
The archimedean product and the squared denominator give a lower bound of \(2^{n_i}>4\), excluding both alternatives.
The resulting equality up to sign of real ratios extends after clearing to a polynomial identity since \(2d<n_i\).
Monicity removes the sign and coprimality with prescribed degrees recovers both factors.
This recovers the powered data from original labelled ideals.
Even powers identify \(P(z)\) and \(P(-z)\), and the proof gives no reconstruction from the scalar norms or the retained divisors after (3).

### Order of limits and relation to Lehmer's problem

Every representative mass divided by \(M\) tends to its own strictly positive height.
The finite minimum of these heights is positive at each fixed input.
Thus (3) implies vanishing maximum relative loss there, and (4) gives the claimed fractions for the level and representative lcms.
For each successive input one can impose its own positive tolerance on both losses and any finite lower cutoff on \(M\), including \(2M\) larger than all preceding supporting primes.
The splitting congruence then excludes all such primes.
No rate uniform in varying inputs follows.

For every fixed admissible tower, every positive fraction and every lower cutoff, there is a dyadic \(M\) above the cutoff with smaller simultaneous relative losses, even with \(n_iT_i=M\) at every level.
This rules out a mandatory positive proportion of repeated logarithmic prime-power mass for arbitrary admissible choices.
The conclusion concerns the discarded exponents after removing the opposite-shift duplication.
It leaves open the number of repeated primes, the largest retained exponent there, a strategy selecting special small powers and comparisons between constructions.

For both height tests I checked the exact reduction from unrestricted gap failure.
Below \(\log 2\) a positive-measure irreducible factor after removing content and zero roots can be taken to be a unit minimum.
At any degree drop, the norm to the proper power subfield preserves units and divides total log measure by the index of the field generated by that norm in the subfield, since extensions of each embedding give the same modulus.
Descent terminates with positive measure, and Smyth's strict threshold gives positive reversal symmetry at the nontorsion endpoint.
Inversion pairs the roots without fixed points.

For the centered integral evaluations \(a,b\) the reduced denominator of \(a/b\) gives \(h(a/b)=H_n(A,B)-n^{-1}\log N(a,b)\).
The subtracted term lies between zero and \(m(B)+(d_B/n)\log2\).
Both signed grid means are nonnegative by nonzero integral resultants.
I checked both sampling directions in C0147 v202, including the integrated pencil and the one-sided interpolation error.
For a single root the near error integrates to \(O(1/n)\) by rescaling the logarithmic singularity on two mesh lengths, and the far error integrates to the same order by the inverse-square angular bound.
The reverse error adds the signed mean difference, and convexity gives the required direction for the maximum.
Thus (7) of v183 has bounded error uniformly in all allowed grids and shifts in these two tests.

In (I) least dyadic entry eventually gives \(u\le a_0\mu<2u\) and \(v_2(a_0)\to\infty\).
The lower bound from the full list of squares in C0147 v56 passes to the doubling integral in v58 by taking the auxiliary conductor to infinity at each fixed polynomial.
The lower bound \(v_2(a_0)\log2\) survives before taking the sequence limit.
The bounded-subsequence implication in v200 therefore forces the uncorrected absolute logarithmic integral to diverge.
The positive-part identity in v184 gives the claimed divergence of \(\log A_{0,k}/M\).

In (II) maximality gives \(M_0/3<j\mu\le2M_0/3\), so \(j\to\infty\) and \(a_0=j/2\) is integral on the tail.
For C0917 v111 the prime is two, the unweighted depth is \(3j\mu/2\le M_0<(\log2)/8\) and the signed depth is \(j\mu/2>0\).
The fixed-prime specialization has scale \(b'=j/2\), empty selected subset and no omitted harmonics.
The compressed Euler list is integral, each negative exterior base squares to a positive one, and positive signed depth leaves a pole incompatible with finite Euler support.
Under a bounded normalized difference cost, at the \(l\)-th occupied index \(N\) the radial and reflection estimates give a single interpolation cost through \(2N\) bounded by a constant times
\[
 \frac{m(F_j-F_{j/2})+(1+M_0)(1+l)^2+M_0}{b'}.
\]
One common bound works eventually for each fixed \(l\).
Choose \(l\) above the resulting uniform mass bound of v110 (2), then take \(b'\) large enough that its trimmed range includes \(N\).
This contradicts integral mass at least \(l\).
The fixed factor \(j/b'=2\) preserves divergence, and \(m(A-B)\le H(A,B)+\log 2\) transfers it to \(\log A_{0,k}/(Mj)\) by v183.

These applications impose their respective measure conditions only at the indicated level.
The separation choice can preserve every normalized mass to the prescribed additive accuracy.
Neither conditional divergence supplies an actual shrinking sequence or the upper estimate that would contradict its existence.
The unrestricted alternative remains open.

### Evidence and registration limits

I found the source identifications and applicability sufficient at the scopes below.
I checked the cited passages of the Corvaja–Zannier preprint and reused recorded source inspections for the other established inputs, without a new full audit of any external proof.
I checked the present arguments where the earlier reviewed texts differ, in particular the explicit positive reciprocity convention and source credits in v183, the field calculation in v42 and the sampling argument in C0147 v202.
The proof texts before assessment history, with LF endings and one final newline, match the recorded digests for C0147 v200 in R1474 and C0917 v111 in R1763, v110 in R1693, v26 in R1545 and v24 in R1543.
I used the deeper estimates at their reviewed scopes.
R0515 records self-review for norm descent, which I also checked directly.

The candidate declares `#proof` twice through its explicit anchor at line 106 and heading at line 107.
Both identify the same mathematical section, but the local anchor count is two.
The file binding below covers that entire section by line range and the separate bindings identify every argument by its unique anchor.
A decision using the generic `#proof` fragment would require a unique locator.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v184 statement](../../claims/Yin_C_G0917_v184.md#statement) | Full hypotheses, both choices, separation (1)–(4), rank (5) and fixed-tower quantifiers. |
| [Finding](#finding) | [Tower labels](../../claims/Yin_C_G0917_v184.md#labels) | Reduced denominator, positive exponents, norm convention, products, representatives and loss. |
| [Finding](#finding) | [Complete proof section](../../claims/Yin_C_G0917_v184.md) | Both declarations of `#proof` at lines 106–107 and the entire argument at lines 106–363 of the identified file, including the comparison plan. |
| [Finding](#finding) | [Relative norms](../../claims/Yin_C_G0917_v184.md#norms) | Auxiliary levels, irreducibility, degree cutoffs, signs in (6) and both involution exclusions. |
| [Finding](#finding) | [Pairs of conjugates](../../claims/Yin_C_G0917_v184.md#independence) | Positive height, dependence up to torsion and the equal-level and different-level cases. |
| [Finding](#finding) | [Orbit rank](../../claims/Yin_C_G0917_v184.md#rank) | Averages, cyclic components, exact formula (7), both bounds and all relations by coset repetition. |
| [Finding](#finding) | [Odd numerator](../../claims/Yin_C_G0917_v184.md#mass) | Local cancellation, splitting congruence, dyadic correction and both height errors. |
| [Finding](#finding) | [Intersections](../../claims/Yin_C_G0917_v184.md#intersection) | All distinct triples, fixed places, exceptional sets, finite positive parts and (8). |
| [Finding](#finding) | [Rational primes](../../claims/Yin_C_G0917_v184.md#rational) | Enumeration at one top prime, largest exponent, simultaneous divisors, gcds and both lcms. |
| [Finding](#finding) | [Example at 257](../../claims/Yin_C_G0917_v184.md#example) | Degree preservation and each congruence at the three reductions. |
| [Finding](#finding) | [Information retained](../../claims/Yin_C_G0917_v184.md#recovery) | Full evaluation rank, recovery with the original ideals, coprime rational pairs and the ambiguity between \(P(z)\) and \(P(-z)\) after even powers. |
| [Finding](#finding) | [Order of limits](../../claims/Yin_C_G0917_v184.md#limits) | Fractions, arbitrary tolerances and cutoffs, prime exclusion, both conditional tests and their limits. |
| [Finding](#finding) | [C0917 v183 adoption](../../claims/Yin_C_G0917_v183.md#decision-reconstruction-at-split-primes) | Selected proof, convention and source clarifications and scope of R1801. |
| [Finding](#finding) | [C0917 v183 ideals](../../claims/Yin_C_G0917_v183.md#statement) | Real nonzero inputs, dyadic conditions, (1)–(2) and the need for the denominator. |
| [Finding](#finding) | [C0917 v183 polynomials](../../claims/Yin_C_G0917_v183.md#polynomial) | Positive reversal, fixed degree, centering and integrality. |
| [Finding](#finding) | [C0917 v183 finite places](../../claims/Yin_C_G0917_v183.md#valuations) | Fractional valuations in (4), exact orders, Frobenius and complete splitting. |
| [Finding](#finding) | [C0917 v183 height](../../claims/Yin_C_G0917_v183.md#height) | Product of absolute sines and single-shift estimate (1). |
| [Finding](#finding) | [C0917 v183 uniqueness](../../claims/Yin_C_G0917_v183.md#uniqueness) | Conjugation quotient, strict sector, (5), local divisibility and incompatible numerator norms. |
| [Finding](#finding) | [C0917 v183 recovery](../../claims/Yin_C_G0917_v183.md#recovery) | Monicity, unit phase, full coefficient recovery and distinction from scalar norms. |
| [Finding](#finding) | [C0917 v183 pair](../../claims/Yin_C_G0917_v183.md#pair) | Common ideal, uniform comparison (7), both tests and the whole exponent normalization in (8). |
| [Finding](#finding) | [C0917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Dyadic degree, integral basis, ramification, real subfield, cyclic action and involution down to grid size four. |
| [Finding](#finding) | [C0911 v1 powering](../../claims/Yin_C_G0911_v1.md#digits) | Full powers, coefficient congruence, unit extraction, norm descent and strict reciprocity threshold. |
| [Finding](#finding) | [C0345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Equal-height argument for a pair of conjugates, including nonunits. |
| [Finding](#finding) | [C0345 v832 intersections](../../claims/Yin_C_G0345_v832.md#intersection) | Pairwise minima and rational norm comparison for integral differences as precedent only. |
| [Finding](#finding) | [C0345 v832 assignment](../../claims/Yin_C_G0345_v832.md#batches) | Largest exponent and charge for discarded powers as a method only. |
| [Finding](#finding) | [C0910 v16 reciprocity](../../claims/Yin_C_G0910_v16.md#statement) | Positive reversal convention and separation of powered roots. |
| [Finding](#finding) | [C0910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation space, dimension, field coordinates and meaning of full rank. |
| [Finding](#finding) | [C0147 v200 first entries](../../claims/Yin_C_G0147_v200.md#window) | Fourth quantity, least dyadic entry, doubling lower bound and divergence by exclusion of bounded subsequences. |
| [Finding](#finding) | [C0147 v202 grid](../../claims/Yin_C_G0147_v202.md#grid) | Both sampling bounds, nonvanishing, resultants and the integrated pencil. |
| [Finding](#finding) | [C0147 v202 error](../../claims/Yin_C_G0147_v202.md#interpolation) | One-sided error, integrability, signed mean correction and convexity. |
| [Finding](#finding) | [C0917 v111 normalized difference](../../claims/Yin_C_G0917_v111.md#statement) | Condition (1) and first limit of (2) at prime two without corrections. |
| [Finding](#finding) | [C0917 v111 products](../../claims/Yin_C_G0917_v111.md#data) | First part of (5) for one fixed prime with empty selected subset. |
| [Finding](#finding) | [C0917 v111 Euler list](../../claims/Yin_C_G0917_v111.md#identity) | Integral coefficients, reflected logarithm, exterior signs and surviving pole. |
| [Finding](#finding) | [C0917 v111 omitted terms](../../claims/Yin_C_G0917_v111.md#missing) | The omitted part is identically zero here. |
| [Finding](#finding) | [C0917 v111 contradiction](../../claims/Yin_C_G0917_v111.md#radial) | Uniform cost eventually at each fixed occupied rank and trimmed endpoint. |
| [Finding](#finding) | [C0917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Return from half the exponent to the full exponent at prime two. |
| [Finding](#finding) | [C0231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm-product calculation (17)–(19), degree decrease and preservation of units and positive small measure. |
| [Finding](#finding) | [C0147 v56 phase](../../claims/Yin_C_G0147_v56.md#gram) | Full square list and common real phase at the auxiliary grid. |
| [Finding](#finding) | [C0147 v56 conjugate ideals](../../claims/Yin_C_G0147_v56.md#ideals) | Reduced norm and finite height of the fractional transform. |
| [Finding](#finding) | [C0147 v56 dyadic estimate](../../claims/Yin_C_G0147_v56.md#digits) | Product-formula floor (4) and its loss divided by the grid size. |
| [Finding](#finding) | [C0147 v58 norms](../../claims/Yin_C_G0147_v58.md#budget) | Integral norm and its reduced divisor at fixed input. |
| [Finding](#finding) | [C0147 v58 limit](../../claims/Yin_C_G0147_v58.md#limit) | Passage to the doubling integral with the input fixed. |
| [Finding](#finding) | [C0904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | One further digit per iteration of the coefficient map at two. |
| [Finding](#finding) | [C0345 v206 matrix form](../../claims/Yin_C_G0345_v206.md#congruence) | Companion matrix interpretation and Mazur–Petrenko Theorem 1.1(ii), p. 184, for attribution. |
| [Finding](#finding) | [C0917 v22 Euler coordinates](../../claims/Yin_C_G0917_v22.md#euler) | Triangular integral recursion for a constant-one series. |
| [Finding](#finding) | [C0917 v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | Integer version of (1) at the occupied index. |
| [Finding](#finding) | [C0917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed exterior coefficients and single interpolant through twice the endpoint in (2)–(4). |
| [Finding](#finding) | [C0917 v110 interpolation](../../claims/Yin_C_G0917_v110.md#statement) | Implication (2) for one real even measure with uniform constants. |
| [Finding](#finding) | [C0917 v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Prime set consisting of two, squaring condition and logarithmic budget. |
| [Finding](#finding) | [C0917 v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Trimmed endpoint in (2) with no extra list. |
| [Finding](#finding) | [Smy08 p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker for an irreducible nonzero unit, total measure, probability integral and absolute height. |
| [Finding](#finding) | [BGH21 v5 §2](../literature/BGH21/Yin_U001.md#normalization) | Integer valuations, absolute ideal norms and degree weights in any containing field. |
| [Finding](#finding) | [Conrad Theorem 4.1](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion on pp. 3–4 for both dyadic translates. |
| [Finding](#finding) | [CZ05 Proposition 2](../literature/CZ05/Yin_U001.md#s-unit-gcd) | All-place statement for units outside a fixed set and scope of the ordinary-unit illustration. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | Preprint version and page correspondence. |
| [Finding](#finding) | [CZ05 title page](../../literature/pdf/CZ05.pdf#page=1) | Author and arXiv v2 identification. |
| [Finding](#finding) | [CZ05 conventions](../../literature/pdf/CZ05.pdf#page=2) | Equation (1.3) and Section 2 on pp. 2–3 for the logarithmic sign, places and absolute height. |
| [Finding](#finding) | [CZ05 inequality](../../literature/pdf/CZ05.pdf#page=7) | Proposition 2 and (2.8) with fixed field, finite set, tolerance and finite exceptions. |
| [Finding](#finding) | [CZ05 exceptional groups](../../literature/pdf/CZ05.pdf#page=13) | Connected subgroups in the conclusion of the proof of Proposition 2. |
| [Finding](#finding) | [Sutherland Lecture 6](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14, p. 9, with full integral power basis and distinct linear factors. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization and integrable logarithms for the grid comparison. |
| [Finding](#finding) | [Hayman (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary zeros after removing any zero at the center. |
| [Finding](#finding) | [Smy08 §5.1](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Equation (15) in the unit reduction and the survey sign convention. |
| [Finding](#finding) | [Smy71 p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for positive reciprocity at the nonzero nontorsion endpoint. |
| [Finding](#finding) | [Field decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Selection of field argument and source clarifications. |
| [Finding](#finding) | [Powering decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Use of descent and the nonreciprocal bound. |
| [Finding](#finding) | [Window decision](../../claims/Yin_C_G0147_v200.md#decision-remove-corrections) | Selected first-entry proof and R1474. |
| [Finding](#finding) | [Grid decision](../../claims/Yin_C_G0147_v202.md#decision-single-grid) | Selected two-sided estimate and R1478. |
| [Finding](#finding) | [Difference decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selection of R1693 and qualification on the earlier mass. |
| [Finding](#finding) | [Interpolation decision](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selection of the single-measure estimate and R1692. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Earlier independent v183 review, including the reciprocity qualification and both test interfaces. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Dyadic field argument and Milne v3.08, Propositions 3.53 and 6.2, at the recorded attribution scope. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Field facts independent of input size, including the last quadratic step. |
| [Finding](#finding) | [R0562 v264](Yin_R_G0562_v264.md#finding) | Equality of heights and reduction to signed exponents. |
| [Finding](#finding) | [R0562 v974](Yin_R_G0562_v974.md#finding) | Integral norm comparison and prime assignment only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Perturbation basis and rational observation rank. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Unit reduction, all-power descent, reciprocal threshold and powering. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed norm identity and existence descent only. |
| [Finding](#finding) | [R0562 v1967](Yin_R_G0562_v1967.md#finding) | Powering contraction and iterated congruence at two. |
| [Finding](#finding) | [R0562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Matrix congruence and source attribution. |
| [Finding](#finding) | [R1474](Yin_R_G1474_v1.md#finding) | First-entry limit and bounded-subsequence implication for the uncorrected logarithm. |
| [Finding](#finding) | [R1309](Yin_R_G1309_v1.md#finding) | Dyadic valuation and constants in the product-formula estimate. |
| [Finding](#finding) | [R1311](Yin_R_G1311_v1.md#finding) | Fixed-polynomial limit and surviving lower bound. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Earlier sampling estimates compared with the current proof. |
| [Finding](#finding) | [R1798](Yin_R_G1798_v1.md#finding) | Later sampling check and uncorrected prime two specialization. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Difference argument, earlier-mass qualification and underlying interpolation input. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Current v111 text at the fixed prime and trivial corrections. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Euler recursion for a constant-one series. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Uniform radial estimate for integral pairs. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reflection and interpolation cost through twice the occupied index. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure estimate (2) and its uniform trimmed range. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted positive gap for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives and total measure, without completion review. |
| [Finding](#finding) | [Allocation of 15 December 2026](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation requirement and limits of the two tests. |
