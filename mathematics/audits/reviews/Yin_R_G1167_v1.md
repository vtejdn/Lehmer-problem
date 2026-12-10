---
author: Yin
---

# Review of the trace-prefix and discriminant upper bound

At 2026-12-10T12:05 UTC an agent outside the development of \(G0910\), physical version 4, independently checked its four sections and its three cited interfaces.
The reviewer had previously reviewed the first-disagreement result in physical version 3.

<a id="finding"></a>
## The low modes, discriminant tail and applicable power range

The asserted upper bound holds for the two monic squarefree reciprocal integer polynomials under the stated prefix and house bounds.
The constant \(K_C\) is uniform in the degrees, trace lengths and inputs for the single fixed cutoff function.
Neither a nonzero mutual resultant nor disjoint root lists are needed.

### Equality on the inner circle

Reciprocity and constant coefficient one make the inverse-root list equal to the root list with multiplicities.
Thus the smallest root modulus is \(e^{-b_T}\ge e^{-C/N}>\rho\), where \(\rho=e^{-(C+1)/N}\).
Taylor expansion of \(\sum_\alpha\log(1-z/\alpha)\), with zero constant term, gives the positive Fourier coefficient \(-\rho^n\sum_\alpha\alpha^{-n}/(2n)\) of its real part.
The assumed common traces give equality through positive index \(N\), real-valuedness gives the negative indices, and the inner-circle means are both zero.

For \(|\alpha|<1\), Poisson extension of the boundary logarithm of \(z-\alpha\) gives \(\log|1-\bar\alpha z|\).
Its excess over \(\log|z-\alpha|\) is nonnegative since the difference of the squared moduli is \((1-|z|^2)(1-|\alpha|^2)\).
For an exterior or boundary root the Poisson extension reproduces the inner logarithm, with the boundary-root identity following from its integrable Fourier series.
The convolution preserves the boundary mean, so the nonnegative excess \(J_T\) has \(L^1\) norm exactly \(\mu_T\).

Multiplication of the Poisson coefficients by \(\chi(n/N)e^{(C+1)|n|/N}\) recovers \(\chi(n/N)\) times the boundary coefficients.
The corresponding transform of the inner logarithm difference is zero by the trace prefix.
For the multiplier kernel, sampling the compactly supported function \(k_C\) bounds its absolute coefficient sum by \(O_C(N)\).
Its derivative has bounded variation even at zero, so the absolute second-difference sum is \(O_C(N^{-1})\) by integrating derivative differences over consecutive mesh intervals.
Twice taking differences of the series gives the bound \(O_C((N|t|^2)^{-1})\) on \(0<|t|\le\pi\).
Splitting the integral at \(1/N\) bounds its circle \(L^1\) norm uniformly, which gives the stated estimate for \(\|U_N(u_F-u_G)\|_1\).

### Discriminant and summation constants

For \(w_i=\alpha_i/\max(1,|\alpha_i|)^2\), the \(n\)-th positive Fourier coefficient of the boundary log is \(-\overline{\sum_i w_i^n}/(2n)\).
The formula follows factor by factor, including by \(L^2\) convergence for roots on the circle.
For roots on the same side, reflecting the exterior pair if necessary gives \(|\alpha_i-\alpha_j|/(a_i a_j)=|w_i-w_j|\le|1-w_i\bar w_j|\).
For a mixed pair the normalized distance equals \(|1-w_i\bar w_j|\).
These identities agree at the boundary.
For \(0<R<1\), the square identity in the claim gives \(|1-Rw_i\bar w_j|\ge\sqrt R\,|1-w_i\bar w_j|\), and the diagonal factors are at least \(1-R\).
The \(d(d-1)\) ordered off-diagonal differences multiply in modulus to \(|\operatorname{disc}T|\).
Each \(a_i\) occurs \(2(d-1)\) times in their denominators, and \(\sum_i\log a_i=\mu_T\).
Taking negative logs and expanding the absolutely convergent series therefore gives the claimed upper bound for \(\sum R^n|S_n|^2/n\), with the final term \(d(d-1)\log(1/R)/2\).

For \(L\le n<2L\), \(R=e^{-1/L}\) gives \(R^n\ge e^{-2}\), \(1/n\le1/L\) and \((1-R)^{-1}\le1+L\le2L\).
In the resulting block inequality put \(A=2(d-1)\mu_T-\log|\operatorname{disc}T|\).
Summing over \(L=2^jM\) gives \(2[d\log(4M)+A]/M\) from the logarithmic and constant terms, since \(\sum 2^{-j}=\sum j2^{-j}=2\) for \(j\ge0\).
The remaining sum is \(2d(d-1)/(3M^2)\) since \(\sum 4^{-j}=4/3\).
The factor \(e^2\) multiplies both sums, giving \(2e^2D_T(M)\) and in particular \(D_T(M)\ge0\).
The complementary multiplier vanishes through \(\lfloor N/2\rfloor\) and has modulus at most one everywhere.
Parseval contributes \(2/(2n)^2=1/(2n^2)\) from each positive index together with its negative.
This gives \(e\sqrt{D_T(M)}\) as the tail norm bound, valid also at \(M=1\).
The pointwise maximum identity and \(\|h\|_1\le\|h\|_2\) now yield both coefficients of the asserted bound for \(H\).

### Degree-scale specialization

When \(\eta d\le N\le d\), one has \(d/M\le3/\eta\) and \(\log(4M)\le\log d+\log2\).
For \(\mu_T\le v\) these bounds imply
\[
 D_T(M)\le (3/\eta)\bigl((\log d-d^{-1}\log|\operatorname{disc}T|)_++\log2+2v\bigr)+3/\eta^2 .
\]
This proves the stated uniform estimate when both discriminants meet the threshold, and squarefreeness and integrality give the weaker estimate through \(|\operatorname{disc}T|\ge1\).
Shared roots of \(F\) and \(G\) never enter either separate discriminant.

In the last application \(b_G=pa\log\operatorname{house}(P)\) for the full powered root list.
For the noncyclotomic irreducible seed with \(d>1\), the cited house inequality gives \(N b_G\ge\eta pa\log2/4\).
Consequently \(N b_G\le C\) bounds \(a\) by \(4C/(\eta p\log2)\) at degree scale.
Retention of degree makes the power polynomials squarefree, and the earlier first-unequal-trace criterion can supply agreement only before its first mismatch.
The general inequality remains conditional on \(N\max(b_F,b_G)\le C\) also when \(N=o(d)\), with the unreduced degree losses in \(D_T(M)\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0910_v4.md#upper) | Exact hypotheses, both coefficients and independence of \(K_C\) from \(N,d\). |
| [Finding](#finding) | [Low modes](../../claims/Yin_C_G0910_v4.md#low) | Taylor and Poisson formulas, positivity, boundary roots and uniform kernel norm. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_G0910_v4.md#tail) | Reflection of all root pairs, ordered discriminant product, dyadic constants and Parseval. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G0910_v4.md#range) | Degree-scale loss, two discriminant regimes, house restriction and sublinear prefixes. |
| [Finding](#finding) | [Disk reflection](../../claims/Yin_C_G0345_v280.md#reflection) | Modulus comparison for reflected roots in the closed disk. |
| [Finding](#finding) | [First mismatch](../../claims/Yin_C_G0910_v3.md#cutoff) | Previously reviewed conditional criterion for a common prefix. |
| [Finding](#finding) | [Dimitrov house bound](../literature/Smy08/Yin_U001.md#smy08-house) | Statement for irreducible noncyclotomic seeds of degree greater than one and its numerical constant. |
