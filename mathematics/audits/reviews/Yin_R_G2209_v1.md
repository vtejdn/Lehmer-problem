---
author: Yin
---

# Common divisors and the plastic number for sparse lists at small points

## Finding

At 2026-12-26T18:30 UTC I found no mathematical gap in the full proof of [C904 v276](../../claims/Yin_C_G0904_v276.md#statement) or unresolved source dependency at the stated scope.
The support bound is fixed, the input dimension may vary, and the gcd condition is on the entire list in the integral Laurent ring.
The proof establishes (3) under bounded coefficients or equivalently bounded projective height on a tail.
Eventual nonvanishing and the lower limit in (4) require no coefficient bound.
The sharpness example uses six terms in total.

Sheng Yin is the human author of this record.
I reviewed the proof as a Codex agent in a separate isolated context with no part in its development or repair.
I checked the entire 369-line, 28,771-byte working file with SHA-256 `70372B16BE50079344CB521E1C4A42200A873D5CFAFAD953BC5576E88E89B317`, before any assessment append.
The assignment supplied the fixed target, review questions, human requirements and startup facts.
I received no development dialogue or defense.
I formed my first findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
Only then did I check the relevant fixed selections, earlier findings and source inspection evidence.
This review covers the intermediate result and makes no Task decision.

### Heights and signs

For \(\mathfrak p\mid p\) of ramification index \(e\) and residue degree \(f\), the logarithm of the local maximum is \(-(\min_j\operatorname{ord}_{\mathfrak p} z_j)\log p/e\).
Its local weight \(ef/D\) gives exactly the contribution to \(B^- - B^+\) in (2).
Both embeddings of each complex pair count.
On enlarging the field the extension multiplicities at infinity and the sums of relative \(ef\) at finite places cancel the change of degree, also for the separate positive and negative parts.
Dividing by a nonzero coordinate preserves the total by the product formula, which gives the ratio height for two entries.
For unit inputs the minimum is the exponent of the ideal sum.

As a sign check, take the admissible singleton \(X\) at \(x=2^{1/n}\).
Then \(A=B^+=(\log 2)/n\) and \(B^-=0\).
For \(X^{-1}\) one gets \(A=-(\log 2)/n\), \(B^-=(\log 2)/n\) and \(B^+=0\).
Both give projective height zero.
A common nonzero rational scaling preserves \(H\), while the coefficient conclusion and the elementary test use the jointly primitive integral representative with no common nonunit Laurent factor.

### Uniform integrability and calibration

In (5) the nonzero character \(\nu-\lambda\) pushes Haar probability onto circle Haar probability even when the exponent difference is a nonprimitive vector.
The excluded translates contribute at most \(\delta^2/4\) to the mean intersection \(\delta^2\).
A remaining translate therefore gives at least \(\delta^2/2\), retains the chosen coefficient and removes the other term at a cost of at most \(8t/\delta\).
With the induction bound extended by the trivial probability bound at arguments at least one, this yields \(\delta^{2+\lambda_{s-1}}\le 2C_{s-1}(8t)^{\lambda_{s-1}}\).
The single-term base case and every constant are independent of dimension.
Integrating the resulting exponential tail proves the truncation estimate, also for the normalized list by choosing an entry attaining the largest coefficient.
The normalized upper bound \(\log s\) gives (6).

For a product \(N\) of the distinct prime orders, a prime multiplier \(\ell\nmid N\) preserves the minimal polynomial of a primitive root.
Otherwise two distinct monic factors of \(X^N-1\) meet modulo \(\ell\) by substitution of \(X^\ell\), contrary to squarefreeness.
Iteration and the Chinese remainder theorem give the full uniform product orbit.
As the least prime grows, a fixed rational equation vanishing at a tuple would capture that entire orbit.
Its closed zero set has Haar measure zero by (5) after rescaling, precluding infinitely many such tuples.
Taking the product of conjugates of an equation over a number field gives the required genericity over \(\overline{\mathbb Q}\).

At the induction step the separate powers of \(Y\) are units at torsion points and put every least exponent at zero.
A common nonunit of the coefficient list would divide every original member.
A positive-degree common divisor over \(\mathbb Q(X)\) would lift by the primitive content rule over \(\mathbb Z[X^{\pm1}]\), and the only possible lost variable factor \(Y\) is excluded.
Bézout is applied in \(\mathbb Q(X)[Y]\), so clearing denominators gives the nonzero \(J(X)\) without assuming that the original multivariable ideal is the unit ideal.

Starting from relatively prime integers, the induction gives nonzero coefficient values and no prime dividing them all.
We can discard the finitely many preceding tuples with \(J(\xi')=0\).
A common prime upstairs must contract to a divisor of \(J(\xi')\).
At each such divisor even one surviving polynomial suffices to make the nonzero common residue roots finite.
Their orders and the residue characteristics can all be avoided when choosing the last prime \(p\).
Above every tested divisor the reduction of a primitive \(p\)-th root then has order \(p\), since reduction to one would force the residue characteristic to divide \(p\).
The specialized polynomials are individually nonzero, so finitely many further complex roots pose no restriction on taking \(p\) arbitrarily large.
All evaluations are integral and both finite terms vanish.

Where the coefficient maximum \(C\) is positive, division by \(C\) makes the logarithm bounded above by \(\log s\).
Its lower truncations are continuous and (5) bounds their integral errors uniformly in the preceding coordinates.
Thus \(J_1-\log C\) is bounded and continuous there.
The exceptional closed set \(C=0\) is Haar-null, so bounded extension across it permits passage to the weak limit by cutting off its shrinking closed neighborhoods.
The possibly unbounded term \(\log C\) has convergent means by the induction hypothesis itself.
Integrability from (5) identifies their combined limit by Fubini.
For each fixed preceding tuple the Bézout identity excludes simultaneous complex zeros at all its embeddings.
The last prime can therefore also give error below \(1/n\) in the finitely many continuous circle averages at step \(n\), while tending to infinity.
This proves (7) without requiring weak convergence alone to control singular logarithms.

### The graph and the separate local limits

For each fixed \(r\ge1\) and fixed list giving a nonconstant map, the graph closure is integral of dimension \(r\) with the indicated dense normal open set.
Normalization preserves that open set, so a generic sequence lifts generically.
The extra projective embedding in the construction over \(\mathbb Z\) keeps the normalized generic fiber.
Finiteness of normalization applies to both closures by The26b U006 on integral affine charts.
The integral model is torsion-free over \(\mathbb Z\), hence flat.
The pulled-back model bundles are globally generated and therefore vertically nef.
At infinity the continuous maximum weights in the projective charts are plurisubharmonic under pullback, with the weights added for the product bundle.
A hyperplane missing at least one image point defines a pullback divisor even for a nondominant last projection.

Write \(\bar L\) for the metrized base pullback and \(\bar M\) for the last pullback.
Dominance of \(\pi\) gives the \((m+1)^r\) independent sections of \(mL\), hence geometric bigness.
The height of \(\bar L\) on the whole graph is the sum of nonnegative projective line heights, and torsion lifts in the open set are dense by successive polynomial vanishing.
Thus both minima are zero.
The statement of Ballaÿ and Sombra recorded in BS26 U001 applies with these hypotheses, without ampleness or positive arithmetic volume of the pullback.
Theorem 4.22 supplies the equality with the normalized self-intersection, Corollary 6.12 gives differentiability, and Proposition 6.4 gives the same global limit in direction \(\bar M\) for every small generic sequence.
In particular the common value is \((\bar L^{\,r}\cdot\bar M)/(L^r)\) at zero minimum, and the point height in direction \(\bar M\) is exactly (2) by the maximum metric.
The argument works for each fixed target \(\mathbb P^{k-1}\), including images of smaller dimension.
For a constant map, including \(k=1\), constancy of the height suffices.
The generic torsion sequence in (7) identifies the common limit as \(H_{\mathbb T}(\mathcal F)\) in both cases.

For a generic sequence with small coordinate heights and the list fixed, write \(E=\sum_\nu h(z^\nu)=o(1)\) over the distinct monomials.
At each finite place integrality and the ultrametric inequality give
\[
 \left(-\min_j\operatorname{ord}_{\mathfrak p}F_j(z)\right)_+
 \le \sum_\nu\left(-\operatorname{ord}_{\mathfrak p}z^\nu\right)_+,
 \qquad B^-\le E
\]
where the second inequality follows by weighted summation.
The triangle inequality gives the same bound on the mean excess over \(\log M\) at infinity, where \(M\) bounds the sum of absolute coefficients of each entry.
Bilu applies to the full embedding measures because genericity implies strictness and the sum of coordinate heights bounds the height of \([1:z_1:\cdots:z_r]\).
The two-sided truncation is bounded and continuous on \((\mathbb C^\times)^r\), including simultaneous zeros.
Removing the lower cutoff on the Haar side using (5) gives \(\limsup A\le H_{\mathbb T}\).
Since \(H-B^-\le A\) and \(B^+=A+B^- - H\), the global limit forces \(A\to H_{\mathbb T}\) and \(B^+\to0\).
No estimate for a singular test at the algebraic points is assumed.

### Varying dimension and exponents

Bounded integral coefficients and the total support bound give finitely many coefficient matrices after labeling the union of the supports.
On the diagonal subsequence the eventual kernel is saturated by torsion freeness.
Successive primitive basis vectors split it off, so finitely many relations suffice for the eventual factorization \(T_n=S_n\pi_0\).
Every fixed nonzero quotient vector survives eventually by lifting it and using stabilization.
This preserves the distinct support vectors and all the finitely many differences in a proposed common factor.
A factor with several terms remains a nonunit, as does a single term of coefficient modulus greater than one.
Either would divide the original list, a contradiction.
Rank zero gives fixed relatively prime integers and the three conclusions directly.

In positive quotient rank, fixed lifts express the new coordinates as fixed products of powers of the small monomial values.
A proper algebraic subgroup forces a fixed character relation by linear independence of distinct characters on the subgroup.
Such a relation is eventually impossible by survival of the vector and multiplicative independence of the original tuple.
Thus Bilu applies in the fixed quotient rank, even if individual \(S_n\) have kernels.
Any persistent algebraic equation would capture full orbits after taking conjugate products and contradict Haar convergence.
The fixed graph argument now gives (3) with the quotient integral since the lists of evaluated numbers coincide.

On the compact tori the pushed probabilities have Fourier coefficients \(\mathbf 1_{\{S_n v=0\}}\), tending to the Haar coefficients.
The nonnegative kernels in the candidate have unit mass and decay off every neighborhood of one, giving uniform approximation for continuous tests in the fixed rank.
After truncation the two discarded tails are bounded by (5) for the quotient and the original lists respectively.
This identifies the moving integral on the same subsequence.
Every subsequence permits this extraction, proving convergence of the differences in (3) without any uniformity assumption on Bilu or BS26 in growing dimension.

### Nonvanishing and coefficient recovery

Let \(\epsilon\) be the maximum in (1).
The union of the supports and their pairwise sums has at most \(s+s^2\) distinct exponents.
Every quotient of two distinct evaluated monomials there is nontorsion and has height at most \(4\epsilon\).
Their degrees tend uniformly to infinity by bounded-degree finiteness and the height-zero characterization.
In C904 v271 (1) with \(L=\mathbb Q\) there are boundedly many summands, each tending to zero.
I checked the finite-place sign in the difference estimate, the phase estimate and the projection argument there.
The squared Gram error costs \(12h_{ij}+6\log(2m_{ij})/m_{ij}\) per unordered pair, and twice the squared row error adds \(4h_{ij}\).
The rank loss is a nonnegative integer tending to zero, hence eventually zero, and one nonzero monomial is already independent.
This proves eventual nonvanishing for every nonzero rational combination on the prescribed supports.

Restricting each local maximum to coordinates \(1,j\) gives \(h(u_j)\le H\).
For a rational solution, clearing \(F_1(x)\) gives a rational relation on the distinct sum monomials, hence the identity \(P_jF_1=P_1F_j\).
A nonzero solution has \(P_1\ne0\).
A reduced common multiplier has no nonunit denominator over the rational Laurent ring by the gcd hypothesis and Gauss's lemma.
The extreme exponents in each variable add in a product because the remaining coefficient ring is a domain.
Support containment for \(P_1\) forces both extremes of the multiplier to be zero in every variable.
The rational kernel is therefore exactly the line of the original coefficients.

Expansion in a rational basis of \(K\) gives rank \(s_0-1\).
Stacking all conjugate equations applies an invertible embedding matrix to each block of expanded rows.
Indeed a rational parameter avoiding the finitely many coincidences gives an element with distinct images, and the powers through \(D-1\) give the Vandermonde basis.
This works for nonnormal fields as well.
Select \(s_0-1\) independent rows over the algebraic closure.
The vector of signed maximal minors spans the kernel, and its height can be computed in a common number field.
Conjugation preserves height and each entry costs at most \(H+\epsilon\).
Each determinant has at most \((s_0-1)!\) terms of length \(s_0-1\), giving the asserted \(O_s(1+H)\) bound independently of \(D\).
The projective height of the vector is bounded by the sum of the entry heights and equals the logarithm of the largest coefficient modulus by primitivity and the product formula.
Thus the coefficients are bounded on any bounded-height subsequence.
For \(k=1\) the gcd hypothesis forces a unit, and the converse in all cases follows from (3) and (6).

### The threshold and its scope

Removing a monomial preserves the torus integral.
In one variable Jensen and reversal give at least \(\log 2\) if either endpoint has modulus above one.
Otherwise the monic normalization has unit constant term.
If the product fails reciprocity up to sign, an irreducible factor must fail it too.
Neither \(X-1\) nor \(X+1\) does, so the factor has a nonzero algebraic integer root other than one and Smyth's strict implication gives multiplicative measure at least \(\theta\).
The remaining factors contribute nonnegative logarithmic measure.
For the multivariable specialization, every fixed nonzero character gives a nonzero polynomial in \(n\), so the weak limit and the tails from (5) give convergence of the integrals.
Eventual injectivity on the support and on all sums of two support vectors, including doubles, lifts any specialized reversal pairing to a single vector sum with the same coefficient sign.
This proves (8) with the stated total logarithmic normalization.

If every pair has a signed monomial as quotient, any member divides the list and must be a unit.
Otherwise the chosen pair still has a quotient outside that class after removing its gcd, whose logarithmic measure is nonnegative.
Let \(D_0\) denote that gcd and \(F,G\) the reduced pair.
Jensen in \(T\) and Fubini, justified by (5), give
\[
 H_{\mathbb T}(\mathcal F)\ge m(D_0)+H_{\mathbb T}(F,G)
 \ge H_{\mathbb T}(F,G)=m(F+TG).
\]
A reciprocal identity for this polynomial must exchange the two \(T\)-layers, giving \(G=\pm X^v F(X^{-1})\).
Their moduli agree on the torus, and reciprocity of \(F\) would make the quotient a signed monomial.
Thus (8) applies either to \(F+TG\) or to \(F\).
If the lower limit in (4) were smaller, one could select a subsequence below \(\log\theta-\delta\) for some \(\delta>0\).
Coefficient recovery puts that subsequence under (3), a contradiction.
Elementary lists have zero torus integral.

The rational root test and the unequal supports after reversal give coprimality of the displayed cubic and its reverse.
Both critical values of \(X^3-X-1\) are negative, and the conjugate nonreal pair has modulus \(\theta^{-1/2}\) by the root product.
The equal moduli on the circle therefore give joint integral \(\log\theta\).
At \(2^{1/n}\) all support heights are at most \(3\log(2)/n\) and the input is nontorsion.
Equation (3) gives equality in the limit with all finite places included.

### Sources and application boundaries

I accept the external statements at the indicated primary-source inspection scopes in the bindings below.
I checked the interfaces and the deductions here without reopening private originals or auditing the original source proofs.
In particular BS26 supplies the global height limit and Bil97 supplies weak convergence.
The equality of that limit with the integral, the finite-place conclusion and the passage to moving supports require the arguments checked above.
The coefficient-lemma endpoint noted in Smy71 U001 does not affect the theorem used on printed p. 169.

I checked the selected decisions and corresponding findings for the four local inputs at the uses indicated below.
The mathematical bodies of C904 v271, C904 v275 and C933 v35 through the final prose newline match the digests in R2177, R2203 and R1890 respectively.
The current C904 v274 body has 35,751 bytes, whereas R2192 identifies 35,696 bytes and describes no normalization reference.
I checked the current graph passage and The26b U006 directly, consistent with the distinction recorded in R2203.
I use R2192 only for the matching interfaces.

For the motivating application, bounded-degree coefficient finiteness forces strict drops tending to zero if the unrestricted gap fails.
At such a drop below \(\log 2\), removing any zero root or taking a positive-measure proper factor contradicts minimality.
The unit endpoints and Smyth's threshold give reciprocal units eventually.
A degree drop for a power would give a lower-degree norm of positive measure at most the record measure, by grouping equal moduli above each embedding of the power field.
For the two independent conjugates in C904 v275 the six terms have heights at most \(L\mu/d\), and the opposed trinomial supports distinguish the irreducible factors up to translation.
The earlier overlap estimate illustrates the setting and supplies no premise of (3).
The last remarks on prime counts and growing support describe the limits of the estimate proved here.
The present result gives degree-normalized common-divisor estimates at fixed sparsity.
It gives no bound on the number of terms in a general record polynomial and settles neither alternative for unrestricted total logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v276 statement](../../claims/Yin_C_G0904_v276.md#statement) | All hypotheses, (1)–(4), primitive normalization, elementary case, sharpness and applications. |
| [Finding](#finding) | [Uniform tails](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction, (5), lower truncation and the normalized estimate (6). |
| [Finding](#finding) | [Torsion calibration](../../claims/Yin_C_G0904_v276.md#calibration) | Product orbits, coefficient induction, residue orders and convergence in (7) across singular fibers. |
| [Finding](#finding) | [Fixed torus](../../claims/Yin_C_G0904_v276.md#fixed) | General fixed graph, models, metric heights, minima, common limit and both finite terms for nonunits. |
| [Finding](#finding) | [Moving supports](../../claims/Yin_C_G0904_v276.md#moving) | Saturated quotient, gcd, strictness, genericity, rank zero, pushed Haar measures and extraction. |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0904_v276.md#coefficients) | Rational independence, sum supports, kernel, embedding rank, minor heights and both implications. |
| [Finding](#finding) | [Plastic number](../../claims/Yin_C_G0904_v276.md#threshold) | Specialization and (8), reciprocal layers, lower limit with unrestricted coefficients, sharp example and limits. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv v2, Jensen, total measure, absolute height, field extensions, bounded-degree finiteness and height zero. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | arXiv v5, §2, integer prime orders, absolute norm and local weights including denominators. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | III.6.11, content over a unique factorization domain and primitive products. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.2, III.3.9 and III.3.11 for polynomial ideals over a field and the finite Bézout identity. |
| [Finding](#finding) | [Hun74 U007 scope](../literature/Hun74/Yin_U007.md#exact-retained-statement-and-proof-inspection-depth) | Printed pp. 136–140, principal ideal hypothesis and extent of proof inspection. |
| [Finding](#finding) | [BS26 edition](../literature/BS26/readme.md#edition) | Author typescript pagination and correspondence of the numbered results. |
| [Finding](#finding) | [BS26 U001 metrics](../literature/BS26/Yin_U001.md#adelic-divisors) | Definition 4.1, semipositivity, model metrics, point heights, genericity and both minima. |
| [Finding](#finding) | [BS26 U001 global limit](../literature/BS26/Yin_U001.md#equidistribution-height) | Theorem 4.22, Proposition 6.4 and Corollary 6.12 for a geometrically big base and a fixed adelic direction. |
| [Finding](#finding) | [The26b U006](../literature/The26b/Yin_U006.md#integer-normalization) | Revision ed88ff78, Tags 032F, 032R and 0335 for finite normalization over a field and over the integers. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Theorem 1.1 and Lemma 2.1(d), fixed dimension, strictness, embedding weights, topology and closed sets. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem on p. 169, excluded roots, reversal, multiplicative threshold and cubic. |
| [Finding](#finding) | [Smy71 source limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Scope of source proof evidence and endpoint qualification. |
| [Finding](#finding) | [C904 v271 estimate](../../claims/Yin_C_G0904_v271.md#statement) | Equation (1) over the rationals for a bounded number of small nonzero values. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | Finite terms of the difference estimate, reflection and phase error in (3)–(4). |
| [Finding](#finding) | [C904 v271 rank](../../claims/Yin_C_G0904_v271.md#rank) | Relation projection and Gram and row costs yielding (1). |
| [Finding](#finding) | [C904 v274 characters](../../claims/Yin_C_G0904_v274.md#generic) | Proper subgroup criterion, joint embedding measures and genericity. |
| [Finding](#finding) | [C904 v274 graph](../../claims/Yin_C_G0904_v274.md#graph) | Fixed projective-line calculation and the model argument generalized in v276. |
| [Finding](#finding) | [C904 v274 orbit](../../claims/Yin_C_G0904_v274.md#torsion) | Squarefreeness and Chinese remainder argument for two primes extended to a finite product. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Conditional supply of strict minima, reciprocal units and power preservation for the example. |
| [Finding](#finding) | [C904 v275 example](../../claims/Yin_C_G0904_v275.md#statement) | Hypotheses (1)–(3), conjugate independence and the exponent window for the denominator factors. |
| [Finding](#finding) | [C904 v275 comparison](../../claims/Yin_C_G0904_v275.md#overlap) | Coprime trinomial factors, normalized ideal sum and the two earlier calibration dimensions. |
| [Finding](#finding) | [C904 v271 selection](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | Selection of the dimension inequality, its argument and R2177. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | Evidence for (1) including finite-place and rank estimates used here. |
| [Finding](#finding) | [C904 v274 selection](../../claims/Yin_C_G0904_v274.md#decision-height-and-denominator-under-exchange) | Selection of genericity, graph and torsion passages and R2192. |
| [Finding](#finding) | [R2192](Yin_R_G2192_v1.md#finding) | Character test, fixed graph, BS26 hypotheses and cyclotomic orbit within the earlier source boundary. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction and R1890. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict drops and norm descent in the record example. |
| [Finding](#finding) | [C904 v275 selection](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | Selection of the window, overlap argument and R2203. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | Independence and window for the example, (18)–(19), calibration comparison and v274 normalization citation. |
