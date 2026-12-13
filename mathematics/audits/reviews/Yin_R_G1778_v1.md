---
author: Yin
---

# Independent whole-proof review of the multivariate quotient bound in C0855 v13

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (20), (9), the automatic vertex condition and the conditional application to the full fixed denominator of C0917 v138.**
I found no mathematical gap, loss in the stated constants or unresolved necessary input at this scope.
This finding makes no Claim assessment or Task decision.

At 2026-12-13T14:08 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received no proposer discussion, defense or earlier verdict on the candidate.
I checked the [fixed working text](../../claims/Yin_C_G0855_v13.md), lines 1–144, 9,345 bytes, SHA-256 `79B44D070BFCAD4CEF373E8D52ABFF9E044111EDC2C3914D55771A36E7FD2861`.
The supplied integration base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input separately.
I formed my findings from the statement, proof, applicable mathematical premises and source passages before comparing prior project reviews.
This is a mathematical review without proof-assistant verification.

### Hypotheses, normalization and direction (lines 10–68)

I read \(b>0\) and \(C<\infty\) as hypotheses, with natural logarithms, total logarithmic measure and Haar probability.
A support point is a vertex exactly when it is outside the convex hull of the other points.
The vector from the point to the nearest point of that compact hull gives a strictly minimizing functional, also in lower affine dimension.
For a separating integral functional, divide out its positive common divisor and take the primitive functional as a coordinate.
After a monomial shift, both end coefficients on every fiber have the fixed moduli of the corresponding scalar coefficients.
Jensen on the polynomial and its reversal gives [v36 (1)](../../claims/Yin_C_G0917_v36.md#means).
The bounded positive part of the logarithm and uniform lower bound on the mean control the negative part, giving absolute log integrability and a null zero set.
Thus \(b<\log 2\) forces both exposed coefficients to have modulus one by integrality.
The pole hypotheses in the main assertions of v36 play no role.

The exposing inequalities persist on an open set.
Removing the countably many hyperplanes perpendicular to nonzero lattice vectors leaves an available \(u\), since each hyperplane is null.
The two independent monomial shifts and the sign multiply the quotient by a unit of modulus one on the torus and preserve coprimality.
Now \(Q=1+V\), the numerator has a unique nonzero term of weight zero at exponent zero, and \(d=\min_{\beta\in\operatorname{supp} V}u(\beta)>0\).
A candidate of weight at most \(B\ge0\) uses at most \(\lfloor B/d\rfloor\) factors from \(V\).
This gives local finiteness even for dense \(u(\mathbb Z^r)\), so the geometric cancellation is coefficientwise exact.
If only finitely many coefficients survived, \(Q\) would divide \(A\) in the rational Laurent ring.
Its two or more terms exclude a unit, since the width in a separating direction is positive and widths add under multiplication.
This contradicts coprimality and supplies every finite prefix, starting with the constant term.

Put \(B=u(\gamma_k)+1\).
Before clearing denominators the neighborhood in line 57 bounds every relevant length by \(\lfloor 2B/d\rfloor\).
Compare **all** distinct exponents of candidates of these lengths, including those whose collected coefficient vanishes.
The injectivity of \(u\) makes these comparisons strict, and they persist on a smaller open neighborhood together with separation of the two finite supports.
A rational point there, scaled by a positive common denominator, gives \(h\).
Longer expressions already exceeded the weight of \(\gamma_k\) before scaling, so they still do afterwards.
Only equal original exponents can coincide through \(n_k\), and every summand for such an exponent acquires exactly the same character.
Since \(Q_\chi(0)=1\), ordinary Taylor division therefore gives precisely \(a_j\chi^{\gamma_j}\) at \(n_j\) and zeros in all intervening gaps for **every** phase.
At each occupied position the modulus is \(|a_j|\ge1\) by integrality before specialization.
This includes \(k=1\) and a monomial numerator.
The direction may depend on \(A,Q,k\), and collisions above \(n_k\) are immaterial.

### Slicing and pole cancellation (lines 73–88)

For each fixed \(z\) on the circle, \(\chi\mapsto(\chi_l z^{h(e_l)})_{l=1}^r\) is a Haar translation.
Thus Fubini gives both averages using the log integrability above and the assumed absolute integral, with arbitrary values assigned on denominator zeros.
This requires neither primitivity of \(h\) nor an equidistribution limit.
For each phase the unit constant gives
\[
 b_\chi=\sum_{Q_\chi(\alpha)=0,\ |\alpha|<1}\log(1/|\alpha|)\ge0
\]
with multiplicity, including when there are also circle zeros.
Almost every slice has \(C_\chi<\infty\).
An uncanceled circle pole of order \(s\ge1\) would give a divergent integral of a positive multiple of \(|\theta-\theta_0|^{-s}\) locally.
The remaining interior poles are nonzero and their multiplicities are bounded by those in the displayed sum.
Their Blaschke product has boundary modulus one and may be normalized to \(I(0)=e^{-t}\), \(0\le t\le b_\chi\).
Thus \(F=IH\) extends past the closed disk with \(\|F\|_1=C_\chi\).
Cancellation on a slice, even complete cancellation with \(I=1\), causes no loss of the Taylor prefix.

### Compression, the ordered inequality and averaging (lines 93–132)

In the orthonormal list \(z^{n_j}\), the matrix is \(D_{ij}=[z^{n_i-n_j}]I\), with negative indices zero.
It is an orthogonal compression of an isometry and triangular with determinant \(e^{-kt}\).
All singular values are at most one, so even the smallest is at least their product \(e^{-kt}\).
On the input coefficients of \(T\) the output consists of the corresponding Taylor coefficients of \(F\), since \(I(H-T)\) vanishes through \(n_k\) as a germ.
The output uses the boundary Fourier coefficients of \(F\), so no Taylor expansion of \(H\) on the circle is assumed.
Each has modulus at most \(C_\chi\), giving \(\|T\|_2\le e^{kt}\sqrt{k}\,C_\chi\).

The mean of \(I\) is \(I(0)\), so orthogonality gives \(\|I-I(0)\|_2^2=1-e^{-2t}\).
The triangle and Cauchy–Schwarz inequalities give
\[
 \|F-(I-I(0))T\|_1
 \le C_\chi\bigl(1+e^{kt}\sqrt{k(1-e^{-2t})}\bigr).
\]
The function \(G\) on the left equals \(I(0)T+I(H-T)\) near zero.
Consequently its first \(k\) occupied positions, including all gaps before the last one, are unchanged and have amplitudes of modulus at least \(e^{-t}\).
This verifies the adaptations of [C0345 v620](../../claims/Yin_C_G0345_v620.md#quotient) and [v632](../../claims/Yin_C_G0345_v632.md#prefix) directly.
A slice may have complex coefficients, a reducible denominator or canceled circle roots, so neither one-variable theorem is applied to it as stated.

For each Taylor polynomial of \(G\) through degree at least \(n_k\), order just its nonzero terms by increasing exponent.
[JKS24, Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) gives weights \(1/(j+1)\) by position in this list, even with zero initial frequency and arbitrary complex amplitudes.
Integer frequencies identify the long average with one period under \(z=e^{2\pi i x}\).
The later terms contribute nonnegative quantities on the lower-bound side regardless of their size.
The radius of convergence exceeds one on each retained slice, so uniform convergence there gives
\[
 \|G\|_1\ge \frac{e^{-t}}{26}\sum_{j=1}^k\frac1{j+1}.
\]
No uniform radius over phases or interchange of the Taylor limit with phase integration is needed.

Since \(\int b_\chi=b\), the discarded set \(b_\chi>\delta\) has probability at most \(b/\delta\).
On the remaining good slices \(e^{-t}\ge e^{-\delta}\) and both nonnegative factors in the error term are nondecreasing in \(t\).
The resulting lower bound for \(C_\chi\) is constant across this set, so integration gives exactly (20) for every \(k\ge1\) and \(\delta>b\).
For \(L=\log(1/b)\to\infty\), \(\delta=bL>b\) eventually and tends to zero.
The choice \(k=\lfloor e^L/L^2\rfloor\) gives \(\log k=L-2\log L+o(1)\), \(k\delta\le1/L\) and \(k(1-e^{-2\delta})\le2/L\).
Thus \(e^{k\delta}\sqrt{k(1-e^{-2\delta})}\to0\), \(1-b/\delta=1-1/L\), and the sum is \(\log k+O(1)\) by integral comparison.
This proves (9) with \(1/26\) even when rank, supports, coefficients and directions all vary.

### The fixed denominator (lines 134–144)

The application is conditional on the [v138 extraction under (1)](../../claims/Yin_C_G0917_v138.md#statement), including the exterior data of v136, \(p\to\infty\) through primes, \(M\le M_0<(\log 2)/8\), the projected zeros, a fixed \(0<\sigma<1\), bounded \(W_H(X)\) and divergent octave supremum.
For each extracted pair take lattice coordinates on \(\Gamma\).
Reduction in \(\mathbb Z[\Gamma\oplus\Lambda]\) gives integral \(P,Q\) coprime over the rational Laurent ring.
The unit initial scalar and nonconstancy follow in [v138, lines 273–292](../../claims/Yin_C_G0917_v138.md#initial).
The invariant denominator lies in \(\mathbb Z[\Gamma]\) and its normalized irreducible factors are fixed by \(Z\mapsto WZ\).
Thus the rank is positive and \(Q\) has at least two terms.
Its least exponent is exposed by an order-preserving functional on this finite support, also supplied by eventual strict comparisons under \(\nu_i\).

In [v138, lines 525–538](../../claims/Yin_C_G0917_v138.md#invariance), eventual separation identifies \(P_i\) with the specialization of \(P_0=[W^0]P\).
In the cyclic ring \([w^0]L_i=K_i\) since \(e_{N+j}=0\) for \(p\mid N+j\).
Thus (2) gives \(P_i(0)=e_N\ne0\), proving \(P_0\ne0\).
The identity \(P=P_0(Z)-W^aP_0(WZ)\) follows from (10) because \(Q_i(wz)=Q_i(z)\) and the degrees \(O(D)\) lie below \(h_i\) eventually.
Any common irreducible of \(P_0,Q\) would divide both terms by invariance, contradicting reduction.
This is coprimality for the fixed Laurent pair only.

I checked that [v138 (12)](../../claims/Yin_C_G0917_v138.md#scales) carries the original \(C_1\) of (5).
At radius \(e^{-v/D}\) the cleared residual after dropping the derivative costs \(O(e^{-v h_i/D}+D/N)\) in mean, by division by \(z^{h_i}\) in the original Hardy norm.
At most \(4M_0D\) Blaschke factors cost at most \(4M_0v\) in mean modulus deficit.
For fixed truncation \(L\) the resulting loss is at most \(4LM_0v+o_L(1)\) at fixed \(v>0\).
Indeed, for the truncation \(T_L=\min(L,|p_iq_i|/(|q_i|^2+1/L))\) one has
\[
 |b_i|T_L\le |a_i|+L|q_i^2 a_i-b_i p_i q_i|
\]
with \(a_i,b_i\) from the original pair.
The independent phase limit followed by \(v\downarrow0\) and then \(L\uparrow\infty\) gives (12).
Since \(Q\) is independent of \(W\), Fubini and the triangle inequality give
\[
 \int_{\widehat\Gamma}|P_0/Q|
 =\int_{\widehat\Gamma}\left|\int_{\widehat\Lambda}P/Q\,dW\right|\,dZ
 \le\int_{\widehat\Gamma\times\widehat\Lambda}|P/Q|\le C_1 .
\]
This takes the coefficient before the absolute value on the left.

The disjoint scale intervals in [v138, lines 449–459](../../claims/Yin_C_G0917_v138.md#mass) charge the combined depth at most \(2(p+1)\mu\le2M_0\) in total, with terminal face one.
For positivity in [v138 (3)](../../claims/Yin_C_G0917_v138.md#factor), the fixed pair meets the integrability and coprimality hypotheses of [v58](../../claims/Yin_C_G0917_v58.md#units).
Indeed a nonconstant measure-one denominator in the multiplicative convention would have a cyclotomic factor in a nonconstant monomial.
Its torus zero set contains a full translated coordinate torus after a primitive change of basis, impossible for the codimension at least two set in [v58](../../claims/Yin_C_G0917_v58.md#torus).
Thus \(0<b\le2M_0\), which also implies the automatic vertex condition.
Apply (20) with \(A=P_0\).
For a sequence of such extractions with \(M_0\to0\), the inequality \(\log(1/b)\ge\log(1/M_0)-\log 2\) gives, eventually,
\[
 \frac{C_1}{\log(1/M_0)}
 \ge \frac{\int |P_0/Q|}{\log(1/b)}
         \left(1-\frac{\log 2}{\log(1/M_0)}\right).
\]
The lower limit is therefore at least \(1/26\) by (9), without requiring comparability of \(b\) and \(M_0\).

For a divisor \(D'\) of \(Q\) the precise comparison is \(\|P_0/D'\|_1\le\|Q/D'\|_\infty\|P_0/Q\|_1\).
It gives no preservation of the same constant in general.
In [v136, lines 226–234](../../claims/Yin_C_G0917_v136.md#translation) the earlier columns cost \(O(K_0)\) in quadratic norm in addition to the extension cost for \(X\).
The rescaling costs at most two since \(m=N+m_i-1<2N\) in v138, and the rotation difference removes every deleted term.
These estimates require no assumption \(J_H=o(p)\).
The proof gives a necessary lower bound on \(C_1\), with no uniform upper bound as the windows shrink, no existence assertion for such a sequence and no resolution of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Dependency coverage and source completeness

I found adequate identification and support for the inputs used.
I compared the checks above with [R1558](Yin_R_G1558_v1.md#finding) for the end coefficients and [R0562 v757](Yin_R_G0562_v757.md#finding) and [v769](Yin_R_G0562_v769.md#finding) for the one-variable methods.
The latter findings supply no review of the multivariate specialization.
For the upstream extraction I rely on [R1734](Yin_R_G1734_v1.md#finding) at its exact v138 scope, including the exclusion of moving factors, and [R1732](Yin_R_G1732_v1.md#finding) for the indicated v136 calculations.
The current bodies through lines 604 and 292 respectively reproduce those reviewed SHA-256 digests before the appended assessments.
I also compared [R1582](Yin_R_G1582_v1.md#finding) on positivity and [R1604](Yin_R_G1604_v1.md#finding) on the initial scalar.
Omitting the added definition labels in v36 and v74 and reversing only the two secondary locator corrections in v58 in memory reproduced the corresponding earlier review digests.
I checked the current [v37 residual](../../claims/Yin_C_G0917_v37.md#residual) and [boundary estimate](../../claims/Yin_C_G0917_v37.md#blaschke) directly, then compared [R1559](Yin_R_G1559_v1.md#finding) without assuming byte identity for v37.
I found no circular reliance and make no new whole-proof finding on those earlier Claims.

I inspected the following retained passages directly and accept the established inputs at statement and applicability depth, without re-auditing the original proofs.

- [Den09, arXiv:0905.0604v1, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) gives the Haar convention and log integrability.
  The polynomial formula in [Den09-U001](../literature/Den09/Yin_U001.md#mahler-measure) agrees with [Hay59, TIFR edition, Part I, §1.2, (1.2), p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) at a nonzero center, including circle zeros.
  No height conversion is used.
- [JKS24, arXiv:2303.10919v2, p. 3](../../literature/pdf/JKS24.pdf#page=3) gives the constant \(1/26\) in part (i) and [p. 4](../../literature/pdf/JKS24.pdf#page=4) gives the integer-period equality.
  Neither the amplitude hypothesis of part (ii) nor the finite interval of part (iii) enters.
- [Keh25, May 2025, Remark 3.54, p. 39](../../literature/pdf/Keh25.pdf#page=39) applies on the product probability spaces, with each variable integrated against its own measure as in the first equality.
  The last differential in the reversed order should be \(d\mu_2(y)\).
  [Sha23, May 2023, Theorem 6.26, p. 50](../../literature/pdf/Sha23.pdf#page=50) and [Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) apply on circles within the holomorphic disk, giving the coefficient formula and geometric tail control.
- [Boy81, published §5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7) states the measure-one characterization used for positivity after clearing Laurent powers.
  The main quotient bound assumes positivity independently of this application.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed candidate](../../claims/Yin_C_G0855_v13.md) | Complete working text at the stated digest, lines 1–144, including the provenance, comparison and limits. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0855_v13.md#statement) | All hypotheses, vertex equivalence and automatic case, finite (20) for every admissible parameter and varying-rank liminf (9). |
| [Finding](#finding) | [Direction](../../claims/Yin_C_G0855_v13.md#direction) | Both shifts, ordered formal division, infinite support, finite cutoff, rational approximation, scaling and collisions for all phases. |
| [Finding](#finding) | [Slices](../../claims/Yin_C_G0855_v13.md#slices) | Both averages, exceptional sets, Jensen with boundary zeros, actual poles with multiplicities and the empty product. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0855_v13.md#prefix) | Full complex compression, Taylor coefficients and gaps, both norm estimates, ordered weights, constants and convergence. |
| [Finding](#finding) | [Averaging and application](../../claims/Yin_C_G0855_v13.md#average) | Good-set probability, monotonicity, all asymptotic choices, full fixed pair, transfer to the original Hardy bound, divisor cost and scope through line 144. |
| [Finding](#finding) | [Laurent convention](../../claims/Yin_C_G0917_v36.md#statement) | Free lattice, Haar probability and total logarithmic measure only. |
| [Finding](#finding) | [End coefficients](../../claims/Yin_C_G0917_v36.md#means) | Separating coordinate, both bounds in (1), integrability and nonnegativity. |
| [Finding](#finding) | [Occupied coefficients](../../claims/Yin_C_G0345_v620.md#quotient) | Triangular compression and the germ calculation for the selected positions. |
| [Finding](#finding) | [One-variable comparison](../../claims/Yin_C_G0345_v632.md#statement) | Scope of (1) and (2) as antecedents of the method. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_G0345_v632.md#prefix) | Germ identity and norm estimate (4) with the actual pole sum substituted. |
| [Finding](#finding) | [Ordered sum](../../claims/Yin_C_G0345_v632.md#littlewood) | Truncation method and one-period normalization. |
| [Finding](#finding) | [Extraction](../../claims/Yin_C_G0917_v138.md#statement) | Assumptions (1), fixed denominator in (2)–(3) and its positive total measure up to twice the budget. |
| [Finding](#finding) | [Witnesses](../../claims/Yin_C_G0917_v138.md#witness) | Rotated difference, original Hardy constant in (5), clearing degree and translated horizon. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0917_v138.md#groups) | Fixed lattices, specialization, integral reduction and normalization of the factors. |
| [Finding](#finding) | [Initial coefficient](../../claims/Yin_C_G0917_v138.md#initial) | Reduced congruence (10), unit initial term and nonconstant denominator. |
| [Finding](#finding) | [Joint integral](../../claims/Yin_C_G0917_v138.md#scales) | Joint Haar limit and (12) with the original constant. |
| [Finding](#finding) | [Depth bound](../../claims/Yin_C_G0917_v138.md#mass) | Disjoint scale charges and telescoping to the upper bound in (3). |
| [Finding](#finding) | [Rotation invariance](../../claims/Yin_C_G0917_v138.md#invariance) | Invariant factors and lines 525–538 on the ordinary fixed pair, nonvanishing, coprimality and integral. |
| [Finding](#finding) | [Positivity](../../claims/Yin_C_G0917_v138.md#factor) | Integrability after removing factors and strict positivity in (3) only. |
| [Finding](#finding) | [Projected data](../../claims/Yin_C_G0917_v136.md#statement) | Lists, budget, projection and local norm in (1)–(2) only. |
| [Finding](#finding) | [Earlier columns](../../claims/Yin_C_G0917_v136.md#crossings) | Column bound and the crossing (7) before any count restriction. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0917_v136.md#translation) | Lines 226–237 on the earlier columns, scaling and shallow terms for the horizon in v138. |
| [Finding](#finding) | [Residual](../../claims/Yin_C_G0917_v37.md#residual) | Division preserving Hardy means and the error in (4) used in v138 (12). |
| [Finding](#finding) | [Boundary estimate](../../claims/Yin_C_G0917_v37.md#blaschke) | Mean deficit, bounded truncation and order of limits for (12). |
| [Finding](#finding) | [Initial scalar input](../../claims/Yin_C_G0917_v74.md#initial) | Integral prefix criterion with shifts negligible relative to the horizon, used for the normalized factors. |
| [Finding](#finding) | [Fixed pair](../../claims/Yin_C_G0917_v58.md#statement) | Positivity for an integrable coprime quotient with a nonmonomial integral denominator. |
| [Finding](#finding) | [Torus zero set](../../claims/Yin_C_G0917_v58.md#torus) | Codimension restriction for positivity. |
| [Finding](#finding) | [Measure-one exclusion](../../claims/Yin_C_G0917_v58.md#units) | Cyclotomic obstruction through line 124 only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability integral, integrability and root formula. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2) with a nonzero center value and zero cost for roots on the circle. |
| [Finding](#finding) | [Jaming, Kellay and Saba](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) and integer-period equality for arbitrary complex coefficients, including the tail. |
| [Finding](#finding) | [Fubini](../../literature/pdf/Keh25.pdf#page=39) | Remark 3.54 on probability spaces, with the differential qualification above. |
| [Finding](#finding) | [Cauchy formula](../../literature/pdf/Sha23.pdf#page=50) | Theorem 6.26 for Taylor coefficients at zero. |
| [Finding](#finding) | [Cauchy estimate](../../literature/pdf/Sha23.pdf#page=53) | Theorem 6.30 at a radius greater than one on each good slice. |
| [Finding](#finding) | [Boyd](../../literature/pdf/Boy81--published.pdf#page=7) | Section 5, multiplicative measure one, only for the v138 positivity input. |
