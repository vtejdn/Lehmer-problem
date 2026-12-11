---
author: Yin
---

# Independent review of short combinations of genuine Salem doubling traces

At 2026-12-11T03:48 UTC a reviewer for Yin checked the three sections of the fixed G0147 v117 candidate and their cited interfaces.
The reviewer had no role in developing this proof and used the fixed candidate and its mathematical dependencies without consulting development dialogue, an explanation from the author or another review of this candidate.

<a id="finding"></a>
## Uniformity in the frequency, filter and prime scale

I find the three stated conclusions valid with fixed \(u,v,\sigma,K,r\) and the additional dependence on \(\eta\) for the logarithmic and angular consequences.
The positive logarithmic weight of primes with small genuine dyadic norm remains a hypothesis throughout.

For a Salem root of modulus \(\lambda\), reflection changes its \(mpk\)-th power contribution by \(e^{ky}-e^{-ky}\), where \(y=mp\log\lambda\).
The interior partner and the circle roots require no reflection.
Subtracting the corrections at powers \(2mp\) and \(mp\) gives exactly \(D_k(y)\).
Conjugation invariance makes the reflected signed trace equal to \(-2k\) times the positive Fourier coefficient of the centered real logarithm, including its integrable circle zeros and poles.
The bound \(2kK\) uses only this coefficient estimate, which holds at every positive frequency.
In particular the restriction on the indices of the separate interpolation theorem in v103 does not enter here.
The genuine dyadic norm comparison in v95 applies since the unique conjugate of maximum modulus ensures Salem powers preserve degree.
Its stronger bound \(Y_k\le2L_k-2k\mu+\log2\) implies the version used in the hypothesis.

I checked the normalization of the filter by its nonzero height \(H\).
The coefficient sphere of real filters of fixed length is compact and any convergent subsequence has a nonzero limit polynomial.
Its zero set on \([e^{2u},e^{2v}]\) is finite, giving a small-sublevel length uniformly over filters.
The equations \(A=\pm\tau\) bound the number of components independently of \(a,H,n,x\), including the separate constant case.
Differentiating the dominant \(\sum a_j e^{2(n+j)y}\) contributes \(A(e^{2y})+O_{r,v}(1/n)\) after division by \(2nH e^{2ny}\); the remaining three exponentials contribute \(O_{r,u,v}(e^{-nu})\).
After fixing the sublevel threshold and then \(n_0\), a component outside the sublevel has slope of constant sign with absolute value at least \(nH\tau e^{2nu}\).
The band allowed by the Fourier errors has width at most \(4K(r+1)(n+r)H\) in value.
Its inverse image there has length \(O_{r,u,v}(K e^{-2nu}/\tau)\), including a possible singleton for \(K=0\).
This establishes the uniform cover for each real level with a bounded number of intervals of total length at most \(\sigma/4\).

At modulus one the inspected prime-number theorem supplies \(\psi(t)=t+o(t)\).
Deleting higher prime powers costs \(O(\sqrt t\log^2(2t))\), and \(u>0\) permits a common \(o(x)\) error at all endpoints in \([ux,vx]\).
Even if the intervals move with the level, filter and frequency, their bounded number costs only \(o(x)\) in total, including individual endpoint primes.
Thus the level of the original integer \(V\) excludes at least \(\sigma x/2\) weight from equality.
Frobenius in the splitting-field integers and contraction of the ideal \(p\) to \(\mathbb Z\) give \(V_p\equiv V\bmod p\) for every selected prime, including \(p\mid m\).
Each unequal integer \(V_p\) is bounded by \(C_1H e^{2vn}\); the distinct corresponding primes divide the product over all permissible integer values except \(V\).
Taking its logarithm gives (1) with constants independent of \(m,n,H,x\).
When \(B\le x^{1-\eta}\), the additive polynomial term in (1) is absorbed because \(x/B\ge x^\eta\), proving (2) even for filters and frequencies that vary with \(x\).
The proof of (1) uses level separation at the prescribed frequency rather than selecting a first discrepancy index.

The two positive real directions contribute zero to the difference of angular power sums.
Their actual contribution gives \(2(\cosh(2k/x)-\cosh(k/x))\) after taking the \(m\)-th power, with all circle directions cancelling in the comparison.
Summation over the filter gives the stated quadratic Taylor error with its exponential remainder.
Since \(H\ge1\), the range of (2) gives \(n=O_v(\log x)\) and \(H\le x^{1-\eta}\), hence the angular error is \(o(1)\) uniformly.
The resulting exponential lower bound concerns the absolute unnormalized moment; its probability normalization divides that absolute bound by the degree.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Filtered traces](../../claims/Yin_C_G0147_v117.md#traces) | Genuine prime-output assumption, constants, every nonzero bounded-length integer filter, unrestricted large frequency in (1), and the range of (2). |
| [Finding](#finding) | [Prime levels](../../claims/Yin_C_G0147_v117.md#levels) | Exterior defect, derivative and sublevel estimates, bounded-interval PNT, Frobenius and the punctured integer product. |
| [Finding](#finding) | [Original angle moments](../../claims/Yin_C_G0147_v117.md#angles) | Exact radial correction, simultaneous Taylor bound and degree normalization. |
| [Finding](#finding) | [Dyadic rate comparison](../../claims/Yin_C_G0147_v95.md#conditioned) | Genuine reciprocal row and the bound on its centered logarithmic norm from its dyadic rate. |
| [Finding](#finding) | [Reflected traces](../../claims/Yin_C_G0147_v103.md#rank) | Individual Fourier identity for every positive index, with multiplicities and boundary roots or poles. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Previously inspected theorem at modulus one and conversion from prime powers to primes; statement-level use. |
| [Finding](#finding) | [Earlier prime-product argument](../../claims/Yin_C_G0147_v102.md#discrepancy) | Comparison with the earlier existential common first discrepancy and boundary-norm conclusion. |
| [Finding](#finding) | [Original angular measure](../../claims/Yin_C_G0147_v51.md#variation) | Unnormalized signed doubled-minus-original counting measure, with angle multiplicities. |
