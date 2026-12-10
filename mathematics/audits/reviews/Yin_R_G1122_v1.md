---
author: Yin
---

# Independent review of the finite signed trace test

<a id="finding"></a>
## The finite-band calculation

At 2026-12-10T08:08 UTC an independent agent for Yin examined all four mathematical sections of [the fixed claim](../../claims/Yin_C_G0909_v1.md#finite-band).
The reviewer received the fixed argument and its cited sources, took no part in its development, and received no development dialogue or prior finding about this claim.
The finite-band inequality, its consequences for small measure, and the torsion equality cases hold as stated.

Writing \(a=r^N\), convolution gives the \(k\)-th complex coefficient of \(Q_{r,N}\) with numerator \((1+a^2)r^{|k|}-a(r^{|k-N|}+r^{|k+N|})\) and denominator \((1+a)^2\).
The numerator vanishes for \(|k|\ge N\), reduces to \(r^{|k|}-r^{2N-|k|}\) for \(0<|k|<N\), and equals \(1-a^2\) for \(k=0\).
The identity \(2r\,\partial_r\log|1-re^{it}|=1-P_r(t)\) fixes the sign.
The constant of the integrated majorant is \(\int_0^1r^{N-1}/(1+r^N)\,dr=(\log2)/N\), and the coefficients at \(k,-k\) together yield \(-w_{k,N}\cos kt\), with \(0<w_{k,N}<1/k\).
All integrals are finite away from the single logarithmic boundary singularity, where the upper inequality holds directly.
Equality at the \(N\) roots of \(z^N=-1\) forces the lower bound on the mean of any majorant by exact quadrature and \(\prod(1-z)=2\) over the nodes.
The Poisson integral of the integrable boundary logarithm gives \(\log|1-z|\) in the open disk, as its Fourier coefficients also show.
The periodic extremal result and its mean agree with Theorem 1.5, equations (1.47)–(1.50), of Carneiro and Vaaler after replacing their degree by \(N-1\).
The source comparison concerns the theorem statement and normalization. [Carneiro and Vaaler, arXiv:0809.4050v1, p. 9](https://arxiv.org/pdf/0809.4050#page=9)

For radii \(R,S\) on the same side of one, reflection gives \(\delta=|u-v|\) and \(|1-u\bar v|^2-\delta^2=(1-|u|^2)(1-|v|^2)\ge0\).
For \(R\ge1\ge S\), the square of each side is \(1+(S/R)^2-2(S/R)\cos(\arg z-\arg w)\), and symmetry gives the reverse ordering.
The companion matrix \(A\) gives \(P(A^p)\equiv P(A)^p=0\bmod p\), so its determinant is a multiple of \(p^d\).
A coincidence \(\alpha_i^p=\alpha_j\) would give \(\alpha_i^{p^h}=\alpha_i\) by iterating a Galois automorphism of order \(h\) that takes \(\alpha_i\) to \(\alpha_j\).
Thus every normalized log distance is finite.
The determinant uses all ordered pairs, including every repeated powered root.
Their normalizing factors subtract \((p+1)dm\) from \(\log|D_p|\).
Since reflection commutes with powering, summation gives \(d^2(\log2)/N-dT_{p,N}\) as an upper bound on this normalized logarithm, proving (1).

With \(p=2,N=2d\), (1) gives \(T_{2,2d}\le3m-(\log2)/2\), including the asserted limit superior and the lower bound on \(\liminf m\) under the stated lower bound on \(\liminf T_{2,2d}\).
Conjugate pairing makes the moments real.
Once \(3m<(\log 2)/2\), the largest \(-b_kb_{2k}\) is positive and at least \(d((\log2)/2-3m)/\sum_{k<2d}w_{k,2d}\).
The harmonic upper bound \(1+\log(2d)\) on that denominator yields (3).
For \(d=2^r\) the control polynomial is \(\Phi_{2d}\), \(P(\alpha_i^2)=2\), and \((\alpha_i^2/\alpha_j)^d=-1\).
Odd multiples of \(d\) retain every ratio among the equality nodes, giving exactly the signed sums stated, including zero at \(N=d\) where the first \(d-1\) moments vanish.
Each exterior root contributes exactly \(2\sinh(k\log|\alpha_i|)e^{ik\arg\alpha_i}\) to the difference between the ordinary and reflected traces.
For a positive Salem number the single exterior root therefore gives the claimed correction, whose size at \(k\) proportional to \(d\) depends on \(dm\).

The [earlier damped-root estimate](../../claims/Yin_C_G0004_v1.md#growing-band-resultant-localization) controls a different sum with pair-dependent damping and a coefficient-size hypothesis for its growing-band conclusion.
The [distance-count estimate](../../claims/Yin_C_G0905_v1.md#certificate) uses the same ordered pairs and bounds the loss below a distance cutoff.
Both comparisons have the stated scopes.
The unrestricted lower bound on signed correlations needed for a Lehmer gap remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite-band criterion](../../claims/Yin_C_G0909_v1.md#finite-band) | The full statement, sign and limit directions, and the individual opposite-sign estimate. |
| [Finding](#finding) | [Logarithmic majorant](../../claims/Yin_C_G0909_v1.md#majorant) | Coefficients, constant, disk inequality, equality nodes, and optimal mean. |
| [Finding](#finding) | [Resultant transfer](../../claims/Yin_C_G0909_v1.md#transfer) | Reflection, multiplicities, arithmetic floor and ordered-pair summation. |
| [Finding](#finding) | [Torsion controls and traces](../../claims/Yin_C_G0909_v1.md#threshold) | Exact controls for odd multiples of the degree and conversion to integer traces. |
| [Finding](#finding) | [Prime resultant](../../claims/Yin_C_G0217_v2.md#statement) | Noncoincidence and divisibility with all powered multiplicities. |
