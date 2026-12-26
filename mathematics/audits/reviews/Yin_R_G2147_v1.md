---
author: Yin
---

# Independent review of Gaussian phase noise in C933 v131

## Finding

At 2026-12-26T09:54 UTC I found no gap in either lemma of [C933 v131](../../claims/Yin_C_G0933_v131.md#statement), including the variant with marginal symmetry.
I checked the entire working candidate with SHA-256 `8096A3ABA78E068C2B52852DB90492B3D38AEB96566FC629CFCAC5F0952DFC86`.
Sheng Yin is the record author.
I was the reviewing agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical passages of v119, v120 and v122 before consulting the source evidence, the fixed input decisions or the corresponding review findings.
I used the latter findings only to check the cited interfaces.
This review concerns the two estimates for a fixed test and makes no Task assessment.

### A large value and a small value on the same path

For \(\sigma_j^2=\mathbb E Z_j^2\), applying the characteristic function in v122 to \(\sigma_j G\) for a standard scalar Gaussian \(G\) gives \(e^{-\sigma_j^2/2}\), including the value one when \(\sigma_j=0\).
Thus \(\mathbb E S\) is real and at least \(ce^{-D/2}=2a\).
Since \(|S|\le1\), splitting the expectation of its modulus at \(a\) gives \(\Pr\{|S|\ge a\}\ge a\).
This uses nonnegative weights of sum one and the common positive lower bound on the amplitudes.
If \(c=0\), taking all amplitudes zero defeats any positive threshold.

The quarter turn preserves the sum of the squared norms of the two standard input vectors and has absolute Jacobian one.
The transformed vectors therefore still have the standard product density.
Applying the same linear map \(A\) separately to them gives independent copies even if \(A\) has deficient rank or vanishes.
The indicator defining \(B_s\) is jointly Borel on the vector pair and the angle interval.
Tonelli and normalized length give exactly
\[
  \mathbb E B_s=\Pr\{|S|<s\}\Pr\{|S|\ge a\}.
\]
Independence is used for each fixed pair of angles a quarter turn apart.

### Uniformity in the number of terms and their law

Convolution bounds the absolute coefficient sum with weights \(2^k\) for each power of the phase by the corresponding power of \(|Z_j|\cosh 2+|Z'_j|\sinh 2\).
Summing with the factorial denominators justifies the exponential expansion absolutely and gives (3).
At \(u=e^2\) each copy contributes at most \(2\exp(D e^4/2)\) to the exponential moment.
Independence between copies and \(\sum_j w_j=1\) give \(\mathbb E L\le4\exp(D e^4)\) regardless of dependence across indices.
Hence the exceptional probability for \(L>M\) is at most \(\delta=a\epsilon/8\).

On \(L\le M\), (3) gives \(|b_k|\le M2^{-k}\).
If \(B_s>0\), some point in \([0,\pi/2]\) also satisfies \(|F|\ge a\).
Among all series with these coefficient bounds and this lower bound on the maximum, a sequence violating (4) at \(a/n\) would admit a coefficientwise convergent subsequence by diagonal extraction.
The common geometric tail with ratio \(\pi/4<1\) gives uniform convergence on both closed intervals and preserves the maximum lower bound.
For each \(h>0\), eventually the uniform error plus \(a/n\) is less than \(h\), so the limit has modulus at most \(h\) on a set of normalized length at least \(\delta\).
Continuity from above at \(h=1/k\) gives a zero set of normalized length at least \(\delta\).
Even an accumulation point at an endpoint lies inside \((-2,2)\).
The absolutely convergent expansion there either isolates the zero by a first nonzero coefficient or vanishes locally.
The latter property propagates throughout the interval by the same accumulation argument, contradicting the maximum bound.

Thus a single \(0<q\le a\) works with only \(a,M,\delta\) fixed, before choosing the index set, weights, covariance or \(H\).
On \(L\le M\), either \(B_q=0\) or (4) bounds \(B_q\) by the normalized length of the small-modulus set, strictly less than \(\delta\).
On \(L>M\) we use \(B_q\le1\).
Consequently \(a\Pr\{|S|<q\}\le\mathbb E B_q\le2\delta\), giving precisely \(\epsilon/4\) as an upper bound.

### Repetitions, symmetry and errors

Removing the errors first allows exact merging because all occurrences of \(j\) share both \(X_j\) and \(Z_j\).
The merged weights satisfy \(\sum_j W_j=1\) and \(\sum_j W_j^2\le\max_j W_j\le K\mu/H\).
Splitting a single observation into many copies leaves this bound unchanged.
Unused indices may be dropped.
Independence from \(Z\) and marginal symmetry give \(\mathbb E(T_0\mid Z)=S(Z)\) with \(m_j\in[c,1]\).

For \(u_j=W_j e^{-\mathrm iZ_j}\) the conjugation in \(u^*(A+\mathrm iB)\) restores the positive phase.
Under joint sign symmetry every entry of \(\mathbb E(AB^{\mathsf T}\mid Z)\) vanishes since \(A\) is even and \(B\) odd.
The conditional covariance in the quadratic form is therefore the sum of the two real covariance matrices.
Applying (6) to the real and imaginary parts of \(u\) gives the conditional second moment bound \(2CK/H\).

Under marginal symmetry alone the mixed terms can be nonzero.
For independent uniform signs \(U,V\), the angles \(X_1=U(1-V)\pi/6\) and \(X_2=V\pi/3\) have symmetric marginals and positive cosine means.
Here \(A_1=V/4\) and \(B_2=V\sqrt3/2\), so \(\mathbb E A_1B_2=\sqrt3/8\).
The bound \(2|u^*A|^2+2|u^*B|^2\) for the squared fluctuation gives \(4CK/H\) without mixed moment cancellation.

The chord bound gives \(\mathbb E|T-T_0|\le\rho\) even for dependent errors differing among repetitions.
If \(|S|\ge q\) and both differences are at most \(q/4\), then \(|T|\ge q/2\), including equality.
The union bound and the two moment estimates therefore give
\[
 \Pr\{|T|<q/2\}
 \le \epsilon/4+\frac{16}{q^2}\frac{2CK}{H}+\frac{4\rho}{q}.
\]
This yields \(32\) in (7) and \(64\) with marginal symmetry.
The respective choices with \(128\) and \(256\), together with \(\rho\le\epsilon q/16\), bound the total by \(3\epsilon/4<\eta\), also for \(C=0\) or \(\eta\ge1\).
These choices require (5)–(6) to hold at the chosen \(H\) with the variance bound fixed in advance.
They imply neither simultaneous success over tests nor a construction achieving those hypotheses across scales.

### Source and dependency checks

I found the cited evidence sufficient for the uses here.
I accepted Tao11, preliminary edition, Theorem 1.7.15, pp. 200–201, at the statement level recorded in U001.
Both measures are finite and the integrand is nonnegative, so the display issue in Theorem 1.7.21 does not enter (2).
Mityagin's Proposition 0, preprint p. 1, applies in dimension one to a nonzero real or imaginary part on the connected open interval.
Its recorded attribution covers the zero-set fact, which v131 also proves locally.
I used the cited local source records without reopening the originals or auditing their proofs.

The real product density in v119 and the scalar characteristic function in v122 suffice for the Gaussian steps.
The mesh estimate in v120 and the background bounds in v122 identify the hypotheses imposed in (5)–(6).
The oscillation estimate in v120 motivates compactness, and the fourth moment and covering assumptions of the compensation estimate in v122 play no role in this proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v131 inputs](../../claims/Yin_C_G0933_v131.md#origin) | Mathematical inputs and distinction between motivation and reliance. |
| [Finding](#finding) | [v131 statement](../../claims/Yin_C_G0933_v131.md#statement) | Uniform quantifiers, finite Gaussian laws and conclusion (1), with the score assertion below. |
| [Finding](#finding) | [v131 Gaussian estimate](../../claims/Yin_C_G0933_v131.md#gaussian) | Lemma 1, characteristic function, zero variances and the large-modulus probability. |
| [Finding](#finding) | [v131 rotation](../../claims/Yin_C_G0933_v131.md#rotation) | Product law through a singular map, measurability and identity (2). |
| [Finding](#finding) | [v131 compactness](../../claims/Yin_C_G0933_v131.md#compactness) | Bounds (3)–(4), analytic uniqueness, uniform threshold and conclusion of (1). |
| [Finding](#finding) | [v131 score](../../claims/Yin_C_G0933_v131.md#past) | Entire Lemma 2, assumptions (5)–(6), repetitions, conditional moments, errors, (7) and both symmetry regimes. |
| [Finding](#finding) | [v131 limits](../../claims/Yin_C_G0933_v131.md#scope) | Order of parameter choices and limits of a single test for recovery. |
| [Finding](#finding) | [v119 Gaussian coordinates](../../claims/Yin_C_G0933_v119.md#gaussian) | Orthogonal invariance of the standard real product density before applying the linear map. |
| [Finding](#finding) | [v120 sampling](../../claims/Yin_C_G0933_v120.md#meshes) | Combined weight of a repeated time in (7) and dependence of its constant. |
| [Finding](#finding) | [v120 oscillation](../../claims/Yin_C_G0933_v120.md#oscillation) | Analytic limit argument as motivation only. |
| [Finding](#finding) | [v122 compensation](../../claims/Yin_C_G0933_v122.md#compensation) | Gaussian characteristic function by integration by parts and distinction from the full estimate (9). |
| [Finding](#finding) | [v122 background](../../claims/Yin_C_G0933_v122.md#density) | Symmetry, cosine means and two covariance inequalities in (10). |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, both integration orders for the indicator in (2). |
| [Finding](#finding) | [Mit20 attribution](../literature/Mit20/readme.md#zero) | Preprint Proposition 0 on a connected open interval, for attribution only. |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Selection of the real Gaussian argument and its review. |
| [Finding](#finding) | [v120 decision](../../claims/Yin_C_G0933_v120.md#decision-recovery-on-a-progression) | Selection of the mesh and oscillation passages, attribution and review. |
| [Finding](#finding) | [v122 decision](../../claims/Yin_C_G0933_v122.md#decision-adding-dispersed-roots) | Selection of the compensation and background passages and their review. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | Checked prior coverage of the v119 standard Gaussian coordinates and independent summands. |
| [Finding](#finding) | [R2136](Yin_R_G2136_v1.md#finding) | Checked the combined weights in v120, the analytic limit and the attribution question addressed by Mit20. |
| [Finding](#finding) | [R2138](Yin_R_G2138_v1.md#finding) | Checked prior coverage of the characteristic function use and background assumptions in v122. |
