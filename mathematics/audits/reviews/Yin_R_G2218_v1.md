---
author: Yin
---

# Sharp joint height over number fields and rigidity near the minimum

## Finding

At 2026-12-26T19:27 UTC I found **no mathematical gap** in the [full working candidate C904 v282](../../claims/Yin_C_G0904_v282.md#statement), including the evaluation consequences under their stated hypotheses.
The SHA-256 of the entire file reviewed was `903AAAFF0272CAC2AEAE4CD5B02004A0AAC054EAB52CEE2872BCFC885527E7F4`.
The sharp minimum is \(\tfrac12\log\varphi\) outside scalar monomials.
The uniform separation concerns functions outside the family (3) with **unrestricted nonzero** \(b,c\).
Within that family small positive parameter heights are allowed in (4), while equality requires torsion.

I reviewed the statement and all five argument sections for Sheng Yin as a Codex agent in an isolated context with no role in proof development or repair.
I received the fixed input, review questions, startup facts and original objective.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, before checking the selected input decisions, earlier findings and source evidence.
I used no development dialogue or author defense.
This intermediate review makes no Task decision.

### Slicing and the constant

A reduced Laurent pair is unique up to a common unit.
Coprimality survives extension of the coefficient field since the product of the distinct normalized conjugates of a common irreducible factor over a finite normal extension would give a common factor over the base.
One may normalize the least exponent to zero and its coefficient to one to remove the Laurent unit ambiguity.
The product formula cancels a scalar, and a monomial has modulus one on the torus.
At a prime above \(p\), the \(ef\) embeddings of the completion each contribute \(-\operatorname{ord}_{\mathfrak p}(z)\log p/e\), giving exactly \(-\operatorname{ord}_{\mathfrak p}(z)\log\mathrm N\mathfrak p\), including negative orders.
Under extension the relative products \(ef\) sum to the extension degree, as does the number of extensions of each complex embedding.
These conventions give \(h(c)\) for \((1,cX^u)\).

Separate shifts preserve (1) and change only the monomial allowed in (3).
Proportional shifted polynomials would give the excluded case.
Thus \(\Delta\ne0\) even if just one polynomial has a term at \(v\).
The sign of the first differing coordinate determines the sign of the weighted difference for large \(N\).
This separates both supports and the eventual product support in one choice made before sampling any embedding or phase.
All nonconstant terms become positive powers.
For each fixed pair the sublevel induction of v276 applies after scaling a nonzero coefficient to modulus one.
The translation retains that coefficient, removes a term, and gives an integrable exponential lower tail for the logarithm.
Haar translation at each circle point therefore permits Fubini, without a common support bound along the sequence.

Each slice has two nonzero constants.
An interior root \(u\) can be reflected because
\[
 |1-\bar u z|^2-|z-u|^2=(1-|u|^2)(1-|z|^2).
\]
For a circle root the radial logarithm series converges in \(L^2\) by square summability of \(1/n\), with the correct limit off that root.
Exterior factors have harmonic logarithm on the closed disk.
This proves the Poisson majorization even for shared zeros and complex coefficients.
The exponential \(O\) is zero-free, and the first nonzero term of the difference acquires exactly \(e^{-2L}\) in (5).

Averaging a bounded disk function retains the multiples of \(j\) and gives a contraction in \(Z=z^j\), since every point in the disk has a \(j\)-th root there.
For \(|H_0|<1\) the disk automorphism followed by division by \(Z\) has value \(H_j/(1-|H_0|^2)\) at zero and modulus at most one by the maximum principle.
Equality forces a unimodular constant and gives (6).
For \(|H_0|=1\) the original function is constant.
The slack in the last step of (7) is \((1-ae)(1-a)(1-e)\).
Thus \(0<ae<1\) and \(0<|d_j|<1\), since \(ae=1\) would force \(d_j=0\).

For \(P=f_0g_0\) or \(\Delta\), the corresponding variable in (8) equals \(2L-\log|\sigma P|\).
The finite bound \(|P|_{\mathfrak p}\le C_{\mathfrak p}^2\) also holds when \(C_{\mathfrak p}<1\), by the ultrametric inequality.
The product formula gives both deficits with the indicated signs.
Since \(q'(s)=-2/(e^{2s}-1)\) increases strictly to zero, convexity and monotonicity give \(2T\ge q(2T)\).
The crossing is determined by \(e^{-s}=1-e^{-2s}\), giving precisely \(s_*=\log\varphi\).

### Stability with varying slice orders

When \(2T\to s_*\), the chain through \(q(2T)\) squeezes both intermediate expectations and \(q(\mathbb E s)\) to \(s_*\).
Strict monotonicity gives \(\mathbb E s\to s_*\).
The difference from the tangent is positive uniformly off every neighborhood of \(s_*\), including near zero and at infinity.
Its vanishing mean gives convergence in probability of \(s\), and \(\mathbb E(t-q(s))\to0\) gives the same conclusion for \(t\).
The bounded negative deviations from \(s_*\) then give (9) using convergence of the means, even on different probability spaces.
At each finite prime the difference of the two nonnegative local deficits in their displayed order is \(\log|c|_{\mathfrak p}\).
Thus their sum controls its absolute value, and at infinity (5) gives \(s-t\).
Together these bounds force (10) with no assumption that \(\Delta\) is a unit.

On any sequence of individual slices with \(s,t\to s_*\) the slack in (7) tends to zero while \(ae\to r_0<1\).
After extraction the initial moduli therefore tend to \(1,r_0\) in one order.
For the first function the squared moduli of all nonconstant coefficients sum to at most one minus its squared initial modulus.
For the second, the determinant now forces \(|H_j|\to r_0=1-r_0^2\).
A diagonal subsequence of the reindexed coefficients \(H_{kj}\) gives a bounded analytic limit by geometric tail control.
Equality in the first coefficient estimate makes this limit (6), with squared coefficient norm \(r_0^2+(1-r_0^2)^2/(1-r_0^2)=1\).
For fixed \(m\) the squared mass outside \(0,j,\ldots,mj\) has limsup at most the tail of that unit sum beyond \(m\).
Letting \(m\) grow proves the claimed norm convergence, including the coefficients between these indices for unbounded \(j\).

With \(A_*\) constant one has \(c_0=r_0\eta/\beta\), so \((r_0+1)c_0=\eta/\beta\) and \(r_0c_0=\bar\beta\eta\).
With \(B_*\) constant the inverse ratio has first difference \(-c_0\).
Inverting back gives numerator coefficient \(-r_0c_0\) and denominator coefficient \(-(1+r_0)c_0\), exactly the choice \(\lambda=-\varphi\).
Consequently one limiting factor vanishes in either case.
Substitution of \(z^j\) preserves the coefficient norm and multiplication by a uniformly bounded analytic factor is bounded in that norm by integration on smaller circles.
These facts justify taking the product limit in (11) without fixing a branch across slices.

### Descent and uniform separation

Each \(Q_\lambda\) has coefficient degree four.
The sum and product of the two roots are both \(-1\), so the product has integral polynomial coefficients of degree eight in the input coefficients.
This gives the finite bound on \(q_0\) even above the discriminant prime.
The identities \(U=\sigma(f_0)g/(e^L O)\), \(V=\sigma(g_0)f/(e^L O)\) and (5) give the denominator \(e^{3L}O\) per factor.
The lowest separated exponent of a nonzero product contributes a single coefficient of modulus \(|\sigma q_0|e^{-8L}\), with \(q_0\) independent of the sampled slice.

If \(\Pr(\|L_{r_0}L_{-\varphi}\|_2>\epsilon)\ge\epsilon\) along a subsequence for some \(\epsilon>0\), (9) would allow selection of slices in those events with both deviations tending to zero, contradicting (11).
Each factor is bounded by \(2+\sqrt5\), so the mean product norm tends to zero.
Yet the product formula gives
\[
 \mathbb E\log(|\sigma q_0|e^{-8L})+8T
 =D^{-1}\sum_{\mathfrak p}\log(C_{\mathfrak p}^{8}/|q_0|_{\mathfrak p})\ge0.
\]
The mean coefficient modulus is therefore at least \(e^{-8T}\to\varphi^{-4}>0\).
This contradiction works across arbitrary fields, supports and dimensions.
The Laurent ring over \(K(\sqrt5)\) is a domain, and the nonzero slope \(\Delta X^v(f_0G-g_0F)\) determines the vanishing factor's root from a single coefficient over \(K\).
Solving gives (12) since \(\lambda^{-1}=\lambda+1\).
Failure of any absolute separation outside this family would give the forbidden sequence with heights below \(c_*+1/n\).
In particular \(2\lambda+1\) would be a square root of five in \(K\), so the gap applies on every field missing it.
The argument gives existence of \(\delta\) without a numerical value.

### Parameters and attainment

For \(t=cX^v\), subtracting \(\lambda(\lambda+t)\) from \(1+\lambda t\) gives the unit \(\lambda\).
This checks coprimality even for nonprimitive \(v\).
The four coefficient moduli at a finite place are \(1,|c|_{\mathfrak p},|b|_{\mathfrak p},|bc|_{\mathfrak p}\), as \(\lambda\) is a unit.
At infinity the nonzero character has uniform distribution even for a multiple of another character.
The two real values of \(\lambda\) occur equally often, giving height \(c_*\).
Jensen applies to the two affine polynomials with nonzero constant terms, including when a root is on the circle.
For \(|b'|\ge1\) use the numerator mean for the lower bound, and otherwise the denominator mean.
The loss in either is at most \(|\log|c'||\).

At unit radius the unscaled moduli agree and are at least \(1-r_0\) for either conjugate.
Moving to radius \(q>0\) costs at most \(\varphi|\log q|/(1-r_0)\) in the upper bound, uniformly in \(b'\).
The mean of the absolute archimedean logarithms of \(c\) is at most \(2h(c)\) by the product formula, and the extra finite contribution of \(c\) lies between zero and \(h(c)\).
This proves (13).
The extracted \(c\) is precisely the one in (10), so the lower bound forces \(h(b)\to0\) and the upper bound proves the converse of (4).
For a constant sequence the shifts, first difference and uniquely determined root can all be held fixed.
Height zero for a nonzero number forces integrality and unit modulus at every conjugate, so its powers lie among roots of finitely many monic integer polynomials by the coefficient bounds.
This yields torsion, and conversely torsion gives equality by (13).
Taking \(b=c=1\) and \(v=1\) in one variable gives the asserted minimum.

### Evaluations

I checked the pair case of v279 directly.
The enlarged box contains every product in its conjugate equations.
Independence gives nonvanishing and lifts the equations to identities over \(K\).
Coprimality makes the multiplier polynomial, with the smaller support box forced by degree additivity, giving dimension \(M\).
The embedding matrix on a basis is invertible by separability, so the conjugate rows span the annihilator of dimension \(2N-M\).
Complementary minors give it the same height as the multiple space.
Scaling at a maximizing coefficient preserves full rank upon reduction because multiplication by a surviving polynomial power is injective.
At infinity the orthogonalization residuals have monic shift factors of nonnegative logarithmic integral by successive Jensen estimates.
This gives the lower cost \(lMT\).
Choose a basis from the individual conjugate rows of (9) in v279.
Each chosen row has Euclidean projective height at most \(l h(R(x))+\tfrac12\log 2+S+\tfrac12\log N\) by the two coordinate powers and the monomial box.
The exterior norm costs at most the sum of these logarithmic costs by orthogonal projection at infinity and minor expansion at finite places.
Division by \(l(2N-M)\) gives (14) first with \(T\) itself, since the projective pair height is the height of either ratio.
Thus \(M/N\to1\) and the stated vanishing loss force \(T\to c_*\) if the output heights tend to \(c_*\).
An infinite nonmonomial subsequence rules out output heights tending to zero under the same box assumptions.

In the one-variable paragraph \(d=[K(x):K]\to\infty\) also governs (15).
Write \(B_d=\log(2d)+2dh(x)\).
Here \(a\ge1\), and \(n=d-la\) gives \(M=d-2la\) and \(2N-M=d\).
If \(aB_d=o(d)\), rounding \(\sqrt{dB_d/a}\) gives \(B_d=o(l)\) and \(la=o(d)\).
Along a putative subsequence with \(aB_d/d\le c_*/4-\epsilon\), the divergence of \(\log(2d)\) gives \(a=o(d)\).
Hence \(l=\lfloor d/(4a)\rfloor\sim d/(4a)\) is admissible, the coefficient of \(c_*\) is at least \(1/2\), and \(B_d/(2l)\le(2+o(1))aB_d/d\).
The resulting positive lower limit contradicts the hypothesis of (15).

For \(x=2^{1/m}\), the prime two divides every lower coefficient of \(X^m-2\), its square misses the constant, and the leading coefficient is one.
Thus \(m/2\le d\le m\), and \(h(x)=\log(2)/m\) makes \(B_d=o(d)\).
Integrality and the unit combination above make the finite projective terms zero.
For fixed \(k\ge1\), \([K(x^k):K]\ge d/k\) while \(h(x^k)=kh(x)\to0\).
Each relative image of \(x^k\) is counted equally often on projecting the images of \(x\), by separability.
Thus (3) of v271 bounds the mean square of the \(k\)-th phase averages by a quantity tending to zero.
Both embeddings have weight \(1/2\), so each average tends to zero individually.
Conjugation supplies negative frequencies, and trigonometric approximation gives Haar convergence.
All radii equal \(2^{1/m}\to1\), and the unit combination excludes a simultaneous zero, giving uniform continuity of the log maximum on a compact annulus.
This proves attainment in the limit.
The argument supplies no independence in a deficient box and no conclusion about a gap in total logarithmic Mahler measure of the original input.

### Evidence and attribution

I found no unresolved mathematical dependency or attribution affecting this argument.
I used the recorded edition and passage inspections for the height conventions, Kronecker's criterion, the centered Jensen formula and Eisenstein's criterion.
The centered corollary and proof in Hay59 supply the real log modulus despite the reported display defect.
I did not re-audit the external proofs or investigate priority.

For the coefficient estimate I checked the connection through C345 v274 to Smy71, §2, pp. 170–171, first inequality.
That statement treats real coefficients and regularity past the circle.
For \(0<|H_0|<1\), rotate the value and the variable so the constant and the chosen coefficient are real and nonnegative.
For the resulting function dilated by \(0<\rho<1\), denoted by \(J\), take \((J(z)+\overline{J(\bar z)})/2\).
The real-coefficient estimate applies with chosen coefficient \(\rho^j|H_j|\), and \(\rho\uparrow1\) gives the bound.
The candidate proves the complex estimate and its equality case directly, with unimodular initial values treated separately.
Neither the real-product assumptions of Smy71 nor the field restrictions of the Schinzel results in C345 v274 enter (2).
The rational cubic in v276 is a comparison only.

I checked the selected proved decisions and the indicated parts of the findings below after my initial analysis.
With LF endings through the last prose line, the bodies of C904 v271, v275 and v279 reproduce the respective review digests.
For v276 removing just the two attribution lines 337–338 in the comparison reproduces the earlier digest.
The attribution question in R2210 concerns the specialization at the cubic threshold, outside the sublevel estimate used here.
I could not reproduce R1473's working digest from the current pre-assessment body of C147 v199.
I checked the present denominator argument directly and used R1473 only for comparison.
The earlier findings do not extend their coverage to the new stability or descent argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v282 statement](../../claims/Yin_C_G0904_v282.md#statement) | Full working hash above, height convention, exclusions, minimum, equality, uniform gap and (4). |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G0904_v282.md#slice) | Separate shifts, ordered specialization, logarithms, disk estimates, determinant, finite deficits and (2). |
| [Finding](#finding) | [Near equality](../../claims/Yin_C_G0904_v282.md#near) | Varying probability spaces, (9)–(10), varying orders, both limiting ratios and (11). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0904_v282.md#rigidity) | Homogeneity, first coefficient, mean contradiction, field of definition, (12) and absolute separation. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G0904_v282.md#parameters) | Coprimality, exact finite cost, both archimedean bounds, (13), equivalence and sharpness. |
| [Finding](#finding) | [Evaluations](../../claims/Yin_C_G0904_v282.md#evaluation) | Relative independence, (14), degree regime, (15), limiting example and scope. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | Joint and projective heights, enlarged box (2), pair specialization of (3) and relative bound (4). |
| [Finding](#finding) | [Evaluation kernel](../../claims/Yin_C_G0904_v279.md#linear) | Polynomial identities, multiplier support, separable base change and row rank. |
| [Finding](#finding) | [Multiple space](../../claims/Yin_C_G0904_v279.md#volume) | Complementary minors, surviving reduction and orthogonalization lower bound. |
| [Finding](#finding) | [Conjugate rows](../../claims/Yin_C_G0904_v279.md#rows) | Height costs and dimension for two entries. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_G0904_v279.md#one) | Relative degree substitution and optimization with the new joint constant. |
| [Finding](#finding) | [C904 v276 tails](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction and logarithmic integrability for each scaled complex polynomial. |
| [Finding](#finding) | [C904 v276 cubic](../../claims/Yin_C_G0904_v276.md#threshold) | Scope of the rational comparison only. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant, circle roots and first surviving coefficient, without the integer separation assertion. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#gap) | Root averaging and first difference, separated from the field-specific bounds. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#phases) | Estimate (3), finite terms in (4), reflection, diagonal cost and applicability to each fixed power. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | Local multiplicities and conversion to integral orders in (16) through v279. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | ArXiv v2, pp. 322–327, absolute height, primitive leading coefficient, Kronecker and the radical example. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Section 2, p. 4, integer ideal orders, prime norms and weights through v279. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, pp. 1–4, centered (1.2) with boundary zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#eisenstein) | Theorem III.6.15, pp. 164–165, applied over the integers at two. |
| [Finding](#finding) | [Smy71 coefficient lemma](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | Section 2, first bound and endpoint qualification, compared with the disk proof. |
| [Finding](#finding) | [Smy71 products](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Section 3, initial quotient coefficient and use of the first bound through C345 v274. |
| [Finding](#finding) | [Sch73 U001](../literature/Sch73/Yin_U001.md#theorem-2) | Theorem 2, coefficient field and endpoint assumptions for comparison only. |
| [Finding](#finding) | [Sch75 conventions](../literature/Sch75/Yin_U001.md#sch75-self-inversive) | Field restriction and conjugated reversal in the comparison. |
| [Finding](#finding) | [Sch75 specialization](../literature/Sch75/Yin_U001.md#sch75-monic-integral-gap) | Monic integral lower bound compared with the scope of (2). |
| [Finding](#finding) | [C904 v279 decision](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | Selected pair inequality and one-variable support. |
| [Finding](#finding) | [C904 v276 decision](../../claims/Yin_C_G0904_v276.md#decision-sparse-valuation-and-height-limits) | Selected tail argument and comparison scope. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the analytic denominator argument. |
| [Finding](#finding) | [C345 v274 decision](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Selection of the section containing the coefficient estimate. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | Selection of the relative phase estimate. |
| [Finding](#finding) | [C904 v275 decision](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | Selection of the local degree count. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | v279 pair normalization, rank, exterior norms, costs and power basis. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | v279 enlarged box, pair costs and relative degree substitution. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | v276 sublevel induction and rational comparison. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | v276 complex scaling, cubic comparison and scope of the attribution note. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | v199 reflection and energy only, subject to the digest limitation above. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | v274 coefficient estimate and limits of the field-specific comparisons. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | v271 relative embedding weights and proof of (3)–(4). |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | v275 local weights in (16). |
