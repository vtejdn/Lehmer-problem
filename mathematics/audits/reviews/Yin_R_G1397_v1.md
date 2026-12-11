---
author: Yin
---

# Review of the additive energy bounds for signed binomial exponents

<a id="finding"></a>
## One occupied octave meets both quantitative bounds

At 2026-12-11T06:37 an agent for Yin independently reviewed the full statement and proof of G0147 v143.
The reviewer received the fixed claim and review assignment, took no part in developing the proof, and received no development discussion, author explanations or earlier finding about this claim.
The pointwise bound, both energy bounds and the location estimate for the selected octave follow with the stated uniformity.

The positive Fourier coefficients of \(\log|1-e(x)|\) are \(-1/(2k)\), so the divisor formula and its Möbius inverse have the stated normalization.
The least occupied frequency gives \(b_{\min S}=a_{\min S}\ne0\), hence \(H>0\).
Parseval on the probability circle gives \(\sum_{d>0}|b_d|^2=2\|G\|_2^2\).
In the inner product of the inverse rows \(n,n'\), only divisors of their gcd occur.
Writing their squares as \(\gcd(n,n')^2/k^2\) bounds the absolute sum by the claimed gcd matrix times \(\zeta(2)\).
Theorem 5 of Lewko and Radziwiłł on the \(t\) distinct dilations applies to the mean-zero sawtooth, whose pair integral is \(\gcd(n,n')^2/(12nn')\).
Using the full sum in that maximal inequality bounds the quadratic form on absolute test vectors by \(O(L^2)\), uniformly in the largest index, including small \(t\) by adjustment of the constant.
Passing from the Gram matrix to the row operator yields \(A\ll L\|G\|_2\).
For each fixed \(n\), the indices \(n/k\) used in the long part of the inverse sum are distinct.
Cauchy–Schwarz and \(\sum_{k>D}k^{-2}\le1/D\) bound this tail by \(O(W/t)\) using the forward column norms.
The endpoint estimate for \(W/t\) follows by summing the inverse bounds with cutoff \(\lceil4\zeta(2)t^2\rceil\) and absorbing the total tail into \(W/2\).
The short inverse sum costs \(O(H\log(2t))\), giving the asserted maximum coefficient bound.

The cosine tail has \(L^4\) norm \(O(K^{-1/4})\) by dual Hausdorff–Young, and dilation preserves this norm.
At \(K=(2t)^2\) the total tail is \(O(A)\).
The initial harmonic sum costs \(O(\ell\|P\|_4)\) because the coefficients are real, and orthogonality gives \(A\le\|P\|_4\).
Interpolation between \(L^1\) and \(L^4\) then gives \(\|P\|_4^4\gg A^6/(H^2\ell^4L^6)\).
The fourth moment counts the equal-sum quadruples with signed weights whose absolute values are bounded by \(M^4\).
Using \(A^2\ge t\) and \(M\ll H\ell\) gives the global estimate with denominator \(H^6\ell^8L^6\).

For the octave inequality in the cited argument, the terms \(P_j(2P_{<j}+P_j)\) in the square of any prefix have Fourier supports in intervals \([2^j,2^{j+2})\) with overlap at most two.
Parseval and Hölder give the claimed upper bound for \(\|P\|_4^2\) by a constant times \(\sum_j\|P_j\|_4^2\).
The ratios \(\|P_j\|_4^2/A_j^2\) therefore have a maximum at least a constant times \(A/(H\ell^2L^3)\), by averaging with weights \(A_j^2\).
On this same octave, squaring the ratio and using \(\|P_j\|_\infty\le\sqrt{s_j}A_j\) gives \(s_j\gg A^2/(H^2\ell^4L^6)\).
The equal-sum expansion also gives \(M^4E(S_j)\gg A_j^4 A^2/(H^2\ell^4L^6)\).
Integrality supplies \(A_j^2\ge s_j\), giving the second local bound.
As \(s_j\le t\), the energy proportion in that octave is at least a constant times \(1/(H^6\ell^8L^6)\).
For bounded \(H\) and growing \(t\), its size bound implies \(\log(1+s_j)\gg_H\log(2t)\).
The initial-frequency estimate applied through \(2^{j+1}\), enlarging the ratio to at least two if necessary, gives the stated distance from the least frequency.
Finally \(E(S)\ll t^{3-\delta}\) forces \(H^6\gg t^\delta/(\ell^8 L^6)\) and hence \(H\to\infty\).
The literature results used for the gcd matrix and the initial-frequency estimate were checked at statement and applicability depth, with their original proofs outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Energy of the support and one octave](../../claims/Yin_C_G0147_v143.md#statement) | Full quantitative conclusions and their implications for bounded logarithmic norm and growing supports. |
| [Finding](#finding) | [Restricted inverse transform](../../claims/Yin_C_G0147_v143.md#coefficients) | Gram norm over the actual indices, Fourier normalization and uniform maximum of the signed integer coordinates. |
| [Finding](#finding) | [Fourth moment and octave selection](../../claims/Yin_C_G0147_v143.md#energy) | Truncation, interpolation, weighted fourth moments, common octave, exponents and its location. |
| [Finding](#finding) | [Divisor coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Möbius inversion, mean zero, reality and the coefficient normalization. |
| [Finding](#finding) | [Endpoint weight estimate](../../claims/Yin_C_G0147_v130.md#tail) | Forward column norm and tail absorption bounding \(W/t\) at \(L^1\). |
| [Finding](#finding) | [Restricted divisor Gram estimate](../../claims/Yin_C_G0904_v227.md#integer) | Entrywise domination and operator estimate on an arbitrarily situated set of distinct positive indices. |
| [Finding](#finding) | [Spectral gcd estimate](../literature/LR17b/Yin_U001.md#lr17b-u001) | Direct specialization of Theorem 5 of the retained source to the mean-zero sawtooth and the full sum. |
| [Finding](#finding) | [Octave estimates and initial frequencies](../../claims/Yin_C_G0147_v134.md#scales) | Fourth-moment tail, bounded overlap for analytic octave pieces and application of the initial-frequency count through the chosen upper edge. |
| [Finding](#finding) | [Normalized Hausdorff–Young](../../claims/Yin_C_G0345_v637.md#limit) | Dual synthesis bound at exponent \(4/3\) for the fourth moment of the tail. |
| [Finding](#finding) | [Ordered Littlewood inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) for increasing integer frequencies and arbitrary coefficients, as used in the initial-frequency count. |
