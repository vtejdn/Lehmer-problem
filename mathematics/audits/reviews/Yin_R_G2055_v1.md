---
author: Yin
---

# Independent review of the two prime restrictions on the cost of a multiple

## Finding

At 2026-12-20T18:42 UTC I found the full argument of [C147 v236](../../claims/Yin_C_G0147_v236.md#statement) mathematically supported at its stated scope, including the prescription limit, both restricted suprema, the count of distinct primes and the conditional implication for records.
The fixed-modulus prime-element theorem stated in Kai22 suffices as an established external input.
I found separate problems with broader assertions in that source, detailed below, which limit what I can endorse about its proof.
The sufficient estimate on shrinking records remains unproved.
This is a key-step review with no Claim assessment or Task completion decision.

I reviewed for Sheng Yin in a fresh isolated Codex context outside development and repair, with the assigned proof, Task requirements, applicable rules and necessary dependencies, without proposer dialogue or defenses.
I checked the entire supplied working file through line 352 before any decision append, with SHA-256 `6265D1D7EB2EEA4388D489B9DDBE19C5FDEF1C5285CC0DDF894F9B5234EF762C`.
I formed my initial findings from the candidate and the relevant mathematical bodies before consulting dependency decisions, prior findings or the new Kai22 source.
I then checked the source passages, prior review relationships, bindings and actual uses.

### Cost and balancing

Each root of the monic reciprocal irreducible \(F\) is an algebraic unit, and inversion pairs the roots without fixed points, so \(d\) is even.
Positive measure forces an exterior root and hence an interior one, so neither an expanding polynomial nor its reversal can vanish at any conjugate.
The monic resultant is the signed field norm, and the total logarithmic measure of an expanding monic polynomial is the logarithm of its absolute constant term.
Monic division identifies the remainder coefficients with the coordinates in the integral basis of the order \(O\), so the finite maximum defining \(e_2\) uses precisely that order.

The choice \(G=F,\ b=1\) gives finiteness and \(\deg G\ge bd\) gives \(B\ge\lambda>0\).
The expanding degree tails in v229 (2) give the lower bound on the unrestricted expanding supremum, and each individual expanding polynomial is nonreciprocal and satisfies the upper bound there.
Thus \(R(Z)\le Bw(Z)\) even at small degree.
For every candidate in (3) the norm of the unit has absolute value one, so \(R(Z)=S\) gives \(w(Z)\ge S/B\), also with the symmetric restriction.

The reversed factors of \(Q\) have roots strictly inside the circle, and conjugate pairing makes the factor comparison valid with no change in absolute scale.
The squared-distance identity gives equality on the circle and strict domination by the reversal outside, so \(A>R(Q)\ge0\).
Inversion exchanges the two values up to the factor \(\alpha_i^n\), giving the claimed relation between the maxima.
The class of \(\alpha\) is invertible in the finite ring \(O/mO\).
The increasing function \(kA+2d\log k\) gives a largest admissible multiple of \(4s\) for large \(S\), tending to infinity, and testing the next multiple gives
\[
 k^2\le L< e^{4sA/d}(k+4s)^2.
\]
In particular \(\log L=O(\log(2k))\) for fixed \(F,Q,p_0\).

The logarithmic target has sum \(d\log L+kA-S=0\) over all embeddings.
On identifying conjugate coordinates this is the hyperplane with complex weights two.
The sign and reduction kernels have finite index, hence the unit logarithms in their intersection have bounded covering radius in that hyperplane.
For the symmetric problem the nontrivial involution and quadratic equation give degree two over \(K^+\), and the integral generator of \(K^+\) gives a full order there.
After subtracting \((kn/2)\log|\alpha_i|\), the target is constant on the two lifts of each embedding of \(K^+\), still conjugation invariant and of sum zero downstairs.
The unit theorem therefore applies also for mixed signature and in dimension zero.
A totally positive unit of \(O^+\) in the required residue kernel stays in the corresponding kernel of \(O\), and \(kn/2\) is even and divisible by \(s\).
These two fixed lattices give common constants in (6) depending only on \(F,p_0\), without any bound on the original shape of \(z\).

### Interpolation, rounding and the limit

At every real node of \(I\) the denominator in \(a_i\) is positive, as is the numerator.
Conjugate choices of argument are possible even for negative values at nonreal nodes by taking opposite signs of \(\pi\).
The fixed Lagrange basis therefore gives a real \(D_0\) with uniformly bounded coefficients.
If \(H_I\) is the sum of the disk suprema of that basis, truncation through degree \(h\) in the exponential series and the nodal correction cost at most
\[
 (1+H_I)\sum_{r>h} C_0^r/r!.
\]
A common \(h\) makes this less than \(e^{-C_0}/2\), giving (7) with \(c_0=e^{-C_0}/2\) and a common degree and coefficient bound for \(D\).
This also bounds all exterior evaluations.

On exterior nodes the parenthesis in \(E\) is bounded by \(C+\max_{i\notin I}|D(\alpha_i)|\).
The finite sum of the circle norms of the fixed \(P_i\) weighted by \(|\alpha_i|^{d-l}\) tends to zero through multiples of \(s\).
Thus a single positive multiple \(l\) of \(s\) exceeding \(d\) plus the uniform bound on \(\deg D\) can make \(\max_{\mathbb T}|E|\le c_0/4\) for every \(Q,k,z,\lambda\).
Conjugate pairing makes \(E\) real, its interior nodal values vanish, and at each exterior node the second summand of (8) contributes exactly \(\eta_i-Lu_i^k D(\alpha_i)\).
The first two summands have degree below \(kn+l\), leaving the last one to give monicity.
After division by \(Q^k\) the second summand costs at most \(c_0 L/4\) on the disk and the third at most \(\max_{\mathbb T}|F|\), eventually at most \(c_0L/4\).
The lower bound \(c_0L/2\) follows by subtraction throughout the disk.

Since \(s\mid N\), (3) gives \(\eta-\alpha^N-p_0\in mO\), so the power basis supplies \(U\) of degree below \(d<N\).
The two monic representatives agree at all \(d\) simple roots and their difference has degree below \(N\).
After removing \(F\), reduction modulo \(Q\) and successive cancellation prove independence of the first \(n\) shifts since \(Q^*\) is invertible modulo \(Q\) over the reals.
Their \(n(a+1)\) dimensions fill all degrees below \(n(a+1)\), and shifts through \(b-n\) fill all degrees below \(na+b=N-d\), including \(n=1\) and \(b=n\).
Redundancy of the full family causes no problem since any real representation can be rounded.
Each error coefficient after rescaling is at most \(m/2\) in absolute value.
There are \(b(a+1)=O_{F,Q,p_0}(k)\) terms and \(a-k=\lfloor(l-d)/n\rfloor-1\) is fixed, with \(\min_{\mathbb T}|Q|>0\) even when that exponent is negative.
All disk maximum estimates apply to functions holomorphic on a neighborhood of the closed disk.
The resulting error divided by \(Q^k\) is \(O_{F,Q,p_0}(k)=o(L)\) uniformly in \(z\).

Thus rounding preserves the value, congruence and leading term, and the quotient stays bounded above and below in modulus by positive multiples of \(L\) on the disk.
This excludes boundary roots as well and gives (9) at zero.
The prescribed nonleading coefficients and exact constant residue give monic Eisenstein irreducibility at \(p_0\).
When \(\iota z=z\), \(\iota\eta=\alpha^{-kn}\eta\), so reversal contributes precisely \(\alpha^{N-kn}=\alpha^l\).

For each fixed auxiliary \(Q\), \(w(Z)=k w(Q)+O(\log(2k))\) and \(S=kA+O(\log(2k))\) uniformly over all permitted generators.
Choosing \(R(Q)/w(Q)>\theta\) first gives \(w(Q)/A<1/\theta\), while \(W(z)/S\ge1/B\).
Letting \(\theta\uparrow B\) after the large-\(S\) bound proves (4) in both cases without varying \(Q\) inside a limit.
Positive integers in the class \(1+p_0\bmod p_0^2\) already give unbounded \(S\) in the symmetric domain.

### Divisibility at two

The norm of a nonzero element of \(2^eO\) has absolute value at least \(2^{ed}\).
For \(p_0=3\) and \(e\equiv2\bmod6\), the symmetric \(z=2^e\) is \(4\bmod9O\) and \(S=ed\log2\).
A unit cannot belong to \(2O\), so \(e_2(Z)=e\), \(Z(\alpha)O=2^eO\) and equality holds in the norm bound.
The construction gives the upper limit for the restricted infimum even if (2) allows more units than (3), and the universal norm bound gives the lower limit.
Here \(l=l(F,3)\) works for every price and \(N\) tends to infinity.
Over \(\mathbb Z/2^e\mathbb Z\) monic division still gives a unique remainder, so divisibility there is \(e_2(Z)\ge e\).
Increasing \(e\) by at most five changes the denominator by a factor tending to one.

### The prime supply and its source boundary

I checked the relevant passages in the retained 30-page preprint by Wataru Kai, arXiv:2209.11816v3 of 8 September 2026, SHA-256 `F835D20E95B6F8738FD29B7BD7ABF38B33B2560E05414CA34DA41D44BEF95E42`.
I accept the classical prime-element estimate in Theorem 1.2.1, p. 2, (1.2)–(1.3), at statement and applicability depth for the fixed modulus here.
I checked Kai's formulation for open convex sets in a common ambient bound, without attributing that precise formulation to the original Mitsui paper.

Continuity at the indicated point of norm \(3/2\) gives the required open box with compact closure, including when there are no real places.
Use \(T=C X^{1/d}\) as Kai's size parameter, with \(C\) strictly above the coordinate bounds of the fixed box.
The additive volume is \(X\operatorname{vol}(\Omega)\) since each complex coordinate contributes two real dimensions.
The modulus has fixed norm \(m_0^d<(\log T)^2\) eventually and the class of \(-1\) is invertible.
The sum in (1.3) runs over prime elements with no quotient by units.
Its leading coefficient is \(w_K/(\varphi_K(\mathfrak q)2^{r_1}\pi^{r_2}h_K R_K)>0\) and its error is \(o(T^d)=o(X)\).
I also checked the specialization described in Kai22-U001 of Theorem 3.1.1 with the unit ideal and \(N_{\rm Kai}=T^d\).
Condition (3.1) holds eventually, the displayed error in (3.2) is \(o(X)\), and a term with the stated fixed \(\beta<1\) and character of modulus one contributes at most \(O(X^\beta)\) since the norms exceed \(X\).

There are limits to this latter comparison.
Under the character definition on p. 8, Theorem 2.3.2 on p. 9 is false for arbitrary characters as printed.
For example, the inverse idèle norm to the power \(i\) is trivial on principal idèles by the norm product formula and on the local unit groups at finite places, with ideal values \((\mathrm N\mathfrak p)^i\).
It varies nontrivially on positive real scalars and is nonreal, so neither of the stated main terms applies.
The trivial-character assertion for fixed modulus would give the weighted counting function \(A(t)=t+o(t)\) away from that modulus.
Partial summation then gives \(t^i A(t)-i\int_1^t A(u)u^{i-1}\,du=t^{1+i}/(1+i)+o(t)\), contradicting the asserted \(o(t)\) for this twist.
The Fourier characters in (4.1) on p. 13 factor through the quotient by positive real scalars, which excludes this example.

There is also a problem with the valuation coordinates in the printed derivation.
In §3.3.2 on p. 12, \((\pi)=\mathfrak p\mathfrak a_\lambda\) need not have zero valuation away from \(\mathfrak p\) and the modulus for a general representative.
Even for the unit ideal in (C.7) on p. 27, the lifts \(-1\) and \(m_0-1\) have the same invertible residue but different valuations away from the modulus since \(m_0-1>1\) is coprime to \(m_0\).
The target on pp. 28–29 fixes those coordinates.
I do not certify this derivation or the general refinement.
Neither the character estimate nor the choice of a lift for (C.7) enters the fixed-modulus formula (1.3) used above.
These objections concern the additional source argument and do not refute the classical estimate or leave a missing step in v236 at the stated external-input depth.

### From elements to the individual resultants

Each logarithmic weight is at most \(\log(2X)\).
Ratios of two generators of the same ideal are units with every embedding bounded by the fixed ratio of the upper and lower coordinate bounds, so coefficient finiteness bounds their number independently of \(X\).
The degree sum bounds the number of prime ideals above a rational prime by \(d\), including ramification.
A prime of residue degree \(f\ge2\) has norm \(p^f<2X\), so all such elements together cost \(O_{F,M}(\sqrt X)\).
The remaining multiplicity per rational prime is bounded, leaving \(\gg_{F,M}X/\log X\) distinct primes.

The signs in the box give positive norm and multiplication in an integral basis is congruent to \(-I_d\) modulo \(m_0\).
Its determinant is therefore \(1\bmod m_0\) since \(d\) is even.
The index \(j_0\) annihilates \(\mathcal O_K/O\), so \(z+1\in4MO\) and \(z\equiv3\bmod4O\).
The prescribed unit has positive norm one, giving the required signed resultant.
Since \(\max(\theta,\lambda/2)<B\), the choice of \(Q\) gives
\[
 A>R(Q)>\lambda n/2+d\,m(Q)/2>m(Q).
\]
Consequently \(\log p=S\) eventually exceeds both \(m(Z)\) and \(\theta w(Z)\), with \(N\to\infty\) uniformly for the counted generators.
A fixed lower degree cutoff changes only the threshold.
Removing primes dividing the nonzero discriminant loses at most finitely many.

Multiplication by \(Z(\alpha)\) on the original order has determinant \(p\) and cokernel of order \(p\).
Reduction gives \(O/(pO+Z(\alpha)O)\cong\mathbb F_p[X]/(\bar F,\bar Z)\) of dimension one, hence the gcd is linear.
A prime ideal dividing two conjugate values would lie above \(p\) because the product over all \(d\) embeddings equals \(p\), yet the discriminant makes the corresponding two reduced roots distinct in its residue field.
This contradicts linearity even over the extension field.
The count gives a restricted prime supremum at least \(\theta\) for every \(0<\theta<B\), and v229 bounds it above by \(B\).

### Earlier evidence and the remaining quantifier

The predecision texts of C147 v225, v226, v229, v233 and C933 v35, v81 match the digests in R2033, R2040, R2046, R2051, R1890 and R2027 respectively.
For C933 v67 the digest in R2011 is recovered on excluding the later Mah64 citation line, outside the number-field facts used here.
I reused R2046 for the unchanged cost identity and record inequality and checked their application here.
In particular the two exterior circles in v229 meet the symmetry and diameter conditions of OS23 v2, and the added circle offsets the logarithmic deficit for every integral test.
Eventual containment of the complete orbits away from zeros of \(F\) allows the two logarithmic averages.
The radial displacement tends to zero before the smoothing is removed, with \(F,\lambda\) fixed.
The kernel argument of v233 needs only coprimality of \(Q,Q^*\) and the displayed degree bounds, independently of any degree loss under powers of \(\alpha\).
I checked the new interpolation and rounding directly.
The ideal statements concern maximal orders, while the determinant-index calculation applies on any full lattice preserved by the multiplier.
The qualification in R2011 about scalar lifts on higher prime-power quotients is immaterial to these uses.

Failure of the unrestricted gap would force strict decreases of the minimum through bounded degrees, by coefficient finiteness at \(M\le2\).
Eventually content, leading and constant coefficients have absolute value one, and removal of zero roots or passage to a positive factor of smaller degree would contradict strict decrease.
Smyth's strict threshold gives reciprocity for the original records.
A power degree drop to a proper subfield would give a lower-degree unit of positive measure at most the record by the relative norm, since the extending embeddings have equal moduli over each embedding of the subfield.
Thus the first crossing gives a monic irreducible reciprocal \(F\) with \(1\le 2^j\mu=m(F)<2\) and \(j\to\infty\).
By v229 (8), the square of the maximum of the two charges per copy at \(\lambda=1\) dominates their product, at least \((j+1)\log 2/(6+\log 2)\).
The bound survives the infimum.
An \(o(\sqrt j)\) upper bound for either restricted supremum along an infinite subsequence of every shrinking sequence would contradict it.
The two tests use separate polynomials and supply no such estimate as the fields vary.

I found the source support sufficient for these specific uses, subject to the distinctions above.
I did not re-audit the complete external proofs or review a full resolution of either alternative of the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithm, the two alternatives and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the individual Task and the question about multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, with content, multiplicities and leading coefficient, without degree normalization. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v236.md#origin) | Opening claims, comparison with v233 and the role of the prime-element input. |
| [Finding](#finding) | [Standing assumptions](../../claims/Yin_C_G0147_v236.md#statement) | All fields, orders, inverse pairs, degree, price, total measure, divisibility and coefficient length. |
| [Finding](#finding) | [Two tests](../../claims/Yin_C_G0147_v236.md#tests) | Definitions and all of (1)–(2), both simultaneous restrictions, degree tails, progression and distinct-prime count. |
| [Finding](#finding) | [Prescribed generators](../../claims/Yin_C_G0147_v236.md#prescription) | All hypotheses and quantifiers in (3)–(4), empty infimum, symmetric version and degree congruence. |
| [Finding](#finding) | [Balancing](../../claims/Yin_C_G0147_v236.md#proof) | Cost input, ratio of reversed values, positivity, (5)–(6), both unit lattices and constants. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v236.md#interpolation) | Boundary and real nodes, uniform nonvanishing in (7), fixed shift, exterior correction and (8). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v236.md#rounding) | Congruence representative, full kernel, coefficient errors, expansion, (9), irreducibility, reversal and ordered limits. |
| [Finding](#finding) | [Powers of two](../../claims/Yin_C_G0147_v236.md#two) | Exact exponent, ideal, resultant, fixed ratio, restricted infimum and all-exponent modular variant. |
| [Finding](#finding) | [Prime resultants](../../claims/Yin_C_G0147_v236.md#prime) | Box and count, removal of associates and higher degrees, signs, congruences, strict inequalities and coprimality. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0147_v236.md#limits) | The sufficient subsequence hypothesis for either test and the absence of a growing-degree estimate. |
| [Finding](#finding) | [Single multiple](../../claims/Yin_C_G0147_v229.md#statement) | The unchanged cost, positivity, individual upper bound and expanding degree tails in (2). |
| [Finding](#finding) | [Cost duality](../../claims/Yin_C_G0147_v229.md#dual) | The degree point and logarithmic tests underlying the two bounds. |
| [Finding](#finding) | [Single inputs](../../claims/Yin_C_G0147_v229.md#upper) | Nonreciprocal bound including every expanding polynomial, with the normalization of (6). |
| [Finding](#finding) | [Expanding orbits](../../claims/Yin_C_G0147_v229.md#source) | Two-circle construction and order of limits giving expanding degree tails. |
| [Finding](#finding) | [Product bound](../../claims/Yin_C_G0147_v229.md#records) | The first dyadic entry, (8) for every multiple and implication at price one. |
| [Finding](#finding) | [Cost decision](../../claims/Yin_C_G0147_v229.md#decision-one-multiple-and-all-resultants) | Selection of the fixed arguments and R2046. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent evidence for the unchanged cost identity, realization and record bound. |
| [Finding](#finding) | [Earlier replacement](../../claims/Yin_C_G0147_v233.md#statement) | Comparison only, with the stronger hypothesis on powers excluded here. |
| [Finding](#finding) | [Earlier parameter](../../claims/Yin_C_G0147_v233.md#sieve) | The free integer in (7) for the comparison in the opening. |
| [Finding](#finding) | [Earlier kernel](../../claims/Yin_C_G0147_v233.md#rounding) | Real span and circle error in (6), rechecked here with the new shift and modulus. |
| [Finding](#finding) | [Replacement decision](../../claims/Yin_C_G0147_v233.md#decision-coprime-expanding-replacement) | The selected earlier kernel argument and its actual scope. |
| [Finding](#finding) | [R2051](Yin_R_G2051_v1.md#finding) | Independent coverage of v233 rounding, without extending its finding to the new interpolation. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded one-variable convention with all multiplicities and no division by degree. |
| [Finding](#finding) | [Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Root product with monic first argument and signed norm in the stated order. |
| [Finding](#finding) | [Logarithmic lattice](../literature/Con26/Yin_U002.md#con26-u002) | Full orders in arbitrary signature and the corrected complex weights. |
| [Finding](#finding) | [Conrad on orders](../../literature/pdf/Con26.pdf#page=4) | Section 3 embedding and norm for a full order. |
| [Finding](#finding) | [Conrad on logarithms](../../literature/pdf/Con26.pdf#page=6) | Pages 6–7 on the weighted map and full lattice, using the established compactness input. |
| [Finding](#finding) | [Conrad on rank](../../literature/pdf/Con26.pdf#page=7) | Discreteness and cocompactness at the two order interfaces. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Recorded monic hypotheses at an arbitrary prime. |
| [Finding](#finding) | [Conrad on irreducibility](../../literature/pdf/Con26d--author.pdf#page=3) | Theorem 4.1 and its reduction argument on pp. 3–4. |
| [Finding](#finding) | [Disk estimates](../literature/ABR01/readme.md#selected-poisson-attribution) | Background for the maximum principle on functions continuous up to the boundary. |
| [Finding](#finding) | [Positive kernel](../../literature/pdf/ABR01.pdf#page=22) | Proposition 1.20 on printed p. 14, positivity and unit mass. |
| [Finding](#finding) | [Harmonic reproduction](../../literature/pdf/ABR01.pdf#page=23) | Theorem 1.21 on printed p. 15, applicable to real and imaginary parts of the holomorphic quotients. |
| [Finding](#finding) | [Realization input](../literature/OS23/readme.md#realization) | Scope of the v2 statement used through v229. |
| [Finding](#finding) | [OS23 v2 diameter](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Equations (1)–(2) and the circle value under inclusion. |
| [Finding](#finding) | [OS23 v2 orbits](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1 on complete conjugate sets and eventual containment. |
| [Finding](#finding) | [OS23 v2 theorem](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3) and Theorem 1.2 for the symmetric union at statement and applicability depth. |
| [Finding](#finding) | [Kai edition](../literature/Kai22/readme.md) | The Edition section identifies the retained preprint and distinguishes its formulation from that of Mitsui. |
| [Finding](#finding) | [Kai22-U001](../literature/Kai22/Yin_U001.md#kai22-u001) | Scope of the recorded theorem acceptance and limits on source proof inspection. |
| [Finding](#finding) | [Prime elements](../literature/Kai22/Yin_U001.md#elements) | Generators of prime ideals in the maximal order, associates and absolute norms. |
| [Finding](#finding) | [Fixed modulus](../literature/Kai22/Yin_U001.md#estimate) | The ordinary estimate and comparison with the displayed exceptional term at a common ambient size. |
| [Finding](#finding) | [Kai title page](../../literature/pdf/Kai22.pdf#page=1) | Author, title, version and date of arXiv:2209.11816v3. |
| [Finding](#finding) | [Kai Theorem 1.2.1](../../literature/pdf/Kai22.pdf#page=2) | The actual input (1.2)–(1.3), convex open set, invertible residue, main coefficient and error at fixed modulus. |
| [Finding](#finding) | [Kai §1.3](../../literature/pdf/Kai22.pdf#page=3) | Common coordinate bound and distinction from unequal bounds. |
| [Finding](#finding) | [Kai §1.5.2](../../literature/pdf/Kai22.pdf#page=6) | Unit ideal for the trivial class and the role of associates. |
| [Finding](#finding) | [Kai conventions](../../literature/pdf/Kai22.pdf#page=7) | Prime-element summation, totient and parameters for the error. |
| [Finding](#finding) | [Kai §2.1](../../literature/pdf/Kai22.pdf#page=8) | Character domain relevant to the norm twist objection. |
| [Finding](#finding) | [Kai exceptional term](../../literature/pdf/Kai22.pdf#page=9) | The stated real exponent and character bounds, with the separate objection to Theorem 2.3.2. |
| [Finding](#finding) | [Kai Theorem 3.1.1](../../literature/pdf/Kai22.pdf#page=10) | Specialization of (3.1)–(3.2) at the unit ideal and the size of the possible secondary integral only. |
| [Finding](#finding) | [Kai §3.3.2](../../literature/pdf/Kai22.pdf#page=12) | Limitation of the asserted diagonal valuations for general class representatives. |
| [Finding](#finding) | [Kai (4.1)](../../literature/pdf/Kai22.pdf#page=13) | Restriction to characters on the quotient by positive real scalars. |
| [Finding](#finding) | [Kai Appendix A](../../literature/pdf/Kai22.pdf#page=20) | Embeddings and absolute norm in §§A.1–A.2. |
| [Finding](#finding) | [Kai size and volume](../../literature/pdf/Kai22.pdf#page=21) | Ordinary complex modulus and additive Lebesgue measure in §§A.4–A.5. |
| [Finding](#finding) | [Kai (C.7)](../../literature/pdf/Kai22.pdf#page=27) | Dependence on the lift outside the modulus. |
| [Finding](#finding) | [Kai Proposition C.2.4](../../literature/pdf/Kai22.pdf#page=28) | Comparison with the fixed valuation coordinates on pp. 28–29 only. |
| [Finding](#finding) | [Number-field facts](../../claims/Yin_C_G0933_v67.md#sources) | Prime degrees and ideal norms over the rationals, with no power-basis hypothesis for the maximal order. |
| [Finding](#finding) | [Prime degree selection](../../claims/Yin_C_G0933_v67.md#decision-primes-on-joint-returns-at-powers) | Selected lecture statements and R2011 qualification only. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent evidence on the degree sum and norms excluding the scalar-lift assertion. |
| [Finding](#finding) | [Lattice index](../../claims/Yin_C_G0933_v81.md#reduction) | Multiplication determinant on a full order, checked for the multiplier here. |
| [Finding](#finding) | [Index selection](../../claims/Yin_C_G0933_v81.md#decision-products-on-a-cube) | Selected arithmetic reduction and its reviewed inputs only. |
| [Finding](#finding) | [R2027](Yin_R_G2027_v1.md#finding) | Independent evidence for the unchanged determinant and index argument. |
| [Finding](#finding) | [Degree sum](../../literature/pdf/Sut21e.pdf#page=10) | Theorem 5.35 for the maximal order in a number field. |
| [Finding](#finding) | [Prime count](../../literature/pdf/Sut21e.pdf#page=11) | Corollary 5.36, excluding the scalar-lift argument for higher powers. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 for principal ideals and multiplication. |
| [Finding](#finding) | [Prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and the residue degree in the exponent. |
| [Finding](#finding) | [Integral lattices](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12, determinant and index argument on pp. 7–8. |
| [Finding](#finding) | [Absolute norms](../../literature/pdf/Sut21c.pdf#page=8) | Lattice volume and Remark 6.13 for the absolute principal norm. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Attainment and eventual reciprocal units with degree preserved under powering. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding multiplicities and possible equality in (17)–(18). |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded strict bound applied to the original minimizer before powering. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of record selection and relative norm descent only. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0147_v226.md#records) | Initial dyadic exponent and preservation of the reciprocal pairs. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of the record and crossing hypotheses only. |
| [Finding](#finding) | [Triple](../../claims/Yin_C_G0147_v225.md#cost) | Normalization for the triple consisting of the multiple and the constant row. |
| [Finding](#finding) | [Dyadic bound](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1 at two with degree preservation on the tower. |
| [Finding](#finding) | [Tower proof](../../claims/Yin_C_G0147_v225.md#proof) | Signed multiplicities and the two resultant estimates giving the factor six. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the tower argument underlying v229 (8). |
