# Johnston and Yang on error terms in the prime number theorem

<a id="overview"></a>
## Unaudited discovery overview

The paper estimates the errors for the prime counting function and the two Chebyshev functions.
The [introduction](../../../literature/pdf/JY22.pdf#page=1) explains how the authors use regions without zeros and density estimates for zeros of the zeta function.
[Section 3](../../../literature/pdf/JY22.pdf#page=7) addresses the prime power sum, and [Section 4](../../../literature/pdf/JY22.pdf#page=11) passes to the other functions.
I used the abstract, introduction, statement of results and section headings for this overview.
I retained the [22-page preprint](../../../literature/pdf/JY22.pdf) at [arXiv:2204.01980v2](https://arxiv.org/abs/2204.01980v2), posted on 20 April 2022 and dated 21 April in the file.

<a id="error"></a>
## A uniform interval estimate

On 31 December 2026 UTC I checked the definitions on p. 1 and the statement on [p. 2, Theorem 1.1, (1.3)](../../../literature/pdf/JY22.pdf#page=2), including comparison with the rendered theorem.
With natural logarithms and \(\psi(x)=\sum_{p^k\le x,\ k\ge1}\log p\), where \(p\) ranges over primes, for real \(x\ge2\) it gives
\[
     |\psi(x)-x|\le9.39x(\log x)^{1.515}\exp(-0.8274\sqrt{\log x}).
\]
In particular, on \([aX,bX]\) for any fixed \(0<a<b\), a sum of \(\log p\) over an interval with endpoints in that range equals its length with error \(O_{a,b,A}(X/(\log X)^A)\) for every fixed \(A>0\).
Indeed the contribution of exponents two or more through \(bX\) is at most \(O_b(\sqrt X\log^2 X)\) by counting the possible bases and exponents.
Subtract the two estimates at the endpoints, with individual endpoint terms \(O_b(\log X)\).

I accept the stated error bound at statement and applicability depth.
I did not audit the proof, its numerical inputs or the journal version.
The interval deduction is elementary.
The retained file has 278380 bytes and SHA-256 `565993a6def48b237a68a92acba604f2c42f99165e0e71e390f8e21a313b74b2`.
