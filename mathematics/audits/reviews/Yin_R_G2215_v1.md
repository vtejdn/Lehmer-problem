---
author: Yin
---

# Independent review of dense Laurent polynomials at small monomials

## Finding

At 2026-12-26T19:11 UTC I found **no mathematical gap** in the [statement of C904 v280](../../claims/Yin_C_G0904_v280.md#statement), its four arguments or the stated corollaries.
This includes eventual nonvanishing and (2) for reduced lists under (1), the sharp threshold (3), and (4) for a possibly unreduced integral pair whose quotient is not a signed Laurent monomial and whose values are both nonzero at a multiplicatively independent input.
The two uniformity assertions concern dimension.
The asymptotic assertion keeps both the number of entries and the joint integral bounded.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a separate isolated context and took no part in developing or repairing the proof.
I checked the entire 288-line working candidate, 18,178 bytes, SHA-256 `3E4B260843FFE83FF3745A64AC05FA20AD709383BA522E4A96B80076D4D1C55E`.
I received the fixed target, review questions, human requirements and startup information.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then compared the selected input decisions, source evidence and the applicable findings and bindings below.
I received no proof-development discussion or author defense.
This intermediate review makes no Task decision.

### Lifting the presentation

For each individual finite support, v276 (5) gives integrability by integrating the exponential tail of the negative logarithm of one member.
Iteration of Jensen on a polynomial after a monomial shift bounds its mean log modulus below by the log modulus of its lexicographic leading coefficient.
Reversing the slice places that coefficient at the center, outside the null sets where a leading coefficient polynomial vanishes.
Thus \(0\le T_0\le T\) for each selected pair.
No uniform tail estimate over the dense lists is required.

If \(C_*\) is the length constant in C147 v203, then \(C_*(2+T_0)\le 2C_*(1+T_0)\).
Thus one can take \(C_0\ge 2C_*\) and fix \(L\) before the integer vector is chosen.
A fixed cutoff at \(-J\) for sufficiently large \(J\) gives a continuous majorant with integral less than \(T_0+1\).
Every nonzero fixed difference in the two finite injectivity tests gives a nonzero polynomial in \(N\).
Hence both tests hold eventually, and the same character calculation gives weak convergence for the majorant by trigonometric approximation.
The two specializations are nonzero and the common shift leaves the circle maximum unchanged in modulus.
The length estimate applies for normalized arclength even with common factors.

At any output position all contributing vertices lie in one component, including contributions that cancel within one product.
Thus each component satisfies the product equation separately.
A component on just one side would give a zero product of nonzero polynomials.
The total vertex count is at most \(2L\) by integrality.
An edge equates two output positions, so its exponent difference is the image of a member of \(\mathcal A-\mathcal A\).
After translation a path of at most \(2L-1\) edges lifts each exponent into \(2L(\mathcal A-\mathcal A)\), padding with zero.
The second injectivity test makes these lifts consistent, and distinct terms of either polynomial stay distinct.
The first test covers the full support of \(FV-GU\), so its zero image proves (5).

Products in (6) have length at most \(L^{k-1}\) by convolution and monomial heights at most \(4L(k-1)\epsilon\).
Cross multiplication gives \(F_1D_j=F_jD_1\), and the reduced denominator of \(D_1/F_1\) divides every \(F_j\) in the integral Laurent ring, including at integer primes.
Hence the multiplier is integral Laurent.
This uses the gcd of the whole list and permits common factors in sublists.
For each functional the extreme parts of the two factors have nonzero product, so the two extrema add separately.
Taking the extrema over entries commutes with adding the fixed factor's extrema.
Consequently the span of differences of \(\mathcal A\) is contained in the span of differences of the support union in (6), by annihilators.
The latter union has at most \(kL^{k-1}\) points, giving the dimension bound.
For \(k=1\) the entry is a signed monomial, \(T=H=0\), and the absolute value of its archimedean mean and both finite parts are bounded by twice its height.

### The two evaluations

In (7), \(s=0\) gives relatively prime integers and the singleton case follows as above.
Otherwise a common monomial shift to coordinate minima zero gives a primitive integral list with no common variable factor or other common nonconstant factor over \(\mathbb Q\).
Each fixed nontrivial quotient of box monomials has small height and eventually is nontorsion, so its degree tends to infinity by (10) or bounded-degree finiteness.
In v271 (1) the sum over the finitely many pairs tends to zero, forcing zero integer rank loss.
This proves eventual nonvanishing and gives independence on the **enlarged** box of sides \(l^2+la_i\) for each fixed integer \(l>\max_i a_i\).
A one-point box is already independent.

Writing \(T_Q=H_{\mathbb T}(\mathcal Q)\), division of v279 (3) gives
\[
 H\ge \frac{M}{2N-M}T_Q-\frac{\log k}{2l}
       -\frac{kN-M}{2N-M}\frac{S+\tfrac12\log N}{l}.
\]
For fixed \(l\), \(S=(l^2-1)\sum_i h(z_{n,i})\to0\).
After taking the lower limit in \(n\), let \(l\to\infty\).
Then \(M/N=\prod_i(1-a_i/l)\to1\), the coefficient \((kN-M)/(2N-M)\) is at most \(k\), and \(\log N/l=2s\log(l)/l\to0\).
This gives the lower limit without independence on any prescribed growing box.

For each nonzero character v271 (3) over \(\mathbb Q\) bounds the squared phase mean by a quantity tending to zero.
Every conjugate of the character value occurs with the same multiplicity.
The mean absolute log radius of each coordinate is at most twice its height, so in fixed dimension the mass outside each neighborhood of the compact torus tends to zero.
Together these facts give Haar convergence for bounded continuous tests.
Above the log of the largest coefficient sum the excess of the log maximum is bounded by the sum of the positive log moduli of the finitely many support monomials, of mean \(o(1)\).
A lower cutoff increases the mean and restores continuity at common zeros.
Only the limiting Haar integral needs this cutoff removed, giving \(\limsup A\le T_Q\).
Integrality gives \(B^-\le\sum_u h(z_n^u)=o(1)\) over the fixed support union.
The shift costs \(o(1)\) in \(A\) and each \(B^\pm\) by the absolute log and order bounds.
Now \(H=A-B^++B^-\) gives all of (7).

Fixing the \(n\)-th list first makes (7) available as the root order \(M\) tends to infinity.
Raising a multiplicative relation to the \(M\)-th power reduces it to one between distinct primes.
The coordinate heights are \(\log p_i/M\) and the support is finite at that index, so a single \(M_n\) satisfies both errors in (8) and all nonvanishing requirements.
There is no bound required on the rate in (7) as the list changes.

After fixing \(k\) on a subsequence, bounded integral lengths in (6) allow a fixed coefficient matrix on \(m\) distinct positions.
For the exponent maps \(T_n:\mathbb Z^m\to\mathbb Z^{r_n}\), diagonal stabilization makes the eventual kernel \(\Lambda\) saturated by torsion freeness of the targets.
All elements of a finite generating set of \(\Lambda\) map to zero simultaneously on a tail.
Hence \(T_n=S_n\pi\) for the quotient map \(\pi:\mathbb Z^m\to\mathbb Z^m/\Lambda\simeq\mathbb Z^s\).
Each nonzero fixed class survives eventually by stabilization of one lift.
Fixed lifts also bound the coordinate heights at both inputs by fixed multiples of \(\epsilon_n\) and \(1/n\), respectively.
Independence of each original tuple excludes every torsion value of a surviving class.

Write \(P_j=DQ_j\) on this fixed lattice with \(D\) the full gcd including integer content, and let \(\phi_n\) be the substitution induced by \(S_n\).
Since \(\phi_n(D)R_{n,j}\) equals the nonzero polynomial in (6), both factors are nonzero polynomials.
Cancellation in the fraction field gives the same ratios as for \(\mathcal F_n\), and the original gcd condition gives the integral multiplier \(C_n\) in (9).
The images \(R_{n,j}\) can have a new common factor.
At each input their values equal those of the **fixed reduced** \(Q_j\) on the induced tuple.
Applying (7) to both sequences thus makes all \(R_{n,j}\), the original values and \(C_n\) nonzero upon evaluation eventually.
No division by the value of \(\phi_n(D)\) occurs.
Projective invariance gives the same limiting height \(T_Q\) for both sequences, and (8) identifies the limit of the original integrals with \(T_Q\).

### Separate finite contributions

Use integer ideal orders, weights \(\log\mathrm N\mathfrak p/[K:\mathbb Q]\) and both embeddings of every complex pair.
Under extension the minimum and its two signed parts scale by the relative ramification index, and the log norm by the relative residue degree.
The sum of the relative products \(ef\) over all primes above one prime is the extension degree.
The embedding count has the same multiplier at infinity.
Thus (7) for the actual values of \(\mathcal Q\) applies in each varying field containing \(x_n\), including for \(B^\pm\) separately.

The support \(\mathcal E\) is contained in the image of the fixed support union of \(\mathcal Q\), so its size is bounded and its monomial heights are uniformly \(o(1)\).
For \(\lambda(u)=\operatorname{ord}_{\mathfrak p}(x^u)\), the two extremal identities are \(m_{\mathcal E}=m_C+m_{\mathcal A}\) and \(M_{\mathcal E}=M_C+M_{\mathcal A}\).
For one \(u_0\in\mathcal A\) chosen independently of the prime, integrality and these identities imply
\[
 c_{\mathfrak p}^-\le |m_{\mathcal E}|+|\lambda(u_0)|,\qquad
 f_{\mathfrak p}^-\le M_{\mathcal E}-m_{\mathcal E}+|\lambda(u_0)|.
\]
Indeed \(m_C\ge m_{\mathcal E}-\lambda(u_0)\), \(m_{\mathcal A}\ge m_{\mathcal E}-M_C\) and \(M_{\mathcal A}\ge\lambda(u_0)\).
The normalized sum of \(|\lambda(u)|\) is at most \(h(x^u)+h(x^{-u})\).
Hence both bounds sum to \(o(1)\) using just \(\mathcal E\cup\{u_0\}\).
By (9) the normalized sum of \(|c_{\mathfrak p}+f_{\mathfrak p}|\) is \(B^++B^-\) for the evaluated \(\mathcal Q\), hence \(o(1)\).
Now \(c^+\le |c+f|+f^-\) and \(f^+\le |c+f|+c^-\) give both positive parts.

For a check with actual cancellation, specialize \((1-X,1-Y)\) by \(Y=X^n\), \(n\ge2\).
The resulting list equals \(C\mathcal F\) with
\[
 C=X^{-a}(1-X),\qquad \mathcal F=X^a(1,1+X+\cdots+X^{n-1}),\qquad a=\pm n.
\]
At \(x=3^{1/n^2}\) all original support heights are at most \(2\log(3)/n\).
The specialized pair has boundary maximum at most two and \(m(C)=m(1-X)=0\), so \(T\le\log 2\).
Above three the two orders are \(-a\operatorname{ord}_{\mathfrak p}x\) and \(a\operatorname{ord}_{\mathfrak p}x\).
Their sum vanishes for either choice of \(a\), illustrating why the separate negative parts matter.

The projective comparison now gives \(A-T=o(1)\).
An infinite subsequence with a vanishing entry or error bounded away from zero would contradict the further extraction just proved.
For unit inputs the Laurent values are integral, so the minimum order is the order of the ideal they generate and its log norm is \([K:\mathbb Q]B^+\).

### The finite inequality and torsion

If a nontorsion \(z\) were dependent with both 2 and 3, eliminating nonzero powers of \(z\) would equate nonzero powers of distinct primes.
Use the independent pair over \(\mathbb Q(z)\) in AV12, Corollary 1.6.
The product exponent is \(2^2\cdot3^2=36\) and the other height is at most \(\log 3\).
Since \(\log^{36}(3m)/m\) is bounded for \(m\ge1\), this proves (10) with an absolute constant.

For any relation length \(2\le b\le t\), the thresholds in v271 satisfy \(H_0\le 1/(16b^2)\) and \(B(b)\le B\).
If all quotient heights are at most \(H_0\) and all relative degrees are at least \(B(b)\), (1) there gives rank loss at most \((53/64)(1-1/b)<1\).
This test allows repeated entries and vanishing proper subsums.
The original nonzero evaluations and \(FV=GU\) give the first rational relation even if \(U(x)=V(x)=0\).
Keeping the two sides labeled, each quotient has height at most \(4L\rho+h(y)\) by (5).
Under (11) this forces some quotient of degree less than \(B\) over \(\mathbb Q\), necessarily torsion by (10).
Distinct exponents on the same side cannot give it.
A cross pair yields \(y=\zeta x^{u-v}\) with \([\mathbb Q(\zeta):\mathbb Q]<B\), including \(\zeta=1\) for equal entries.
When \(y\) itself is torsion, independence forces \(u=v\).

If \(U=\zeta X^{u-v}V\) identically, comparing one nonzero coefficient makes \(\zeta\) rational, hence \(1\) or \(-1\), contrary to the quotient hypothesis.
This excludes total cancellation also for either sign.
After collecting the polynomial difference, at least two exponents remain because one monomial cannot vanish at \(x\).
For each surviving exponent take one original contributing entry.
Its ratio to the new monomial value is either one or \(\zeta\), preserving every pairwise quotient height.
The distinct exponents now give only nontorsion quotients.
The collected length is still at most \(t\), and (11) still bounds every quotient height by \(H_0\).
Over the varying base \(\mathbb Q(\zeta)\) the same test gives a quotient \(q\) of relative degree below \(B\), with no height condition on the coefficients of the relation.
Then
\[
 [\mathbb Q(q):\mathbb Q]\le [\mathbb Q(\zeta,q):\mathbb Q]<B^2,
 \qquad h(q)>cB^{-4},
\]
contradicting (11).
If \(\rho=0\), independence forces a single support position, and the rational quotient outside \(\{1,-1\}\) already has height at least \(\log 2\).
Since \(B\ll L^3\), failure of (11) yields \(\delta\gg L^{-13}\).
The ceiling in \(L\) and the absolute constants are absorbed by increasing \(C\) in (4), since \(T\ge0\).
This reasoning uses the given pair and its actual support throughout.

### Consequences and input coverage

For (3) the whole-list gcd ensures that a nonelementary list contains a pair whose quotient is not a signed monomial.
Removing their gcd costs its nonnegative logarithmic measure.
For the remaining pair \(F,G\), Jensen in \(Z\) gives \(m(F+ZG)\) as the joint integral.
If \(F+ZG\) is reciprocal up to a unit, reversal exchanges the two layers, so \(G=\pm X^v F(X^{-1})\) and this integral equals \(m(F)\).
Then \(F\) cannot itself be reciprocal up to a unit.
Thus v276 (8) applies in either case.
Its one-variable use of Smy71 removes monomial factors, handles nonunit endpoints by reversal and Jensen, and applies the theorem to a nonreciprocal monic irreducible factor with neither zero nor one as a root.
Injectivity on support sums lifts reversal under specialization.
For \(X^3-X-1\) and its reverse, irreducibility and distinct supports give coprimality.
Both critical values of the cubic are negative, and the product of its roots is one, so its two nonreal roots have modulus \(\theta^{-1/2}\).
The equal boundary moduli give \(T=\log\theta\).
At \(2^{1/n}\) the six terms have heights at most \(3\log(2)/n\), and v279 (13) gives absolute error tending to zero since \(T\) is fixed.

With \(\mu=d h(x)>0\) the polynomial exponents from zero through \(a\) give \(\epsilon,\rho\le a\mu/d\).
This gives (1) for the stated reduced pairs with bounded integral and \(a=o(d/\mu)\), including \(a=O(d)\) when \(\mu\to0\).
A signed monomial taking value \(x^j\) at nontorsion \(x\) must have sign plus and exponent \(j\), also for zero or negative \(j\).
Without that identity (4) applies and \(h(x^j)=|j|\mu/d\) gives (12).
If \(a+|j|\le K_0 d\) for a fixed \(K_0>0\), then for sufficiently small \(\mu\) one has \(T\ge C^{-1}\log\log(1/(K_0\mu))-1\).
This gives a necessary cost for those representations and settles neither alternative for unrestricted total logarithmic Mahler measure.

I checked the selected proved decisions and the independent review coverage at the interfaces in the bindings below.
The mathematical bodies through the final prose newline of C904 v271, v275, v279 and C933 v4 match the digests in their cited reviews.
For v276 omitting the two attribution sentences on lines 337–338 in the byte comparison recovers the digest of R2209 and R2210.
The IL13 and Den09 records address the attribution raised by R2210.
The upper comparison used here follows directly from the continuous majorant.
With the same newline convention the C147 v199 and v203 digests differ from those in R1473 and R1480.
I rechecked the needed passages directly and compared them with the reasoning in those findings.
In particular v203 explicitly uses the normalized arclength for which R1480 established the result.
The counterexample there for arbitrary probability measures does not apply.
Division by the common analytic denominator multiplies the first surviving integer coefficient by \(e^{-H}\), and the entropy deficit forces a collision with coefficient error at most \(e^{-H}/4\).
The translate bound with \(\log(1/\epsilon)\ll1+H\) there gives the double exponential length independently of degrees.

I found no unresolved source issue affecting these uses.
I accept the external statements and conventions at the recorded edition and passage scopes below.
I used the local source inspections without reopening original files or independently auditing external proofs, including the geometric estimates behind AV12.
The fixed-list limit uses the box estimate and relative phase means, with no appeal to convergence of global graph heights.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v280 statement](../../claims/Yin_C_G0904_v280.md#statement) | All hypotheses and conclusions (1)–(4), dimension, ideal norm, sharpness and the degree range. |
| [Finding](#finding) | [C904 v280 lift](../../claims/Yin_C_G0904_v280.md#lift) | Specialization, length, components, support control (5)–(6), integral multiplier, dimension and singleton. |
| [Finding](#finding) | [C904 v280 comparison](../../claims/Yin_C_G0904_v280.md#comparison) | Fixed-list limit (7), diagonal choice (8), simultaneous lattice, gcd and evaluations in (9). |
| [Finding](#finding) | [C904 v280 orders](../../claims/Yin_C_G0904_v280.md#orders) | Extrema, the two signs of both orders, varying fields, archimedean mean and subsequence conclusion. |
| [Finding](#finding) | [C904 v280 finite](../../claims/Yin_C_G0904_v280.md#finite) | (10)–(12), both relations and fields, torsion, constants, unreduced pairs and growth of the integral. |
| [Finding](#finding) | [C147 v203 estimate](../../claims/Yin_C_G0147_v203.md#estimate) | Length in (1) for nonzero integral pairs with normalized arclength and unrestricted common factors. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Disjoint mass increments, covering and size bound in (2). |
| [Finding](#finding) | [C147 v203 rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Moment estimates, finite rounded output, entropy deficit and length from the collision. |
| [Finding](#finding) | [C147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | Joint logarithmic integral in (1) with circle Haar probability. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant, coefficient energy and first surviving integer coefficient. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian entropy comparison and the two digit moments used in v203. |
| [Finding](#finding) | [C904 v276 statement](../../claims/Yin_C_G0904_v276.md#statement) | Natural logarithms, probability Haar measure, height and signs in (1)–(2), ideal interpretation. |
| [Finding](#finding) | [C904 v276 sublevel](../../claims/Yin_C_G0904_v276.md#sublevel) | Difference induction, integrable logarithms and cutoff removal on each fixed support. |
| [Finding](#finding) | [C904 v276 calibration](../../claims/Yin_C_G0904_v276.md#calibration) | Content, unique factorization and localization at variables only. |
| [Finding](#finding) | [C904 v276 moving](../../claims/Yin_C_G0904_v276.md#moving) | Saturated eventual kernel, fixed lifts, character approximation and specialization. |
| [Finding](#finding) | [C904 v276 coefficients](../../claims/Yin_C_G0904_v276.md#coefficients) | Separating element and Vandermonde change of basis used in v279. |
| [Finding](#finding) | [C904 v276 threshold](../../claims/Yin_C_G0904_v276.md#threshold) | Joint integral bound, reciprocity, specialization, cubic and its reverse. |
| [Finding](#finding) | [C904 v279 statement](../../claims/Yin_C_G0904_v279.md#statement) | Coefficient normalization, enlarged box (2) and finite inequality (3) over the rationals. |
| [Finding](#finding) | [C904 v279 linear](../../claims/Yin_C_G0904_v279.md#linear) | Kernel of conjugate evaluation and rank using the full enlarged box. |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | Leading coefficient argument, finite normalization, complementary minors and lower volume estimate. |
| [Finding](#finding) | [C904 v279 rows](../../claims/Yin_C_G0904_v279.md#rows) | Hyperplanes and remaining rows giving both constants in (3). |
| [Finding](#finding) | [C904 v279 relative](../../claims/Yin_C_G0904_v279.md#relative) | Bounded-coefficient upper limit, order of limits and (13) on the sharp example. |
| [Finding](#finding) | [C904 v271 statement](../../claims/Yin_C_G0904_v271.md#statement) | Rank loss (1) and the small relative degree consequence over arbitrary number fields. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | Product formula, uniform embedding weights and phase estimate (3) for fixed characters. |
| [Finding](#finding) | [C904 v271 rank](../../claims/Yin_C_G0904_v271.md#rank) | Projection argument, Gram and row errors and constants in (1). |
| [Finding](#finding) | [C904 v271 descent](../../claims/Yin_C_G0904_v271.md#descent) | Strict degree cutoff for any dependence, before the nondegenerate descent. |
| [Finding](#finding) | [C904 v275 layers](../../claims/Yin_C_G0904_v275.md#layers) | Local degree count, integer orders and fractional element convention at (16). |
| [Finding](#finding) | [C933 v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | Extension of orders and norms, product formula and the two height bounds. |
| [Finding](#finding) | [AV12 note](../literature/AV12/readme.md#published) | Published volume 87 (2012), printed p. 359 and the scope of the deduction. |
| [Finding](#finding) | [AV12 U002](../literature/AV12/Yin_U002.md#product) | Corollary 1.6 for two independent numbers in the field of degree \(m\), exponent 36 and absolute heights. |
| [Finding](#finding) | [AV12 U002 scope](../literature/AV12/Yin_U002.md#argument) | Recorded statement and convention checks and limits of the proof inspection on pp. 378–379. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, logarithmic measure with normalized Haar probability. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, primitive minimal polynomial, total measure, absolute height and bounded-degree finiteness. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, p. 4, integral ideal orders and local multiplicities. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Project Tag 09E8, sum of relative ramification indices times residue degrees in a finite separable extension. |
| [Finding](#finding) | [Hun74 note](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, content over a unique factorization domain. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, §1.2, centered (1.2) with logarithmic modulus and boundary zeros. |
| [Finding](#finding) | [Kni14 note](../literature/Kni14/readme.md#edition) | Preprint v3, (1) and Corollary 8, conjugation for the Gram identity in v279. |
| [Finding](#finding) | [Mil22 note](../literature/Mil22/readme.md#finite-splitting-field) | Chapter 2, splitting fields and separability in characteristic zero for v271. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, exclusions, reversal and multiplicative threshold. |
| [Finding](#finding) | [Smy71 U001 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Main theorem inspection and the separate constant case in the coefficient lemma. |
| [Finding](#finding) | [IL13 note](../literature/IL13/readme.md#specialization) | Theorems 1.1 and 1.2(i), pp. 759–760, attribution and comparison. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14, p. 12, Laurent specialization attribution. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Independent coverage of v203 for normalized arclength, including the length and normalization qualification. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent coverage of the v199 analytic denominator and rounded digit estimates. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | Independent coverage of v276 conventions, sublevel, content, lattice, embeddings and threshold. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | Second independent coverage of those v276 interfaces and the specialization attribution question. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | Independent coverage of v279 (3), the bounded case in (13) and sharpness without a graph limit. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | Second independent coverage of the enlarged box, both cost coefficients, successive limits and v276 attribution. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | Independent coverage of v271 (1), (3) and the relative degree threshold with varying bases. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | Independent coverage of v275 (16), local weights and signs. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent coverage of the place and extension formulas in C933 v4. |
