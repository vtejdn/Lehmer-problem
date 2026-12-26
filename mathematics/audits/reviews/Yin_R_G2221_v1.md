---
author: Yin
---

# Sparse Laurent presentations over number fields of unbounded degree

## Finding

At 2026-12-26T19:38 UTC I found **no mathematical gap** in the [statement of C904 v284](../../claims/Yin_C_G0904_v284.md#statement) or any of its five argument sections.
This covers (1)–(7), including the use of one set of shifts for all embeddings, the bound after reduction and the test over the coefficient field.
The test assumes both the height and relative degree conditions in (7).
It gives no unconditional gap or sequence of arbitrarily small positive total logarithmic Mahler measures.
This is an intermediate proof review with no Task verdict.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire 14,548-byte working file `mathematics/claims/Yin_C_G0904_v284.md` at SHA-256 `FA8D1594D4ADF828461B6D7307904BA54CC73EF5D405B1F3C1532679AF131E54`.
I received the fixed input, review questions, human requirements and startup facts, without development dialogue or author defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories excluded.
Only then did I check the input decisions, source evidence and prior findings at the interfaces below.

### Heights and analytic division

At each embedding rescale one fixed member \(P\) so that a chosen coefficient has modulus one, and let \(\delta\) be the Haar measure of \(\{|P|\le t\}\) for \(0<t<1\).
For a monomial the set is empty.
When \(\delta>0\), the translates excluded in v276 (5) contribute at most \(\delta^2/4\) to a mean intersection measure of \(\delta^2\).
On a remaining intersection of measure at least \(\delta^2/2\), the difference polynomial retains the chosen coefficient, loses another and has modulus at most \(8t/\delta\).
Induction on the number of terms gives an integrable exponential lower tail for the logarithm.
This works for complex coefficients and controls the negative part of the log maximum even at common zeros.
For the original polynomial after a monomial shift, reversing each successive one-variable slice puts its leading coefficient at the center in Jensen's formula.
The exceptional base sets have measure zero by the same tail bound.
Iteration gives \(\int\log\max_j|F_j^\sigma|\ge\log|\sigma c|\) for the same nonzero lexicographic leading coefficient \(c\) of the chosen member at every embedding.
Since \(C_{\mathfrak p}\ge |c|_{\mathfrak p}\), the product formula gives \(T\ge0\), including for a single factor.

For the real boundary log maximum \(g_\sigma\), the analytic function
\(\widehat g_\sigma(0)+2\sum_{n\ge1}\widehat g_\sigma(n)z^n\) has real part the Poisson extension.
Its exponential has value \(e^{L_\sigma}\) at zero and never vanishes in the disk.
No evenness of \(g_\sigma\) is needed.
For an interior root \(a\), the difference \(|1-\bar a z|^2-|z-a|^2=(1-|a|^2)(1-|z|^2)\) verifies domination, including at \(a=0\).
An exterior factor has harmonic logarithmic modulus through the boundary, and a circle root admits the radial \(L^2\) limit by square summability of \(1/n\).
Positivity of the Poisson kernel now bounds both quotients by one in modulus.
Orthogonality at radius \(r<1\) and monotone convergence as \(r\uparrow1\) bound each sum of squared coefficient moduli by one.

### Row selection and the two determinant inequalities

Let \(R_i\) be the original row and \(i_1<\cdots<i_p\) the first indices of successive rank increases over \(K\).
Every prefix has the same rank after embedding, by its minors.
Writing \(1/O_\sigma=\sum b_n z^n\), the divided row at \(i_j\) is
\[
 e^{-L_\sigma}\sigma R_{i_j}
       +\sum_{t<i_j} b_{i_j-t}\sigma R_t .
\]
All summands after the first belong to the span of the preceding \(j-1\) retained rows.
The resulting lower triangular left multiplier is independent of the columns selected and has determinant \(e^{-pL_\sigma}\).
Its entries may vary with \(\sigma\).
This proves the transformation simultaneously for all maximal minors on those rows, including zero minors, with no division by an earlier minor.

Each shifted divided column has norm at most one even before restriction.
The determinant bound from orthogonalization thus gives \(\log|\sigma M_I|\le pL_\sigma\) for each nonzero minor.
At a prime the ultrametric inequality gives \(\log|M_I|_{\mathfrak p}\le p\log C_{\mathfrak p}\), also when every coefficient has positive order.
Taking local maxima proves (4).
For a single fixed nonzero minor, the product formula instead gives
\[
 D^{-1}\sum_\sigma\log|e^{-pL_\sigma}\sigma M_I|
 =D^{-1}\left(-p\sum_\sigma L_\sigma-\sum_{\mathfrak p}\log|M_I|_{\mathfrak p}\right)
 \ge -pT(F,G).
\]
Here each complex pair contributes twice and \(\log C_{\mathfrak p}\) is minus the minimum order times \(\log\mathrm N\mathfrak p\).
At \(\mathfrak p\mid q\) the \(ef\) local multiplicity cancels the \(1/e\) in the normalized valuation and leaves \(f\log q=\log\mathrm N\mathfrak p\).
This checks the sign and the single factor \(1/D\) in (5).

### The size of the common set and the relation

The embedding average defines one nonnegative mass of total at most two.
The bound \(H\ge0\) gives \(0<\epsilon<1/2\).
In v203 the doubled box is covered by at most \(2^\ell\) translates for \(\ell\) generators, also after taking its image in \(\mathbb Z\).
The product of the \(J\) successive ratios is therefore below \((3/2)^J\) for \(\ell\le d_0\).
A failed choice captures more than \(\epsilon\) outside the previous box because \(S+B_b\subseteq T_0\) before translation.
The added generator and radius \((2J+1)b\) retain all captured sets disjointly.
There are at most \(d_0\) additions, even for infinite support.
At termination \(b\le(2J+1)^{d_0}\) and \(j<2J\), hence \(|S|\le(4Jb+1)^{d_0}\le N/2\) with \(N=N(H)\).
Translating both sets together makes \(S\) nonnegative without changing any required bound.
Also \(\log N\le\log 2+d_0\log(4J+1)+d_0^2\log(2J+1)\), which gives (3) since \(d_0\le3e^{16(H+2)}\).

Under full column rank, at most \(3p/4\) of the \(p=2|S|\) distinct retained indices are exceptional.
The embedding mean of the squared norm of divided row \(i\) is exactly \(w(i-S)\), since the indices \(i-s\) are distinct within each of the two series.
It is at most two on the exceptional set and at most \(\epsilon\) elsewhere.
The determinant is then nonzero at every embedding.
Bounding the determinant by the product of row norms and applying concavity of \(\log\) to their squares bounds the mean log modulus per row by
\(\tfrac18\log\epsilon+\tfrac12\log2=-2(H+2)+\tfrac12\log2<-(H+1)\).
This contradicts (5) even with the whole specialization allowance.

Among \(p+1\) columns containing a basis, the cofactor omitting the extra column is nonzero.
The cofactor vector annihilates every retained row by repeated-row expansion, hence every row.
Grouping its entries as \(V,-U\) gives \(FV=GU\) over \(K\).
Distinct shifts within each group and the domain property exclude either polynomial being zero.
There are at most \(p+1\le 2|S|\le N\) terms.
Each local coefficient maximum is bounded by the maximum over all minors, so (4) gives \(h_{\rm coeff}(U,V)\le p(H+1)\).

### Specialization and lifting

Put \(\mathcal E=\mathcal A-\mathcal A\), symmetric and containing zero.
Both finite injectivity sets are fixed before specialization, and \(\mathcal A\subseteq\mathcal A+N\mathcal E\).
Each nonzero difference maps to a nonzero polynomial in \(m\), hence survives for all sufficiently large \(m\).
The same test on each nontrivial character gives weak convergence of the image measures by uniform trigonometric approximation.
By integrability and finiteness of the embedding set, one continuous lower truncation increases each integral by less than \(1/2\).
A single large \(m\) then achieves both injectivities and error below \(1/2\) for each continuous capped integrand.
Only an upper bound is needed for the uncapped integrals.
Injectivity on \(\mathcal A\) preserves the finite maxima exactly, and the common shift clearing negative exponents preserves all circle moduli.
Thus the one-variable input has height at most \(H+1\).

All contributions at a given output exponent belong to a single component, including cancellations on one side.
The identity splits by components, each necessarily meeting both sides since a single side would give a zero product of nonzero polynomials.
Along an edge the change of vertex exponent is the image of a difference in \(\mathcal E\), since the common clearing shift cancels.
Translation to a base vertex and simple paths of at most \(N-1\) edges put every lift in \(N\mathcal E\) by padding with zeros.
Injectivity there makes different paths agree and preserves distinct terms within each polynomial.
The entire lifted product difference is supported on \(\mathcal A+N\mathcal E\), where a zero specialization forces every coefficient to vanish.
Coefficient selection cannot increase a local maximum.
This proves all three bounds of (2) for the same pair, including singleton input supports.

### Simultaneous presentation, dimension and converse

Restricting to any pair weakly decreases every local maximum, giving \(T(F_j,F_1)\le H\).
The products in the candidate satisfy \(F_1D_j=F_jD_1\) and are nonzero.
Each uses one factor from each pair, giving at most \(N^{k-1}\) terms per entry with exponents in \((k-1)N\mathcal E\).
At a finite prime every coefficient is bounded by the product of the pair maxima.
At infinity a sum has at most \(N^{k-1}\) products, so normalization costs at most \((k-1)\log N\).
Summing the pair heights gives precisely the bound \((k-1)(N\cdot(H+1)+\log N)\) in (6).

In the Laurent unique factorization domain over \(K\), the reduced denominator of \(D_1/F_1\) divides every \(F_j\).
For a reduced list it is therefore a unit, even if some pairs share factors.
For each functional the extreme parts of the common multiplier and of each entry have nonzero product at both extremes.
Taking extrema over the entries adds the same respective extrema of the multiplier.
Hence zero width of the new union implies zero width of the original union.
Taking annihilators gives inclusion of the original difference span in the new one and dimension at most \(kN^{k-1}-1\).

Removing a common factor subtracts its nonnegative height from (1).
The logarithms add away from a null set and are integrable.
At a prime normalize the factor and the list separately by coefficients attaining their respective maxima.
At least one product survives reduction in the residue Laurent domain, proving exact multiplicativity.
Consequently the bound applies after reduction as well.
For the converse the same divisibility argument makes the proportional list a common polynomial multiple of the reduced list.
At infinity its torus maximum is at most \(s\) times its largest coefficient modulus, giving \(T(\mathcal F)\le B+\log s\) after removing the multiplier.
Reduction matters here, since multiplying a constant pair by \((X-2)^n\) leaves its quotient constant but adds \(n\log2\) to \(T\).

### The two relative degree tests

I checked the dependence implication in v271 for arbitrary number fields.
For distinct relative conjugates \(u,w\) of \(a\), the product formula for \(u-w\) and the bound \(\operatorname{ord}(u-w)\ge\min(0,\operatorname{ord}u)+\min(0,\operatorname{ord}w)\) give the normalized lower bound \(-2h(a)\) per ordered pair after averaging over embeddings.
No transitivity on pairs is needed.
For relative degree \(m\ge2\), reflection and the logarithm series at \(t=1-1/m\) bound the embedding average of the squared modulus of the reflected mean by \((2\log m+1)/m+2h(a)\).
Restoring phases costs at most \(4h(a)\).
The \(m=1\) case follows from \(3\log2\ge1\).
Every embedding of each quotient field has the same extension multiplicity above the fixed base embedding.
The squared Gram error thus counts each unordered pair twice, while the mean squared row scaling error costs at most \(2\sum_{i<j}h_{ij}\).
Applying the trace inequality to the embedded relation space counts this last error twice and yields the constants \(12+4=16\) and \(6\) in v271 (1).

For any actual length \(2\le b\le N\), if all relative degrees are at least \(B=64N^2\log(2N)\) and all ratio heights are at most \(1/(16N^2)\), the dimension loss is at most
\[
 \binom b2\,\frac{1+42/64}{N^2}<1
\]
by monotonicity of \(\log(2t)/t\) for \(t\ge2\) and \(2B\le(2N)^7\).
Thus any dependence forces a degree strictly below \(B\), with no minimality hypothesis or bound on the coefficients of the relation.

Since \(G(x)\ne0\), cross multiplication gives \(U(x)-yV(x)=0\) even if both short values vanish.
Keep the two lists labeled, with all entries nonzero since \(x\) has nonzero coordinates and \(y\ne0\).
For \(d\in j\mathcal E\) the scalar height inequalities give \(h(x^d)\le j\rho\).
The ratio heights of the entries \(x^u\) and \(yx^{u'}\), with coefficients kept outside the entries, are therefore bounded by \(h(y)+2N\rho\).
Within one list each difference is nonzero and belongs to \(2N\mathcal E\subseteq4N\mathcal E\).
Condition (7) therefore forces a cross pair, giving \(\lambda=yx^{u'-u}\) of degree below \(B\) over \(K\), since inversion preserves the generated field.

In \(U-\lambda X^{u-u'}V\) the common shift cancels in differences within the second polynomial, so differences within either polynomial still lie in \(2N\mathcal E\).
Differences between the two polynomials belong to \(2N\mathcal E-(u-u')\subseteq4N\mathcal E\) or its negative.
A nonzero polynomial after collection would have at most \(N\) terms and must have at least two because no single monomial can vanish at \(x\).
The new coefficients belong to \(K(\lambda)\) and the monomial ratios have heights at most \(4N\rho\).
The second test supplies a nonzero difference \(v\) with
\[
 [K(x^v):K]\le [K(\lambda):K]\,[K(\lambda,x^v):K(\lambda)]< B^2,
\]
contradicting (7).
Thus the polynomial vanishes identically.
Comparing one coefficient gives \(\lambda\in K^\times\), and \(FV=GU\) gives the asserted rational function identity.
When \(\mathcal E=\{0\}\) the degree condition is empty and the quotient is already constant.
For positive width \(a\) in one variable, \(0<|v|\le4Na\) and \(x\) satisfies a polynomial of degree \(|v|\) over \(K(x^v)\), also for negative \(v\) by inversion.
Thus \([K(x):K]\ge4NaB^2\) suffices, including equality.

### Input versions and source coverage

I checked the selected proved decisions for C147 v199 and v203 and C904 v271, v276, v279 and v280 against the sections used here.
Through the final prose newline, v271, v279 and v280 match the working digests in their corresponding reviews.
For v276 the earlier digest is recovered by excluding the two specialization citations at lines 337–338 from the comparison.
Those citations and the IL13 and Den09 records cover the attribution raised in R2210.
Here the upper bound follows directly from the continuous cap.
For the place formulas I checked C933 v4 and C904 v275 against the corresponding reviewed bodies and verified the normalization of C904 v274 (6)–(7) directly because its body digest differs from R2192.

The current pre-assessment bodies of C147 v199 and v203, through their last prose newlines, have respective SHA-256 digests `4F66D256A5C10EE64A861A1EBF380A75C87D14671735031CC169FAFAA9F34507` and `17AB14E09E20A552E21C081B9584DBCDE6D70BCD2363B64213AC328D7A99031C`.
These differ from R1473 and R1480.
I independently rechecked the present denominator and box proofs above.
The current v203 specifies the normalized arclength required in R1480.
For the rational comparison, clear denominators and divide by the joint integer content, so all finite maxima are one.
In the integer argument the first surviving coefficient after division has modulus at least \(e^{-H'}\) for the specialized integral \(H'\).
With \(q=e^{-H'}/4\), the fourth moment and Gaussian comparison give entropy \(O((M/q)^4v_i^{3/2})\) at each index \(i\) of squared weight sum \(v_i\).
Off the exceptional set \(v_i^{3/2}\le\sqrt\epsilon\,v_i\) and \(\sum_i v_i\le2|S|\).
Summing there costs at most \(|S|\) for the stated sufficiently small constant in \(\epsilon=c(q/M)^8\).
The remaining cost is at most \(\tfrac32|S|(\log(M/q)+C_1)\), so the total is below the input entropy \(2|S|\log(2M+1)\) for the stated large exponential choice of \(M\).
A collision follows.
The coefficient error is at most \(q\), so the relation is exact with integer coefficients bounded by \(2M\).
The component lift retains that bound.
The number field proof only needs the analytic bounds and the translate lemma from this construction.

I found no unresolved source issue affecting the proof.
I used the identified local source inspections at statement, normalization and applicability scope, including the centered formula in Hay59 with its display qualification.
I did not re-audit the original external proofs.
The rational value test in v280 serves as a comparison.
Neither its torsion deduction nor a height lower bound for nontorsion points enters (7).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | Joint height without cancellation, hypotheses, coefficient and support bounds (1)–(3), uniformity and rational comparison. |
| [Finding](#finding) | [Initial independent rows](../../claims/Yin_C_G0904_v284.md#rows) | Complex analytic denominator, prefix ranks, all maximal minors and both bounds (4)–(5). |
| [Finding](#finding) | [Common translates](../../claims/Yin_C_G0904_v284.md#translates) | One averaged mass, explicit sizes, full rank contradiction and a relation over the given field. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0904_v284.md#lifting) | One specialization for all embeddings, components, two injectivity sets and coefficient preservation. |
| [Finding](#finding) | [Simultaneous list](../../claims/Yin_C_G0904_v284.md#lists) | Products, cost (6), common multiplier, dimension after reduction and boundedness converse. |
| [Finding](#finding) | [Relative degree test](../../claims/Yin_C_G0904_v284.md#values) | Both applications of the rank bound, collection, tower degrees, recovery of the scalar and one-variable consequence of (7). |
| [Finding](#finding) | [C147 v199 pair height](../../claims/Yin_C_G0147_v199.md#height) | Circle normalization and integer pair hypotheses for comparison. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson extension, disk bounds, energy and the scope of integer separation. |
| [Finding](#finding) | [C147 v199 digit bounds](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian entropy comparison and the second and fourth moments used for integer rounding. |
| [Finding](#finding) | [C147 v203 estimate](../../claims/Yin_C_G0147_v203.md#estimate) | Normalized arclength, integer length and coefficient bounds in (1). |
| [Finding](#finding) | [C147 v203 translates](../../claims/Yin_C_G0147_v203.md#shifts) | All of (2), disjoint mass, termination, box size and common translation. |
| [Finding](#finding) | [C147 v203 rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Integer coefficient comparison through the entropy collision and exact relation. |
| [Finding](#finding) | [C904 v279 joint height](../../claims/Yin_C_G0904_v279.md#statement) | Only (1) and the projective convention, extended explicitly here to unreduced Laurent lists. |
| [Finding](#finding) | [C904 v279 leading coefficient](../../claims/Yin_C_G0904_v279.md#volume) | Iterated Jensen and exceptional fibers in the lower bound for the logarithmic integral. |
| [Finding](#finding) | [C904 v280 lift](../../claims/Yin_C_G0904_v280.md#lift) | Upper specialization, component decomposition, support lift, products and widths. |
| [Finding](#finding) | [C904 v280 rational test](../../claims/Yin_C_G0904_v280.md#finite) | Comparison of the two relations and their representation cost, without importing the torsion argument. |
| [Finding](#finding) | [C904 v276 logarithms](../../claims/Yin_C_G0904_v276.md#sublevel) | Complex coefficient induction (5) after rescaling, integrability and truncation. |
| [Finding](#finding) | [C904 v276 factorization](../../claims/Yin_C_G0904_v276.md#calibration) | Only content, polynomial unique factorization and inversion of the variables, starting here over a field. |
| [Finding](#finding) | [C904 v276 attribution](../../claims/Yin_C_G0904_v276.md#threshold) | Lines 334–338 on the one-polynomial and maximum specialization references. |
| [Finding](#finding) | [C904 v271 dependence](../../claims/Yin_C_G0904_v271.md#statement) | First implication of (1) for arbitrary number fields, all lengths from two to the presentation bound. |
| [Finding](#finding) | [C904 v271 phase estimate](../../claims/Yin_C_G0904_v271.md#phases) | Ordered-pair averaging, signed finite terms, reflection and constants in (3)–(4). |
| [Finding](#finding) | [C904 v271 rank estimate](../../claims/Yin_C_G0904_v271.md#rank) | Extension multiplicities, projection, Gram and scaling costs yielding (1). |
| [Finding](#finding) | [C904 v271 threshold](../../claims/Yin_C_G0904_v271.md#descent) | Only the strict degree consequence in the first paragraph. |
| [Finding](#finding) | [C904 v275 local count](../../claims/Yin_C_G0904_v275.md#layers) | Embedding multiplicity and normalization in (16), extended by subtraction to fractional elements. |
| [Finding](#finding) | [C904 v274 valuation convention](../../claims/Yin_C_G0904_v274.md#orbit) | Only the finite orders, local factors and absolute height in (6)–(7). |
| [Finding](#finding) | [C933 v4 heights](../../claims/Yin_C_G0933_v4.md#weights) | Orders and norms in extensions, projective formula, inversion and product bounds. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, probability Haar measure and logarithmic singularities. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, absolute height, archimedean multiplicities and total logarithmic measure. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, integral prime orders, absolute norms and local weights. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Project Tag 09E8, sum of ramification indices times residue degrees for finite separable extensions. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, centered (1.2), logarithmic modulus and boundary roots. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, products over a unique factorization domain. |
| [Finding](#finding) | [Mil22 field facts](../literature/Mil22/readme.md#finite-splitting-field) | Chapter 2, Proposition 2.7 and separability in characteristic zero for the relative averages. |
| [Finding](#finding) | [IL13 specialization](../literature/IL13/readme.md#specialization) | Theorems 1.1 and 1.2(i), pp. 759–760, comparison with the upper limit used here. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14, Laurent specialization attribution only. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Analytic majorant and coefficient estimates at the earlier integer input. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Haar qualification, box sizes, entropy and integer relation at the earlier input. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | Rank loss and strict dependence threshold in v271. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | Translation induction and the logarithmic tail in v276. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | Place weights, complex sublevel estimate and earlier specialization attribution issue. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | Signed finite maxima and the leading coefficient proof in v279. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | Finite normalization, slice reversal and integrability in v279. |
| [Finding](#finding) | [R2215](Yin_R_G2215_v1.md#finding) | Specialization, components, widths and the two relations in v280, including the C147 scope. |
| [Finding](#finding) | [R2216](Yin_R_G2216_v1.md#finding) | Lift, product bounds and dependence at the actual list length in v280. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Finite projective convention and extension factors in C933 v4. |
| [Finding](#finding) | [R2192](Yin_R_G2192_v1.md#finding) | Prime ideal and archimedean normalization only, compared with current v274 (6)–(7). |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | Embedding count and local weights for v275 (16). |
