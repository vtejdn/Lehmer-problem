# Dusart on explicit estimates over the primes

<a id="overview"></a>
## Unaudited discovery overview

On 26 December 2026 UTC I read the abstract and opening discussion on pp. 1–2, selected passages on pp. 4–5 and the statements and proof outlines relevant to the prime sums on pp. 9–11.
The [full preprint](../../../literature/pdf/Dus10--arxiv-v1.pdf#page=1) has 20 pages, with matching printed and PDF page numbers and no printed contents list.
It is [arXiv:1002.0442v1](https://arxiv.org/abs/1002.0442v1), posted 2 February 2010 and internally dated 24 January 2007.
I checked the statement on p. 10 against the rendered page.
I have not checked the numerical computations, earlier inputs or full proofs.

The [introduction](../../../literature/pdf/Dus10--arxiv-v1.pdf#page=1) defines \(\vartheta\) by summing \(\log p\) over primes through \(x\) and \(\psi\) by including their powers.
The method combines information on the zeros of the zeta function with estimates of the contribution of higher prime powers in [Section 3.2](../../../literature/pdf/Dus10--arxiv-v1.pdf#page=4).
For the prime counting function \(\pi(x)\), [Theorem 6.9, p. 9](../../../literature/pdf/Dus10--arxiv-v1.pdf#page=9) gives two-sided estimates with explicit lower cutoffs by integrating bounds on \(\vartheta\).
The paper also treats the prime with a prescribed index, reciprocal sums and products over primes.

<a id="weighted"></a>
## The weighted prime sum

[Theorem 6.11, p. 10](../../../literature/pdf/Dus10--arxiv-v1.pdf#page=10) gives an explicit version of the estimate often called Mertens' first theorem.
With \(E=-\gamma-\sum_{j\ge2}\sum_p(\log p)/p^j\), the difference
\[
           \sum_{p\le x}\frac{\log p}{p}-\log x-E
\]
is bounded below by \(-0.2/\log x-0.2/\log^2 x\) for \(x>1\) and above by \(0.2/\log x+0.2/\log^2 x\) for \(x\ge2974\).
The argument on [pp. 10–11](../../../literature/pdf/Dus10--arxiv-v1.pdf#page=11) compares \(\vartheta(x)-x\) divided by \(x\) to the integral of the same error at \(y\) against \(dy/y^2\), then cites Theorem 5.2 and a finite verification.
The neighboring Theorems 6.10 and 6.12 concern the sum of reciprocals and the Euler product respectively.
This supplies a comparison for the bounded error in the weighted sum.
The elementary factorial argument in the project provides its own constants.

<a id="prime-powers"></a>
## The Chebyshev bound with prime powers

On 27 December 2026 UTC I checked the definition on [p. 1](../../../literature/pdf/Dus10--arxiv-v1.pdf#page=1) and the two displayed statements on [printed and PDF p. 4](../../../literature/pdf/Dus10--arxiv-v1.pdf#page=4) for Sheng Yin in the same version.
The rendered formulas give \(\psi(x)-\vartheta(x)<1.00007\sqrt{x}+1.78x^{1/3}\) in Proposition 3.2 and \(\vartheta(x)-x<x/36260\) in Proposition 5.1 for \(x>0\).
Here \(\psi(x)=\sum_{p^h\le x}\log p\) includes every positive exponent, and \(\vartheta\) retains only \(h=1\).
Together the statements give the classical upper bound \(\psi(x)=O(x)\) for \(x\ge1\).
This is a reference for the estimate, with no priority claim.
The [prime sum calculation](../../../claims/Yin_C_G0901_v618.md#sum) proves the needed upper bound directly by a factorial identity.
I have not checked the original computations or proof of the sharper estimates and use them solely to locate the classical result.
