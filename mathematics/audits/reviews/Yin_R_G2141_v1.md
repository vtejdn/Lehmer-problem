---
author: Yin
---

# Independent review of Gaussian recovery with variable retained rows in C933 v125

## Finding

At 2026-12-26T09:19 UTC I found no mathematical gap in [C933 v125](../../claims/Yin_C_G0933_v125.md#statement).
The construction proves (1) with the same density for every admissible selection.
The partition consequence and the stated asymptotic estimate follow.
I checked the entire working candidate, lines 1–189, 9,847 bytes, SHA-256 `DC7EC0A6D045A9D73A3E5587790D5D84DDD10CEAC6533D2CE7C9E1791350B147`.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, scope, requested checks, original objective and startup facts.
I formed my initial findings from v125, the density formula in v119 and the product integration statements in Tao11 U001 before comparing the selected v119 decision, the relevant R2135 evidence and the source inspection limits.
I used no development dialogue, author defense or alternative argument from another candidate.
The references in the origin section motivate the question and supply no premise of (1).

### Gaussian laws and conditioning

The density in v119 uses real orthonormal coordinates.
Substituting \(r=1/2\), precision matrix \(C^{-1}\) and center zero in v66 gives the factor \((2\pi)^{-k/2}(\det C)^{-1/2}\) in dimension \(k\).
The change of variables by \(C^{1/2}\) verifies normalization and covariance.
I matched the first 31,369 bytes of v119 to the digest recorded in R2135 and checked its bindings for this convention.
No root hypothesis from v119 enters the calculation.

Write \(K=AQ^{-1/2}\) with the stated zero extension.
On a right singular vector with singular value \(s>0\), \(K\) has multiplier \(\sqrt{1+s^2}\) into the matching left direction.
On \(\ker A=\ker Q\) it vanishes.
Consequently \(KQ^{1/2}=A\) and \(KHK^*=\Pi\).
The two independent noises \(KH^{1/2}G\) and \((I-\Pi)G'\) have covariances \(\Pi\) and \(I-\Pi\) and are jointly independent of \((U,X)\).
This proves (2) by adding \(AU\), including for deficient rank and zero rows.
The marginal of \(W\) is standard since \(Q+H=I\), and \(H\) is positive definite even when \(Q\) is singular.
All conditional integrations can be taken over the independent Gaussian factors with \((U,X)\) fixed, so arbitrary dependence of \(X\) on \(U\) is allowed.

### The list density and its logarithm

For fixed \(S,z\) and \(p=P_SZ(w,G')\), expansion gives
\[
 \log r_{S,z}(Z(w,G'))=
 \tfrac12\log\det C_S-\tfrac12 p^*(I-C_S^{-1})p
 +\langle p,z\rangle-\tfrac12\|z\|^2 .
\]
Since \(C_S\succeq I\), the exponential is bounded for fixed \(w,z\) by a constant times \(\exp(\|z\|\|G'\|)\), integrable by Gaussian decay.
The integrand is positive and Borel on each of the finitely many parameter spaces.
I accept Tao11, preliminary edition, Theorem 1.7.15, pp. 200–201, at the statement scope recorded in U001.
The Euclidean and Gaussian measures are sigma-finite, and section integration gives measurability in \(w,z\) and permits both orders for nonnegative functions.
Splitting integrable logarithms into their two parts also suffices, so the repeated order in Theorem 1.7.21(iii) is immaterial.
I used the recorded source inspection without reopening the original or auditing the source proof.

If \(w\) is a fresh standard Gaussian independent of \(G'\), then \(p\) has density \(\varphi_{C_S}\).
It cancels the denominator and leaves the integral of a translated standard density, equal to one.
This calculation fixes the entry throughout.
For \(S=\varnothing\) the ratio is one.
Averaging over the measurable finite list therefore gives a measurable positive density using only \(A\) and that list.
Every selected entry has weight at least \(1/L\), even with repetitions.
For fixed \(W,S,z\) the displayed logarithm is quadratic in \(G'\), so Jensen's inequality over \(G'\) gives (3) pointwise.

Given \((U,X)\), the entry is fixed and \(P_SZ\) has mean \(BU\) and identity covariance.
The conditional means of the numerator and denominator quadratic forms are \(|S|+\|BU-z\|^2\) and \(\operatorname{tr}C_S^{-1}+U^*D_SU\).
Adding \(\tfrac12\log\det C_S\) to half their difference (second minus first) gives (4) because \(\operatorname{tr}D_S=\operatorname{tr}(C_S^{-1}(C_S-I))\).
Both expectations are finite after averaging, by the assumed error bound and \(U^*D_SU\le\|A\|^2\|U\|^2\).
The finitely many log determinants are bounded, so (3) controls the negative part of the score.
For the positive part, integrating \(\log^+(q/h_U)\) against \(h_U\) with \(Y\) fixed by \((U,X)\) costs at most \(\int q(w\mid Y)\,dw=1\).
Also \(\log(h_U(W)/\varphi_I(W))=D+(\|W\|^2-\|G\|^2)/2\) is integrable.
No moment bound on unselected entries is needed.

### Row weights and adaptive choice

For \(F=I+AA^*\), \(\log F\succeq0\) and \(\operatorname{tr}\log F=\log\det(I+A^*A)=2D\) by the nonzero singular values.
The compression \(P_SFP_S^*=C_S\) has an orthonormal eigenbasis whose zero extensions \(v\) satisfy \(\log(v^*Fv)\ge v^*(\log F)v\) by scalar concavity with squared spectral coordinates as weights.
Summing gives (5) with the diagonal of the matrix logarithm.
This pointwise inequality yields \(D-B_{\rm miss}\) in expectation for any allowed selection.

For each fixed set the eigenvalues \(\lambda=x/(1+x)\) of \(D_S\) satisfy \(\lambda^2\le\lambda\le\log(1+x)\), the last inequality by differentiation.
The determinant comparison follows by conjugating \(I+B^*B\preceq I+A^*A\) by \(H^{1/2}\).
Thus \(\sum\lambda^2\le 2D\).
In a fixed eigenbasis, each independent standard normal coordinate contributes \(e^{t\lambda}/\sqrt{1+2t\lambda}\) to the moment generating function of \(T_S\).
Its logarithm is at most \(t^2\lambda^2\) for every \(t>0\).
The pointwise maximum over the fixed global family followed by the sum of exponentials gives
\[
 \tfrac12\mathbb E T_S\le \frac{\log M}{2t}+Dt .
\]
The infimum is \(\sqrt{2D\log M}\).
Since (4) contains \(-T_S/2\), averaging (3) and applying (5) leaves exactly this loss alongside \(\log L\), \(B_{\rm miss}\) and \(E_{\rm app}/2\) in (1).
For \(M=1\) take \(t\downarrow0\), and for \(D=0\) one has \(A=0\), every \(T_S=0\) and \(q=\varphi_I\).

As a check on the selection step, in dimension one take \(A=1\) and a constant list with the zero estimate on the full set and the empty option.
Retain the row precisely when \(|U|\le1\).
Then \(T_S=(1-U^2)\mathbf1_{\{|U|\le1\}}/2\) has strictly positive mean.
The exponential estimate uses the unconditional Gaussian law only for fixed sets and hence avoids assuming centering after selection.

### Partition and limits

The list offers every combination including omission before the selector tests accuracy.
A first acceptable entry on each piece can be chosen measurably by finite comparisons.
There are at most \(2^m\) row sets and \((l+1)^m\) entries.
Summing the nonnegative \(b_j\) times the omission probability of the corresponding piece gives \(B_{\rm miss}\le\eta D\) without independence.
The retained squared errors add on disjoint coordinates.
When \(D\to\infty\) and \(\eta=o(1)\), at least one candidate must be possible eventually, so \(l\ge1\).
Thus the assumption \(m\log(l+1)=o(D)\) controls both \(\log L\) and \(\log M\le m\log 2\).
In particular \(\sqrt{2D\log M}=o(D)\), and \(E_{\rm app}=o(D)\) gives the claimed \(D-o(D)\) lower bound.
The estimate needs no lower bound on the positive spectrum of \(Q\).
An application still has to produce the lists, identify the normalized rows and verify the joint noise independence.
Existence of integral lifts remains outside the estimate.
This is an intermediate proof review only, with no Claim assessment or Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v125.md#origin) | Distinction between the motivating recurrence and the finite model. |
| [Finding](#finding) | [Finite estimate](../../claims/Yin_C_G0933_v125.md#statement) | All quantifiers, side information, fixed family, common density, constants in (1), degeneracies and partition consequence. |
| [Finding](#finding) | [Gaussian construction](../../claims/Yin_C_G0933_v125.md#design) | Singular directions, conditional and marginal laws (2), measurable normalized mixture, (3)–(4) and both parts of the logarithm. |
| [Finding](#finding) | [Retained weight](../../claims/Yin_C_G0933_v125.md#weights) | Compression, direction of (5), trace on the selected rows and expectation. |
| [Finding](#finding) | [Adaptive choice](../../claims/Yin_C_G0933_v125.md#selection) | Spectral and exponential bounds, maximum over the global family, optimization, endpoints, assembly of (1) and partition count. |
| [Finding](#finding) | [List precision](../../claims/Yin_C_G0933_v125.md#scope) | Asymptotic losses, singular value uniformity and limits on application. |
| [Finding](#finding) | [Real Gaussian density](../../claims/Yin_C_G0933_v119.md#gaussian) | Lines 118–132, real orthonormal Lebesgue measure, covariance and determinant normalization only. |
| [Finding](#finding) | [Gaussian normalization in v66](../../claims/Yin_C_G0933_v66.md#proof) | Lines 109–114, change of variables underlying the v119 formula at zero center and r equal to one half. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, pp. 200–201, nonnegative section integrals and both orders. Theorem 1.7.21(iii) is unnecessary. |
| [Finding](#finding) | [Selected v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Identification of the Gaussian argument, normalization input and applicable review. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | Reviewed v119 prefix, relationship and bindings for real Gaussian coordinates, v66 normalization and Tao11 at statement scope. |
