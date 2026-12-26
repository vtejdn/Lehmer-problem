---
author: Yin
---

# Dense Laurent lists at small monomials and the cost of representing a power

## Finding

At 2026-12-26T19:12 UTC I found **no mathematical gap** in the entire [C904 v280 candidate](../../claims/Yin_C_G0904_v280.md#statement) at SHA-256 `3E4B260843FFE83FF3745A64AC05FA20AD709383BA522E4A96B80076D4D1C55E`.
This covers (1)–(12), including eventual nonvanishing, the separate finite sums, the affine dimension bound, sharpness and the finite estimate for unreduced pairs.
The convergence is uniform in ambient dimension for bounded list size and bounded joint integral as the maximum support height tends to zero.
The result gives no explicit rate for (2).

Sheng Yin is the human author of this record.
I reviewed the fixed working file as a Codex agent in a separate isolated context with no role in proof development or repair.
I received the locator, digest, review questions, human requirements and startup facts.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
Only then did I check the input selections, previous findings and source evidence at the interfaces below.
I received no development dialogue or author defense.
This review makes no Task decision.

### Specialization and the lift

For a fixed pair the negative tail of the logarithm is integrable by v276 (5) with the actual finite term count of either member.
This estimate is needed only for the chosen pair.
A common monomial shift costs nothing on the torus.
Iterating Jensen on one member bounds the integral below by the log modulus of its nonzero integer leading coefficient, so \(T_0\ge0\).
For \(w=(1,N,\ldots,N^{r-1})\) every fixed nonzero difference has nonzero image eventually, since its image is a nonzero polynomial in \(N\).
This gives injectivity on both finite sets once \(L\) is fixed, and convergence on characters gives weak convergence of the image measures.
Capping below at \(-J\) gives a continuous majorant even at a common zero.
Choose \(J\) first to make its Haar integral less than \(T_0+1/2\), then \(N\) large enough for both injectivity and the desired upper bound.
For \(r=1\) the specialization already preserves the integral.

In C147 v203 the analytic denominator gives squared coefficient mass at most two and separates a nonzero integer combination at its first surviving coefficient by \(e^{-H}\).
Each box enlargement captures disjoint mass greater than the chosen cutoff.
The entropy outside the exceptional translates costs at most one unit per shift by summing \(v_x^{3/2}\le\sqrt\epsilon\,v_x\) there.
The strict total entropy deficit gives a collision, and neither difference can vanish because the polynomial ring is a domain.
This gives the length bound with normalized arclength, including common factors.
Since \(1+H\le 2+T_0\le 2(1+T_0)\), an absolute enlargement of the exponent constant suffices **before** choosing \(w\).

In the graph, all contributions to a given output position occur within one component, even if some cancel on the same side.
Consequently each component gives its own identity.
A component confined to one side would give a zero product with two nonzero factors.
With at most \(2L\) vertices, simple paths give at most \(2L-1\) differences of support exponents, unaffected by the common clearing shift.
Zero belongs to \(\mathcal A-\mathcal A\), so shorter paths fit the stated sum set.
Two paths to the same vertex lift to points of the second injectivity set with the same image, hence to the same point.
Distinct terms on one side stay distinct, while vertices on opposite sides may have equal exponents.
This includes singleton supports.
Every exponent of \(FV-GU\) lies in the first injectivity set, so the shifted identity in one variable forces every coefficient to vanish.

Products in (6) are nonzero and have length at most \(L^{k-1}\) by convolution.
Their monomial heights are at most \(4L(k-1)\epsilon\).
The integral Laurent ring has unique factorization, so the denominator of a common multiplier in lowest terms divides every \(F_j\), including at integer primes.
Thus \(D_j=B F_j\) with integral \(B\).
For any linear functional the two minimal parts multiply to a nonzero polynomial, as do the maximal parts.
Taking extremes over the list adds the same extremes of \(B\).
Every functional annihilating the differences of the new support union therefore annihilates \(\mathcal A-\mathcal A\).
The latter spans a space of dimension at most \(kL^{k-1}-1\).
For \(k=1\) the sole entry is a signed monomial, \(H=T=0\), and its mean log modulus and both finite parts tend to zero in absolute value by its height.

### The fixed list and the two evaluations

I read (7) with the stipulated nonzero members and joint coprimality.
For \(s=0\) the entries are fixed relatively prime integers, with both finite sums zero.
For \(s>0\) the quotient of any two distinct monomials in a fixed box is eventually nontorsion and its height tends to zero.
Its degree tends to infinity, for example by (10).
The finite sum in v271 (1) tends to zero over \(\mathbb Q\), so the integer rank loss vanishes.
A singleton box is already independent.
This proves eventual nonvanishing and allows a different sufficiently late tail for each fixed enlarged box.

One common shift to coordinate minima zero leaves no common variable, and Gauss's lemma excludes any other common polynomial factor over \(\mathbb Q\).
Joint primitivity gives zero finite coefficient term in v279 (1).
In v279 the enlarged box turns the evaluation equations into polynomial identities, so the kernel is spanned by the \(M\) monomial translates of the vector of \(l\)-th powers.
Jensen applied to the monic shift polynomials bounds the distances of successive columns from the preceding spans, and reduction at a prime retains full column rank through one nonzero polynomial after scaling.
Tensoring the annihilating hyperplanes with \(N\) independent evaluation rows makes their sum direct.
Together with \(N-M\) additional rows this costs \(2N-M\) copies of the output bound and \(N(k-1)+N-M=kN-M\) copies of the box bound.
For \(l>\max_i a_i\), sides \(l^2\) and independence through exponents \(l^2+la_i-1\), v279 (3) gives
\[
 H\ge \frac{M}{2N-M}H_{\mathbb T}(\mathcal Q)
       -\frac{\log k}{2l}
       -\frac{kN-M}{2N-M}\frac{S+\tfrac12\log N}{l}.
\]
Here \(S\to0\) for each fixed \(l\).
Then \(M/N=\prod_i(1-a_i/l)\to1\), \(\log N/l=2s\log l/l\to0\), and the last ratio of dimensions is at most \(k\).
This proves the lower limit in the stated order, with \(s\) fixed.

For the upper limit on \(A\), v271 (3) over \(\mathbb Q\) gives convergence of each nonconstant phase average to zero, counting extensions of embeddings equally.
The mean absolute log radius of each coordinate is at most twice its height, so bounded continuous tests have the same limit as on the torus.
Above \(\log\max_j\ell(Q_j)\) the excess of the log maximum is bounded by the sum of positive log moduli of the fixed support monomials.
Its mean is \(o(1)\).
A lower cap only increases the integral and can be removed in the Haar limit by the sublevel bound.
Integrality gives \(B^-\le\sum_u h(z_n^u)=o(1)\) over this fixed support.
A fixed common monomial changes each finite part by at most twice its height by the Lipschitz bound for the positive part, and the same bound holds for \(A\).
Now \(H\le A+B^-\) forces both limits and \(B^+=A+B^--H\to0\).

For each individual original list the prime roots in (8) are independent by raising a relation to power \(M\).
Their coordinate heights are \(\log p_i/M\).
All finitely many support heights, the projective error and nonvanishing can therefore be handled together by (7) with that list held fixed.
No estimate uniform in these lists is used to choose \(M_n\).

On any subsequence fix \(k\) and the bounded integer coefficient matrix of (6) after extraction.
Let \(T_n\) send the standard basis of \(\mathbb Z^m\) on the \(m\) distinct term positions to their exponents.
Diagonal stabilization of membership in \(\ker T_n\) defines a saturated subgroup \(\Lambda\) of eventual relations because the targets are torsion free.
Finite generation makes \(T_n=S_n\pi\) simultaneous on a tail for the quotient map \(\pi:\mathbb Z^m\to\mathbb Z^m/\Lambda\simeq\mathbb Z^s\).
A fixed nonzero quotient vector survives eventually by stabilization of a fixed lift.
Fixed basis lifts and the difference estimate for (6) give small coordinate heights for **both** tuples.
Independence gives eventual nontorsion character by character, even if every \(S_n\) has a kernel.

Write \(P_j=gQ_j\) on this fixed lattice, dividing out the polynomial gcd including the integer content.
The image \(g_n\) is a nonzero polynomial because \(g_n R_{n,j}=D_{n,j}\ne0\).
Cancelling \(g_n\) in the cross products gives proportionality of \(\mathcal R_n\) and \(\mathcal F_n\).
The denominator argument with the original reduced list gives (9).
This calculation requires no division by \(g_n(x_n)\) or \(g_n(w_n)\).
By (7) all \(R_{n,j}\) are nonzero at both tuples eventually, so (9) also gives nonvanishing of the original entries and of the scalar there.
Both projective heights converge to the same fixed integral by scalar invariance.
Equation (8) then gives that limit for \(H_{\mathbb T}(\mathcal F_n)\).

As a test of possible new common factors, take \(r_n=n\), \(Z=X_1\cdots X_n\) and substitute \(U=Z,\ V=Z^n\) into the coprime pair \(((1-U)^2,(1-V)^2)\).
The exponent map has kernel generated by \((-n,1)\), yet each fixed nonzero vector survives eventually.
The images share \((1-Z)^2\), leaving the reduced pair
\[
             \big(1,(1+Z+\cdots+Z^{n-1})^2\big).
\]
Its support grows and its largest coefficient is \(n\).
The joint integral is at most \(\log 4\) because the removed factor has logarithmic measure zero and both images have modulus at most four on the torus.
Prime roots chosen with \(n h(Z(x_n))\to0\) satisfy (1).
Thus preservation of coprimality under substitution would be an invalid shortcut even in the claimed range.

### Separate finite sums

Use integer ideal orders, weight \(\log\mathrm N\mathfrak p/[K:\mathbb Q]\) and both embeddings of each complex pair.
Under extension the minimum scales by the relative ramification index and log norm by the residue degree.
Their products sum to the extension degree above each prime, so each signed part has the same normalized sum in any common field.

The support \(\mathcal E\) in (9) is bounded in size by the fixed supports of the \(Q_j\), and each of its monomial heights tends to zero by the fixed lifts.
For the order functional \(\lambda\), the two extreme identities give
\[
 m_C\ge m_{\mathcal E}-\lambda(u_0),\qquad
 m_{\mathcal A}\ge m_{\mathcal E}-M_{\mathcal E}+\lambda(u_0).
\]
Indeed \(m_{\mathcal E}=m_C+m_{\mathcal A}\) and \(M_C=M_{\mathcal E}-M_{\mathcal A}\le M_{\mathcal E}-\lambda(u_0)\).
The normalized sum of \(|\lambda(u)|\) is at most \(h(x^u)+h(x^{-u})\).
Only \(\mathcal E\) and **one** original exponent occur in the two bounds.
Summing over the entire dense support would have no such justification.

Integrality bounds \(c=\operatorname{ord}_{\mathfrak p}C(x)\) and \(f=\min_j\operatorname{ord}_{\mathfrak p}F_j(x)\) below by \(m_C,m_{\mathcal A}\), respectively.
Thus both negative parts have vanishing normalized sums.
The minimum order for the image list is exactly \(c+f\), so (7) gives the same for \(|c+f|\).
Since \((c)_+ + (f)_+\le |c+f|+(-c)_+ + (-f)_+\), positive and negative contributions cannot mask one another.
It follows that \(B^\pm(\mathcal F,x)\to0\) and \(A=H+B^+-B^-\) gives the remaining limit.
For unit inputs the minimum is the exponent of the ideal generated by the values, proving the log norm assertion.
An infinite subsequence with a zero entry or with error bounded away from zero would contradict the further subsequence just obtained.
The argument uses no separate bound on the original support, coefficients, degrees or ambient dimension.

### Sharp threshold and finite height bound

If all pairwise quotients were signed Laurent monomials, every entry would divide the entire list and hence be a unit.
For a pair outside this case, removing its gcd costs nonnegative logarithmic measure.
Jensen in a new variable \(Y\) gives the reduced pair integral as \(m(F+YG)\).
Reciprocity up to a unit would exchange the two layers, giving \(G=\pm X^v F(X^{-1})\) and integral \(m(F)\), with \(F\) then necessarily nonreciprocal.
In either case v276 (8) applies to a nonreciprocal polynomial.
Its specialization preserves nonreciprocity by injectivity on the support and its pairwise sums, and Smyth applies after monomial removal and monic factorization when both endpoints have modulus one.
Thus (3) uses a pointwise torus bound without a support cap.
The cubic \(X^3-X-1\) and its reverse are coprime by irreducibility and unequal reversed supports.
The two critical values are negative, and the complex pair has modulus \(\theta^{-1/2}\).
Their joint integral is \(\log\theta\) by equality of the two polynomial moduli on the circle.
At \(2^{1/n}\) all support heights are at most \(3\log(2)/n\), so v279 (13) gives the sharp limit.
In one variable a reduced ordinary polynomial pair of degrees at most \(a\) has \(\epsilon\le a\mu/d\), giving the two stated degree regimes under bounded integral.

For (10), dependence of a nontorsion \(z\) with both 2 and 3 would give a nontrivial relation between those primes by eliminating \(z\).
With an independent choice \(p\) among them, AV12, Corollary 1.6, in \(\mathbb Q(z)\) gives
\[
     h(z)\log p\ge m^{-1}\big(33600\log(3m)\big)^{-36}.
\]
The ratio \(\log^{36}(3m)/m\) is bounded on \(m\ge1\), giving a single \(c>0\).

Since \(G(x)\ne0\), (5) gives \(U(x)-yV(x)=0\) even if both short values vanish.
Use the terms of \(U\) and \(V\) as separate indices even at coincident exponents.
Every entry \(x^u\) or \(yx^v\) is nonzero and the quotient heights are bounded by \(4L\rho+h(y)\), since each exponent is a sum of at most \(2L\) support differences.
For any actual term count \(2\le b\le t\), the height cutoff in v271 is at least \(H_0\) and its degree threshold is at most \(B\).
Indeed if every relative degree were at least \(B\), the rank loss in v271 (1) would be at most
\(\binom b2(1+42/64)/t^2<1\), since \(\log(2B)\le7\log(2t)\).
Thus dependence suffices without minimality of the relation.
Under (11) a quotient of degree less than \(B\) must be torsion by (10).
Distinct exponents on the same side preclude this, giving the indicated cross pair and \([\mathbb Q(\zeta):\mathbb Q]<B\), also for the inverse quotient.

An identity \(U=\zeta X^{u-v}V\) would force a rational root of unity by comparing nonzero coefficients, hence the excluded signed monomial quotient.
After collection the nonzero difference polynomial vanishes at \(x\), so at least two distinct exponents remain.
Each retained value agrees with an original entry up to a root of unity, preserving the pairwise height bounds.
All new quotients are nontorsion by independence.
Over \(\mathbb Q(\zeta)\) the second rank estimate gives relative degree below \(B\), hence absolute degree below \(B^2\) by the tower law.
Its height is then greater than \(cB^{-4}\) by (10), contradicting (11).
Since \(B\le64t^3\), failure of (11) gives \(\delta\gg L^{-13}\), sufficient for (4) after increasing the absolute constant, also at \(T=0\).
No reduction of the input pair was used here.

For a defined equality with \(x^j\), a signed monomial yielding this value must have exponent \(j\) and positive sign, since \(x\) is nontorsion.
Outside the identity case \(\rho\le a\mu/d\) and \(h(x^j)=|j|\mu/d\), proving (12) also for negative \(j\).
If \(a+|j|\le Kd\) with fixed \(K>0\) and \(\mu\to0\), then eventually
\[
           C(1+T)\ge \log\log(1/(K\mu)).
\]
This is a necessary cost for those representations.
It supplies neither such a family of shrinking inputs nor a degree-independent positive gap in total logarithmic Mahler measure.

### Input coverage and source limits

I checked the selected proved decisions and the relevant independent findings listed below.
The mathematical bodies through the final prose newline of v271 and v279 match the reviewed digests.
For v276 the digest of R2209 and R2210 is recovered on omitting the two later specialization citations from the comparison.
The IL13 and Den09 records cover the attribution raised by R2210.
The specialization used here follows already from the character and truncation argument.
For C147 v203 I checked the present length argument directly and used R1480 only within its normalized arclength scope.
Its objection for arbitrary probability measures does not affect (5).

I found no unresolved source issue affecting these deductions.
I accept the external statements and conventions at the recorded passage scopes, including the published AV12 corollary, the centered Jensen formula with boundary zeros and the nonreciprocal theorem of Smyth.
I used local source evidence without reopening original files or independently auditing those external proofs.
The proof of (7) uses the box estimate directly and needs no global height limit from v276.
The review covers the fixed candidate and the specified input interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v280 statement](../../claims/Yin_C_G0904_v280.md#statement) | Entire fixed candidate, (1)–(4), all quantifiers, normalizations, degree regimes and sharpness. |
| [Finding](#finding) | [Short presentations](../../claims/Yin_C_G0904_v280.md#lift) | Specialization, components, path lengths, (5)–(6), common multiplier, affine dimension and singleton. |
| [Finding](#finding) | [Two evaluations](../../claims/Yin_C_G0904_v280.md#comparison) | Fixed-list limit, prime roots, saturated quotient, gcd and projective comparison in (7)–(9). |
| [Finding](#finding) | [Original finite orders](../../claims/Yin_C_G0904_v280.md#orders) | Both extremes, common scalar, signed sums, ideal norm and subsequence conclusion. |
| [Finding](#finding) | [Finite bound](../../claims/Yin_C_G0904_v280.md#finite) | (10)–(12), both relation fields, degeneracies, constants and representation cost. |
| [Finding](#finding) | [C147 v203 (1)](../../claims/Yin_C_G0147_v203.md#estimate) | Length for two nonzero integral polynomials with Haar probability, unrestricted degrees and common factors. |
| [Finding](#finding) | [C147 v203 translates](../../claims/Yin_C_G0147_v203.md#shifts) | Disjoint mass and the size of the chosen shift set. |
| [Finding](#finding) | [C147 v203 collision](../../claims/Yin_C_G0147_v203.md#rounding) | Entropy, separation and the absolute double exponential length. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Common analytic denominator, energy and the first nonzero integer coefficient. |
| [Finding](#finding) | [C147 v199 moments](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison and digit moments used in v203. |
| [Finding](#finding) | [C904 v271 (1)](../../claims/Yin_C_G0904_v271.md#statement) | Rank loss and dependence threshold over the rationals and the cyclotomic coefficient field. |
| [Finding](#finding) | [C904 v271 (3)](../../claims/Yin_C_G0904_v271.md#phases) | Absolute heights, embedding weights and phase character decay. |
| [Finding](#finding) | [C904 v271 rank](../../claims/Yin_C_G0904_v271.md#rank) | Projection argument and constants in the integer defect bound. |
| [Finding](#finding) | [C904 v271 degree cutoff](../../claims/Yin_C_G0904_v271.md#descent) | Strict threshold for any dependence, without the minimal subsum condition of (2). |
| [Finding](#finding) | [C904 v276 (1)–(2)](../../claims/Yin_C_G0904_v276.md#statement) | List convention, independence, heights and separate local terms. |
| [Finding](#finding) | [C904 v276 (5)](../../claims/Yin_C_G0904_v276.md#sublevel) | Integrable tails at fixed term count and passage through a lower cap. |
| [Finding](#finding) | [C904 v276 content](../../claims/Yin_C_G0904_v276.md#calibration) | Gauss's lemma and localization at the variables only. |
| [Finding](#finding) | [C904 v276 lattice](../../claims/Yin_C_G0904_v276.md#moving) | Stabilization, saturation, basis lifts and character convergence. |
| [Finding](#finding) | [C904 v276 embeddings](../../claims/Yin_C_G0904_v276.md#coefficients) | Vandermonde basis change used in v279. |
| [Finding](#finding) | [C904 v276 (8)](../../claims/Yin_C_G0904_v276.md#threshold) | Specialization, reciprocal case, joint integral bound and the cubic example. |
| [Finding](#finding) | [C904 v279 (3)](../../claims/Yin_C_G0904_v279.md#statement) | Enlarged box, primitive input and lower estimate with fixed sides. |
| [Finding](#finding) | [C904 v279 evaluation](../../claims/Yin_C_G0904_v279.md#linear) | Full kernel and annihilator from independence on the enlarged box. |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | Leading coefficient argument, maximal minors and lower volume estimate. |
| [Finding](#finding) | [C904 v279 row costs](../../claims/Yin_C_G0904_v279.md#rows) | Independent hyperplanes, additional rows and dimension coefficients. |
| [Finding](#finding) | [C904 v279 (13)](../../claims/Yin_C_G0904_v279.md#relative) | Fixed-support phase and cap argument, successive limits and bounded-integral sharpness example. |
| [Finding](#finding) | [C904 v275 (16)](../../claims/Yin_C_G0904_v275.md#layers) | Local degree count and signed order weights. |
| [Finding](#finding) | [C933 v4 place formulas](../../claims/Yin_C_G0933_v4.md#weights) | Extension of orders, product formula and two-sided height bounds. |
| [Finding](#finding) | [AV12 Corollary 1.6](../literature/AV12/Yin_U002.md#product) | Published p. 359, two independent numbers, absolute degree and exponent 36 in (10). |
| [Finding](#finding) | [AV12 inspection](../literature/AV12/Yin_U002.md#argument) | Published edition, height conventions and limits of the source proof inspection. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, nonmonic leading term and total logarithmic measure. |
| [Finding](#finding) | [BGH21 places](../literature/BGH21/Yin_U001.md#normalization) | Integer ideal orders and absolute prime norm. |
| [Finding](#finding) | [The26b degree formula](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for finite separable extensions in the weight comparison. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithms and singularities. |
| [Finding](#finding) | [Hay59 Part I §1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, reversal to the leading term and boundary zeros. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict implication for monic irreducibles, exceptions and sharp constant. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection and the coefficient endpoint outside the application. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 and primitive products used for Laurent divisibility. |
| [Finding](#finding) | [Mil22 separability](../literature/Mil22/readme.md#finite-splitting-field) | Characteristic-zero conjugates and multiplicities in v271. |
| [Finding](#finding) | [Kni14 Cauchy–Binet](../literature/Kni14/readme.md#edition) | Complex adjoint in the Gram norm in v279. |
| [Finding](#finding) | [IL13 comparison](../literature/IL13/readme.md#specialization) | Theorems 1.1 and 1.2(i), attribution and fixed-list specialization only. |
| [Finding](#finding) | [Den09 Theorem 14](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Laurent specialization and the least size of an orthogonal relation. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selected support for separation and entropy. |
| [Finding](#finding) | [C147 v203 selection](../../claims/Yin_C_G0147_v203.md#decision-quantitative-pair) | Accepted normalization and length bound. |
| [Finding](#finding) | [C933 v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Place formulas only. |
| [Finding](#finding) | [C904 v271 selection](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | Relative rank and phase estimates. |
| [Finding](#finding) | [C904 v275 selection](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | Local embedding weights only. |
| [Finding](#finding) | [C904 v276 selection](../../claims/Yin_C_G0904_v276.md#decision-sparse-valuation-and-height-limits) | Sublevel, lattice, threshold and attribution update. |
| [Finding](#finding) | [C904 v279 selection](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | Box inequality and fixed-support estimates. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | C147 v199 analytic and digit estimates used by v203. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | C147 v203 Haar normalization, length proof and limit of the objection. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | C933 v4 field extension and prime weights. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | C904 v271 phase means, rank loss and strict degree cutoff. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | C904 v275 (16), ramification and residue degree. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | C904 v276 signs, tails, lattice, torus bound and sharpness. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | C904 v276 mathematical coverage and specialization attribution question. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | C904 v279 box estimate, separate local limits and dependence of the sharpness example. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | C904 v279 dimension factors, order of limits, source limits and v276 attribution. |
