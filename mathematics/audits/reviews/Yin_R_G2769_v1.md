---
author: Yin
---

# Independent review of localization for sums in a set of small doubling

<a id="finding"></a>
## One set of positions for every prescribed count

At 2026-12-29T22:17 UTC I found the full statement and argument of [C987 v7](../../claims/Yin_C_G0987_v7.md#statement) valid at their stated scope.
I checked the 12,992 bytes with SHA-256 `EECBF9C464D8ABA53CDB9770FE867C823CB569FA622D23EA2698C1B3A1303613`.
I worked as an isolated Codex reviewer for Sheng Yin and took no part in developing or repairing the proof.
I formed and reported my initial findings from the candidate before consulting its mathematical inputs, assessment decisions or earlier reviews.
I received no development discussion or author defense.
This review concerns an intermediate Claim and makes no Task completion judgment.

### The rate bound and the Fourier region

The character expansion counts ordered occurrences, including the empty word and both signs even at a zero column.
The majorant \(e^a\) at intensity \(\mu\) permits integration term by term at each input.
The absolute values of the surviving coefficients are bounded by their counterparts with every \(b_j=1\).
Choosing phases separately and applying Jensen on \(V\) bounds the sum in (6) by \((\log Z(\mu)-\log |V|)/\mu=hn+o(n)\).
This works for any sequence of the indicated volumes, without a restriction on dimension or a rate for \(\mu\).

Orthogonality selects exactly the targets in \(B\), and \(\int |D_B|^p\le N^{p-2}N\) yields (2) without small doubling.
This also covers an inaccessible \(B\) of zero word weight.
Under (3) the total mass of \(M\) and the word weight agree at exponential scale even if (7) involves cancellation.
On the small Fourier values the logarithmic loss after taking the \(p\)-th root is \((1-2/p)\eta a=(2\lambda-1)\eta a\).
Factoring out \(e^{(\lambda-\lambda')\mu G}\) gives loss \(|\lambda-\lambda'|\eta a\) on the appropriate tail of \(G\).
The diagonal choice can keep at least half the mass since all three losses are positive at each fixed tolerance.
The log density on \(E\) is then \((1+\lambda)ha+o(a)\) uniformly, giving (8).

### Differences and the choice of positions

In the identity for \(D_B(x)D_B(y)\), integration selects the unique sum of each ordered pair regardless of the number of representations of that sum.
With \(t=x-u\) and \(z=x-y\), Cauchy–Schwarz gives precisely the two squared factors at \(t,t-z\).
Their integrated product has mean \(N^2\) in \(z\), so the volume in (9) is at most \(|B+B|e^{4\xi a}/N^2\).
Continuity and compactness ensure measurability.

Counting pairs of indices of difference \(s\) gives \(L-|s|\) for \(|s|<L\).
The constant term in (10) contributes \(e^{a/L}\), and Jensen averages the remaining exponentials with the unused weight \(1/L\) placed at zero.
Every positive integer multiple of a Haar point has Haar law by surjectivity of the torus map, so this average integrates to at most \(Z(\mu)\).
The difference density is bounded by \(1/|E|\).
Thus the union over integer \(2\le L\le a\) costs at most \(a Z(\mu)e^{-(h+\tau)a}/|E|\), which tends to zero for a sufficiently slow \(\tau\downarrow0\).
Dividing the integral of the good overlaps by the volume bound (9) gives an overlap of size at least \(\exp(-ha+o(a))\), while \(|E|\) bounds it above.

Both translates in (12) have mean cosine sum at least \((h-\eta)n\).
The deficit from the sum of absolute means bounds \(\sum_j |b_j||1-\chi_j(z)|^2/8\) because \(1-\sqrt{1-t}\ge t/2\) for \(0\le t\le1\).
Choose \(\rho\downarrow0\) with this deficit \(o(\rho^2 n)\).
The absolute means outside \(A\) then sum to \(o(n)\), and those inside force the lower size bound.
For each fixed \(L\) the normalized geometric sums on \(A\) differ from one by at most \((L-1)\rho/2\).
Nonnegativity in (11) gives \(\limsup |A|/n\le h+1/L\) before \(L\) tends to infinity.
The resulting size and the real means on \(E_z\) give the vanishing mean square defect per position on \(A\).
Keeping points with defect at most twice its mean gives the required uniform bound, including the case of zero mean.
The construction has used neither \(J\) nor the eventual count tolerance.

### Uniformity and exponential tails

Failure of (14) for one fixed \(\delta>0\) permits a subsequence and varying maximizing sets \(J\) with loss in the log mass divided by \(a\) tending to zero.
For each fixed Fourier threshold the discarded mass is exponentially smaller along this subsequence.
The threshold parameter may thus tend to zero slowly and be increased to at least \(\eta\).
Hölder gives \(\log|F|\ge(\lambda h-h)a/(1-\lambda)+o(a)\), and the second moment gives \(|F|\le e^{2\xi a}/N\).
The translates have total overlap \(|F||E^*|\) supported in the difference set of (9).
Some overlap therefore has the volume required by (6).
On it the rotated means on \(A\) and the unrotated means on \(J\) would contribute at least \((h+\delta)n-o(n)\) together.
Disjointness makes this impossible, establishing a single positive loss for all such \(J\) eventually.

In (15) the field on \(J\) is multiplied by \(e^u\) at each occurrence.
The stated majorant allows the expansion, and (3) ensures that the denominator is positive eventually.
The ratio of total \(M\)-mass to word weight costs \(e^{o(a)}\) uniformly in the test set.
After centering at \(\lambda\mu|J|\), the log upper tail bound is at most \((\lambda(e^u-1-u)-u\epsilon)a+o(a)\), negative at linear scale for fixed small \(u>0\).
On \(I\setminus A\), first fixing \(\delta\) and then taking \(u\) small absorbs the exceptional mass in (14) while leaving the other exponent below \(u\epsilon a/2+o(a)\).
This yields the improved center by splitting each count into its two parts.
The total lower tail uses only (2) at the fixed admissible \(\lambda e^{-u}\), with log bound \((\lambda h(e^{-u}-1+u)-u\epsilon)a+o(a)\).
Subtracting the complementary upper count gives the lower tail for every \(J\).
Splitting tolerances and absorbing the fixed union factors preserves a positive exponent.
The supremum in (4) stays outside the probability, and an additional prescribed family of size \(\exp(o(a))\) still costs only \(o(a)\) in logarithms.
Neither endpoint of the intensity interval is used.

### Inputs and limits

I found the source evidence sufficient for these uses.
I checked the selected proved decisions and matched the mathematical texts of C987 v1, v5, v6 and C933 v136 before assessment to the digests and applicable independent bindings in R2748, R2766, R2768 and R2152–R2153, respectively.
For a shrinking record the total logarithmic measure is \(\mu\), and the power columns and Haar normalization agree.
Concatenating zero residues gives superadditivity of \(\log Z_n\) at fixed polynomial because the second residue is multiplied by \(X^n\).
Thus \(0\le\log Z_n(\mu)\le n p_P(\mu)=o(n\mu)\) for the varying lengths of v1, with the length limits in v136 taken first at fixed input.
I used the accepted critical theorem without repeating the proof of its underlying estimates.
The finite kernel in (10) is the Fejér kernel of integral one divided by \(L\).
No approximation rate enters, and the overlap integrals use only nonnegative measurable functions on finite products.
I used recorded source inspections without reopening the originals or auditing the external proofs.

The example in v5 allows length near \(a\) on only \((1/2+o(1))n\) positions under its stated family budget.
By v6 (2), a subset retaining \(\exp(a/2+o(a))\) targets gives the required weight rate for each image under \(c_i\), with \(h=1/2\) and \(\lambda=2\pi_i\).
An application would still require small doubling for the chosen set.
The energy statement there does not assert that bound for the full set.
Neither comparison is a premise of the general implication in v7.
I did not review the extraction of a small doubling subset, development history, strategy or any Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0987_v7.md#origin) | Mathematical comparisons and the role of differences, excluding development and Task history. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G0987_v7.md#statement) | All sequences of integer columns with (1), every fixed allowed \(h,\lambda\), (2) and under (3) a single \(A\) in (4) for all fixed tolerances, including prescribed families. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0987_v7.md#upper) | Complex coefficients, arbitrary sets of the stated volume, (5)–(8), three losses and the diagonal choice. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0987_v7.md#differences) | Pair identity, measure in (9) for every positive vanishing threshold and (10) for every integer \(L\ge2\). |
| [Finding](#finding) | [Positions](../../claims/Yin_C_G0987_v7.md#positions) | Joint choice of a good difference and large overlap, (11)–(13), fixed kernel limits and the uniform subset. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0987_v7.md#transfer) | Uniformity over varying disjoint tests for each fixed positive threshold in (14), translated overlap and phase comparison. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0987_v7.md#counts) | All real fields in (15), both upper estimates, admissible downward tilt and complementary lower tail. |
| [Finding](#finding) | [Ordered weights](../../claims/Yin_C_G0987_v1.md#statement) | Equation (1), Haar convention, empty word, repeated occurrences and extension by Fourier selection. |
| [Finding](#finding) | [Record regime](../../claims/Yin_C_G0987_v1.md#records) | Monic inputs, total measure, ascending columns, length regime and critical estimate only. |
| [Finding](#finding) | [Pressure theorem](../../claims/Yin_C_G0933_v136.md#statement) | Accepted critical bound for all monic inputs as the positive total measure tends to zero, including every finite length. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of the two limits at fixed polynomial before the shrinking sequence. |
| [Finding](#finding) | [Pressure normalization](../../claims/Yin_C_G0933_v90.md#statement) | Factor \(e^{-nt}\) connecting the integrals, without using the restricted transition theorem. |
| [Finding](#finding) | [Concatenation](../../claims/Yin_C_G0933_v90.md#elementary) | Zero residues and the length supremum without an exterior root count restriction. |
| [Finding](#finding) | [Short intervals](../../claims/Yin_C_G0987_v5.md#positions) | Comparison with (5)–(8) at the specified even lengths and family budget. |
| [Finding](#finding) | [Three targets](../../claims/Yin_C_G0987_v6.md#statement) | Comparison of the single-color rates in (2) and the energy conclusion (4) with the two premises in v7 (3). |
| [Finding](#finding) | [Three-color equality](../../claims/Yin_C_G0987_v6.md#equality) | Joint and single-color rates and determination of the exponent \(1/2\) for comparison only. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0987_v6.md#energy) | Size of the Fourier region and quadruple lower bound for large subsets, with no small doubling conclusion assumed. |
| [Finding](#finding) | [Measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total natural logarithmic measure for monic polynomials. |
| [Finding](#finding) | [Finite kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Finite one-dimensional multiplier in the proof of Proposition 9, scaled by \(1/L\) only. |
| [Finding](#finding) | [Product integrals](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the nonnegative overlap and second moment integrals. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Independent coverage of the v1 weights and record application. |
| [Finding](#finding) | [R2766](Yin_R_G2766_v1.md#finding) | Independent coverage of the v5 construction and its family restriction. |
| [Finding](#finding) | [R2768](Yin_R_G2768_v1.md#finding) | Independent coverage of the v6 target rates and energy conclusion. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent coverage of the pressure statement, length supremum and fixed-input limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of the same unrestricted pressure theorem and order of limits. |
