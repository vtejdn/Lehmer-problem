---
author: Yin
---

# Independent review of collision entropy for long sparse returns

<a id="finding"></a>
## Uniform tails, longer words and conditional means

At 2026-12-29T22:28 UTC I found the full statement and argument of [C987 v9](../../claims/Yin_C_G0987_v9.md#statement) valid at their stated scope.
I checked the 15,654 bytes with SHA-256 `C293BBE5F1777539661F4A6DBD58AC05A1C1840ECBEF451225F65D911C522BE9`.
I worked as an isolated Codex reviewer for Sheng Yin outside development and repair of the proof.
I formed and reported my initial findings from the candidate before checking the mathematical inputs, assessment decisions and earlier findings.
I received no development discussion or author defense.
This review concerns an intermediate Claim and gives no Task completion judgment.

### The two collisions

The forward collision uses two independent choices given \(W\).
For the inverse collision, fixing \(W,B\) fixes \(Y\), and the law under each fresh mask depends on these data only through \(Y\).
Thus the two inverse sums use the same forward displacement \(D\) and independent inverse displacements \(E,F\) at each occurrence.
Averaging their probability of agreement over the independent forward displacements produces the product multiplier law in (3).
The unit hypothesis allows arbitrary negative powers, and infinite order makes \(E=F\) necessary and sufficient for the inverse difference to vanish.
Both zero masses therefore equal \(\rho\).
The forward Fourier transform is a squared modulus, and the inverse transform is an average of squared moduli conditional on \(D\).
Both laws are symmetric, so changing a sign preserves the factor.
All occurrences draw independently even at repeated labels, and the empty word gives collision probability one.

### The phase estimate

Multiplication by any element of \(O\) is integral in the power basis and has nonzero determinant for a nonzero element.
Its transpose then induces a surjection on the torus by lifting real coordinates, so it preserves Haar probability even when the determinant has modulus greater than one.
Orthogonality gives the first identity in (4).
The modified law has mass \(1/2\) at zero and no larger atom elsewhere.
The factor \(2^K\) changes the numerator to the sum in v5 (3) at \(b=2\), bounded by \(Z(\mu)^2\), leaving one \(Z(\mu)\) after normalization.
The antipodal coupling separates values even at equality in the atom bound, so the two arguments in that comparison are jointly Haar.
This step requires no short representation of the multipliers.

The kernel loss is an average of \(1-\operatorname{Re} e((s-t)y)\), at most \(L^2(1-\operatorname{Re} e(y))\) by the geometric sum and the squared chord identity.
Conditioning off zero costs at most two.
For the exponential integral Jensen permits one common nonzero multiplier for all labels because the exponent is linear in its law.
After the Haar change of variables, the constant Fourier term \(1/L\) gives \(e^{a/L}\).
The other cosine weights sum to \(1-1/L\), so Jensen with the remaining weight at zero bounds the residual integral by \((1-1/L)Z(\mu)+1/L\le Z(\mu)\).
This uses only (10) of v7, independently of its small doubling hypotheses.
Finally \(1-1/(2(1-\rho))\ge d_\kappa>0\) gives \(\psi_j\ge d_\kappa\) and \(1-\phi_j/\psi_j\ge d_\kappa(1-\phi_j)\).
The choice \(2L^2\tau H\le d_\kappa\) and \(\psi_j\le\psi_j^{1-\tau}\) give (6), including at \(\phi_j=0,1\).

### The weighted count and the fractional moment

At fixed \(x\) the first field change adds at most \(\mu\sum_j(e^{h z_j}-1)\) to the exponent because every increment is nonnegative.
The second count divides by \(S(J)\) only on admissible lists, where summing over signs cancels this factor exactly.
Adding the other lists and dropping \(1/Z(\mu)\) gives the exponential series with intensity \(\mu/2\).
The two endpoint chords on \([0,1]\) then give (7).
At each fixed input all exponential moments of \(K\) exist by comparison with the unrestricted exponential series.

The coefficient of \(T\) after Hölder is \(\omega^2+(1-\omega)(1+\omega)=1\).
The exponent on the words is \(gN-(1-\omega)t(K-N)=gK-H(K-N)\), with \(g=-\log b+2b-1=b+\Delta\).
Thus (5) gives (8) with the stated \(\epsilon\).
In (9) the coefficients of \(K\) combine as \((1-\tau)b+\tau g=b+\tau\Delta\).
The factors are nonnegative on the product of the countable return space and Haar probability.
Two valid signings split the positions into two returns by agreement and disagreement since the additive group has no torsion.
Interleaving cancels the factorials, giving the total two-signing weight \(Z(\mu)^2\).
Hence \(\mathbb E_\mu S(J)=Z(\mu)\), and \(\beta\tau(1-\omega)=1-\beta\) cancels the denominator exactly in (10).

Fixed \(L,t\) can be chosen independently of the law and the shrinking sequence because \(\Delta>0\).
The resulting \(\tau,\beta\) are strictly between zero and one for each fixed \(\kappa\).
Conditional concavity gives \(\mathbb E[e^{-\beta R}\mid W]\le f_\nu(W)^\beta\) also for the random forward mask.
On the stated exceptional event the exponential in the proof is at least \(e^{\beta\tau\Delta a/4}\).
Subtracting the loss \(\beta\tau\epsilon a\) leaves at least \(\beta\tau\Delta a/8\) before absorbing \(\log Z(\mu)=o(a)\).
This gives the claimed \(c\) uniformly over all finite laws chosen in advance, with the starting index allowed to depend on the sequence.
In the narrower window \(K\ge a/2\) and \(\eta a\le\delta K\).
At \(\rho=1/2\), two fair choices give support of size at most \(2^K\) and preclude a positive uniform gain.

### The change of law and the even lengths

For each family and rate allowed by v1 (3), the first word is longer with probability tending to one at the unequal intensities.
On the stated length window its likelihood ratio is bounded by \(e^{2r^4a}\) by monotonicity of \(Z\).
At equal intensities the weight vanishes on ties and is at most \(2a e^{2r^4a}\) on \(\mathcal H\).
Its mass is at least \((1-o(1))a\) by v1 (5) and \(Z(\lambda\mu)Z(\mu/\lambda)\ge Z(\mu)^2\) by Cauchy–Schwarz.
Summing over either longer color therefore costs only \(\exp(o(a))\) in density.
Sampling a mask conditionally by the same law preserves each comparison.
In both cases \(K/a\to1\) in probability, so restricting to the high probability events in the proof and using \(H\ge h_2\) gives (2).
For each input these conditional entropies are finite since the length has finite mean and the alphabet is finite.

At any even \(k\sim a\), \(C_1(k)\) in v5 is independent of the multipliers and can be evaluated using the three powers.
Both \(\log C_1(k)\) and \(\log Z(\mu)\) are \(o(a)\), and a paired return ensures positive mass.
At that length all positive intensities give the same conditional word law.
For the three uniform shifts, vary the first forward displacement in the forward difference, or the first inverse displacement in the inverse difference, holding all other choices fixed.
Infinite order gives three distinct values in each case.
Each difference law has atoms of mass at most \(1/3\) and satisfies v5 (1) with \(H_*=2\), \(B_*=2\).
Consequently (3) and \(C_2(k)/(2^k C_1(k))\) give the asserted conditional mean.
The contribution from \(R>(b+\delta)k\) divided by that mean is at most \(\exp(-\delta k+o(a))\).
The conditional mean claim uses these short representations and evenness.
The uniform tail requires neither.
The earlier three-choice zero test in v8 is a comparison only.
This argument leaves the posterior uncertainty of the actual mask and the two weighted moment tests in v1 unresolved.

### Evidence and limits

I found the source evidence sufficient for these uses.
I matched the mathematical texts before assessment of C987 v1, v3, v4, v5, v7 and v8 to the digests and applicable independent bindings selected by their proved decisions, using the final LF variants for v4 and v5.
I also checked the accepted pressure interface in C933 v136 and matched its text to the two selected findings.
The fixed-polynomial length supremum gives \(\log Z_n(\mu)\le n p_P(\mu)=o(a)\) at every chosen length before the shrinking sequence limit.
I relied on that theorem without repeating the underlying proof audits.
I used the recorded source inspections for the measure convention, finite kernel, product integrals and record setting without reopening the originals or auditing the external proofs.
No approximation rate for the Fejér kernel is used.
I did not review the development history, strategy, Task decisions or unrelated conclusions of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0987_v9.md#origin) | Three-choice zero test, distinct role of collisions, modified zero mass and two count estimates, excluding development and Task history. |
| [Finding](#finding) | [Uniform tails](../../claims/Yin_C_G0987_v9.md#statement) | All specified shrinking records, fixed positive margin below one half, all finite laws chosen in advance, (1), the narrower window, both experiments, the indicated longer words and (2). |
| [Finding](#finding) | [Conditional collisions](../../claims/Yin_C_G0987_v9.md#differences) | Both laws in (3), repeated labels, zero mass, common forward choice and conditional Fourier positivity. |
| [Finding](#finding) | [Fourier comparison](../../claims/Yin_C_G0987_v9.md#phase) | Product Haar, modified law at the endpoint, every integer \(L\ge2\), common multiplier, (4)–(6) and the phase endpoints. |
| [Finding](#finding) | [Two counts](../../claims/Yin_C_G0987_v9.md#fields) | Both field estimates (7), the signing divisor, choice of weights and integrated normalization in (8). |
| [Finding](#finding) | [Fractional moment](../../claims/Yin_C_G0987_v9.md#moment) | Fixed choices, Hölder in (9)–(10), conditional concavity, all constants and uniformity in the law. |
| [Finding](#finding) | [Changes of law](../../claims/Yin_C_G0987_v9.md#laws) | Each admissible family and rate, both longer words, Shannon averages, every even \(k\sim a\) and every positive intensity, the three uniform shifts, fraction of the conditional mean and the binary endpoint. |
| [Finding](#finding) | [Ordered returns](../../claims/Yin_C_G0987_v1.md#statement) | Weights and Haar integral, pressure regime, admissible families and rates, length restrictions and (5). |
| [Finding](#finding) | [Shrinking records](../../claims/Yin_C_G0987_v1.md#records) | Unit, power basis, total logarithmic measure, allowable lengths and critical pressure. |
| [Finding](#finding) | [Two signings](../../claims/Yin_C_G0987_v1.md#weights) | Occurrence bijection, interleaving and equal-intensity normalization in (7). |
| [Finding](#finding) | [Label fields](../../claims/Yin_C_G0987_v1.md#counts) | Expansion in separate fields and positive increments at critical intensity. |
| [Finding](#finding) | [Endpoint lengths](../../claims/Yin_C_G0987_v1.md#ends) | Upper and lower intensity length estimates for each admissible rate. |
| [Finding](#finding) | [Tilted pair](../../claims/Yin_C_G0987_v1.md#unequal) | First word longer with high probability, symmetric event and normalization in (5). |
| [Finding](#finding) | [Moment tests](../../claims/Yin_C_G0987_v1.md#scope) | Two outstanding upper bounds for comparison. |
| [Finding](#finding) | [Entropy conventions](../../claims/Yin_C_G0987_v3.md#statement) | Conditional averages, finite laws, natural logarithms and Shannon domination. |
| [Finding](#finding) | [Marginal law](../../claims/Yin_C_G0987_v3.md#weights) | Third weighted experiment, either longer color, support cutoff, mass and marginal density. |
| [Finding](#finding) | [Antipodal coupling](../../claims/Yin_C_G0987_v3.md#basis) | Mass at most one half, distinct draws and product Haar for the two equations. |
| [Finding](#finding) | [Inverse collision](../../claims/Yin_C_G0987_v4.md#targets) | Shared forward displacement and two fresh inverse masks in the binary comparison. |
| [Finding](#finding) | [Even coefficients](../../claims/Yin_C_G0987_v5.md#statement) | Atom and representation hypotheses, (2) at indices one and two, even lengths asymptotic to \(a\) and every positive intensity. |
| [Finding](#finding) | [Two equations](../../claims/Yin_C_G0987_v5.md#basis) | Equation (3) at index two on the full label set, independent choices by occurrence and no representation bound. |
| [Finding](#finding) | [Lower estimate](../../claims/Yin_C_G0987_v5.md#even) | Even power, shorter interval and normalization by the scalar coefficient. |
| [Finding](#finding) | [Fresh inverse law](../../claims/Yin_C_G0987_v5.md#inverse) | Definitions of the experiment and the two collision multipliers, excluding the specialized entropy conclusions for localized words. |
| [Finding](#finding) | [Pressure convention](../../claims/Yin_C_G0987_v7.md#statement) | Columns, Haar normalization and (1) only. |
| [Finding](#finding) | [Finite kernel](../../claims/Yin_C_G0987_v7.md#differences) | Equation (10) for every integer \(L\ge2\) independently of the doubling argument. |
| [Finding](#finding) | [Zero test](../../claims/Yin_C_G0987_v8.md#statement) | The three distinct multipliers, fixed probabilities and near-critical window for comparison only. |
| [Finding](#finding) | [Critical theorem](../../claims/Yin_C_G0933_v136.md#statement) | Monic inputs, total measure, fixed-polynomial length supremum and uniformity at the critical intensity. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of the two length limits at fixed input before the sequence limit. |
| [Finding](#finding) | [Measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total natural logarithm for a monic polynomial without degree division. |
| [Finding](#finding) | [Record setting](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the v1 reduction only. |
| [Finding](#finding) | [Length example](../literature/Vou96/Yin_U001.md#height) | Corollary 2 in the optional v1 example only. |
| [Finding](#finding) | [Fejér kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Finite one-dimensional formula in the proof of Proposition 9 divided by the kernel length. |
| [Finding](#finding) | [Product integrals](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the nonnegative functions of the word and the Haar point. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Ordered returns, record specialization, signings, fields and unequal intensities in v1. |
| [Finding](#finding) | [R2753](Yin_R_G2753_v1.md#finding) | Entropy conventions, half-turn comparison and the third weighted law in v3. |
| [Finding](#finding) | [R2759](Yin_R_G2759_v1.md#finding) | Fresh inverse collision with a shared forward choice in v4. |
| [Finding](#finding) | [R2766](Yin_R_G2766_v1.md#finding) | Two-equation bound, even coefficients and inverse experiment in v5. |
| [Finding](#finding) | [R2769](Yin_R_G2769_v1.md#finding) | Finite kernel inequality (10) of v7. |
| [Finding](#finding) | [R2770](Yin_R_G2770_v1.md#finding) | Three choices and the zero test in v8 for comparison. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | All-length critical pressure and fixed-input limits of C933 v136. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Critical pressure, normalization and order of limits of C933 v136. |
