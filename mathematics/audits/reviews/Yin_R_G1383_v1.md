---
author: Yin
---

# Independent review of Fourier bounds for cyclotomic quotients

At 2026-12-11T05:00 UTC a reviewer for Yin independently examined all five sections of the fixed G0147 v130 candidate.
The reviewer had previously checked the specialization in v129 and received the v130 proof separately from its development.

<a id="finding"></a>
## Divisor tails, valuation-layer transforms and the fixed-window test

I find (1)–(8) valid with the stated exponents, norm conventions and uniformity.
The endpoint criteria exclude the proposed divergent numerator traces when the corresponding additional hypothesis holds.
The bound on the quotient \(L^1\) norm alone remains an open case of this argument.

Taking the real part of the radial logarithm puts the coefficient \(-1/(2j)\) at each positive frequency \(j\).
For \(f(nx)\) the resulting sequence after multiplication by \(-2\) has value \(1/k\) at \(j=nk\) and vanishes elsewhere.
This yields the convolution in (2), and its inverse follows from \(\sum_{k\mid m}\mu(k)=\mathbf1_{m=1}\).
It also proves uniqueness of the binomial coordinates, with \(A=B=1\) when all coordinates vanish by monicity and coprimality.
Hausdorff–Young in probability normalization gives \(\|b\|_q\le2H\).
For \(k\le t\), distinctness of the quotients of the selected multiples of \(k\) costs at most \(t^{1-1/q}\) by Hölder.
For fixed \(n\), the quotients \(n/k\) are likewise distinct as \(k\mid n\) ranges above \(t\).
The other Hölder factor is bounded by \((t^{1-p_0}/(p_0-1))^{1/p_0}\).
Summing gives the first inequality in (1).
Integrality yields \(t\le W\), and applying \(\log(2y)\ll\sqrt y\) once to \(y=t^{1/q}\) before resubstitution gives the second, with constants depending on \(p_0\).

For (3), each individual coordinate has positive-frequency \(\ell^2\) norm \(\sqrt{\zeta(2)}|a_n|\), so the unrestricted norm of \(b\) is at most \(\sqrt{\zeta(2)}W\).
With \(D=\lceil4\zeta(2)t^2\rceil\), the inverse sum over \(k>D\) costs at most \(t\|b\|_2/\sqrt D\le W/2\), including all multiplicities.
Writing \(H_D=\sum_{k\le D}1/k\), the other part gives the explicit estimate
\[
 \frac{W}{t}\le4 H_D
       \left(\sqrt{\frac{M H_1}{t}}+E_G(M)\right).
\]
Here the bounded restriction of \(G\) has squared \(L^2\) norm at most \(MH_1\), and Parseval gives the same upper bound for the sum of squared coefficients on any set of frequencies.
The tail restriction contributes at most \(E_G(M)\) per frequency.
The factor four includes both the conversion from \(\widehat G\) to \(b\) and absorption of the long sum.
Using \(H_1\) per frequency directly gives \(W/t\le4H_D H_1\).
Since \(H_D=2\log t+O(1)\), at \(M=t^\alpha\) these estimates even give the lower bound \(1/8\) for the liminf in (4) when \(H_1\) stays bounded.
Condition (5) contradicts this lower bound along any sequence with \(t\to\infty\), and then the second estimate bounds \(W\).
The logarithmic-moment example follows by integration in \(u=\log(1/x)\), which gives \(e^{-\sqrt u}\) times at most a fixed power of \(u\) in the \(L^1\) moment and \(e^{(p-1)u-p\sqrt u}\) in the \(p\)-th moment.

The filter \(I-D_p/p\) removes exactly the nonzero frequencies divisible by \(p\) from the Fourier series of \(f\).
Parseval on both signs gives \(\|\psi\|_2^2=\zeta(2)\prod_{p\in\mathcal P}(1-p^{-2})/2\ge1/2\).
The dilation norms on \(L^1,L^4\) equal one.
The support of \(\psi(nx)\) in each selected prime coordinate is the single valuation \(v_p(n)\), so injectivity gives the exact orthogonal \(L^2\) identity for \(J\).

