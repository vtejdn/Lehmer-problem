---
author: Yin
---

# Primitive relations and rational lines of bounded Mahler measure

<a id="finding"></a>
## Independent review of both bounds

At 2026-12-29T08:20 UTC I found the full argument of [G0345 v1032](../../claims/Yin_C_G0345_v1032.md#statement) valid, including the Laurent extension of (1) and the uniform count (2) for every \(L\ge0\).
Yin is the record author.
I worked as a separate Codex reviewer outside proof development and received no development discussion, author defense or prior verdict.
I checked the four sections and the mathematical inputs from G0917 v64 and v5 and reported my initial findings before consulting the input assessments, review findings and source records.
The reviewed file before any assessment had SHA-256 `79EAB1104EE2F5437CF704FC67C215AB1333807984DA6CDB8846B07C31A6AD66`.

### The determinant order and the height

The columns span a plane since any two are independent and the relation is nontrivial.
Conversely, a relation with full support spanning the kernel of a rank-two matrix rules out dependence of any two columns.
A common monomial shift preserves the relation, the measures and independence, so we may take the least occupied exponent to be zero even for Laurent inputs.
For the first independent rows \(x,y\), the cross product is a nonzero rational multiple of \(a\).
Its multiplier is integral since an integer linear combination of the coordinates of \(a\) equals one.
Thus each minor is nonzero and their largest modulus dominates \(H\).
At most one \(x_i\) vanishes.
If \(x_i=0\), every row below order \(j\) is proportional to \(x\), and the nonzero minors force \(y_i\ne0\).
Jensen applied to \(A_i/z^j\) and \(A_k\) for \(k\ne i\) gives \(|y_i x_k|\le e^{m(A_i)+m(A_k)}\le e^M\), since every nonzero integer polynomial has nonnegative measure.

For \(x_i x_k\ne0\) the two signed triples satisfy the sum relations and both have nonzero constant vectors.
Their determinant \(a_i a_k(A_i x_k-A_k x_i)\) has leading coefficient \(a_i a_k(y_i x_k-y_k x_i)\) at order \(j\).
The polynomial row costs \(M+\sum_t\log|a_t|\), and each nonzero constant costs at most its corresponding polynomial cost.
G0917 v64 (2) therefore applies at scale \(j\), with zero logarithmic penalty, even if the remaining constant vanishes.
The constant pair has height at least zero, and dividing the first two moving entries by \(a_i x_i,a_k x_k\) can only decrease the pointwise maximum.
This proves (3) without a derivative model or a coprimality assumption on the polynomials.

### First difference, absorption and counting

The normalized constant terms are one and the first difference has modulus \(|x_i y_k-x_k y_i|/(e|x_i x_k|)\) since \(r^j=e^{-1}\).
The first inequality of G0917 v5 (1) uses \(\int|\log|G|-\log|F||\,d\nu=2h(F,G)-m(F)-m(G)\) and a Fejér mean bounded by \(e^{m(F)+m(G)}\).
The two differentiated rational factors together contribute at most the same exponential by Cauchy–Schwarz, since the coefficient weights \(1-2t/j\) have modulus at most one for \(0\le t\le j\).
Padding by factors \(1-0z\) leaves every one of these quantities unchanged, even for a constant polynomial.
The alternative common perturbation also works since \(d+1>j\), and subtracting the perturbed logarithms from a common upper bound gives nonnegative functions to which Fatou applies.
All means in the weaker bound are nonnegative by the constant terms, and circle zeros give only integrable singularities.
The bound increases in each mean after the subtraction term is dropped, so the upper limits suffice.

Jensen at radii \(r\) and one gives \(e^{m(F)+m(G)}\le e^M/|x_i x_k|\), canceling the denominator in (4).
For \(C\ge1\) sufficiently large the resulting inequality reads \(X\le C(1+2M+\log X)\) with \(X=He^{-M}>0\).
The tangent to the logarithm at \(2C\) gives \(X/2\le C(2M+\log(2C))\), proving (1) uniformly even at \(M=0\).
The count is immediate for at most two eligible lines.
Otherwise, fixing representatives on two such lines makes the ratio of their relation coefficients determine the direction of their nonzero linear combination and hence the third line.
Each coefficient has modulus \(O((1+L)e^{3L})\) since the three representatives have \(M\le3L\).
Counting ordered integer pairs and adding the two fixed lines gives (2), including \(L=0\).

### Sources and limits

I found the source evidence sufficient for the uses here.
I used Den09 v1, §1 for the total measure convention and Hay59, Part I, §1.2, (1.2) for the centered formula after removal of initial monomials, including boundary zeros.
I checked the input statements and relevant arguments against the independent findings R2606 and R1162.
The mathematical text of v64 matches the normalized digest in R2606, whose coverage of the integral triples includes the zero-coordinate case.
I relied on that review for the underlying radial estimates and checked the application at \(1/j\).
I did not repeat the underlying covering argument, reopen the original literature, or assess the other conclusions about derivative models, matching or power windows.
The line count concerns each fixed plane and gives neither a degree bound for that plane nor a conclusion on the unrestricted Lehmer gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1032.md#statement) | All hypotheses and both uniform bounds, including nonprimitive inputs and the Laurent extension. |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G0345_v1032.md#minors) | Primitive kernel, all zero cases, signed determinants, costs and (3). |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_G0345_v1032.md#coefficient) | Normalization, both unequal-degree arguments, (4), cancellation and absorption. |
| [Finding](#finding) | [Lines](../../claims/Yin_C_G0345_v1032.md#lines) | All planes, coefficient ratios, count and endpoints of (2). |
| [Finding](#finding) | [Height conventions](../../claims/Yin_C_G0917_v64.md#statement) | Radial height, measure and omission of zero entries. |
| [Finding](#finding) | [Integral triples](../../claims/Yin_C_G0917_v64.md#separate) | Estimate (2) for the signed polynomial and constant rows at the determinant order. |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1), including reflection, boundary logarithms, Fejér weights and padding. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure, probability arclength and monomial shifts. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Nonzero central value, radial monotonicity and circle zeros. |
| [Finding](#finding) | [R2606](Yin_R_G2606_v1.md#finding) | Independent coverage of v64 (2) for integral triples and its radial inputs. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Comparison with the first coefficient estimate of v5 (1) only. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison of measure conventions and scope only. |
