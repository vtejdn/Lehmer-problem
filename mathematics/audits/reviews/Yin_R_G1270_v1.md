---
author: Yin
---

# Review of cyclotomic sampling with growing coefficient length

On 2026-12-10T19:15 UTC a reviewer outside the development of G0147 physical version 18 independently checked its four prepared sections and the fixed inputs listed below.
The reviewer had worked on earlier cyclotomic sampling and Salem constructions in this family.
This inspection used the complete candidate, its cited interfaces and independent calculations, without the current developers' argument discussion or earlier verdicts on this proof.

<a id="finding"></a>
## The conductor count, growing-length bounds and zero-free estimate hold

For each nonzero frequency \(h\), the orbit integral is \(c_m(h)/\varphi(m)\) and the circle integral is zero.
The fixed Ramanujan bound controls its sum of absolute values by \(M^{o_A(1)}\) because \(Kd\le M^{A+1}\) eventually.
Taking the triangle inequality before summing over orders charges the nonconstant Wiener sum once, independent of the number of frequencies or the constant coefficient.
For a list of \(J\) tests the union of the exceptional sets has cardinality bounded by \(J\,15^{K+2}M^{\epsilon/8+o_A(1)}\).
The exponent charged is \(\epsilon((\log15)/100+1/8)<0.153\epsilon\), leaving room to absorb any fixed \(J\) asymptotically.
The proof uses an absolute bounded number of tests, and does not require the list or its exceptional set to be universal over \(P\).
For a monomial, direct evaluation gives its log coefficient modulus in both means.

For the upper estimate, \(W(|P|^2)\le B^2\), so \(W(q)\le2\) and the nonconstant part of the logarithmic truncation costs at most \(\frac12\sum_{j\le K}2^j/j\le2^{K+1}\).
The constant \(\log B\) has no sampling cost even when \(B\) grows.
The frequencies of \(q^j\) have modulus at most \(jd\).
In the Turán–Nazarov source use the interval of length one, exponential frequencies \(2\pi i e_j\), and a measurable sublevel set of positive Haar mass.
The exponential prefactor is one; taking the \((s-1)\)-th root leaves the absolute source constant as an unpowered prefactor in the sublevel bound.
Also \(\|P\|_\infty\ge1\) since any nonzero integral Fourier coefficient is bounded by the supremum, and a sublevel set of zero measure already satisfies the inequality.
The layer-cake identity for \(\exp(-j|P|^2/B^2)\) evaluates its integral as the integral against \(e^{-w}\,dw\) of the mass at threshold \(B\sqrt{w/j}\).
The resulting gamma factor is uniformly bounded for \(0<\nu\le1\).
The omitted nonnegative series has integral bounded by an absolute multiple of \(B^\nu\sum_{j>K}j^{-1-\nu/2}\le (2/\nu)(B/\sqrt K)^\nu\), validating the direction of (2) at every nonzero resultant.
At a zero resultant, the stated convention and \(\mu\ge0\) from the leading coefficient in Jensen's formula suffice for (2).
For \(H=\log K\) and \(B\le H/[8(D+2)\log H]\), eventually \(B/\sqrt K\le K^{-1/4}\) and \(s-1\le B\).
Thus the error before adding \(v\) is \(O(B\exp(-H/(4B)))=O(H^{-D})\), and \(v\) is smaller still.

The auxiliary test \(q^L\) costs at most \(2^L\) in the Wiener norm and stays within the same frequency cutoff.
For large \(K\), \(L\ge K/(12\log K)\), giving \(B/\sqrt L\le2t\), with \(2^\nu\le2\).
On \(|P|\le t\), the stated lower bound for \(q^L\) follows from \(2L(3\log K/K)\le1\).
These two estimates give the required orbit mass bound even if the displayed right side exceeds one.
On the complement, \(q^{K+1}\le\exp(-(K+1)3\log K/K)\le K^{-3}\) and \(2(K+1)(1-q)\ge1\) eventually.
On a nonvanishing orbit the tail is always at most \(\log(B/\min|P|)\).
Its average is at least \(\eta-v\), so removing the complementary contribution leaves at least \(\eta-v-K^{-3}\ge\eta/2\).
Dividing by the upper bound for the sublevel mass gives exactly the direction of (3), including when this only gives a weak pointwise bound.

