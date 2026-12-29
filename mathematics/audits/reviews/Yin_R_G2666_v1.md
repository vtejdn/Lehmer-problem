---
author: Yin
---

# Pointwise logarithm coefficients and the product of three leading terms

<a id="finding"></a>
## Independent review of C978 v5

At 2026-12-29T12:50 UTC I found the full statement and proof of [C978 v5](../../claims/Yin_C_G0978_v5.md#statement) valid at SHA-256 4FA593B5BE85ACC37491E85B81A5838956DCAABE7C4D963C55B4BD937CD8B589.
Yin is the record author.
I worked as an isolated Codex reviewer with no role in developing the argument.
I received the fixed candidate before assessment and no proposer discussion, defense or prior verdict.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting the cited claims' decisions, previous findings and source records.

The coefficient bounds hold for each fixed integer \(L\ge2\) on a tail that may depend on \(L\), simultaneously at all embeddings.
The first coefficient estimate needs only the order, unit constants and uniform small measure.
In both applications the constants in the height and house bounds are absolute, and the height estimates hold at every positive depth on the same tail.
No field degree bound or growth of the orders is needed.

### The ordered estimate and the number of terms

Put \(\delta_i=\max_\sigma(m(X_i^\sigma)+m(Y_i^\sigma))\), \(N=Lb_i\) and \(R=e^{-1/N}\).
At radius \(R\) the two log means are nonnegative and sum to at most \(\delta_i\) by Jensen.
Thus the mean absolute difference of the log moduli is at most twice the pair height, including when a root lies on the circle.
The product \(B\) of the reflection quotients has constant one and constant boundary modulus at most \(e^{\delta_i}\).
Consequently \(\|B-1\|_2^2\le e^{2\delta_i}-1\) at every embedding.

I checked the analytic cutoffs in C345 v904 and v1027 with the full logarithm of this scaled quotient.
At each positive frequency the Taylor coefficient of the reflected logarithm is twice the corresponding Fourier coefficient of the log modulus difference, with circle roots allowed by square summability of the logarithm series.
Multiplication by \(B\) removes the interior poles of the logarithmic derivative.
At scale \(M\), the differentiated reflected logarithm divided by \(M\) uses the symbol \(x_+\eta(x)\) with a smooth cutoff \(\eta\).
Its derivative has bounded variation, giving the uniform kernel bound by two differences, while the truncated reflection factors and their scaled derivatives are bounded in supremum norm.
The cutoffs telescope from \(b_i\) through \(N\) and the last multiplier restores \(R^{-n}\) there.
This costs \(O((1+h_{1/N})\log(2L))\) in \(L^1\).

Correcting every coefficient through \(n_h\), including intervening zeros, costs at most \(e\|B-1\|_2\sum_{j\le h}|\sigma\ell_{n_j,i}|\) in \(L^2\) by summing shifted coefficient vectors with weights \((m/n)R^{m-n}\le e\).
The ordered inequality applies to the whole corrected polynomial, whose first \(h\) ranks agree at every embedding by injectivity.
Dropping the later ranks gives (6) with error coefficient at most \(26e\sqrt{e^{2\delta_i}-1}\).
Since the first coefficient is \([z^{b_i}](X_i-Y_i)\ne0\), absorption against weight \(1/2\) at \(L=2\) gives (3) independently of the radial hypothesis.

The integral norm of \(Z_i\) gives \(\mathbb E\log^-|\sigma Z_i|\le\mathbb E\log^+|\sigma Z_i|\le A\).
Thus (1) gives the averaged ordered estimate with main term \(O_A(\log^2(2L))\).
In the integral factorization into \(1-u_m z^m\) every contributing power \(d\) at \(n\le Lb_i\) satisfies \(d\le L\), giving the stated common denominator.
If the logarithm coefficient vanishes at every proper divisor of \(n\), induction gives \(u_m=0\) at each such divisor \(m\ge b_i\).
An occupied index \(n\) of this kind contributes the nonzero algebraic integer \(-u_n\) of mean absolute value at least one.

At \(L=2^k\) the number of other occupied indices is at most \(2^k\) times the preceding half-range count, starting with one index at \(b_i\).
Discarding that many earliest ranks leaves a harmonic lower bound.
Choosing the test rank before taking \(i\) large allows absorption up to that rank, with logarithmic growth of the count bound \(O_A((k+1)^2)\) per doubling.
Summation and rounding \(L\) up give the asserted cubic logarithm.
Now at the actual count \(H\) the smallest weight is \(1/(H+1)\), so (6) absorbs simultaneously at every embedding for fixed \(L\).
The remaining factor \((H+1)\log^2(2L)\) fits (2) after increasing \(C_A\).
The finite sets in C972 v1 would require a degree bound and are unused here.

### The two row estimates

For \(r>0\), evaluating the relation at zero gives \(a=c\), and \([z^r](A-C)=b/a\) proves integrality.
For \(C/A\), even after cancellation, preimages of \(0,\infty,1\) off zero are covered by zeros of \(C,A,B\).
Their summed Jensen weight is at most one eventually at every embedding.
The radial estimate with unit constants, order \(r\) and no determinant count therefore gives the first bound of (4) after absorbing the logarithmic cost.
At depth \(1/r\), Jensen bounds \(\log|\sigma\kappa|\) above by that pair height plus \(1+\log 2\).
Recovering \(B\) by division adds at most \(\log 2+\log^-|\sigma\kappa|\) to the row bound.
The pair \(C,A\) alone meets (1) with controlling integer one.

In the second comparison, division by \(Q\) preserves integrality of all Taylor coefficients.
The zero measures and unit initial coefficients exclude all nonzero open-disk roots of \(P,Q,T\), and \(Q\) has radial log mean zero.
The first minor is \(-A(B/A-P/Q)\), so the rows have rank two and their cross product is a nonzero multiple of \((a,-b,-c)\).
All three minors have order \(J\), nonzero integral leading terms and the same zeros away from the origin.
Removing the monomials from each cross pair leaves constants one and difference order \(J-r_j-r_k>J/2\).

I checked the passage to one embedding in C972 v2, (4).
Scaling columns by \(a,-b,c\) gives the two sum relations without changing the three quotients.
The local area estimate controls one of the three areas by row zeros and a constant, leaving twice the count of distinct determinant zeros.
After dilation by \(e^{-u}\), the rows are holomorphic past the closed disk and the row zero weights only decrease.
The unscaled pairs have central Euclidean log norm \(\tfrac12\log 2\) and common atoms charged to row zeros.
Power substitution preserves weighted nonzero counts at the corresponding depth, and the disk integration factors for area and determinant tend to one.
The summed mean loss for the common denominators is bounded by \(W_\sigma(u+s)\) because the first constants equal one.
At depth \(t>16/J\) the angular fraction exceeding the loss threshold is at most \(\min(1,16W_\sigma(u+s)/(Jt))\), giving the logarithmic cost after integration against \(dt/t\).
Disks meeting denominator zeros charge row zeros, and on the remaining good disks the half-radius Poisson bound and Cauchy's estimate give integrable area \(O(e^{-Jt/2})\).
These bounds use no average over embeddings.

At \(v=u+s/2\), Jensen on each normalized difference charges \((J-r_j-r_k)v\le1\) and subtracts \(\log|\sigma d_{jk}|\).
Averaging these three bounds on the same distinct zero sum gives the factor \(1/3\) on both \(W_\sigma(v)\) and the upper error \(L_\sigma\).
The resulting coefficient on the next height tends to \(2/3\), leaving strict contraction after absorption.
Starting with \(s=u\), the remainder is at most \(\theta^l W_\sigma(u)\) for some absolute \(\theta<1\), and the logarithmic errors grow only linearly in \(l\) before geometric weighting.
Taking \(u\) equal to half the desired depth through \(1/J\) and then using monotonicity covers every positive depth.

Proportionality fixes a minimizing minor throughout each embedding and its mean logarithm is at least \(-L_\sigma-1\) through depth \(1/J\).
For different maximizing row indices one cross maximum is the product of both row maxima.
If both rows attain their maximum at \(l\) and \(j,k\) are the other indices, multiplying the two incident cross maxima gives \(M_{lj}M_{lk}\ge H_xH_yM_{jk}\) by taking both possible cross terms.
In either case \(M_{jk}\ge |E_{jk}|/2\) for each pair gives C972 v2, (6).
Restoring monomials only lowers the cross means, so integration and monotonicity give the same bound for the sum of row heights.

### The controlling integer

Multiplication by \(Q\) clears the pairs without changing their radial heights.
The resulting polynomials have unit constants and uniformly vanishing measure sums by additivity, monomial invariance and the zero measures of the comparison entries.
The first log coefficient equals \(d_{jk}\) in the indicated order.
For \(b=J-r_j-r_k\), the depth \(1/(2b)\) costs at most \(\log 2\) in the depth term, and every pair height is nonnegative.
Thus (3) bounds each leading modulus by \(C_0(1+L_\sigma)\) before any house assumption on their product.
The factors below one multiply to \(e^{-L_\sigma}\), and the others contribute at most \(C_0^3(1+L_\sigma)^3\).
This gives a bounded house and \(L_\sigma/2\le\log^-|\sigma Z|+O(1)\), proving (5).
The two stated pairs reverse the entries within the cleared pairs \(12\) and \(13\), respectively, which preserves heights and only negates log coefficients.
At depth \(1/(Lb)\) the depth term is at most \(\log L\), so a fixed absolute choice of the constant in (1) works for both pairs.
This includes \(r=0\) and the constant comparison row whenever \(J\) is finite and positive.

### Sources and limits

The mathematical texts of C972 v1, C972 v2 and C917 v20 before their assessment histories, with a single final LF, match the digests in R2633, R2634 and R1514 respectively.
I used the recorded source inspections for the measure convention, centered Jensen formula, ordered inequality, disk Poisson kernel, Ahlfors area bound and Riesz formulas.
Hay59, Part I, §1.2, (1.2) supplies the centered formula with multiplicities and zero weight for circle roots.
Theorem 1.1(i) of JKS24 (arXiv:2303.10919v2, pages 3–4) allows arbitrary complex coefficients and gives weights \(1/(26(j+1))\) for increasing integer frequencies on a single normalized period.
The finite disk statements checked in R1514 apply to meromorphic maps past each enlarged disk, with area divided by \(4\pi\), distinct interior preimages and the two fixed triples of values.
The disk potential uses \(\Delta/(2\pi)\), including common zero atoms.
I found no missing source input at these scopes.
I did not reread the original publications, audit their proofs, check unrelated conclusions of the earlier claims or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0978_v5.md#statement) | All quantifiers, normalizations, (1)–(3), denominators and dependence on the height bound. |
| [Finding](#finding) | [Three directions](../../claims/Yin_C_G0978_v5.md#triples) | Both row hypotheses, (4)–(5), all depths, house bounds and the two uses of (2). |
| [Finding](#finding) | [Ordered estimate](../../claims/Yin_C_G0978_v5.md#ordered) | Pointwise reflection error, (6), first rank, averaging, counting and final absorption. |
| [Finding](#finding) | [Product control](../../claims/Yin_C_G0978_v5.md#control) | Positive order, all three discrepancies, contraction, row recovery, polynomial pairs and product estimate. |
| [Finding](#finding) | [Earlier count](../../claims/Yin_C_G0972_v1.md#statement) | Original degree restriction and distinction between the count and finiteness. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G0972_v1.md#divisors) | Integral recursion, norm lower bound and denominator clearing. |
| [Finding](#finding) | [Ordered coefficients](../../claims/Yin_C_G0972_v1.md#ordered) | Single-embedding construction through prefix correction and the rank estimate. |
| [Finding](#finding) | [Doubling](../../claims/Yin_C_G0972_v1.md#doubling) | Exceptional positions, absorption, growth, rounding and order of choices. |
| [Finding](#finding) | [Averaged comparison](../../claims/Yin_C_G0972_v2.md#statement) | Comparison with the three averaged logarithm bounds and row hypotheses. |
| [Finding](#finding) | [Cross products](../../claims/Yin_C_G0972_v2.md#cross) | Common zeros, normalized orders, (4) before averaging, Jensen and iteration. |
| [Finding](#finding) | [Row recovery](../../claims/Yin_C_G0972_v2.md#rows) | Embedding-dependent minimum, both cases of (6), integration and all depths. |
| [Finding](#finding) | [Positive order](../../claims/Yin_C_G0972_v2.md#delay) | Single pair, preimages of three values and the leading coefficient before averaging. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0917_v20.md#statement) | Total logarithmic measure and embedding convention. |
| [Finding](#finding) | [Radial means](../../claims/Yin_C_G0917_v20.md#determinant) | Pair means, order correction and both zero counts in (4). |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual factors and derivative identity (2) only. |
| [Finding](#finding) | [Analytic cutoffs](../../claims/Yin_C_G0345_v904.md#prefix) | (11)–(13), kernel bounds, telescoping and radial multiplier. |
| [Finding](#finding) | [Full quotient](../../claims/Yin_C_G0345_v1027.md#euler) | Cutoffs and correction before integer exponent inversion. |
| [Finding](#finding) | [Holomorphic rows](../../claims/Yin_C_G0345_v1024.md#comparison) | Extension to one embedding, common atoms, majorization and mean losses. |
| [Finding](#finding) | [Three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, cancellation and distinct preimages. |
| [Finding](#finding) | [Local areas](../../claims/Yin_C_G0917_v20.md#local) | Sum relations, disk normalization and two determinant counts in (9). |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) with determinant coefficients zero and two. |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), central norms, power substitution and weighted lifts. |
| [Finding](#finding) | [Disk averages](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), positive integration and leading factors. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), loss, exceptional centers and integrable area decay. |
| [Finding](#finding) | [Disk potential](../../claims/Yin_C_G0345_v904.md#area) | Green kernel and Riesz normalization only. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization including circle zeros. |
| [Finding](#finding) | [Measure convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability arclength and monomial invariance. |
| [Finding](#finding) | [Centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with initial monomials, multiplicity and circle roots. |
| [Finding](#finding) | [Ordered inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), complex coefficients, rank weights and integer period. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Positivity, mass one and harmonic reproduction. |
| [Finding](#finding) | [R1514](Yin_R_G1514_v1.md#finding) | C917 v20 identification and the Ahlfors, finite disk and Cherry–Eremenko source checks. |
| [Finding](#finding) | [R2633](Yin_R_G2633_v1.md#finding) | C972 v1 identification and original scope of the ordered estimate. |
| [Finding](#finding) | [R2634](Yin_R_G2634_v1.md#finding) | C972 v2 identification and original scope of the averaged comparison. |