For one prime, the translation average modulo the subgroup of order \(p^j\) is the conditional expectation onto the frequencies divisible by \(p^j\).
The expectation beyond the largest active valuation is zero on the sum of active layers, since the mean is zero.
Reading successive differences in decreasing \(j\) therefore gives a finite real martingale starting at zero, with missing layers permitted.
The first-crossing bound integrated against \(4\lambda^2\,d\lambda\) gives \(\|M^*\|_4\le4x_4/3\).
Orthogonality of \(M_{i-1}d_i\) gives
\(\|\sum_i M_{i-1}d_i\|_2^2=\sum_i\mathbb E[M_{i-1}^2d_i^2]\le\|M^*\|_4^2y_4^2\).
Taking the reverse triangle inequality in \(L^2\) for \(M_{\rm last}^2\) and \(Q^2\) yields \(|x_4^2-y_4^2|\le(8/3)x_4y_4\).
The two roots for the extreme positive norm ratios are \(1/3\) and \(3\).
Changing deterministic layer signs preserves \(Q\) and costs at most \(9\) in \(L^4\) in each direction.
These multipliers commute and preserve the other valuation supports, so the inverse operation costs at most \(9^r\) for every sign choice.

For the randomized sum, the independent signs are indexed by a prime and a valuation at that prime.
Products of signs for different tuples may share factors.
Conditioning on the other arrays, the one-array fourth moment is \(3(\sum_i u_i^2)^2-2\sum_i u_i^4\) for real coefficients.
Iteration uses \(\|\sum_i |U_i|^2\|_2\le\sum_i\|U_i\|_4^2\), giving \(3^{r/4}\) in the norm even for an incomplete array of tuples.
Distinctness of the tuples makes each coefficient a single \(a_n\psi(nx)\).
Averaging the fourth power of the inverse-transform inequality and using that square-function triangle inequality once more on the circle gives the asserted upper bound for \(\|J\|_4\).
Finally \(\|J\|_2^3\le\|J\|_1\|J\|_4^2\) yields (6) with an absolute exponential constant.
It includes the empty prime set for a singleton support.
Pivot coordinates in the finite valuation matrix separate the rational span of the ratios, and integrality gives both \(\sqrt{t}\le\|a\|_2\) and \(W\le\|a\|_2^2\).

The positive and negative multiplicities on each membership class are at most \(W\).
Every intersection in the expansion contains its original nonempty set of indices, so it is a single gcd root group.
The term count is bounded by \(W(3^t-2^t)\) for each part.
A group of order \(d\) contributes either zero or \(d\le j\) to the \(j\)-th trace and one copy of \(f(dx)\) to the log modulus, up to its sign in the representation.
This proves (7), and (1) bounds both \(t\) and \(\log(1+W)\) as required by (8).
For the v129 test the two log means vanish, making the mean maximum exactly \(\|G\|_1/2\).
Bounded \(t\) on a subsequence with bounded \(H_1\) would bound \(W\) and its first numerator trace there.
The three exclusions and the \(\sqrt{k}\) comparison for balanced prime partitions thus apply to their stated families.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fourier coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Möbius inversion, uniqueness, both divisor ranges, norm normalization and logarithmic inversion. |
| [Finding](#finding) | [Endpoint tails](../../claims/Yin_C_G0147_v130.md#tail) | Positive-frequency sequence norm, long-divisor absorption, Parseval for the bounded restriction, liminf, logarithmic uniformity and integrability example. |
| [Finding](#finding) | [Prime valuation rank](../../claims/Yin_C_G0147_v130.md#rank) | Orthogonality, reverse filtration, fourth-moment norm comparisons, independent arrays, shared signs across tuples, interpolation, empty array and rank selection. |
| [Finding](#finding) | [Numerator and denominator](../../claims/Yin_C_G0147_v130.md#parts) | Coprimality, gcd intersections, signed count and bounds for every trace and finite log moment. |
| [Finding](#finding) | [Fixed-window test](../../claims/Yin_C_G0147_v130.md#window) | Mean maximum, necessary growth for every divergent pair sequence and balanced prime-family comparison. |
| [Finding](#finding) | [Normalized Hausdorff–Young inequality](../../claims/Yin_C_G0345_v637.md#limit) | Probability measure and coefficient norm for \(1<p_0\le2\). |
| [Finding](#finding) | [Transfer to irreducible minima](../../claims/Yin_C_G0147_v129.md#factor) | Bounded mean maximum, divergent first trace on the numerator and precise scope of the dyadic-window implication. |
| [Finding](#finding) | [Cyclotomic pair construction](../../claims/Yin_C_G0147_v129.md#input) | Identification of the coprime numerator and denominator for the balanced partition. |
| [Finding](#finding) | [Two-sided prime-partition estimate](../../claims/Yin_C_G0345_v330.md#statement) | Uniform \(\sqrt k\) size for the mean maximum over every eligible choice of \(2k\) primes and balanced partition. |