The Frobenius length inequality applies to the monic irreducible noncyclotomic minimum with nonzero constant term, and a prime between \(2B\) and \(4B\) gives \(\mu\ge(\log2)/(4B)\).
Under the stated length bound, \(\log t=\log B+(\log(3H)-H)/2\le-0.45H\) eventually.
Hence \(t^\nu\le \exp(-0.45H/B)\le H^{-18}\), and the measure lower bound exceeds the minimum admissible deficit.
At \(R_m=1\), multiplication by \(P\) is an integral unimodular map on the free integral power basis of the cyclotomic quotient, so applying its inverse to one gives an integral polynomial representative.
For every such representative, including Laurent representatives, evaluation at a minimizing primitive point gives \(\log\|Q\|_1\ge c' H^{18}/B-\log B\).
This eventually exceeds \((\log\log M)^{10}\) since \(H=\log\log M+O_\epsilon(1)\).
At \(R_m=0\) an inverse is impossible by evaluation at a zero.
These estimates apply on the prescribed good conductors and place a necessary size condition on representatives whenever the resultant is a unit.

For real reciprocal even-degree \(P\) without a circle zero, the centered value is real and continuous of constant strict sign, so the chosen \(w\) has Wiener norm one, values in \([\delta,1]\) and frequencies of modulus at most \(d/2\).
The affine change then gives \(W(x)\le(2+1+\delta)/(1-\delta)\le7\).
Direct substitution shows that \(c_\delta(1+2rx+r^2)\) has values \(\delta\) and one at \(x=-1,1\) respectively and is exactly \(w\).
The real logarithm series for \(|1+r e^{i\theta}|^2\) yields the Chebyshev expansion with the displayed signs.
The recurrence charges at most \(14\cdot15^j+15^{j-1}\le15^{j+1}\), starting at \(T_0=1\) and \(W(T_1)\le7\).
The truncated nonconstant sum is bounded by \(2\sum_{j\le K}15^j/j<15^{K+2}\), and the maximal frequency is at most \(Kd/2\).
The two mean approximations each pay the uniform tail, bounded using \(\log r\le-2\sqrt\delta\) and \(1-r=2\sqrt\delta/(1+\sqrt\delta)\ge\sqrt\delta\).
The condition \(B/g=o((\log M)^2)\) gives \(K\sqrt\delta\to\infty\) for fixed \(\epsilon>0\), including when \(\delta\) is clipped at \(1/2\).
This proves (5) with the specified exceptional set and no bound on the number of coefficients.
The upper estimate continues to admit circle zeros; the last two-sided estimate needs the positive circle minimum.
I found no gap in the four prepared sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Conductor sampling](../../claims/Yin_C_G0147_v18.md#sampling) | Polynomial frequency range, nonconstant Wiener sum and simultaneous exceptional count. |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_G0147_v18.md#upper) | Sublevel bound, logarithmic tail, zero orbits and growing-length rate. |
| [Finding](#finding) | [Inverse estimate](../../claims/Yin_C_G0147_v18.md#inverse) | Extra test, deficit threshold, lower length bound and all integral or Laurent inverse representatives. |
| [Finding](#finding) | [Zero-free reciprocal estimate](../../claims/Yin_C_G0147_v18.md#positive) | Centering, Chebyshev expansion, Wiener cost, two tails and the relative minimum condition. |
| [Finding](#finding) | [Absolute Ramanujan mean](../../claims/Yin_C_G0147_v11.md#sampling) | Uniform estimate for nonzero frequencies of polynomial size. |
| [Finding](#finding) | [Measurable-set Turán–Nazarov inequality](../literature/BS13/Yin_U001.md#bs13-u001) | Imaginary frequencies, normalized measure and absolute base constant at statement level. |
| [Finding](#finding) | [Frobenius coefficient-length inequality](../../claims/Yin_C_G0217_v2.md#bounded-length-gap) | Noncyclotomic unit minimum and the prime choice giving \((\log2)/(4B)\). |
