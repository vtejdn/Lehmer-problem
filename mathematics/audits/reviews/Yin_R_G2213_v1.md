---
author: Yin
---

# Independent review of the finite height inequality on a box of monomials

## Finding

At 2026-12-26T18:49 UTC I independently reviewed for Sheng Yin the entire working version of [C904 v279](../../claims/Yin_C_G0904_v279.md#statement), SHA-256 `1ACAF39C1C606EA7C925ACE455739777EE820DDEEC5ED01E27C637A19BB703D1`.
I found no mathematical gap in (3), its one-variable and many-conjugate consequences, or the sparse estimate (13) and its example.
The independence from BS26 in the proof of (13) holds at the level of the arguments actually used.
The earlier proof of the sharpness example uses BS26, and (13) recovers the example independently.

I was the Codex reviewer in a separate context and took no part in developing the proof.
I received the fixed input, the review questions and the original objective.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld, before consulting selected decision data, prior findings or source inspections.
I received no development discussion or author defense.
This review covers all six argument sections at the stated hash.
It gives no Task verdict and establishes neither alternative of the unrestricted question about total logarithmic Mahler measure.

### Normalization and the evaluation kernel

With \(|p|_p=p^{-1}\), each of the \(ef\) local embeddings contributes \(-\operatorname{ord}_{\mathfrak p}(c)\log p/e\) to the log modulus.
Taking the maximum first gives precisely the negative minimum times \(\log\mathrm N\mathfrak p\) after summation.
This works for fractional ideals, since the count applies to any signed order, or one can subtract the counts for a numerator and a denominator.
Under extension the minimum scales by the relative ramification index and the log norm by the relative residue degree.
The sum of the relative products \(ef\) over primes above a given prime equals the extension degree.
The archimedean sum acquires the same multiplier, counting each member of a conjugate pair.
The product formula cancels a common scalar in (1), in projective height and in its Euclidean variant.
For example \((X/2,1)\) over \(\mathbb Q(i)\) has zero archimedean integral and finite contribution \(2\log 2/2\) at the ramified prime over two, in agreement with \((X,2)\).

Each \(F_j\) is supported in (2), and the largest possible exponent in coordinate \(i\) of either product in (7) is \(n_i-1+la_i\).
Independence in (2) gives \(F_j(x)\ne0\) for all \(j\) and lifts the equations to identities for coefficients in \(K\).
The reduced denominator of the common multiplier \(P_1/F_1^l\) divides every \(F_j^l\), so this denominator is constant by unique factorization in the polynomial ring.
This uses the gcd of the whole list and allows shared factors in sublists.
For each \(i\) choose a member attaining \(a_i\).
Additivity of degree in that coordinate forces \(\deg_i Q<n_i-la_i\) for a nonzero solution, and the zero solution is included.
Conversely all those multiples fit, and multiplication by one nonzero entry is injective.
This gives \(M\) independent columns.

Over \(K\) expand each of the \(k-1\) equations into \(D_1\) coordinates.
On each such group the matrix of the \(D_1\) embeddings on a basis is invertible by separability and the Vandermonde determinant on powers of a separating element.
A separating element exists by avoidance of finitely many proper linear subspaces over the infinite field \(K\).
Thus passing to the embedded equations over a common normal closure preserves rank \(kN-M\).
It also preserves the rank \(N\) of the coordinate columns of the original box monomials.
At each embedding \(y_{\tau,1}\ne0\), so the \(k-1\) two-entry relations span the bilinear annihilator of \(y_\tau\).
Their tensors with \(v_\tau\) annihilate \(T\), and the rank count proves equality with the full annihilator.
This order of scalar extension avoids assuming independence of the evaluated monomials over the algebraic closure.

### Exterior norms and the lower bound

For bases in the forms \(\binom{I}{C_1}\) and \((-C_1\ \ I)\), selecting lower rows of the first matrix and omitting the same number of identity rows leaves a minor of \(C_1\).
The complementary columns of the second matrix leave the same minor up to sign, including the empty determinant.
Changing either basis multiplies its list of minors by a common nonzero scalar, which disappears globally.
Thus the two spaces have equal \(h_2\), including for a hyperplane and its defining vector.
The pairing is bilinear even at a complex embedding.
Conjugation enters the Gram determinant, where Cauchy–Binet gives the **sum of squares of absolute values** of the minors.
No comparison of a largest minor with this Euclidean norm is needed.
The only conversions in (10) used in the row estimate are for vectors of lengths \(k\) and \(N\).

At a finite prime divide the entire list by a coefficient of minimal order \(u\), possibly negative.
The new integral matrix still has independent columns modulo the prime because at least one reduced polynomial is nonzero and its \(l\)-th power acts injectively on the shift box.
All product coefficients are retained, even if some intermediate coefficients vanish in the residue characteristic.
Hence the minimum order among maximal minors of the original \(T\) is exactly \(lMu\).

At infinity the squared distance to earlier columns is the squared coefficient norm of the list \(Q F_j^l\) minimized over the indicated monic shifts.
Orthogonality of characters gives the integral in the proof.
For the first variable reverse each slice at its leading degree to put the leading coefficient at the center in Jensen's formula.
The circle mean is unchanged and the center is nonzero off a null set.
Iteration in lexicographic order ends at coefficient one.
The sublevel induction of v276 works for complex coefficients after scaling, since the difference with a translate preserves one chosen coefficient and eliminates another.
It gives integrable negative logarithms for the slices' leading polynomials and the products, also in the presence of torus zeros.
Consequently the log of each distance is at least
\[
  \int\log|Q|+\tfrac12\int\log\sum_j|F_j|^{2l}
  \ \ge\ l\int\log\max_j |F_j|
\]
with the first expression evaluated at a minimizing \(Q\).
Multiplying the \(M\) distances and including the signed finite contributions proves (11).

### The cost of the rows

Absolute heights are invariant under the embeddings used for the rows.
The local maximum over the rectangular box factors coordinate by coordinate, so \(h(v_\tau)=S\), while \(h(y_\tau)=lH\).
For \(N\) independent second factors, applying their dual functionals separates the \(N\) summands, of total dimension \(N(k-1)\).
For a basis matrix of \(y_\tau^\perp\), tensoring each row with \(v_\tau\) multiplies its Gram determinant by \(\|v_\tau\|_2^{2(k-1)}\).
At a finite prime repeated first-factor column indices give a zero minor.
One can attain the upper product bound by choosing a maximizing minor in the first factor and the same maximizing coordinate of \(v_\tau\) for each of its distinct columns.
Duality therefore charges \(h_2(y_\tau)\) **once** and \(h_2(v_\tau)\) exactly \(k-1\) times per block.

The remaining dimension is \(kN-M-N(k-1)=N-M\).
Extend the basis from the spanning two-entry rows, with no requirement of distinct new embeddings.
Restriction to the two entries contracts each local norm and the tensor of two vectors has product norm.
The volume of concatenated independent bases is at most the product of their volumes by successive orthogonal projections, with the finite analogue given by Laplace expansion and the ultrametric inequality.
The two costs in (3) thus have coefficients \(N+(N-M)\) and \(N(k-1)+(N-M)\), respectively.
When \(M=N\) no additional rows are needed, including for a constant list with \(N=1\).

### Consequences for one input

For \(n_1=d-la>la\) the enlarged box is the power basis, \(S=(d-la-1)h(x)\), \(M=d-2la\) and both cost coefficients for a pair are \(d\).
Division by \(ld\) and the projective ratio identity give (4), including \(a=0\).
For a rational pair one clears denominators and divides out the joint integer content.
Gauss's lemma excludes a residual common nonunit in the Laurent ring.
The resulting joint integral is exactly (1).
The lower bound \(c\) uses this rational normalization and the signed Laurent monomial exclusion.

I checked the separate torus argument in v276.
In one variable, after removing a monomial, either endpoint of modulus at least two suffices by Jensen and reversal.
With unit endpoints, failure of reciprocity up to a unit forces a monic irreducible nonreciprocal factor after sign normalization, with zero and one excluded as roots.
Smy71, p. 169, then gives total log measure at least \(c\).
Specializing at powers \(1,n,\ldots,n^{r-1}\) separates both the support and all its pair sums eventually, so a reversal pairing with one common sign would lift.
Every fixed nontrivial character has eventually zero mean under this specialization.
The sublevel bound permits passage from truncated means to logarithms.
Jensen in the extra variable gives \(m(F+TG)=H_{\mathbb T}(F,G)\).
If this polynomial is reciprocal up to a unit, its two layers must be exchanged, so \(G=\pm X^vF(X^{-1})\).
The moduli agree on the torus and \(F\) itself must be nonreciprocal by the quotient exclusion.
This proves the same absolute bound in every finite dimension.

For (5), with \(d\to\infty\) and output height tending to zero, take a putative subsequence with \(aB_d/d\le c/4-\epsilon\) for some \(\epsilon>0\), where \(B_d=\log(2d)+2dh(x)\).
Constants outside the exception have height at least \(\log 2\), so eventually \(a>0\).
Since \(B_d\ge\log(2d)\), we have \(a/d\to0\) and flooring \(d/(4a)\) keeps \(2la<d\).
The lower bound is then at least \(c/2-(2+o(1))aB_d/d\), with positive lower limit.
For (6), if \(aB_d=o(d)\) and \(a>0\), rounding \(\sqrt{dB_d/a}\) makes both \(B_d/l\) and \(la/d\) tend to zero.
Constant pairs give equality with their joint height.
The multiplicative error need not be an absolute \(o(1)\) when the joint height grows.
For a shrinking strict record the degrees diverge by bounded-degree finiteness and \(x\) is nontorsion.
Then \(h(x^t)=|t|h(x)\), and a different signed monomial agreeing at \(x\) would give a nonzero power equal to \(1\) or \(-1\), or an impossible sign change at the same exponent.
Thus when \(|t|h(x)\to0\), (5) applies along any infinite subsequence of nonidentities for reduced pairs.

### Conjugates in several blocks

I read power stability as \([\mathbb Q(\alpha^j):\mathbb Q]=d\) for every \(j\ge1\).
A torsion quotient of distinct conjugates would lower one of these degrees.
Thus the class product in C345 v270 is \(\alpha\) itself, and the bounded positive total measure and growing degree meet that input's uniform hypotheses.
Its independent alternating groups act on labels, with at most two roots per label.
I checked the partition argument at its cited block-size and primitive-action inputs.
In particular the large minimum block size rules out competing systems by \(bb'\le v\), and the block kernel's commutator projects onto each \(A_b\).
A diagonal linkage would identify point stabilizers across linked blocks by the triple-support argument for \(b\ge9\), giving a forbidden block of size between two and \(u<b\).
Thus the permutation group contains the full product of the alternating groups on the individual blocks.

On nonconstant indices write \(D_a=\sum_i a_i\ge1\).
Then (12) gives \(r=o(b/\log(3b))\), so the remaining \(b-t_i\) letters eventually number at least five uniformly.
The derived series of the preimage of the alternating group on these letters stabilizes in the finite splitting group.
Every term still maps onto that perfect alternating group.
The stable term acts trivially on every earlier fiber because its image in a group of order at most two is perfect.
Its orbit of \(x_i\) therefore witnesses relative degree at least \(b-t_i\) over the field of the earlier **roots**.
Grouping a relation by the last variable and descending through this tower proves independence of the full rectangular box of side lengths at most \(b-r+1\).

The geometric mean of \(r\log(3b)\) and \(b/D_a\) can be rounded to an integer \(l\) with both required strict asymptotic separations.
For \(n_i=\lfloor b/2\rfloor\) we get \(la_i<n_i\), \(n_i+la_i\le b-r+1\) and \(1-M/N\le lD_a/\lfloor b/2\rfloor=o(1)\).
Also \(b\le d\), so \(S\le rb\,m(\alpha)/d=O(r)\) and \(\log N\le r\log b\).
For \(k=2\) the coefficient of \(\mathcal H\) in the lower bound is \(M/(2N-M)\to1\), and the additive cost tends to zero.
Constant indices are immediate regardless of \(r\).
This yields both assertions of (6) in the range (12).

### Sparse lists and the use of BS26

The bound on the number of terms permits a fixed incidence pattern along a subsequence without fixing any coefficient.
Diagonal extraction stabilizes each integral relation on the distinct exponents.
The eventual kernel is saturated and finitely generated, giving a simultaneous factorization on a tail through a free quotient.
Fixed lifts of its basis express the new coordinates as fixed monomials of small-height values.
Each fixed nonzero difference survives eventually, so each fixed nontrivial quotient of monomials is eventually nontorsion.
These assertions require no injectivity on the whole lattice at one index.

If a common Laurent factor moves with the coefficients, translate its support to minimum zero in every coordinate.
Widths add in a domain, so the fixed supports of the entries give one finite box for every possible translated factor.
Eventually the substitution is injective on that box.
A factor with at least two terms would remain a nonunit dividing every original entry, and the unchanged coefficient list excludes a common prime.
The common clearing monomial leaves no common variable factor, so Gauss's lemma gives the polynomial hypothesis over \(\mathbb Q\).
It preserves \(H\) and the torus integral and changes \(A\) by at most twice its height, which tends to zero.
Quotient rank zero gives relatively prime constants.
For a singleton the entry is a signed Laurent unit, the projective height and torus integral vanish, and \(|A|\) and both finite parts tend to zero by the monomial height hypothesis.

For a fixed enlarged box the nontrivial ratios have heights tending to zero and degrees tending to infinity by bounded-degree finiteness and nontorsion.
I checked the two estimates of v271 used here over \(\mathbb Q\).
The product formula applied to differences of conjugates bounds the normalized off-diagonal log sum below by \(-2m(m-1)h\) for a ratio of degree \(m\) and height \(h\), including its finite denominators.
The reflected logarithm series at \(t=1-1/m\) bounds the squared mean by \(2h+(2\log m+1)/m\) for \(m\ge2\).
Passing to phases costs at most \(4h\) since the mean absolute log modulus is at most \(2h\).
This gives (3) there, also trivial at \(m=1\).
The Gram error counts each pair twice, and projection to the relation space adds twice the squared row error bounded in (6) there.
The resulting pair cost \(16h+6\log(2m)/m\) in (1) tends to zero.
There are finitely many pairs, so the integer rank loss eventually vanishes, including for varying rational coefficient vectors.
A box of one monomial already has full rank.

With sides \(l^2\), the fixed supports give \(M/(2N-M)\to1\) and \(\log N/l\to0\) as \(l\to\infty\), while \((kN-M)/(2N-M)\le k\le s\).
Thus for each \(\epsilon>0\) one can first fix \(l\) so the coefficient of the integral is at least \(1-\epsilon\) and the two logarithmic costs after division by \(l(2N-M)\) total less than \(\epsilon/2\).
For the chosen \(l\) take the sequence index sufficiently large for independence and \(S=o(1)\).
Nonnegativity of the integral for integer lists follows already by iterating Jensen on one entry.
These facts give (14) with the stated order of quantifiers.

Write \(E\) for the sum of the heights of the distinct original support values.
Then \(E=o(1)\), \(B^-\le E\) by the ultrametric inequality and integrality of coefficients, and \(A\le\log(sL_n)+E\).
If \(L_n\to\infty\), normalizing by \(L_n\) in the sublevel estimate gives both integrals equal to \(\log L_n+O_s(1)\).
Using (14) for every fixed \(\epsilon>0\) and \(H\le A+B^-\) gives \(H/\log L_n,A/\log L_n\to1\).
Thus \(B^+=A+B^--H=o(\log L_n)\).

For bounded coefficients fix the quotient polynomials on a further subsequence.
The pushed Haar probabilities converge by the surviving characters, and the uniform sublevel tails on both presentations give convergence of the moving integral.
For the conjugate tuples the mean of every fixed nontrivial phase character tends to zero by v271 for its monomial, with equal extension multiplicities.
The moduli tend to one in probability by the absolute log estimate in fixed dimension.
Continuity on a compact neighborhood of the unit torus and boundedness elsewhere suffice for the resulting weak convergence.
Capping the logarithm above the log coefficient sum costs \(o(1)\) by the support heights.
Capping below at \(-T\) increases the mean and gives continuity even at joint zeros.
Only the limiting Haar integral needs its lower cutoff removed.
Thus \(\limsup A\) is at most the fixed integral, and (14) and the same finite-place identity give all four absolute errors \(o(1)\).
Every subsequence admits a further subsequence in one of these two cases, proving (13).

The argument uses v276's lattice construction, character approximation and sublevel bounds independently of its fixed-graph limit.
It needs neither its coefficient boundedness conclusion nor the convergence of graph heights from BS26.
The cited sharpness passage in v276 **does** use v276 (3), whose original proof goes through that global limit.
Here (13) itself applies to the coprime cubic \(X^3-X-1\) and its reverse at \(2^{1/d}\), with all support heights at most \(3\log(2)/d\).
Their equal circle moduli and the two other roots of modulus \(\theta^{-1/2}\) give joint integral \(c\).
Hence (13) yields the sharp limit in (6) without that earlier invocation.
There is no circular dependence on sharpness in (13).

Finally take \(d\ge2\), \(x=2^{1/d}\), \(a=2^d\), \(F=X-a\) and \(G=a^d-2\).
The polynomial \(X^d-2\) is Eisenstein at two.
Since \(G>a+2^{1/d}\), the joint integral is \(\log G\) and \(G/(a-x)=\sum_{j=0}^{d-1}a^{d-1-j}x^j\) is an algebraic integer of modulus greater than one at every embedding.
The norm of \(a-x\) equals \(G\).
Inverting the ratio and averaging therefore gives \(H=(1-1/d)\log G\), with \(A=\log G\), \(B^-=0\) and \(B^+=\log G/d\).
The height loss diverges although its ratio to the integral is \(1/d\).

### Evidence and limits

I found the cited source evidence sufficient at the interfaces used.
I used the recorded edition and passage checks for the external statements, including the centered formula in Hay59 despite its noted display issue, the adjoint convention for Kni14 and the strict threshold in Smy71.
I did not re-audit the original source proofs.
I used the earlier independent reviews for the stated inputs to the alternating-block result, without repeating the underlying classification arguments.
The translate-volume and trace estimates are comparisons only.
The finding concerns this fixed mathematical argument and leaves adoption to the responsible decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v279 statement](../../claims/Yin_C_G0904_v279.md#statement) | All hypotheses, normalizations, inequalities (3)–(6), exceptions and sharpness. |
| [Finding](#finding) | [C904 v279 evaluation](../../claims/Yin_C_G0904_v279.md#linear) | Support bounds, polynomial multiplier, embedding rank and the annihilator in (7)–(9). |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | Norm comparison, complementary minors, finite scaling and the archimedean lower bound (11). |
| [Finding](#finding) | [C904 v279 row costs](../../claims/Yin_C_G0904_v279.md#rows) | Independent hyperplanes, individual rows, exterior product estimates and both coefficients of (3). |
| [Finding](#finding) | [C904 v279 one input](../../claims/Yin_C_G0904_v279.md#one) | Power basis, rational normalization, optimization, constants and strict-record implication. |
| [Finding](#finding) | [C904 v279 several conjugates](../../claims/Yin_C_G0904_v279.md#many) | Power stability, label actions, tower degrees, full box and all errors under (12). |
| [Finding](#finding) | [C904 v279 sparse lists](../../claims/Yin_C_G0904_v279.md#relative) | Moving factors, eventual independence, (14), both coefficient regimes in (13) and the divergent loss example. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | The embedding count and ideal normalization in (16), extended by additivity to fractional ideals. |
| [Finding](#finding) | [C904 v276 sparse setting](../../claims/Yin_C_G0904_v276.md#statement) | Precise hypotheses (1), the three local quantities and projective height in (2), and the earlier sharpness claim. |
| [Finding](#finding) | [C904 v276 content](../../claims/Yin_C_G0904_v276.md#calibration) | Only the primitive product and unique factorization argument, including localization at variables. |
| [Finding](#finding) | [C904 v276 embedding matrix](../../claims/Yin_C_G0904_v276.md#coefficients) | Separating element and Vandermonde change of basis, extended from the rationals to the coefficient field. |
| [Finding](#finding) | [C904 v276 logarithms](../../claims/Yin_C_G0904_v276.md#sublevel) | Complex coefficients in (5), integrability, uniform tails and the coefficient comparison (6). |
| [Finding](#finding) | [C904 v276 exponent lattice](../../claims/Yin_C_G0904_v276.md#moving) | Saturation, fixed lifts, survival of characters, circle kernels and truncation for moving integrals. |
| [Finding](#finding) | [C904 v276 joint integral](../../claims/Yin_C_G0904_v276.md#threshold) | Specialization, reciprocity, (8), the two-layer argument and the precise earlier use of (3) for sharpness. |
| [Finding](#finding) | [C904 v276 global limit](../../claims/Yin_C_G0904_v276.md#fixed) | Location of the earlier BS26 invocation and its role in the cited proof of sharpness only. |
| [Finding](#finding) | [C904 v271 dimension loss](../../claims/Yin_C_G0904_v271.md#statement) | Equation (1) for rational linear relations on each fixed enlarged box. |
| [Finding](#finding) | [C904 v271 phase means](../../claims/Yin_C_G0904_v271.md#phases) | Finite denominators, reflected logarithm series and the phase bound (3) for fixed monomials. |
| [Finding](#finding) | [C904 v271 relation space](../../claims/Yin_C_G0904_v271.md#rank) | Quotient multiplicities, projection and Gram and radial costs giving (1). |
| [Finding](#finding) | [C933 v4 place formulas](../../claims/Yin_C_G0933_v4.md#weights) | Field extension, projective signs, inverse height and the finite terms used by v271. |
| [Finding](#finding) | [C933 v35 strict drops](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), finite competitors at bounded degree and the nontorsion root of a shrinking record. |
| [Finding](#finding) | [C345 v270 block theorem](../../claims/Yin_C_G0345_v270.md#statement) | Bounded positive measure, compressed degree, fiber sizes and independently acting alternating factors in (1). |
| [Finding](#finding) | [C345 v270 block kernel](../../claims/Yin_C_G0345_v270.md#partition) | Size bounds, natural point stabilizers and the exclusion of linked factors. |
| [Finding](#finding) | [C345 v264 compression](../../claims/Yin_C_G0345_v264.md#labels) | Torsion quotients, class product and at most two roots over each label. |
| [Finding](#finding) | [C345 v264 block size](../../claims/Yin_C_G0345_v264.md#block) | Uniform lower bound in (2) for every nontrivial block used in v270. |
| [Finding](#finding) | [C345 v268 primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Scope of the natural-action or classical-action dichotomy used in v270. |
| [Finding](#finding) | [C345 v268 subdirect products](../../claims/Yin_C_G0345_v268.md#normal) | Simple diagonal decomposition by projection onto all but the last factor. |
| [Finding](#finding) | [C345 v269 classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) | The three excluded cases under the same bounded-measure and compressed-degree hypotheses. |
| [Finding](#finding) | [C917 v77 volume comparison](../../claims/Yin_C_G0917_v77.md#statement) | Truncated two-polynomial volume in (1), used for comparison only. |
| [Finding](#finding) | [C345 v113 trace comparison](../../claims/Yin_C_G0345_v113.md#statement) | Discriminant and trace hypotheses in (1), used for comparison only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, absolute scalar height, total measure, bounded-degree finiteness and torsion. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Section 2, integer orders, residue degrees, absolute norms and denominators. |
| [Finding](#finding) | [Kni14 source note](../literature/Kni14/readme.md#edition) | Equation (1), p. 1, and the transpose convention on p. 16 for complex Gram determinants. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, centered formula (1.2), reversal for the leading coefficient and boundary zeros. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, hypotheses for monic irreducible factors, multiplicative threshold and cubic equality. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Coefficient lemma endpoint and the reduction to an irreducible nonreciprocal factor. |
| [Finding](#finding) | [Hun74 source note](../literature/Hun74/readme.md#primitive-products) | Gauss’s lemma III.6.11 underlying the content passage in v276. |
| [Finding](#finding) | [Mil22 source note](../literature/Mil22/readme.md#finite-splitting-field) | Characteristic-zero separability, conjugate orbits and extension counts used in the phase argument. |
| [Finding](#finding) | [BS26 U001](../literature/BS26/Yin_U001.md#equidistribution-height) | Identification of Proposition 6.4 and Corollary 6.12 as the earlier fixed-graph input, excluded from the derivation of (13). |
| [Finding](#finding) | [C904 v275 decision](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | Local count in the selected layers argument and the R2203 locator. |
| [Finding](#finding) | [C904 v276 decision](../../claims/Yin_C_G0904_v276.md#decision-sparse-valuation-and-height-limits) | Selected arguments for the separate torus and graph steps and both review locators. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | Selected phase and rank arguments and the R2177 locator. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the records section and the R1890 locator. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selection of the partition argument and the independent review at this version. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selected compression and block-size inputs to v270. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selected alternatives and subdirect product input to v270. |
| [Finding](#finding) | [C345 v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Selected exclusion used by v270 and its review locator. |
| [Finding](#finding) | [R2203 v1](Yin_R_G2203_v1.md#finding) | Local embedding multiplicities and signed order conventions in v275 (16). |
| [Finding](#finding) | [R2209 v1](Yin_R_G2209_v1.md#finding) | Uniform tails, denominator estimate, lattice and the separation between the torus bound and the sharp limit in v276. |
| [Finding](#finding) | [R2210 v1](Yin_R_G2210_v1.md#finding) | Checks of the v276 sublevel estimate, graph dependence, moving lattice, embedding matrix and threshold. |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | Finite-place contribution, phase constants and rank loss in v271 (1) and (3). |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Bounded-degree attainment and irreducibility at a strict drop in v35. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent alternating factors, point stabilizers, perfect lifts and reliance on the separate classical exclusion. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Reviewed compression, label fibers and bound for all nontrivial blocks. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Reviewed primitive alternatives and subdirect decomposition at the input to v270. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Reviewed exclusion of the three classical actions, including the even-characteristic cases. |
