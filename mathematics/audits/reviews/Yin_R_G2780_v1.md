---
author: Yin
---

# Independent review of joint concentration for two return equations

<a id="finding"></a>
## One set of pairs on a subset of the same exponential measure

At 2026-12-29T22:58 UTC I found the full statement and proof of [C987 v12](../../claims/Yin_C_G0987_v12.md#statement) valid at their stated scope.
I checked the 10,794 bytes with SHA-256 `5F9F6E7B18BD2B67445C500B16014C94D5B6AFEFD9F167DB4E917D161145C4E9`.
I worked as an isolated Codex reviewer for Sheng Yin and took no part in developing or repairing the argument.
I formed and reported my initial findings from the candidate before consulting the cited mathematics, its assessments and earlier reviews.
I received no development discussion or author defense.
This review covers an intermediate Claim and makes no Task completion judgment.

### Choosing the three projections

The determinant of the paired projection is the determinant of \((v-u)^{\mathsf T}\), so real lifts give surjectivity even when the map has a nontrivial kernel.
Translation invariance gives product Haar probability, hence the same \(Z^2\) for every distinct pair.
After reserving the lower masses for \(Q\), the residual atom at \(u\) is \(\pi_u(1-\kappa(1-\pi_u))\).
It is nonnegative and at most \(1/2-\kappa\), while the residual total is at least \(1-\kappa\).
The normalized half-open intervals therefore separate antipodal points, giving both marginals without diagonal mass.
Convexity gives (3) since the mean of the paired exponent is \(2\mu H\).

For each fixed positive excess the conditional tail bound on \(E\) tends to zero uniformly in the pair.
Boundedness gives the same uniform convergence for the positive-part means.
The \(Q\)-average of the signed sums is at least \(-o(1)\), so the identity \(|r|=2r_+-r\) and the reserved masses give the claimed absolute mean estimate.
The probability of three distinct draws is bounded below by \((1/2+\kappa)2\kappa\).
Conditioning on distinctness thus keeps the expected sum of all three absolute pair errors \(o(1)\), with no factor depending on the support size.
Inverting the three pair sums and bounding the union of the three exceptional sets yields \(D\) of at least half the measure of \(E\).
The two bounds \(\sqrt{|D|}\le |U|\le Ze^{-(h-\epsilon)a}\) prove (4).

### Retaining the overlap under the two translations

Taking a Borel subset of full measure preserves the pointwise lower bound and makes the fiber integrals measurable.
In the coordinates \((L_i z,y)\) the thin fibers account for at most \(|U|\cdot |D|/(5|U|)\) of \(D\).
For fixed \(t\), membership of both translates in \(D\) restricts each other projection to its own intersection in \(U\).
Product Haar law for these two projections gives the product bound without any independence assumption on the functions \(R_{ij},R_{ik}\) of \(t\).
Each has integral \(|U|^2\), so bounding the first by the threshold off \(V_i\) and integrating the second gives (5).
For each \(i\) the restriction loses more than \(|D|/(10|U|)\) on at most another tenth of \(D\).
The common good set thus has measure at least \(2|D|/5\), giving the constant \(1/250\) in (6).

With \(p=z+T_1(s)\) one has \(p-w=z+T_2(t)\).
Dropping the original restriction \(z\in D\) bounds the common-point integral above by the translated overlap with the indicated sign.
The second coordinate of \(w\) fixes \(s-t\) on real lifts, and the first then determines \(s\) by the invertible difference of the transposed matrices.
The resulting Haar law applies on the full parameter space, which suffices to bound the exceptional contribution on the restricted product.

### One difference and one set of pairs

The nonconstant coefficients in the kernel expansion have sum \(1-1/m\).
The remaining weight at zero contributes at most \(Z^2/m\) after removing \(e^{2a/m}\), since \(\int G\ge0\) gives \(Z\ge1\).
All positive integer dilations preserve Haar law, proving (7).
For the union over integers \(2\le m\le a\), the ratio of the exceptional contribution to the lower bound in (6) is at most
\[
  250aZ^2 e^{-2(h+\tau)a}\frac{|U|^2}{|D|^2}
       =\exp(-2\tau a+o(a)).
\]
The error is independent of \(\tau\), so a positive \(\tau\to0\) can make this ratio tend to zero.
Dividing the retained integral by the upper bound on \(|V_1||V_2|\) gives an overlap of the required rate, bounded above by \(|D|\).

The character expansion has absolute majorant \(e^{2a}\) for each input.
Integration keeps only zero frequencies, whose coefficients with all \(c_{ju}=1\) dominate the absolute contributions for every allowed field, including for repeated or zero columns.
Alignment and convexity on \(V\) give \(2\mu\sum_{j,u}\pi_u|b_{ju}|\le 2\log Z-\log|V|\).
The two lower bounds at \(z,z-w\) leave a deficit \(o(n)\) in the triangle inequality.
Since \(1-|(1+\zeta)/2|^2=|1-\zeta|^2/4\) on the circle, this controls the weighted squared error with weights \(\pi_u|b_{ju}|\).
A sufficiently slow cutoff \(\rho\to0\) leaves \(o(n)\) total weight of these means outside \(A\).
This gives the lower mass bound, while \(|1-\zeta^l|\le l|1-\zeta|\) gives the upper bound by taking the upper limit for each fixed \(m\) before sending \(m\) to infinity.
The weighted sum of squared deviations on \(A\) has mean \(2\|A\|-2\sum_A\pi_u\operatorname{Re} b_{ju}=o(n)\) over \(V\).
The subset where the sum is at most twice its mean has at least half the measure of \(V\), also when the mean is zero.
The same \(A\) works throughout that subset and the real-part identity gives the stated uniform estimate for \(H_A\).
This includes \(h=1\) and requires no rate relating the number of matrices to \(n\).
The subset need only preserve the exponential rate of \(|E|\).

### Inputs and source scope

I matched the mathematical bodies of C987 v3, v7 and v8 before assessment, with one final LF, to the digests and applicable independent bindings in R2753, R2769 and R2770 respectively.
For the comparison in v8 the first two color sums are determined by the third because the two equations on them have determinant \(u_1-u_0\ne0\) in the field.
The present argument uses the coupling of v3 and adapts the field, kernel and phase calculations of v7 directly with weights of total mass \(n\).
It assumes the pressure bound and needs neither the small doubling hypothesis of v7 nor the word estimates of v8.
I checked the cited mechanisms and comparisons without reauditing the other results of those versions or the development history.

I found no unresolved source or applicability issue in this argument.
The recorded Fejér multiplier divided by \(m\) agrees with the finite expansion, and no approximation rate is used.
The product integrations use nonnegative Borel functions on finite measure spaces, and the convexity applications use bounded real arguments for each input.
I used the source inspections below at statement scope without a fresh audit of the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0987_v12.md#origin) | Three-color elimination, two translations and adaptation of the phase argument, excluding Task and development history. |
| [Finding](#finding) | [Joint concentration](../../claims/Yin_C_G0987_v12.md#statement) | All stated sequences, varying finite matrix laws with fixed positive margin, fixed \(0<h\le1\), uniform (1), a single \(A\) and subset in (2) and the estimate for \(H_A\). |
| [Finding](#finding) | [Three projections](../../claims/Yin_C_G0987_v12.md#projections) | Pair laws, coupling, (3), uniform conditional bounds, triple choice and (4). |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0987_v12.md#translations) | Borel fibers, both restricted parameter sets, common points, overlap and Haar image in (5)–(6). |
| [Finding](#finding) | [Difference](../../claims/Yin_C_G0987_v12.md#difference) | Every integer \(m\ge2\) in (7), simultaneous range through \(a\), vanishing tolerance and retained overlap in (8). |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G0987_v12.md#phases) | All bounded fields, alignment, two translates, weighted cutoff, fixed kernel limits, uniform subset and its measure. |
| [Finding](#finding) | [Two equations](../../claims/Yin_C_G0987_v3.md#basis) | Half-open antipodal coupling and product Haar comparison for a nonsingular difference. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0987_v7.md#statement) | Integer list, normalized Haar integral and hypothesis (1) only. |
| [Finding](#finding) | [Complex fields](../../claims/Yin_C_G0987_v7.md#upper) | Coefficient domination and alignment in (5)–(6). |
| [Finding](#finding) | [Finite kernel](../../claims/Yin_C_G0987_v7.md#differences) | Expansion and convexity in (10) only. |
| [Finding](#finding) | [Position selection](../../claims/Yin_C_G0987_v7.md#positions) | Joint kernel bounds, phase deficit, cutoff and order of limits in (11)–(13). |
| [Finding](#finding) | [Three multipliers](../../claims/Yin_C_G0987_v8.md#statement) | Distinct field multipliers and the two return equations for comparison. |
| [Finding](#finding) | [Common target](../../claims/Yin_C_G0987_v8.md#targets) | The three coefficients from elimination only. |
| [Finding](#finding) | [Fejér normalization](../literature/Tao10/Yin_U001.md#fejer-rate) | One-dimensional multiplier in the proof of Proposition 9 divided by \(m\). |
| [Finding](#finding) | [Product integrals](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the nonnegative overlap and fiber integrals. |
| [Finding](#finding) | [Convexity](../literature/BV04/Yin_U002.md#jensen-probability) | Section 3.1.8, (3.5) for expectations of the exponential. |
| [Finding](#finding) | [R2753](Yin_R_G2753_v1.md#finding) | Independent coverage of the v3 coupling and product Haar calculation. |
| [Finding](#finding) | [R2769](Yin_R_G2769_v1.md#finding) | Independent coverage of the indicated v7 estimates and position selection under its original hypotheses. |
| [Finding](#finding) | [R2770](Yin_R_G2770_v1.md#finding) | Independent coverage of the v8 equations and common target comparison. |
