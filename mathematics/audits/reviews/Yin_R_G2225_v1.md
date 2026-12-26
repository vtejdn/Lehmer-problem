---
author: Yin
---

# Sparse evaluation on inverse labels and the absolute height of factor pairs

## Finding

At 2026-12-26T19:57 UTC I found **no mathematical gap** in [C904 v287](../../claims/Yin_C_G0904_v287.md#statement) under its stated hypotheses.
This covers the entire 344-line, 22,572-byte working candidate, SHA-256 `C999E7752A89B1CDBCB4508E6452DEEC9CDCBFB53A2B7298F4B1638A21488E44`, including (1)–(13) and both examples.
The bound in (6) is uniform for each nonzero polynomial in the span.
The divergence in (10) assumes shrinking strict records, whereas the limit in (13) requires only the stated bounded total measure and growing degree within the specified class.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a separate isolated context and took no part in developing or repairing the proof.
I received the fixed input, questions, original objective and startup facts, with no development dialogue or author defense.
The candidate itself mentions the acceptance of v284 and cites R2221 in its origin paragraph.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, then checked the selected input decisions, earlier findings and source evidence at the interfaces below.
This is an intermediate proof review with no Task verdict.

### Records, labels and heights

At multiplicative measure at most two, a degree-\(j\) polynomial \(F\) satisfies \(|[Z^{j-i}]F|\le2\binom ji\).
This gives a finite set of integer competitors at each degree bound, and the constant two ensures attainment of a positive minimum.
A strict decrease below \(\log 2\) forces full degree and precludes a zero root since deleting it preserves the measure.
The leading and constant coefficients are then nonzero integers of modulus below two, so each has modulus one.
A proper factorization would give a lower-degree positive competitor by additivity and nonnegativity.
Below the strict Smy71 threshold the irreducible monic polynomial is reciprocal.
If \(E=\mathbb Q(x^n)\) were proper in \(\mathbb Q(x)\) for some \(n>0\), the extensions of each embedding of \(E\) would give equal moduli for \(x\).
For \(y=\mathrm N_{\mathbb Q(x)/E}x\) this gives \(m(P)=[E:\mathbb Q(y)]m(y)\), with \(m(y)\) the total logarithmic measure of its minimal polynomial.
The lower-degree unit \(y\) has positive measure at most \(m(P)\), including the possible equality that strict decrease excludes.
This checks the use of C933 v35 for a hypothetical failure of the original gap.

Full degree for every positive power precludes a torsion quotient of distinct roots.
A torsion product forces the two roots to be inverses by applying the quotient test to one root and the inverse of the other.
Inversion has no fixed point, so compression leaves \(d\) unchanged and there are exactly \(d/2\) labels.
Thus C345 v270 applies at the original \(M\), with \(b=d/(2u)\to\infty\).

At a prime above \(p\), summing the normalized orders over the \(ef\) local embeddings gives the integer order times \(f\), hence the weight \(\log\mathrm N\mathfrak p=f\log p\) per unit of order.
In a field extension each minimum order scales by the relative ramification index and the log norm by the residue degree.
The sum of the relative products \(ef\) over all primes above one prime is the extension degree, and every embedding into \(\mathbb C\) has that same number of extensions.
Thus (1) is absolute with just one division by \(D\).
The product formula cancels a common scalar and gives equal heights for a nonzero scalar and its inverse.
Taking positive parts then gives the power and quotient bounds, and the unit hypothesis gives \(d h(x)=\mu\).
Each boundary log maximum is integrable since it is bounded above and bounded below by the integrable logarithm of any nonzero member, up to null sets.

### The rectangular matrix and all its minors

The action used from C345 v270 is on labels.
For row \(i\le q\), there are \(b-t_i\ge b-i+1\ge m_0\) unused labels in its block.
Even with just three labels left, a three-cycle and its inverse send the chosen label to the two other labels.
A lift fixing all labels outside the triple may switch the roots over them.
Its fourth power fixes those roots individually and induces the same cycle since \(4\equiv1\bmod 3\).
Together with the identity these maps give \(b-t_i\) distinct images over \(E_i\).
This works without the five remaining letters used for the perfect subgroup in v279 or a choice of orientations in v281.
For nonzero \(n\), inclusion and equality of absolute degrees give \(\mathbb Q(x_i^n)=\mathbb Q(x_i)\), using inversion for negative \(n\).
Taking the compositum with \(E_i\) proves (4).

For \(s\ge2\) the \(s\) entries in row \(i\) are nonzero and the quotient for each \(j<l\) has absolute height \((e_l-e_j)h(x)\) and degree at least \(m_0\) over \(E_i\).
I checked the constants in v271.
In the notation of v271, \(\mathbb E_v\|I-G_v\|_{\rm HS}^2\) counts each unordered quotient twice, contributing at most \(12h_{jl}+6\log(2m_{jl})/m_{jl}\) per pair.
For the orthogonal projection \(P_v\) onto the embedded relation space of dimension \(k\), the row-scaled matrix satisfies \(W_vP_v=0\).
Thus \(\operatorname{tr}(P_vG_v)=\|(U_v-W_v)P_v\|_{\rm HS}^2\le\|U_v-W_v\|_{\rm HS}^2\).
Bounding \(\operatorname{tr}(P_v(I-G_v))\) by \((k+\|I-G_v\|_{\rm HS}^2)/2\) gives \(k\le\|I-G_v\|_{\rm HS}^2+2\|U_v-W_v\|_{\rm HS}^2\).
The second term adds at most \(4h_{jl}\) per pair on average, giving the coefficient \(16\).
The decreasing degree term and integrality of dimension give the bound \(\lfloor\Lambda\rfloor\) on the space of relations over \(E_i\).

If the first \(q\) rows are independent the rank is \(q\).
Otherwise take the first dependent row \(i\) among them.
An \((i-1)\)-minor of the preceding rows witnesses the same rank over \(E_i\) as over \(\mathbb C\).
Their right kernel in \(E_i^s\) has dimension \(s-i+1\), and every vector in it annihilates row \(i\) because the dependence is over \(\mathbb C\).
The coefficients expressing that dependence need never belong to \(E_i\).
Consequently
\[
  \operatorname{rank}V\ge i-1\ge s-\lfloor\Lambda\rfloor .
\]
This gives (2) for both aspect ratios, including a nonpositive last bound.
For \(s=1\) every entry is nonzero and \(\Lambda=0\).
Minors preserve the rank under extension of the splitting field.

For any selected square of order \(j\ge2\) restart the tower on its own rows, even if they occur after row \(q\) of the original matrix.
The relative degrees are at least \(b-j+1\ge\mathcal B(j)\) and every quotient height is at most \(1/(16j^2)\).
Since \(\log(2\mathcal B(j))\le7\log(2j)\), the dimension loss at each row is at most
\[
 \binom j2\,\frac{1+42/64}{j^2}=\frac{53}{64}(1-1/j)<1 .
\]
Both weak inequalities in (3) suffice.
A first dependent row would give a nonzero relation, and order one is immediate.
A \(j\)-term polynomial vanishing on \(j\) labels would give a nonzero complex kernel vector by choosing a vanishing root on each label.
This proves (5) for its actual support, regardless of multiple roots or hits at both orientations.
For fixed \(s\), the product of \(s-1\) indicated linear factors has width \(s-1\), meets the hypotheses eventually since \(h(x)\le M/d\), and hits exactly those labels.
The empty product covers \(s=1\).

### One multiplier for the whole list

Each pair \(F_j,F_1\) satisfies \(T(F_j,F_1)\le H\) by restriction of every local maximum.
C904 v284 permits common factors in the input pair and gives nonzero \(U_j,V_j\) over \(K\) with the **sum** of their term counts at most \(N(H)\).
I checked why the same bound controls the exponents in one variable.
For the first independent coefficient rows, division by the analytic denominator acts by a triangular matrix with diagonal \(e^{-L_\sigma}\), even on a minor whose earlier principal minors vanish.
The two bounded analytic quotients have combined squared coefficient mass at most two by integration on smaller circles.
Applying the translate argument to its embedding average gives a single shift set of size at most \(N/2\).
Indeed each failed box captures disjoint mass greater than \(\epsilon\), so there are at most \(d_0\) enlargements and the terminal size is at most \((4J(2J+1)^{d_0}+1)^{d_0}\).
Under full column rank at least a quarter of the retained rows have mean squared norm at most \(\epsilon\).
Bounding the absolute determinant after division by the product of the row norms and using concavity of the logarithm gives a mean log modulus per row of at most \(\log(\epsilon)/8+\log(2)/2<-(H+1)\), contradicting the product formula lower bound \(-T(F_j,F_1)\).
A cofactor relation on at most \(N\) columns has terms of both types.
Within one connected component of overlapping product exponents, a simple path uses at most \(N-1\) differences of original exponents.
Translation by a base exponent and padding by zero give the required support in \(N(\mathcal A-\mathcal A)\).

The coarser total \(kN^{k-1}\) in v284 alone would not give (6).
In (7) the products for the individual \(D_j\) use the terms of \(\prod_{j=2}^k(u_j+v_j)\) containing either no \(u_j\) or exactly one.
Collisions and cancellations only reduce support, so their total is at most \(S=N^{k-1}\).
Each factor has exponents in \([-NL,NL]\), giving width at most \(2(k-1)NL\) for the union.
Writing \(D_1/F_1\) in lowest terms, the denominator divides every \(F_j\) by the identities \(F_1D_j=F_jD_1\).
Laurent primitivity makes this denominator a unit.
Thus one nonzero Laurent multiplier \(C\) works before any scalars are chosen.

For each choice with \(Q\ne0\), the product \(CQ\) stays nonzero over \(\mathbb C\), is regular on \(\Omega\), and retains every zero there even if \(C\) itself vanishes.
Its support and width meet (5) with \(S,W_0\).
This does not require independence of the \(F_j\), restriction of the scalar field or a height bound on \(Q\).
Deleting zero entries changes no maximum or common divisor, and a single remaining primitive entry is a Laurent unit.
The explicit \(N(H)\) is nondecreasing, so fixed upper bounds for \(k,H\) work as \(b\to\infty\) and \(Lh(x)\to0\).
Here \(Lh(x)=L\mu/d\), which tends to zero for \(L=O(d)\) on shrinking records.
The list \((P,P)\) has height \(\mu\) and a common nonunit, while \((1,Z)\) has height zero and allows a different \(Z-\alpha\) for every root.
These examples verify the primitivity and quantifier distinctions.

### Disjoint factors and the strict threshold

The pair \(cA,B\) is primitive over a number field containing the roots and \(c\).
Each of its two nonzero multiples has width at most \(2NL\), with respective term counts \(s_1,s_2\ge1\) summing to at most \(N\).
The conditions in (8) imply those of (5) separately for both counts.
The union has size at most \(s_1+s_2-2\), also when an inverse pair straddles the factors or a factor is constant.

For (9), put \(\ell_{\mathfrak p}=\log|c|_{\mathfrak p}\).
Every unscaled monic factor has integral coefficients and leading coefficient one, so twice the finite log maximum is \(2(\ell_{\mathfrak p})_+\).
At infinity the identity for twice the maximum gives the absolute difference and the two separate integrals.
Each linear factor has nonzero center value and Jensen mean \(\log^+|\sigma\alpha|\), including zero mean for a circle root.
Every embedding of its root field occurs equally often, giving \(h(x)\) per root.
The scalar outside the absolute difference contributes
\[
  \mathbb E_\sigma t_\sigma+\frac2D\sum_{\mathfrak p}(\ell_{\mathfrak p})_+
   =\frac1D\sum_{\mathfrak p}\big(2(\ell_{\mathfrak p})_+-\ell_{\mathfrak p}\big)
   =\frac1D\sum_{\mathfrak p}|\ell_{\mathfrak p}|.
\]
This handles both signs of the order, including denominators.

For \(AB=P\), separability gives coprimality, the union has size \(d/2\), and \(Lh(x)\le\mu\).
For any fixed \(H\ge0\), eventually the size and width tests in (8) hold simultaneously for every partition, while \(d/2>N(H)-2\).
Thus every cost exceeds \(H\), and taking \(H\) arbitrarily large proves (10) even if an infimum is unattained.
At \(c=1\) only \(\mu\) and the mean norm remain in (9), proving the asserted divergence of that norm.

Positive total degree supplies a zero or pole in \(\mathbb C^\times\) of the reduced function \(cA/B\).
The strict sublevel conclusion of v282 allows arbitrary nonzero parameters \(a,w\).
Its numerator and denominator impose respectively \(Z^v=-\lambda/w\) and \(Z^v=-1/(\lambda w)\) there.
For either sign of \(v\) they give disjoint sets of \(|v|\) simple roots since \(\lambda^2\ne1\).
This already excludes one constant factor.
For \(|v|\ge2\) two zeros have torsion quotient, impossible.
For \(|v|=1\) the ratio of a zero to a pole has \(v\)-th power \(\lambda^2\).
The two conjugates of the unit \(\lambda\) have moduli \(\varphi^{-1},\varphi\), so
\[
 \log\varphi=h(\lambda^2)=h(\alpha/\beta)\le2h(x)<\log\varphi .
\]
This excludes precisely \(T<c_*+\delta\), giving the weak lower bound (11).
The argument uses the strict height hypothesis and gives no contradiction at \(h(x)=c_*\).

### The minimizing scalar and the Haar integral

The two unscaled factors in (12) have finite maximum one and the same Jensen mean at each embedding because \(|1-az|=|\bar z-a|\) on the circle.
Pairing \(z,\bar z\) uses \((|t+y|+|t-y|)/2=\max(|t|,|y|)\).
For \(a=\sigma x\ne1\), \(L_a\) is continuous and zero at \(1\), so any nonzero \(t\) strictly increases the integral on an arc of positive measure.
This holds also for real \(a\), when \(L_a=0\) almost everywhere.
The baseline average over \(\sigma x\) is unchanged when the field is enlarged for the scalar.
Hence equality requires all \(t_\sigma=0\) and every finite order of \(c\) zero.
Then \(c\) is integral and all its conjugates have modulus one.
Its powers have bounded degrees and uniformly bounded integral minimal polynomial coefficients, so two powers coincide.
Conversely torsion gives equality.
This characterizes \(c\) in \(R_c\) exactly.
For the two **monic** factors \(Z-x,Z-x^{-1}\) the corresponding multiplier on the first is \(-c/x\).

Write \(a=rw\) with \(|w|=1\).
The nonnegative remainder \(g_r=f_r-f_1-\frac12\log r\) has integral \(\log^+r-\frac12\log r=\frac12|\log r|\) by Jensen, including \(r=1\) almost everywhere.
The difference \(L_a-L_w=g_r(z\bar w)-g_r(zw)\) therefore has norm at most \(|\log r|\).
The error in the half mean is at most \(\tfrac12\mathbb E_\sigma|\log|\sigma x||=h(x)\), since the unit has zero mean log modulus.
This error and the explicit \(h(x)\) in (13) both vanish for \(\mu\le M\).

For fixed \(n>0\), the embeddings give the full degree-\(d\) orbit of \(x^n\).
The squared phase mean in v271 (3) is bounded by \(6nM/d+3\log(2d)/d\), which tends to zero.
Conjugation supplies negative frequencies.
The indicated nonnegative kernels have integral one by orthogonality and are bounded by \(4/(m|1-z|^2)\) away from \(1\).
Uniform continuity then gives uniform approximation by their convolutions.
Replacing \(f_1\) by its continuous lower truncation changes \(\|L_w\|_1\) by at most twice the truncation error in \(L^1\), uniformly in \(w\).
Thus the function tested against the phase distributions is continuous even at \(w=\pm1\).

The character with exponents \(j,l\) on \((z\bar w,zw)\) has mean zero unless \(j+l=l-j=0\).
This proves product Haar distribution despite the two-to-one map.
The logarithmic singularities are integrable, so exchangeability changes half the absolute difference into one positive part.
Folding the angle gives the increasing quantile \(Q(u)=\log(2\sin(\pi u/2))\).
Integrating \(Q(v)-Q(u)\) over \(0<u<v<1\) gives
\[
 \int_0^1(2u-1)Q(u)\,du
 =-\sum_{n\ge1}\frac{2((-1)^n-1)}{\pi^2 n^3}
 =\frac4{\pi^2}(1-2^{-3})\zeta(3)
 =\frac{7\zeta(3)}{2\pi^2}.
\]
Indeed the radially damped logarithm series converges in \(L^2\) by square summability of \(1/n\) and agrees in the limit almost everywhere with the boundary logarithm.
After folding, the integral of each cosine against \(2u-1\) is \(2((-1)^n-1)/(\pi n)^2\) by integration by parts.
This independently checks the factor of two in (13) without any conductor estimate.

### Prior coverage, sources and limits

I checked the selected proved decisions and the finding scopes listed below.
The bodies through their final prose newlines for C933 v4 and v35 and C904 v271, v275, v279, v281, v282 and v284 reproduce the corresponding earlier review hashes.
For C147 v199 and v203 the current body hashes differ from the working digests in R1473 and R1480 and agree with the later comparison in R2221.
I checked the present analytic denominator and translate arguments directly.
For complex coefficients the Poisson extension of the boundary log maximum majorizes both polynomial log moduli, with no evenness requirement.
Reflection replaces an interior factor \(z-a\) by \(1-\bar a z\), with nonnegative difference of squared moduli \((1-|a|^2)(1-|z|^2)\).
Circle factors admit the radial limit used above.
The normalization here is Haar probability, as required by the qualification in R1480.

For C345 v270 I used the reviewed partition result, checking its hypotheses and the separate coverage of the primitive alternatives and the excluded classical actions in v268 and v269.
The block estimate in v264 uses the fixed rank two of AD99 Theorem 1.6, with joint degree at most \(2db\) and logarithmic exponent \(2(3(3!)^2-2)=212\).
The resulting lower bound on every nontrivial block rules out both competing partitions with \(bb'\le d/2\) and a diagonal linkage giving a block of size between two and \(u\).
This gives independent alternating factors, which is essential when earlier roots occupy other blocks.
I relied on the prior findings for the underlying classification arguments.
For v282 the reviewed uniform separation is from functions outside the displayed family, without assuming torsion of its two parameters.
The argument for (11) excludes that entire family.

I found the source evidence adequate at the stated uses.
I accepted the recorded conventions and theorem statements at the indicated editions and passages without reopening the external originals or re-auditing their proofs.
For Hay59 the centered real log-modulus formula (1.2) and the recorded treatment of boundary zeros resolve the electronic display issue.
The comparisons with powers of one unit, sublevel counts and integer pairs supply no additional premise for (2)–(13).

The bounded cost of a single inverse pair gives no upper bound for a complementary partition of the whole orbit.
A bounded-cost subsequence for every hypothetical shrinking record sequence would contradict (10), but the proof constructs none.
Neither a degree-independent positive gap in natural log total Mahler measure nor arbitrarily small positive measures on nonzero integer polynomials follow from these results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and origin](../../claims/Yin_C_G0904_v287.md#origin) | Meaning of a uniform bound per combination and identification of the prior presentation. |
| [Finding](#finding) | [C904 v287 statement](../../claims/Yin_C_G0904_v287.md#statement) | Full working hash above, orbit hypotheses, record implication, labels and height (1). |
| [Finding](#finding) | [Rectangular rank](../../claims/Yin_C_G0904_v287.md#rank) | Both matrix shapes, signed exponents, arbitrary blocks, fields, integer loss and (2)–(4). |
| [Finding](#finding) | [Determinants and zeros](../../claims/Yin_C_G0904_v287.md#determinant) | Every selected square, threshold endpoints, actual support, complex coefficients, (5) and attainment. |
| [Finding](#finding) | [Scalar combinations](../../claims/Yin_C_G0904_v287.md#simultaneous) | Pair inputs, total support (7), Laurent multiplier, width, (6), uniform limits and both examples. |
| [Finding](#finding) | [Disjoint factors](../../claims/Yin_C_G0904_v287.md#pairing) | Individual counts and union in (8), all places in (9), uniform infimum and unscaled divergence in (10). |
| [Finding](#finding) | [Exclusion near the minimum](../../claims/Yin_C_G0904_v287.md#rigidity) | Reduced pair, constant factors, both signs of the exponent, torsion quotients and the strict test for (11). |
| [Finding](#finding) | [One inverse pair](../../claims/Yin_C_G0904_v287.md#inverse) | Normalization, (12), all minimizers, radial error, angular convergence, product Haar law and constant in (13). |
| [Finding](#finding) | [Original question](../../claims/Yin_C_G0904_v287.md#scope) | Conditional consequence for complementary partitions and missing upper bound. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | arXiv math/0701397v2, printed pp. 322–327, inspection scope for the height conventions. |
| [Finding](#finding) | [Smy08 heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, absolute height, local weights, coefficient bound and height zero for nonzero algebraic numbers. |
| [Finding](#finding) | [BGH21 inspection](../literature/BGH21/Yin_U001.md#bgh21-u001) | arXiv 2108.09857v5, recorded scope of the convention check. |
| [Finding](#finding) | [BGH21 §2](../literature/BGH21/Yin_U001.md#normalization) | Printed p. 4, fractional ideal orders, prime norms and local-degree normalization. |
| [Finding](#finding) | [Hay59 §1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, printed pp. 1–4, centered (1.2) with nonzero center and integrable circle zeros. |
| [Finding](#finding) | [C933 v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | Extension of orders and norms, complex embeddings, projective formula and inversion only. |
| [Finding](#finding) | [Stacks Project](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8, sum of relative ramification indices times residue degrees for a finite separable extension. |
| [Finding](#finding) | [C904 v275 local count](../../claims/Yin_C_G0904_v275.md#layers) | Equation (16), completion multiplicities and signed integer orders. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), finite minima, strict descent, reciprocity and norm obstruction to any power degree drop. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, recorded inspection of printed pp. 169–175 for the record reduction. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold on a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Unit reduction and the separate constant endpoint of the coefficient lemma. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton quotient classes, multiplicative independence across labels and reciprocal pairing. |
| [Finding](#finding) | [C345 v264 block estimate](../../claims/Yin_C_G0345_v264.md#block) | Two independent labels, upper bound for their joint degree and the fixed-measure size bound. |
| [Finding](#finding) | [AD99 Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) | Published edition, printed pp. 145–148, fixed rank two, joint degree and exponent in the block estimate. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Natural and classical alternatives for minimal blocks at large compressed degree. |
| [Finding](#finding) | [C345 v268 subdirect argument](../../claims/Yin_C_G0345_v268.md#normal) | Projection kernel and diagonal copies in a product of nonabelian simple factors. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Uniform exclusion of all three classical subspace types in the primitive alternative. |
| [Finding](#finding) | [C345 v270 action](../../claims/Yin_C_G0345_v270.md#statement) | Equation (1) at fixed positive measure bound, including the single-block case. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness, independent alternating factors and absence of diagonal linkage. |
| [Finding](#finding) | [C904 v279 normalization](../../claims/Yin_C_G0904_v279.md#statement) | Embedding and ideal convention in (1), with the uncancelled pair scope supplied by v284. |
| [Finding](#finding) | [C904 v279 field tower](../../claims/Yin_C_G0904_v279.md#many) | Earlier roots and the number of labels left in the current block, with the older five-letter restriction distinguished. |
| [Finding](#finding) | [C904 v281 supported lifts](../../claims/Yin_C_G0904_v281.md#action) | Fourth power of a lift on fixed labels, without any requirement on image signs. |
| [Finding](#finding) | [C904 v271 rank loss](../../claims/Yin_C_G0904_v271.md#statement) | Equation (1) over arbitrary number fields, quotient degrees and heights. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | Equation (3), absolute heights, embedding average and specialization to each fixed power over the rationals. |
| [Finding](#finding) | [C904 v271 phase matrix](../../claims/Yin_C_G0904_v271.md#rank) | Embedded relation space, Gram and scaling errors, projection and constants 16 and 6. |
| [Finding](#finding) | [C904 v271 thresholds](../../claims/Yin_C_G0904_v271.md#descent) | Strict loss below one at the inclusive degree and height thresholds. |
| [Finding](#finding) | [C904 v271 single-root comparison](../../claims/Yin_C_G0904_v271.md#powers) | Equation (11) and its hypothesis of large degrees over the coefficient field. |
| [Finding](#finding) | [C904 v284 pair theorem](../../claims/Yin_C_G0904_v284.md#statement) | Uncancelled (1), common factors allowed, sum of supports over the original field in (2) and explicit integer (3). |
| [Finding](#finding) | [C904 v284 coefficient rows](../../claims/Yin_C_G0904_v284.md#rows) | Analytic division on rank-increasing rows and product formula lower bound (5). |
| [Finding](#finding) | [C904 v284 shifts](../../claims/Yin_C_G0904_v284.md#translates) | One averaged mass, dimension contradiction, nonzero relation and total count. |
| [Finding](#finding) | [C904 v284 exponent bound](../../claims/Yin_C_G0904_v284.md#lifting) | One-variable component and path argument for the difference set. |
| [Finding](#finding) | [C904 v284 list construction](../../claims/Yin_C_G0904_v284.md#lists) | Products and common Laurent multiplier, distinguishing the earlier total from (7). |
| [Finding](#finding) | [C147 v199 pair comparison](../../claims/Yin_C_G0147_v199.md#height) | Integer pair identity and scope of the presentation comparison in (1)–(2). |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | Disk domination and coefficient energy used in v284, without the integer separation assertion. |
| [Finding](#finding) | [C147 v203 normalization](../../claims/Yin_C_G0147_v203.md#estimate) | Current normalized arclength convention. |
| [Finding](#finding) | [C147 v203 boxes](../../claims/Yin_C_G0147_v203.md#shifts) | Equation (2), disjoint mass, termination and explicit box size used in v284. |
| [Finding](#finding) | [C904 v282 separation](../../claims/Yin_C_G0904_v282.md#statement) | Reduced Laurent pair, scalar monomial exclusion, strict sublevel and arbitrary nonzero parameters. |
| [Finding](#finding) | [C904 v282 minimum](../../claims/Yin_C_G0904_v282.md#slice) | First discrepancy, finite deficits and the fixed point giving the minimum. |
| [Finding](#finding) | [C904 v282 stability](../../claims/Yin_C_G0904_v282.md#near) | Varying orders and product of the two limiting branches in (11) there. |
| [Finding](#finding) | [C904 v282 descent](../../claims/Yin_C_G0904_v282.md#rigidity) | Lowest coefficient, product formula and absolute separation outside form (3). |
| [Finding](#finding) | [C904 v282 parameters](../../claims/Yin_C_G0904_v282.md#parameters) | Quadratic unit conjugates and the height-zero argument for torsion. |
| [Finding](#finding) | [C147 v22 notation](../../claims/Yin_C_G0147_v22.md#profile) | Definition of the logarithm on the circle and normalization of the constant. |
| [Finding](#finding) | [C147 v22 Haar integral](../../claims/Yin_C_G0147_v22.md#constant) | Folded quantile and one-sided expectation only. |
| [Finding](#finding) | [C147 v16 logarithm series](../../claims/Yin_C_G0147_v16.md#sign) | Radial justification of the square-integrable Fourier series only. |
| [Finding](#finding) | [C345 v590 setting](../../claims/Yin_C_G0345_v590.md#statement) | Comparison with fixed coefficients and powers of one unit. |
| [Finding](#finding) | [C345 v590 determinant](../../claims/Yin_C_G0345_v590.md#determinant) | Comparison only, kernel vector and alternant in one residue class. |
| [Finding](#finding) | [C345 v737 sublevels](../../claims/Yin_C_G0345_v737.md#statement) | Comparison only, normalized small values along varying small-height orbits. |
| [Finding](#finding) | [C345 v738 finite bound](../../claims/Yin_C_G0345_v738.md#statement) | Comparison only, finite sublevel fractions with no power degree assumption. |
| [Finding](#finding) | [C933 v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Selected proof and review for the weights. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Field extension and ideal-norm evidence for the weight formulas only. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected proof and review for the records. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict decreases, threshold and multiplicities in the norm descent. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selected proof and review for the labels and block bound. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Class compression, label independence and two-coordinate degree estimate. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selected proof and review for the alternatives and subdirect argument. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Uniform alternatives and scope of the subdirect product argument. |
| [Finding](#finding) | [C345 v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Selected proof and review for the classical exclusion. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separate review of all classical cases needed for the action on a block. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selected proof and review for the partition in (1). |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent alternating actions at fixed measure bound and reliance on v269. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | Selected proof and review for the rank loss and angular means. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | Phase average, rank comparison, numerical threshold and earlier single-root test. |
| [Finding](#finding) | [C904 v275 decision](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | Selected proof and review for the local count in (16). |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | Local embedding weights and signs in (16). |
| [Finding](#finding) | [C904 v279 decision](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | Selected proof and review for the height and field tower. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | Normalization, independent alternating factors and field tower. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | Earlier tower proof with at least five remaining letters. |
| [Finding](#finding) | [C904 v281 decision](../../claims/Yin_C_G0904_v281.md#decision-interpolation-of-conjugate-products) | Selected proof and review for the supported lifts. |
| [Finding](#finding) | [R2217](Yin_R_G2217_v1.md#finding) | Action of the fourth power over labels outside the triple. |
| [Finding](#finding) | [C904 v282 decision](../../claims/Yin_C_G0904_v282.md#decision-minimum-over-number-fields) | Selected proof and review for the minimum and separation. |
| [Finding](#finding) | [R2218](Yin_R_G2218_v1.md#finding) | Uniform separation from the unrestricted family, heights and torsion. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | Both branches, qualitative separation, reversed exponent and equality conditions. |
| [Finding](#finding) | [C904 v284 decision](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows) | Selected proof and review for the presentation in (2)–(3) and list construction. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | Pair and list conclusions, exact version, shift bound, lifting and checks of current C147 inputs. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selected proof and review for the pair and denominator. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Earlier integral and disk argument at its own working digest. |
| [Finding](#finding) | [C147 v203 decision](../../claims/Yin_C_G0147_v203.md#decision-quantitative-pair) | Selected proof and review for the translate lemma. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Earlier box proof and restriction to normalized arclength at its own working digest. |
| [Finding](#finding) | [C147 v22 decision](../../claims/Yin_C_G0147_v22.md#decision-prime-torsion-profile) | Selected proof and review for the product Haar integral. |
| [Finding](#finding) | [R1274](Yin_R_G1274_v1.md#finding) | Folded-angle product integral, cosine weights and constant only. |
