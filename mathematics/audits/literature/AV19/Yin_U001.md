---
author: Yin
---

<a id="av19-u001"></a>
# Coefficient bounds by position in the ordered support

Theorem 1.1 of the [inspected preprint](readme.md#edition), page 2, equations (1.4)–(1.6), concerns a nonzero complex polynomial \(P(z)=\sum_{j=0}^{N}c_jz^{m_j}\) with \(0\le m_0<\cdots<m_N\).
For each \(0\le j\le N\) it gives
\[
        |c_j|\le {N\choose j}\,M(P),
        \qquad M(P)=\exp\!\int_0^1\log |P(e^{2\pi it})|\,dt .
\]
In particular, listing only the \(r\) nonzero coefficients in increasing exponent order gives \(N=r-1\), with \(j\) starting at zero.
The exponents may have arbitrary gaps, and the two endpoint coefficients have binomial factor one.
In the project's logarithmic convention the factor \(M(P)\) is \(\exp(m(P))\).

Corollary 1.1, page 2, equations (1.7)–(1.8), gives the same indexed bound for a nonzero trigonometric polynomial \(\sum_{j=0}^Nc_je^{2\pi i m_jt}\) with strictly increasing integer frequencies.
Multiplication by \(e^{-2\pi im_0t}\) translates the frequencies to nonnegative integers and preserves the modulus on the circle.
This also gives the Laurent polynomial formulation.

The statements and the one-variable induction in Section 2, pages 4–5, were checked in the preprint.
After shifting the least exponent to zero, the proof differentiates \(P\) and its reversal \(Q(z)=z^{m_N}P(1/z)\), which has the same measure.
Induction on the number of terms bounds \(m_j|c_j|\) and \((m_N-m_j)|c_j|\) by adjacent binomial multiples of \(m_NM(P)\).
Adding and using Pascal's identity proves the displayed estimate.
The historical derivative inequality \(M(P')\le(\deg P)M(P)\) in (2.5) is used as cited by the authors.
