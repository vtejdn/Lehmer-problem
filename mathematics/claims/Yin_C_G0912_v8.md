---
author: Yin
---

# Exact invariance of the least quadratic cyclotomic correction under integer dilation

<a id="dilation"></a>
## Descending an integral correction through a prime

Use probability circle measure and put \(L_n(t)=\log|1-e^{int}|\).
Write \(\mathcal L\) for the lattice of finite integer sums of the \(L_n\), including zero, and let \(\rho(f)=\inf_{g\in\mathcal L}\|f+g\|_2\) for real \(f\in L^2\).
For every positive integer \(m\),
\[
                   \rho(f(m\,\cdot))=\rho(f).                           \tag{1}
\]
Every attaining correction to \(f(m\,\cdot)\) has the form \(g(m\,\cdot)\) for an attaining correction \(g\) to \(f\).
There is also a quantitative assertion.
If \(G\in\mathcal L\) has any nonzero binomial exponent at an index not divisible by \(m\), then
\[
                 \|f(m\,\cdot)+G\|_2^2\ge \rho(f)^2+\tfrac14.           \tag{2}
\]
Binomial exponents are unique since the first occupied index \(n\) has Fourier coefficient \(-b_n/2\) in their sum.
In particular every nonzero sum in \(\mathcal L\) has squared norm at least \(1/2\).

For a prime \(p\), split \(G=g_1(p\,\cdot)+g_0\), with \(g_0\) supported on binomial indices prime to \(p\) and \(g_1\in\mathcal L\).
For any such index \(n\), averaging \(L_n((t+2\pi j)/p)\) over \(j=0,\ldots,p-1\) gives \(L_n(t)/p\).
Indeed multiplication by \(n\) permutes the residue classes modulo \(p\) and the product over the \(p\)-th roots of unity is \(1-e^{int}\).
By linearity and changing variables,
\[
      \langle u(p\,\cdot),g_0\rangle=p^{-1}\langle u,g_0\rangle
\]
for \(u\in L^2\).
Set \(u=f+g_1\) and use the isometry of dilation to obtain the exact identity
\[
 \|f(p\,\cdot)+G\|_2^2
   =(1-p^{-1})\|u\|_2^2+p^{-1}\|u+g_0\|_2^2+(1-p^{-1})\|g_0\|_2^2.   \tag{3}
\]
Both \(g_1\) and \(g_1+g_0\) are integral corrections.
Thus (3) bounds the left side below by \(\rho(f)^2\) and adds at least \(1/4\) when \(g_0\ne0\).
The reverse inequality in (1) follows by dilating every correction to \(f\).
Iteration over the prime factors of \(m\) proves (1).
At each step a correction either has a nonzero \(g_0\), giving (2) at once by (1) for the remaining factors, or descends exactly with its squared norm unchanged.
If (2)'s index condition holds some step has a nonzero \(g_0\).
This also proves the characterization of all attaining corrections.

<a id="attainment"></a>
## A locally finite set of minimizers for general circle functions

Fix \(f_0\in L^2\) real and \(0\le r<1/(2\sqrt2)\).
A single finite list of lattice elements contains all minimizers and achieves the minimum for every real \(f\) with \(\|f-f_0\|_2\le r\).
Indeed every \(g\in\mathcal L\) competitive with zero satisfies \(\|g\|_2\le2(\|f_0\|_2+r)\).
The [short divisor inversion bound](Yin_C_G0912_v7.md#finite) bounds both the number of its binomial exponents and their absolute values in terms of this norm alone.
At any prefix \(g_*\) of such a vector, choose \(N\) so that the \(L^2\) projection of \(f_0+g_*\) onto frequencies \(|j|\ge N\) has norm strictly less than \(1/(2\sqrt2)-r\).
The corresponding projection for \(f+g_*\) has norm strictly less than \(1/(2\sqrt2)\) for every \(f\) in the ball.
A nonzero suffix \(h\) starting at \(N\) or later lives in that frequency space and has \(\|h\|_2\ge1/\sqrt2\).
Hence \(\|f+g_*+h\|_2^2>\|f+g_*\|_2^2\) by expansion and Cauchy–Schwarz.
Discard the suffix at the first such gap.
All earlier occupied indices had finitely many choices, their amplitudes are bounded integers and the uniform support bound limits the depth of this tree.
The resulting finite list contains zero and strictly dominates all competitive elements outside it.

<a id="lehmer-family"></a>
## The complete set of substitutions of Lehmer's polynomial

Let \(P=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1\).
For every \(m\ge1\), among all signed integral cyclotomic corrections to \(P(X^m)\) the unique minimizing boundary logarithm is obtained by dividing by \(1+X^m\).
Its squared centered norm is strictly between \(1.409\) and \(1.412\).
Every other correction has squared centered norm greater than \(1.42\).
Indeed \(m(P(X^m))=m(P)\) by Haar invariance, where \(m(P)\) here denotes logarithmic Mahler measure.
The [fixed-degree certificate](Yin_C_G0912_v7.md#lehmer) gives the complete list under the threshold for \(m=1\).
Corrections supported on multiples of \(m\) descend with equality, and (2) puts every other correction above \(1.409+1/4>1.42\).
Cyclotomic numerator and denominator representations that cancel to the same log give the same correction.
The positive measure is fixed across this family, although its degrees tend to infinity.

## Assessment history

### Decision dilation-of-nearest-corrections

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:12 |
| status | proved |
| reason | The prime splitting identity preserves the optimum and separates all corrections outside the dilated lattice. Uniform truncation gives locally finite sets of minimizers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Descent through primes](#dilation) | Descent through primes. |
| argument | [Locally finite minimizers in quadratic mean](#attainment) | Locally finite minimizers in quadratic mean. |
| argument | [Exact correction throughout the substitution family](#lehmer-family) | Exact correction throughout the substitution family. |
| dependency | [Bound on integral binomial exponents](Yin_C_G0912_v7.md#finite) | Bound on integral binomial exponents. |
| dependency | [Degree-ten minimum](Yin_C_G0912_v7.md#lehmer) | Degree-ten minimum. |
| review | [Dilation and substitution family](../audits/reviews/Yin_R_G1180_v1.md#finding) | Prime splitting and the global threshold. |
| review | [Finite covering on a ball](../audits/reviews/Yin_R_G1180_v1.md#attainment-finding) | Local existence and uniform finite list. |
| review | [Separate local check](../audits/reviews/Yin_R_G1181_v1.md#finding) | Dependency and uniform support and frequency truncation on the ball. |

## Current assessment

[Selected decision](#decision-dilation-of-nearest-corrections)
