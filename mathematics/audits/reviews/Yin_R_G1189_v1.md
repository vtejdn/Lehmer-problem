---
author: Yin
---

# Independent check of the longest zero coefficient segment at bounded first moment

On 2026-12-10T13:37 UTC a reviewer outside the development of G0916 physical version 6 independently inspected its three sections and the interfaces used from physical version 5.
The reviewer previously reviewed physical version 5 and contributed to the older circle-root construction used there.
The reviewer received the present proof for inspection without participating in its development.

<a id="finding"></a>
## The upper bound and the constructed lengths have the same two logarithmic terms

The stated upper bound holds for the real reciprocal class with a single simple positive exterior root and its inverse.
The rational construction attains both displayed terms with an additive bounded remainder in \(K\varepsilon\), with the signed-sum and angular conclusions retained for the same polynomials.

Writing \(P=\prod_\alpha(1-X/\alpha)\) at constant term one, the zero coefficient segment gives zero sums of inverse powers through \(K\) by logarithmic differentiation.
Reciprocity gives the same ordinary power sums.
On the circle the positive Fourier coefficient of the centered log is \(-1/(2n)\) times the conjugate of the reflected power sum, including multiplicities at boundary roots.
Only the term \(e^{n\varepsilon}\) is replaced by \(e^{-n\varepsilon}\), so the coefficient equals \(\sinh(n\varepsilon)/n\).
Bounding its modulus by the first moment at \(n=K\ge1\) proves (2).
For \(x=K\varepsilon\ge1\), the factor \(1-e^{-2x}\) in \(2\sinh x\) stays bounded below, giving \(e^x/x\le C_M/\varepsilon\).
Writing \(L=\log(1/\varepsilon)\), monotonicity on \(x>1\) and \(e^{2L}/(2L)>C_M e^L\) for large \(L\) first give \(x\le2L\).
Taking logarithms in the original inequality then gives \(x\le L+\log L+O_M(1)\), while \(x<1\) satisfies the same bound directly.

With probability circle measure, multiplication of the Poisson kernel by \(\cos(Kt)\) averages its two coefficient translates.
For \(0\le n\le K\), multiplication by \(e^{Ks}\) gives \((e^{ns}+e^{-ns})/2\), and subtraction of the original coefficient leaves \(\sinh(ns)\).
This includes zero mean and the index \(K\).
The kernel norm bound \(e^{Ks}+1\) is integrable on \((0,\eta)\), so the integral exists in \(L^1\) and its low coefficients are \((\cosh(n\eta)-1)/n\).
The integrable centered circle logarithm supplies exactly the missing \(1/n\).
The mean-one Fejér kernels have coefficients \((1-|n|/N)_+\), so \(2\mathcal F_{2K}-\mathcal F_K\) has multiplier one through \(|n|=K\) and zero from \(|n|=2K\), inclusive at both ends.
Its norm is at most three by positivity of the component kernels.
Convolving with \(J-b_N\) gives a real even polynomial and costs at most \(3(\|J\|_1+\|b_N\|_1)\), retaining the high coefficients of the spike polynomial exactly.

For \(\eta=e^{-j}\), the chosen integer \(K\) gives \(K\eta=L+\log L+O(\eta)\).
In particular \(e^{K\eta}/K\) is uniformly bounded since \(e^L=1/\eta\), so the first-moment constant is independent of the stage and all the finite budgets.
The composite modulus and test primes may be increased after \(K\) has been chosen, including the lower bound needed to make the first Fourier coefficient divided by a test prime negligible.
All \(a\ell\) and \(a k_0\) used at the stage are then above \(2K\).
The old root realization uses the low coefficients only to match the Taylor series of the inverse positive radial pair through \(K\), and the bounded first moment and selected high coefficients give the same error margins as before.
The truncation and phase degrees can be increased after fixing the finite frequency set and the new trigonometric polynomial.
The power-of-two total degree can therefore exceed \(2K+2\), leaving at least one free reflected pair and a free central entry.
Their congruences still give even noncentral entries and a central entry zero modulo four, so the shift is Eisenstein at two.
A free numerator prime to three ensures that the common denominator \(3^e\), \(e\ge1\), contributes at least \(\log3\) to the primitive integral measure.
The required approximation can be arbitrarily fine within these congruences.
Simple reciprocal root stability and the singleton exterior power fiber preserve the root configuration and the degree of every positive power.
The prime-row and joint orbit proofs use the surviving high-frequency list, uniform first moments and the same budgets on earlier stages, so signed cyclotomic corrections and the periodic terms retain their original quantifiers.

Finally \(K|\varepsilon_j-\eta|<1/j\) and \(|\varepsilon_j/\eta-1|<1/(jK\eta)\to0\).
Consequently both \(\log(1/\varepsilon_j)-L\) and \(\log\log(1/\varepsilon_j)-\log L\) tend to zero.
This proves (1) for the actual monic measures while retaining the positive integral normalization cost.
The argument gives an \(O(1)\) remainder in the scaled length and makes no determination of an optimal additive constant.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sharp coefficient length](../../claims/Yin_C_G0916_v6.md#length) | Exact reflected Fourier coefficient, inversion of the exponential estimate, and both leading terms in the actual measure. |
| [Finding](#finding) | [Low coefficient extension](../../claims/Yin_C_G0916_v6.md#extension) | Endpoint harmonics, Bochner integral, logarithmic base term, multiplier support and absolute first-moment cost. |
| [Finding](#finding) | [Simultaneous realization](../../claims/Yin_C_G0916_v6.md#realization) | Stage parameters, high frequencies, degree and congruence freedom, closeness of the actual measure and retained orbit estimates. |
| [Finding](#finding) | [Rational orbit conclusions](../../claims/Yin_C_G0916_v5.md#model) | Quantifiers for signed coefficients, budget, periodic terms, angular comparison and primitive normalization. |
| [Finding](#finding) | [Test frequencies](../../claims/Yin_C_G0916_v5.md#frequencies) | Spike norm, free choice of modulus and primes, and all frequencies requiring preservation. |
| [Finding](#finding) | [Earlier realization](../../claims/Yin_C_G0916_v5.md#realization) | Taylor interpolation, high-degree phase, reciprocal stability, Eisenstein congruences and the primitive denominator. |
| [Finding](#finding) | [Prime tests](../../claims/Yin_C_G0916_v5.md#rows) | Annihilation of signed corrections modulo half-integers and deletion of the periodic profile primes. |
| [Finding](#finding) | [Power and angle estimates](../../claims/Yin_C_G0916_v5.md#orbit) | Error margins, earlier-stage controls and the composite frequency for angular matching. |
