---
author: Yin
---

# The sharp length of an initial zero coefficient segment in the rational orbit model

<a id="length"></a>
## The coefficient length in terms of the actual measure

There are examples satisfying all the [signed orbit separation and angular matching conclusions](Yin_C_G0916_v5.md#model) with the first \(K_j\) nonconstant coefficients zero, where their actual positive monic logarithmic measures \(\varepsilon_j\to0\) satisfy
\[
 K_j\varepsilon_j=\log(1/\varepsilon_j)+\log\log(1/\varepsilon_j)+O(1).
 \tag{1}
\]
They remain monic reciprocal irreducible polynomials over \(\mathbb Z[1/3]\) with one positive exterior root and constant term one, of increasing degrees and with every positive power of a root retaining the degree.
Their centered boundary first moments are uniformly bounded.
The budgets for the signed sums, periodic corrections, angular comparisons and tail levels can grow at any prescribed finite rates at each stage.
The primitive integral normalization still has logarithmic measure at least \(\log3+\varepsilon_j\).

Conversely, take any real monic reciprocal polynomial \(P\) with constant term one, exactly one positive exterior root \(e^\varepsilon\) counted with multiplicity, its inverse, and all other roots on the circle.
Write \(f=\log|P|-\varepsilon\) on the circle with probability Haar measure.
If the coefficients in degrees \(1,\ldots,K\) vanish then
\[
                        \|f\|_1\ge \sinh(K\varepsilon)/K.                \tag{2}
\]
Consequently if \(\|f\|_1\le M\), then as \(\varepsilon\downarrow0\),
\[
 K\varepsilon\le \log(1/\varepsilon)+\log\log(1/\varepsilon)+O_M(1).
 \tag{3}
\]
These estimates use the sizes of the coefficients of \(P\) only through the vanishing segment.
They describe the limit of such segments for the rational comparison class with bounded first moment.

Indeed reciprocity and Newton's identities give zero power sum for the full root list at each \(1\le n\le K\).
Reflection of the single exterior root into the disk changes that sum by \(-2\sinh(n\varepsilon)\).
Thus \(\widehat f(n)=\sinh(n\varepsilon)/n\), proving (2).
With \(x=K\varepsilon\ge1\), (2) gives \(e^x/x\ll_M1/\varepsilon\).
For \(L=\log(1/\varepsilon)\to\infty\) the function \(e^x/x\) increases for \(x>1\), first giving \(x\le2L\), then \(x\le L+\log L+O_M(1)\).
Smaller \(x\) already satisfies (3).

<a id="extension"></a>
## Extending the required low Fourier coefficients with bounded first moment

Use \(\widehat u(n)=\int u(t)e^{-int}\,d\nu(t)\) and take \(K\ge1\), \(\eta>0\).
The Poisson kernel \(P_{e^{-s}}\), for \(s>0\), is positive, of mean one and coefficients \(e^{-s|n|}\).
For \(0\le n\le K\) the \(n\)-th coefficient of
\[
 H_s(t)=(e^{Ks}\cos(Kt)-1)P_{e^{-s}}(t)
\]
is \(\tfrac12 e^{Ks}(e^{-s(K-n)}+e^{-s(K+n)})-e^{-sn}=\sinh(ns)\), including zero at \(n=0\).
The even function \(H_s\) has first moment at most \(e^{Ks}+1\).
Hence
\[
 J=-2\log|1-e^{it}|+\int_0^\eta H_s\,ds
\]
exists in \(L^1\), is even and centered, has norm at most \(C+\eta+(e^{K\eta}-1)/K\), and satisfies \(\widehat J(n)=\cosh(n\eta)/n\) for \(1\le n\le K\).
The integral at zero is justified by the integrable norm bound on \(s>0\).
The multiplier \(V_K=2\mathcal F_{2K}-\mathcal F_K\), with \(\mathcal F_N\) the mean-one Fejér kernel of order \(N\), equals one in Fourier coefficients for \(|n|\le K\), vanishes at \(|n|\ge2K\), and has \(L^1\) norm at most three.
For the [finite-frequency construction](Yin_C_G0916_v5.md#frequencies) with centered spike polynomial \(b_N\), replace its modification at the low frequencies by
\[
                         b=b_N+V_K*(J-b_N).
\]
This real centered trigonometric polynomial has precisely the required coefficients through \(K\) and agrees with \(b_N\) at every \(|n|\ge2K\).
Since \(\|b_N\|_1\le32\), it has \(\|b\|_1\ll1+\eta+(e^{K\eta}-1)/K\).

<a id="realization"></a>
## Preserving the high frequencies and the denominator

At stage \(j\) take \(\eta=e^{-j}\), \(L=\log(1/\eta)\) and \(K=\max(1,\lfloor(L+\log L)/\eta\rfloor)\).
Then \(e^{K\eta}/K\) is bounded by an absolute constant and the estimate for \(b\) in the preceding section is uniform.
In the finite-frequency construction choose its product modulus \(k_0>2K+10^5B_j\) and every test prime \(\ell>\max(2K,10^5B_j)\), increasing the absolute multiple of \(B_j\) if the new uniform first moment requires it.
All frequencies \(a\ell\) and \(ak_0\) used there are now outside the support of the change.
The outer polynomial, the simple circle-root construction and the finite congruences at two and three in the [irreducible realization](Yin_C_G0916_v5.md#realization) use exactly the low coefficients \(\cosh(n\eta)/n\) and the finite high-frequency list.
Choose the total degree larger than \(2K+2\) as well as the existing lower bounds, so that free interior pairs and the central entry remain available.
The rational approximation within the prescribed coefficient space may be made arbitrarily fine after \(K\) and the total degree are fixed.
Require additionally \(|\varepsilon_j-\eta|<\min(\eta/4,1/(jK))\) by continuity of the simple exterior root.
The achieved measure therefore satisfies \(K\varepsilon_j=L+\log L+O(1)\) and \(\log(1/\varepsilon_j)=L+o(1)\), yielding (1).
The centered logs keep their uniform first moment by the preceding bound and the unchanged radial and phase estimates.
Their fixed Fourier coefficients tend to zero by the formula preceding (3).
The [prime rows](Yin_C_G0916_v5.md#rows) and [joint orbit estimates](Yin_C_G0916_v5.md#orbit) depend only on the selected high frequencies, the uniform first moment and the same irreducible root configuration, so all the stated finite-budget conclusions persist.
This construction does not produce an integral monic polynomial of small positive measure.

## Assessment history

### Decision sharp-initial-zero-segment

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:43 |
| status | proved |
| reason | The exact reflected Newton coefficient gives the necessary length bound and the Poisson kernel extension attains it with all finite orbit tests and the prescribed rational denominator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two-term sharp length at the actual measure](#length) | Two-term sharp length at the actual measure. |
| argument | [Exact extension of the low Fourier coefficients](#extension) | Exact extension of the low Fourier coefficients. |
| argument | [Uniform realization on each height and exponent budget](#realization) | Uniform realization on each height and exponent budget. |
| dependency | [Orbit model and separation conclusions](Yin_C_G0916_v5.md#model) | Orbit model and separation conclusions. |
| dependency | [Irreducible realization with prescribed low coefficients](Yin_C_G0916_v5.md#realization) | Irreducible realization with prescribed low coefficients. |
| dependency | [High-frequency and angular comparisons](Yin_C_G0916_v5.md#orbit) | High-frequency and angular comparisons. |
| review | [Sharp length, approximation and preservation of the orbit tests](../audits/reviews/Yin_R_G1189_v1.md#finding) | Sharp length, approximation and preservation of the orbit tests. |

## Current assessment

[Selected decision](#decision-sharp-initial-zero-segment)
