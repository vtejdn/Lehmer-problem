---
author: Yin
---

# Agreement with a theta quotient tested by three forms

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-29T07:04 UTC I found [C345 v1024](../../claims/Yin_C_G0345_v1024.md#statement) valid for every pair of positive integers \(b,k\), both signs independently, all the stated complex polynomial pairs and every three-element selection from the six forms.
The constants are absolute, with no restriction on degrees, common factors or \(k/b\).
The coefficient penalty in (1) disappears for integer and Gaussian integer polynomials.
This finding concerns the intermediate estimate only and makes no adoption or Task decision.

Yin is the record author.
I worked as a separate Codex reviewer outside proof development, with the fixed candidate, its necessary mathematical inputs and the review instructions.
I formed and reported my first findings before consulting prior assessments or reviews, without proposer discussion or defenses.
The initial SHA-256 was `9590F955797B9CE688F26C9DBBCD8F95A49FB322235916A48A171E4B3AA9D5A8`.
I flagged the scope of the comparison with v915 and then checked the full clarified text, SHA-256 `139F5A96F598A8173FC4EDE4E16B205207858329FAB69F0AB98A116228730539`.
Restoring the original comparison sentence reproduces the first digest.
The sole change makes explicit the stationary restriction \(b/(b+k)\to0\) in that comparison.

### Height and rational arguments

Substituting \(X=z^{4b}\) and \(T=\sigma z^k\) in v913 (3) gives the two displayed quadratic exponents and integer coefficients.
The quadratic bounds for \(|j|\ge2\) follow from \(k<Q/4\) and \(4b+k<Q/2\), and the other terms have nonnegative exponents.
The product factors are nonvanishing for \(0<|z|<1\), including those of (4) in v913 with \(v=u z^b\) and the four choices of \(\zeta\).
Thus \(U\) and \(H\) have mean log modulus zero, and taking the positive part after subtracting \(bs\) loses at most \(bs\le t/8\).
The four progressions in the product for \(H\) start at \(k,Q-k,r,Q-r\) with step \(Q\), all carrying the same sign \(\sigma\).
Expanding at positive depth gives (3) absolutely.
Beyond \(1/t\) the denominator has modulus at least \(1-e^{-1}\), and subtracting the leading monomial leaves only exponents at least \(Q/4\) before multiplication by \(m\).
The integrated tail is uniformly bounded because the remaining leading frequencies \(km\) are distinct even when \(k/Q\) tends to zero.

The reduced fractions, including \(0/1\), give distinct lifts with the asserted circular separation, and \(tN^2\to0\).
For \(n\nmid m\), integration of the exponential derivative along the ray gives the stated \(\sqrt2\) bound, so the triangle inequality controls the inverse denominator by \(O(n)\).
For \(n\mid m\) the reciprocal denominator differs from \(1/(mt(1-iy))\) by a bounded amount on \(0<mt\le1,\ |y|\le1\), and all numerator exponents are at most \(Q\).
The scaled replacement error is \(O(t/m)\).
At \(m=nj\) the complementary powers pair into cosines because \(\xi^{Qnj}=1\), with relative sign \((-1)^{j(nl+a)}\) from \(r=Q/2-k\).
This yields the factor \(4\sigma\) in (4) for odd \(n,j,nl+a\), with the minus sign from (3).

On the indicated parity class of lifts the doubled phase sums to zero exactly when \(Q\nmid4nk\).
The mean absolute first cosine is at least its mean square \(1/2\), while the absolute tail is below \(1/4\).
The error relative to \(n^{-2}\) is \(O(tN^3\log(2/t))=o(1)\), uniformly on the arcs.
The \(Q\) lifts and the factor \(dx=s\,dy\) cancel the scale \(1/t\) in the integral.
Avoiding one prime factor \(p\) of \(Q/\gcd(Q,4k)>1\) suffices, also when \(p=2\).
The count of eligible integers through \(X\) is at least \(X/3-O(1)\), and a prime \(q\ge3\) costs at most \(X/q^2\) in the totient deficit.
Thus their sum of \(\varphi(n)/n\) is at least \(X/12-O(1)\), giving the logarithmic lower bound by partial summation.
Since \(\log N=\tfrac14\log(1/t)+O(1)\), the bounded tail loss preserves (2), and nonnegativity covers depths outside this range.
For \(T(0)=1\) the mean of \(\log^+|S/T|\) equals \(h_s(S,T)-m_s(T)\le h_0(S,T)\), even with shared zeros.
This contradicts (2) for the model quotient and proves finiteness of \(J\).

### Comparison at positive depth

Expansion of the three brackets gives the sum relation and the stated determinant factor, with all bracket moduli in \([1,2]\).
Each unscaled leading coefficient has modulus one, so the three polynomial zero costs sum to \(M\), and the analytic row has no nonzero interior zeros.
For \(J\le2b\) the left side of (1) is at most \(\log2\).
Otherwise \(r_i+r_j\le b<J/2\), the two constants of each pair agree and have modulus in \([1,4]\), and the normalized differences have order \(>J/2\).

I checked the argument of v20 at the holomorphic inputs directly, using \(E\) for a local disk of radius \(d\) in (6)–(9) of v20.
On the enlarged cylinder disks the meromorphic quotients after cancellation are defined past the closures.
The three-value area estimate counts distinct interior preimages with coefficient one, since area with multiplicity is divided by \(4\pi\).
Constant maps have zero area.
For each row, the targets \(0,\infty,-1\) and the common-zero atoms bound its log norm mass by \(O(1+n_0(64E))\).
The disk Green kernel has integral \(O(d^2)\) over \(E/4\) per unit mass in the normalization disk.
At a point of bounded combined loss the two sum relations supply distinct large columns, and Jensen on the disk of radius \(2d\) there gives weight at least \(\log(8/5)\) on \(E\).
This controls one cross-product area without the determinant.
The other two use \(0,\infty,1\), leaving precisely the coefficient two in (9).

The weighted common-zero masses in (13) cost at most \(M\) per pair and the central log norms are bounded absolutely.
Power substitution divides the depths of nonzero roots by the power and gives that many distinct lifts, preserving the weighted counts at corresponding radii.
It brings the normalized pairs uniformly to their nonzero constants on the inner disk, so the discarded deep part of (13) costs \(O(1)\).
At each positive depth the averaging uses only compact subdisks and nonnegative measures.
The radius factors for (15) at \(1+\eta\) and the inverse of (16) both tend to one with error \(O(\eta)\), whereas (15) at \(64\) multiplies the row costs by an absolute constant.

Factoring the finitely many zeros through the chosen circle leaves a harmonic log modulus there.
Reflection of the interior factors and the integrable boundary logarithms give the required common Poisson majorant, including at common boundary zeros.
The summed angular mean loss is at most \(W(s)\) since all normalized constants have modulus at least one.
At cylinder depth \(v>16/J\), exceptional centers without nearby zeros therefore occupy fraction at most \(\min(1,16W(s)/(Jv))\).
Its integral against \(dv/v\) is \(O(1+\log(2+W(s)))\).
On the other zero-free disks the Harnack bound costs \(3Jv/16\) in the exponent, leaving decay at least \(Jv/4\) after the order estimate.
The resulting area is integrable uniformly, and the shallow centers cost \(O_\eta(1+\log(1/(Js)))\).
These checks justify (5) without a boundary mean for the analytic row.

With \(E=\log^+(1/|\Delta|)\) as in v1024, each difference bounds the same distinct zero sum by its pair mean at \(s/2\) plus \(\log2+1/2+E\), since the determinant coefficient has modulus at least \(|\Delta|\).
Averaging and absorption give contraction factor below \(6/7\).
For each fixed input the Gaussian bound gives only linear growth of \(W(2^{-l}/J)\) in \(l\), which suffices to discard the remainder before taking the uniform geometric sum.
Two cross maxima dominate \(|D|/2\) each and one dominates \(H_aH_d/2\).
Restoring monomials subtracts \((r_i+r_j)/J\) from each pair mean.
Jensen gives \(m_{1/J}(D)\ge-1-E\) and nonnegative mean log maximum for the polynomial row.
The bounded inverse of two rescaled forms now yields the claimed upper bound for \(h_{1/J}(U,V)\).
Applying (2) and \(Q\le8(b+k)\) proves (1), and a nonzero Gaussian integer has modulus at least one.

### Sources and limits

I checked the two source units below and the [retained Jacobi identity](../../literature/pdf/Nat26/section-17-8.html#E1), using [R1529](Yin_R_G1529_v1.md#finding) for the DLMF 1.2.8 product conventions in 17.2.4–6.
I accepted the source checks in [R1514](Yin_R_G1514_v1.md#finding) for Ahlfors §21 (B₁), the finite disk formulations cited in v20 and Cherry–Eremenko §3, Theorems 3.1–3.2, at the hypotheses and normalizations checked above.
I found no missing source input at this scope and did not re-audit the external proofs.
I compared [R1593](Yin_R_G1593_v1.md#finding) for the pointwise product alone.
The integral-row height theorem there is unnecessary.
The stationary comparisons in [R1529](Yin_R_G1529_v1.md#finding) and [R1532](Yin_R_G1532_v1.md#finding) concern integer pairs with a finite first discrepancy \(k\) of \(B/(u z^b A)\) from one and four vanishing limiting measures.
Their \(b+k\) differs in meaning from the present determinant order \(J\).
I checked those comparisons at statement depth without repeating the stationary proofs or computations.
This review establishes neither sign selection from three measures nor the unconditional height bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [First disagreement](../../claims/Yin_C_G0345_v1024.md#statement) | All quantifiers, (1), both integral specializations and the clarified comparison. |
| [Finding](#finding) | [Model height](../../claims/Yin_C_G0345_v1024.md#height) | Quadratic exponents, products, means, (2)–(3) and uniform truncation. |
| [Finding](#finding) | [Rational arcs](../../claims/Yin_C_G0345_v1024.md#arcs) | Separation, (4), uniform averaging, totient sum, lower bound and irrationality. |
| [Finding](#finding) | [Analytic comparison](../../claims/Yin_C_G0345_v1024.md#comparison) | All forms, (5), complex coefficients, contraction and height extraction. |
| [Finding](#finding) | [Theta model](../../claims/Yin_C_G0345_v913.md#theta) | (3)–(4), integral expansions, convergence and omitted values. |
| [Finding](#finding) | [Stationary agreement](../../claims/Yin_C_G0345_v913.md#statement) | Comparison only, signs and eventual agreement for each fixed range. |
| [Finding](#finding) | [Stationary exclusion](../../claims/Yin_C_G0345_v915.md#statement) | Comparison only, four measures and negligible initial delay. |
| [Finding](#finding) | [Logarithmic measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, natural logarithm and singularities. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2), monomial removal, multiplicity and circle zeros. |
| [Finding](#finding) | [Two triples](../../claims/Yin_C_G0917_v20.md#determinant) | Measures, zero counts and minor conventions. |
| [Finding](#finding) | [Spherical area](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), source scope, common atoms and distinct preimages. |
| [Finding](#finding) | [Local choice](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9) for holomorphic rows with sum relations. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | First alternative in (10), (11)–(12) at all required positive depths. |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), central costs, power substitution and weighted lifts. |
| [Finding](#finding) | [Disk averages](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), compactness, count weights and absolute factors. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Majorization, (17), loss, exceptional centers and area decay. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0917_v20.md#orders) | Low column orders and (18) with the explicit coefficient penalty. |
| [Finding](#finding) | [Product comparison](../../claims/Yin_C_G0917_v64.md#separate) | Pointwise extraction from the three cross maxima. |
| [Finding](#finding) | [Disk potentials](../../claims/Yin_C_G0345_v904.md#area) | Green kernel and its area integral only. |
| [Finding](#finding) | [Boundary factors](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic denominator and reflected linear factors after rescaling. |
