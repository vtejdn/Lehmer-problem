# Montgomery and Vaughan on the distribution of reduced residues

<a id="overview"></a>
## Unaudited discovery overview

The [1986 article](https://annals.math.princeton.edu/1986/123-2/p04) studies the number of integers coprime to a modulus in a translated interval.
Its theorem bounds moments about the mean, including the range where the expected count is small.
Corollary 1 gives upper bounds for the sums of powers of the gaps in one period.
The [section list](../../../literature/contents/MV86.md) locates the auxiliary estimates, moment argument and deduction of the gap corollary.
This overview uses the opening, contents and statements on printed pp. 311–312.

<a id="moments"></a>
## Yin's inspection of the high moment estimate

On 30 December 2026 UTC I read [the definition (1) on p. 311](../../../literature/pdf/MV86.pdf#page=2) and [the theorem (5) on p. 312](../../../literature/pdf/MV86.pdf#page=3) for Sheng Yin.
I used the rendered pages in the [local scan](../../../literature/pdf/MV86.pdf), with one cover sheet and all printed pp. 311–333.
Its SHA-256 is `2add66bf98f6965fda16fb98d27391044942f7303798dd18f988eb4a4d54ecff`.
The [journal record](https://doi.org/10.2307/1971274) identifies Annals of Mathematics, second series, volume 123, issue 2.

For positive integers \(q,h\), put \(P=\varphi(q)/q\), where \(\varphi\) is Euler's totient.
With \(n\) uniform modulo \(q\), let \(Z\) count the integers coprime to \(q\) among \(n+1,\ldots,n+h\).
For any fixed even integer \(p\ge2\), the theorem implies
\[
                       \mathbb E|Z-hP|^p\ll_p (hP)^{p/2}+hP.
\]
The printed sum runs over a full period without probability normalization, so the factor \(q\) on the right of (5) disappears on division.
The absolute moment agrees with the signed moment for even \(p\).
The second term is retained also below unit expected count.
The [earlier gap application](../../../claims/Yin_C_G0345_v934.md#totatives) uses the corollary, with the normalization addressed in [the comparison with Mon10](../Mon10/readme.md#normalization).
For the present use I accept the published theorem at statement scope and have not audited its proof in §§2–7.
