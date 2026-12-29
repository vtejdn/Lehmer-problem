---
author: Yin
---

# Row heights and the first coefficients of the three minors over a number field

<a id="finding"></a>
## Independent review of C972 v2

At 2026-12-29T10:23 UTC I found the full statement and proof of [C972 v2](../../claims/Yin_C_G0972_v2.md#statement) valid at SHA-256 `997EB7FF4E42612A75FFFCE0AD2EB31DF0C02C181130000EA0E78BE5160B4B69`.
Yin is the record author.
I worked as an isolated Codex reviewer outside proof development.
I formed and reported my first findings from the candidate, the necessary mathematical passages and the centered Jensen unit before consulting the inputs' assessments and prior findings.
I received no development discussion, defense or earlier verdict on this candidate.

The estimates hold for every number field and all positive depths with absolute constants.
The averages count every embedding once.
Only the finiteness assertion requires a bound on the field degree, and (3) and finiteness require no given analytic comparison row.

### Integrating the three pairs

The two rows have rank two over the Laurent series field since \(E_{12}\ne0\).
Their cross product is a nonzero multiple of \((a,-b,-c)\), so every minor is a fixed nonzero scalar times \(E_{12}\).
The identities persist throughout each open disk by convergence of the series.
Thus each minor has order \(J\), the same nonzero zeros with the same multiplicities and a nonzero algebraic integer as its first coefficient.
Removing the common monomial in each pair leaves two constants equal to one and difference order \(J-r_j-r_k>J/2\).

Multiplying both rows by the column factors \(a,-b,c\) makes the third column the sum of the first two.
The quotient of each cross pair is unchanged by these factors and by monomial removal.
In the local disks the quotients extend meromorphically past the enlarged disks, with common zeros canceled.
Preimages of \(0,\infty,1\) still force zeros of a row entry or the determinant, and the row quotients use \(-1\) as third value.
Constant maps have zero area.
With spherical area divided by \(4\pi\), the three-value estimate counts distinct interior preimages with coefficient one.
The disk Green kernel has integral \(O(d^2)\) on the inner quarter of a disk of radius \(d\) per unit mass in the normalization disk.
The two normalized rows have a common point there with combined loss \(O(1+n_0(64E))\), where \(n_0\) counts row zeros with multiplicity.
The sum relations allow distinct large coordinates at this point, and the Jensen weight on the original disk is at least \(\log(8/5)\).
This controls one area by row zeros and an absolute constant, leaving just two determinant counts in the sum.

Fix \(0<u\le1/(2J)\) and take \(0<s\le1/J\) in (4).
After dilation by \(e^{-u}\) the entries are holomorphic past the closed disk.
The total Jensen weight of row zeros off zero can only decrease and its embedding average is at most \(M\), by the initial coefficients and the absence of other zeros of the analytic row.
The central Euclidean log norms of the unweighted pairs equal \(\tfrac12\log 2\), and their common atoms off zero cost at most the row zero weights per pair.
Substituting \(z^h\) multiplies the orders by \(h\) and divides the depths of the \(h\) lifts of each nonzero root by \(h\).
The local inequalities still apply, and a single sufficiently large \(h\) works on the inner disk for the finitely many pairs and embeddings.
Returning at depth \(s/h\) preserves \(Js\).
The two disk averaging factors for area and determinant counts tend to one, and the enlarged row counts have bounded weight.

Factoring the finitely many zeros through the comparison circle gives the common Poisson majorant, including at boundary zeros.
The summed mean loss averaged over embeddings is at most \(W(u+s)\) because the first constants equal one.
At depth \(t>16/J\) the fraction with loss above \(Jt/16\) is at most \(\min(1,16W(u+s)/(Jt))\), costing \(O_\eta(1+\log(2+W(u+s)))\) against the center measure.
Disks meeting denominator zeros charge row zeros.
On the other good disks Harnack bounds the loss by \(3Jt/16\), leaving quotient error at most \(2e^{-Jt/4}\) and integrable area \(O(e^{-Jt/2})\) by Cauchy's estimate.
The shallow centers cost \(O_\eta(1+\log(1/(Js)))\).
This verifies (4) without a cost for the column factors.

At \(v=u+s/2\), Jensen on each normalized difference charges \((J-r_j-r_k)v\le1\) and subtracts the logarithm of the corresponding leading modulus.
Each subtracted logarithm has nonnegative mean by the integral norm.
The same distinct zero sum is bounded three times, giving the factor \(1/3\).
The resulting coefficient tends to \(2/3\), so a fixed small enlargement and absorption of the logarithm give a strict absolute contraction.
Starting at \(s=u\), the iterated errors grow at most linearly in the iteration index before geometric weighting.
The remainder is bounded by \(\theta^l W(u)\) for the fixed input, with no boundary growth assumption.
Taking \(u\) equal to half any desired depth through \(1/J\) gives (5) there, and monotonicity covers larger depths.

### Leading coefficients, individual rows and finiteness

At depth \(1/J\) each normalized pair mean is nonnegative in every embedding.
Hence Jensen and (5) bound the mean positive logarithm of each leading modulus, and the integral norm bounds its mean negative logarithm by the same quantity.
The negative part for the smallest modulus is bounded by the sum of the three negative parts, even when the minimizing pair varies across embeddings.
Within an embedding proportionality makes one such pair minimal everywhere, so its mean log modulus loses at most \(Js\le1\) from its leading logarithm.

With distinct maximizing indices one cross maximum is \(H_xH_y\).
With a common maximizing index \(l\), the product \(M_{lj}M_{lk}\), using symmetric subscripts, dominates both \(H_xH_y|x_jy_k|\) and \(H_xH_y|x_ky_j|\).
In both cases \(M_{jk}\ge |E_{jk}|/2\) gives the factor \(1/4\) in (6).
All logarithms used in integration have at worst integrable singularities on each such circle.
Restoring each monomial subtracts \((r_j+r_k)s\) from its pair mean.
Together these checks give (1) through \(1/J\), then at every greater depth by subharmonicity.

For \(r>0\) the constant terms force \(a=c\) and \([z^r](A-C)=b/a\ne0\) is integral.
After cancellation every preimage of \(0,\infty,1\) for \(C/A\) off zero is a zero of \(C,A,B\), respectively.
The single pair has difference order \(r\), unit constants and zero determinant cost in the radial bound.
Jensen at depth \(1/r\) and the norm control both signs of the logarithm of \(|\sigma(b/a)|\).
The pointwise bound on \(B^\sigma\) then adds at most \(\log 2+\log^-|\sigma(b/a)|\) to the pair log maximum.
For \(r=0\) the constant row satisfies the relation and \(A=B\) would force \(C=A\).
Thus for nonproportional entries the comparison has finite positive order, and the three leading coefficients recover the projective relation by the cross product.
With both \(M\) and the field degree bounded, the averaged estimates control each conjugate individually and bound every integer coefficient of the possible monic minimal polynomials.
This proves the stated finiteness.

### Source evidence and limits

I accepted the recorded measure, centered Jensen and disk Poisson statements at the scopes below.
For Ahlfors §21 (B₁), the finite disk formulations and Cherry–Eremenko §3, Theorems 3.1–3.2, I used the source inspections in [R1514](Yin_R_G1514_v1.md#finding) and checked their hypotheses and normalizations in the argument above.
The mathematical texts of C917 v20 and v64 and C345 v1024 and v1033 before their assessments match the reviewed digests in R1514, R2606, R2603 after clarification and R2616, respectively, with one final LF.
I found no missing source input in this argument.
I did not re-audit the original source proofs, the unrelated applications in the cited claims or the full Task.
This finding concerns the intermediate claim only and makes no adoption decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0972_v2.md#statement) | All normalizations, quantifiers, (1)–(3), minor orders and projective finiteness. |
| [Finding](#finding) | [Cross products](../../claims/Yin_C_G0972_v2.md#cross) | Proportionality, weighted rows, unweighted pairs, dilation, (4), norm averaging, iteration and (5). |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0972_v2.md#rows) | Both logarithmic parts, embedding-dependent minimum, both cases of (6), integration and all depths. |
| [Finding](#finding) | [Positive order](../../claims/Yin_C_G0972_v2.md#delay) | Single pair, coefficient bound, recovery of the third entry and finiteness in both order cases. |
| [Finding](#finding) | [Weighted precedent](../../claims/Yin_C_G0345_v1033.md#comparison) | Comparison only, integer leading coefficients and the earlier choice of pair. |
| [Finding](#finding) | [Product precedent](../../claims/Yin_C_G0917_v64.md#separate) | Pointwise product for sum rows compared with the direct proof of (6). |
| [Finding](#finding) | [Holomorphic entries](../../claims/Yin_C_G0345_v1024.md#comparison) | Extension of radial integration to holomorphic rows, zero costs, majorants and central terms. |
| [Finding](#finding) | [Measure convention](../../claims/Yin_C_G0917_v20.md#statement) | Total logarithmic measure and the uniform embedding average only. |
| [Finding](#finding) | [Radial means](../../claims/Yin_C_G0917_v20.md#determinant) | Pair means, centered Jensen and both zero counts in (4). |
| [Finding](#finding) | [Three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, multiplicities, atoms and the two fixed triples. |
| [Finding](#finding) | [Local areas](../../claims/Yin_C_G0917_v20.md#local) | Sum relations, disk potentials and two determinant counts in (8)–(9). |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | First alternative in (10), determinant coefficients two and zero in (11)–(12). |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), common atoms, power substitution and return to the original depths. |
| [Finding](#finding) | [Disk averages](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), positive integration and the limiting factors. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Majorants, (17), loss, exceptional centers and integrable area decay. |
| [Finding](#finding) | [Order cases](../../claims/Yin_C_G0917_v20.md#orders) | Comparison with the single pair and the norm averaging in (18). |
| [Finding](#finding) | [Disk potential](../../claims/Yin_C_G0345_v904.md#area) | Green kernel and the local integral bound only. |
| [Finding](#finding) | [Majorization](../../claims/Yin_C_G0147_v199.md#separation) | Reflection of zeros, integrable boundary logarithms and the common denominator. |
| [Finding](#finding) | [Logarithmic measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability arclength and monomial invariance. |
| [Finding](#finding) | [Centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), initial monomials, multiplicity and circle zeros. |
| [Finding](#finding) | [Disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Positivity, unit mass and harmonic reproduction. |
| [Finding](#finding) | [R1514](Yin_R_G1514_v1.md#finding) | Ahlfors and Cherry–Eremenko source checks and C917 v20 radial argument. |
| [Finding](#finding) | [R2603](Yin_R_G2603_v1.md#finding) | Holomorphic integration in the clarified C345 v1024. |
| [Finding](#finding) | [R2606](Yin_R_G2606_v1.md#finding) | Row product comparison in C917 v64. |
| [Finding](#finding) | [R2616](Yin_R_G2616_v1.md#finding) | Weighted comparison and integer leading terms in C345 v1033. |
