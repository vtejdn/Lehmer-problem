---
author: Yin
---

# Wiener's lemma along primes and other subsequences

<a id="overview"></a>
## Unaudited discovery overview

Christophe Cuny, Tanja Eisner and Bálint Farkas study averages of squared Fourier coefficients along subsequences.
The [outline on p. 4](../../../literature/pdf/CEF19--arxiv-v6.pdf#page=4) locates the abstract criterion in Section 2, extremal behavior in Section 3, polynomial and prime sequences in Section 4, operator applications in Section 5 and continuous parameters in Section 6.
The [first page of v6](../../../literature/pdf/CEF19--arxiv-v6.pdf#page=1) warns of a gap in an example on polynomial return times on p. 13.
The application here concerns the ordinary sequence of all positive integers.

<a id="wiener"></a>
## The one-sided mean square formula

On 1 January 2027 UTC I checked the retained [arXiv v6 of 18 February 2023](https://arxiv.org/abs/1701.00101v6), including the rendered [Theorem 1.1 on p. 1](../../../literature/pdf/CEF19--arxiv-v6.pdf#page=1).
The SHA-256 of this local edition is `fdcc0b42f7f1472acfd9d8a984a1f061ab5f1eaf2db6abebe6705137d6d4e237`.
The [journal article](https://doi.org/10.1016/j.aim.2019.02.005) predates the warning in the retained edition.

For a finite complex Borel measure on the circle, the theorem uses the moments with exponent \(+n\).
The mean of their squared moduli over \(1\le n\le N\) tends to the sum of the squared moduli of the atomic masses.
The atomless case gives zero, as recorded in [R1940](../../reviews/Yin_R_G1940_v1.md#wiener-source).
Only that one-sided conclusion is used for attribution.
[C1039 v4, (7)](../../../claims/Yin_C_G1039_v4.md#atoms) derives the estimate directly for finite positive measures and [handles moving intervals and varying measures](../../../claims/Yin_C_G1039_v4.md#windows).
I did not audit the original proofs or use assertions about polynomial subsequences.
