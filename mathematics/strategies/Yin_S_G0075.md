---
author: Yin
---

# Finite free multiplication before the reciprocal lift

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek integral spectra near the trace interval by multiplicative convolution and test whether the small exterior roots can be retained in an integral factor. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test the arithmetic cost at unequal ranks and the possibility of extracting a monic factor from a rational output. |

<a id="mechanism"></a>
## Positive spectra and zero roots

On 31 December 2026 UTC I selected this construction test under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
I asked for a construction without a prescribed small input as the [integer-valued method](Yin_S_G0074.md#defer) still needs a threshold in advance.
A strategy delegate proposed changing the operation in the [finite additive test](Yin_S_G0070.md#inputs).
The [exclusion for addition](../claims/Yin_C_G1003_v5.md#statement) leaves multiplication open.
The elementary [degree two examples](../audits/literature/MSS15/Yin_U001.md#degree-two-integer-counterexamples) already require checking denominators.

Take monic integer polynomials of degree \(n\) with nonnegative real roots and with \(r,s\) positive roots \(a_i,b_i\), respectively, counting multiplicities and taking \(1\le r\le s\le n\).
After removing zero roots the [symmetric multiplicative convolution](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) has the form
\[
             f(X)=\sum_{j=0}^r(-1)^j
                 \frac{e_j(a)e_j(b)}{\binom nj}X^{r-j}.
\]
Here \(e_j\) is the elementary symmetric polynomial, with \(e_0=1\).
Test the lift \(z^r f(2+z+z^{-1})\).
The omitted factors give only roots at minus one in the full lift.
The candidate must pay the leading coefficient after clearing denominators, unless a separate monic integral factor can retain a small positive contribution.
A scalar nonzero input of full rank can simply copy or rescale the other polynomial.
The direct construction seeks two nonscalar inputs.

<a id="first"></a>
## The first arithmetic test

The first proposal uses two short lists of positive roots and many zeros to make the exterior overshoot small by integral scaling.
I requested a proof with the ranks equal, including the cost at the constant coefficient and the fate of factor extraction at the proposed prime parameters.
For the general test one rank can be much smaller than the other and a whole-lift estimate may not control an individual factor.
I will compare the spectral restrictions and the divisibility of the same output in those regimes.
